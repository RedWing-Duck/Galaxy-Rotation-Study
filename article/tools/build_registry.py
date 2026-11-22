"""Build the document-level pre-registration registry from git history.
For each committed *PREREGISTRATION* file: first commit (hash, UTC), the matching report(s) and their first commit,
and whether the pre-registration commit strictly precedes the report commit. Also flags files whose code (.py) in the
same directory was first committed before the pre-registration. Usage: python3 article/tools/build_registry.py"""
import csv, os, re, subprocess
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
OUT = os.path.join(ROOT, "article", "packets", "prereg-documents.csv")


def git(*a): return subprocess.check_output(["git", "-C", ROOT, *a], text=True).strip()


def first_commit(path):
    s = git("log", "--diff-filter=A", "--follow", "--format=%H %cI", "--", path).splitlines()
    if not s: return None, None
    h, t = s[-1].split(" ", 1)
    ts = git("log", "-1", "--format=%ct", h)
    return h, int(ts), t


def ts_iso(h):
    return git("show", "-s", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", "--format=%cd", h) if h else ""


MANUAL = {
    "PREREGISTRATION.md": ["report/phase9_passfail.md"],
    "bitorsion-tests/ONCEOVER-1A-PREREGISTRATION.md": ["bitorsion-tests/ONCEOVER-1-REPORT.md"],
    "bitorsion-tests/ONCEOVER-1B-PREREGISTRATION.md": ["bitorsion-tests/ONCEOVER-1-REPORT.md"],
    "decisive-tests/PREREGISTRATION.md": ["decisive-tests/DECISIVE-TESTS-REPORT.md"],
    "explore/BRIDGE_PREREGISTRATION.md": ["explore/bridge_results.json"],
    "explore/GAS_TEST_PREREGISTRATION.md": ["explore/gas_test_results.json"],
    "explore/MEMORY_PREREGISTRATION.md": ["explore/memory_results.json"],
    "explore/SWITCHED_PREREGISTRATION.md": ["explore/switched_results.json"],
    "failure-set-classes/PREREGISTRATION-FEATURES-2.md": ["failure-set-classes/FEATURE-HEIGHTS-2-REPORT.md"],
    "failure-set-classes/PREREGISTRATION.md": ["failure-set-classes/FAILURE-SET-TESTS-REPORT.md"],
    "next-phase/B2-B1-PREREGISTRATION.md": ["next-phase/B1-B2-B3-REPORT.md"],
    "phase10-time-data/ENVIRONMENT-PREREGISTRATION.md": ["phase10-time-data/PHASE10-ENVIRONMENT-REPORT.md"],
    "phase10-time-data/NEXT-1-2-PREREGISTRATION.md": ["phase10-time-data/PHASE10-NEXT-1-2-REPORT.md"],
    "phase10-time-data/OPTIONS-2-3-PREREGISTRATION.md": ["phase10-time-data/PHASE10-OPTIONS-2-3-REPORT.md"],
    "phase11-handedness/OUTER-SPIN-PREREGISTRATION.md": ["phase11-handedness/PHASE11-STEP3-COSMIC-AXIS-REPORT.md"],
    "phase11-handedness/STEP1-IMPLEMENTATION-PREREGISTRATION.md": ["phase11-handedness/PHASE11-STEP1-STELLAR-DISKS-REPORT.md"],
    "phase12b-sweep/CANDIDATES-2-3-4-PREREGISTRATION.md": ["phase12b-sweep/REPORT.md"],
    "phase12b-sweep/GAP10-PREREGISTRATION.md": ["torsion-tests/GAPS-9-11-REPORT.md"],
    "phase12b-sweep/GAP11-PREREGISTRATION.md": ["torsion-tests/GAPS-9-11-REPORT.md"],
    "phase12b-sweep/GAPS-1-2-PREREGISTRATION.md": ["phase12b-sweep/GAPS-REPORT.md"],
    "phase12b-sweep/GAPS-3-4-PREREGISTRATION.md": ["phase12b-sweep/GAPS-REPORT.md"],
    "phase12b-sweep/PREREGISTRATION.md": ["phase12b-sweep/REPORT.md"],
    "phase2-fT/STEPS-5-8-PREREGISTRATION.md": ["phase2-fT/STEP5-REPORT.md", "phase2-fT/STEP8-REPORT.md"],
    "phase3b-solver/GAP5-PREREGISTRATION.md": ["phase12b-sweep/GAPS-REPORT.md"],
    "torsion-tests/GAP9-PREREGISTRATION.md": ["torsion-tests/GAPS-9-11-REPORT.md"],
}


def reports_for(pre):
    if pre in MANUAL: return MANUAL[pre]
    d, b = os.path.split(pre)
    files = [f for f in git("ls-files", d or ".").splitlines() if os.path.dirname(f) == d and f.upper().endswith("REPORT.MD")]
    stem = re.sub(r"[-_]?PREREGISTRATION.*", "", b.upper())
    stem = stem.replace("PREREGISTRATION-", "")
    m = [f for f in files if stem and os.path.basename(f).upper().startswith(stem)]
    return m if m else []


def main():
    os.environ["TZ"] = "UTC"
    pres = [f for f in git("ls-files").splitlines() if "PREREGISTRATION" in os.path.basename(f).upper()]
    rows = []
    for p in sorted(pres):
        h, t, _ = first_commit(p)
        reps = reports_for(p)
        rh = []
        for r in reps:
            x = first_commit(r); rh.append((r, x[0], x[1]))
        d = os.path.dirname(p)
        pys = [f for f in git("ls-files", d or ".").splitlines() if f.endswith(".py") and os.path.dirname(f) == d]
        early = []
        for f in pys:
            x = first_commit(f)
            if x[0] and x[1] < t: early.append(f)
        same = [r for r, x, y in rh if x == h]
        rows.append(dict(prereg_file=p, prereg_commit=h, prereg_utc=ts_iso(h),
                         reports=";".join(r for r, _, _ in rh),
                         report_commits=";".join(x[:12] for _, x, _ in rh), report_utc=";".join(ts_iso(x) for _, x, _ in rh),
                         prereg_before_report=("yes" if rh and all(y > t for _, _, y in rh) else ("same-commit" if same else ("no-report-matched" if not rh else "NO"))),
                         py_in_dir_committed_earlier=len(early)))
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(Counter(r["prereg_before_report"] for r in rows)); print("rows", len(rows), "->", OUT)


if __name__ == "__main__":
    main()
