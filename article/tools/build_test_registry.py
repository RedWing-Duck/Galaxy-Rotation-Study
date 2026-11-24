"""Test registry builder (Phase B). Parses the test cards in article/packets/NN-*.md and writes
article/packets/test-registry.csv. Commit hashes and UTC times are looked up from git (never typed by hand):
  prereg commit = first commit that added the card's `prereg:` file; result commit = first commit that added its `result:` file.
Card format (one per test, under '## Pre-registered results' or '## Exploratory results'):
  ### <TEST-ID>: <question>
  - chapter: <WHERE-WE-ARE-NOW chapter number(s)>
  - scale: <...>
  - prereg: <path>            (exploratory cards: "none")
  - result: <path>
  - outcome: <supported | not supported | not detected | cannot tell | blocked | measurement | exploratory>
    (measurement = a pre-registered measurement or classification with no pass/fail prediction; counted separately)
  - erratum: <none | text>
Usage: python3 article/tools/build_test_registry.py"""
import csv, glob, os, re, subprocess
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
OUT = os.path.join(ROOT, "article", "packets", "test-registry.csv")
OUTCOMES = {"supported", "not supported", "not detected", "cannot tell", "blocked", "measurement", "exploratory"}


def first(path):
    if not path or path == "none": return "", ""
    s = subprocess.check_output(["git", "-C", ROOT, "log", "--diff-filter=A", "--format=%H", "--", path], text=True).split()
    if not s: raise SystemExit(f"not committed: {path}")
    h = s[-1]
    t = subprocess.check_output(["git", "-C", ROOT, "show", "-s", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", "--format=%cd", h],
                                text=True, env={**os.environ, "TZ": "UTC"}).strip()
    return h, t


def main():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "article", "packets", "[0-9][0-9]*-*.md"))):
        txt = open(f, encoding="utf-8").read(); section = ""
        for block in re.split(r"(?m)^(?=## |### )", txt):
            if block.startswith("## "): section = block.splitlines()[0][3:].strip().lower(); continue
            if not block.startswith("### ") or section.startswith("disclosures"): continue
            m = re.match(r"### ([A-Z0-9][A-Za-z0-9.\-]*): (.+)", block.splitlines()[0])
            if not m: continue
            fld = dict(re.findall(r"(?m)^- ([a-z ()]+): (.+)$", block))
            oc = fld.get("outcome", "").strip().lower()
            if oc not in OUTCOMES: raise SystemExit(f"{os.path.basename(f)} {m.group(1)}: bad outcome '{oc}'")
            path_of = lambda v: (v.strip().split() or ["none"])[0].strip("`;,")   # first token is the path; the rest is a note
            ph, pt = first(path_of(fld.get("prereg", "none")))
            rh, rt = first(path_of(fld.get("result", "none")))
            if ph and rt and pt > rt: raise SystemExit(f"{m.group(1)}: pre-registration committed after result")
            rows.append(dict(test_id=m.group(1), packet=os.path.basename(f)[:2], chapter=fld.get("chapter", ""), scale=fld.get("scale", ""),
                             question=m.group(2).strip(), outcome=oc, exploratory="yes" if section.startswith("exploratory") else "no",
                             prereg_file=path_of(fld.get("prereg", "none")), prereg_commit=ph, prereg_utc=pt,
                             result_file=path_of(fld.get("result", "none")), result_commit=rh, result_utc=rt,
                             erratum="no" if fld.get("erratum", "none").strip() == "none" else "yes",
                             rule=fld.get("rule (verbatim)", "").strip()))
    hyp = os.path.join(ROOT, "article", "packets", "hypotheses.csv")      # test_id, hypothesis, hyp_type (drafted by the article agent, reviewed by the coordinator)
    H = {r["test_id"]: r for r in csv.DictReader(open(hyp))} if os.path.exists(hyp) else {}
    for r in rows:
        h = H.get(r["test_id"], {})
        r["hypothesis"] = h.get("hypothesis", ""); r["hyp_type"] = h.get("hyp_type", "")
        if h.get("rule"):                                                          # verbatim rule extracted from the pre-registration file overrides the card
            q = h["rule"].strip().strip('"')
            if q not in open(os.path.join(ROOT, r["prereg_file"]), encoding="utf-8").read():
                raise SystemExit(f"{r['test_id']}: rule text not found verbatim in {r['prereg_file']}")
            r["rule"] = h["rule"]
    pk = os.path.join(ROOT, "article", "packets", "prior-knowledge.csv")   # what the pre-registration itself says was known or seen
    PK = {r["test_id"]: r for r in csv.DictReader(open(pk))} if os.path.exists(pk) else {}
    import datetime, json, statistics
    for r in rows:
        q = PK.get(r["test_id"])
        if q and q["quote"] not in open(os.path.join(ROOT, r["prereg_file"]), encoding="utf-8").read():
            raise SystemExit(f"{r['test_id']}: prior-knowledge quote not found in {r['prereg_file']}")
        r["prior_knowledge"] = q["prior_knowledge"] if q else ("none" if r["exploratory"] == "no" else "")
        if r["prereg_utc"] and r["result_utc"]:
            t = lambda x: datetime.datetime.strptime(x, "%Y-%m-%dT%H:%M:%SZ")
            r["gap_s"] = str(int((t(r["result_utc"]) - t(r["prereg_utc"])).total_seconds()))
        else:
            r["gap_s"] = ""
    gaps = [int(r["gap_s"]) for r in rows if r["exploratory"] == "no" and r["gap_s"]]
    stats = dict(n=len(gaps), median_s=statistics.median(gaps), min_s=min(gaps), max_s=max(gaps),
                 n_under_60s=sum(g < 60 for g in gaps), n_under_120s=sum(g < 120 for g in gaps), n_under_600s=sum(g < 600 for g in gaps),
                 n_over_1h=sum(g >= 3600 for g in gaps), n_negative=sum(g < 0 for g in gaps))
    pre = [r for r in rows if r["exploratory"] == "no" and r["gap_s"]]
    pairs = {(r["prereg_commit"], r["result_commit"]) for r in pre}
    pairgaps = sorted({(a, b): int(r["gap_s"]) for r in pre for a, b in [(r["prereg_commit"], r["result_commit"])]}.values())
    stats.update(n_commit_pairs=len(pairs), n_prereg_commits=len({r["prereg_commit"] for r in pre}),
                 median_s_by_pair=statistics.median(pairgaps))
    json.dump(stats, open(os.path.join(ROOT, "article", "packets", "registry-stats.json"), "w"), indent=1)
    canon = {"solar": "solar-system", "wide": "wide-binaries", "gcs": "globular-clusters", "mw": "milky-way", "lg": "local-group"}
    for r in rows:                                   # first named scale, normalised (e.g. "disks (cosmic)" -> "disks")
        first_scale = re.split(r"[ /(]", r["scale"].strip().lower())[0]
        r["scale_group"] = canon.get(first_scale, first_scale)
    ids = [r["test_id"] for r in rows]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup: raise SystemExit(f"duplicate test IDs: {sorted(dup)}")
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["test_id", "packet", "chapter", "scale", "question", "outcome", "exploratory", "prereg_file",
                                           "prereg_commit", "prereg_utc", "result_file", "result_commit", "result_utc", "erratum", "hyp_type", "hypothesis", "rule", "scale_group", "prior_knowledge", "gap_s"])
        w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} tests -> {OUT}")


if __name__ == "__main__":
    main()
