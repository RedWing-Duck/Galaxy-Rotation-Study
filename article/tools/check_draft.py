"""Phase E number and quote check for the article draft (coordinator tool).
1. The ledger is current: build_ledger.py --check (every value still matches its committed source).
2. Every \\val, \\valpm, \\valu, \\valrange, \\valpmu key used in the draft exists in the ledger.
3. Every \\prerule{...} quote is found (after stripping LaTeX markup) in some committed pre-registration file.
4. Literal numbers left in the prose (outside ledger macros, refs, citations, labels, test IDs, quotes and maths
   identifiers) are listed per file with context, so each can be checked or whitelisted.
Output: article/build/CHECK-DRAFT.md (summary first). Exit code 1 if checks 1-3 fail.
Usage: python3 article/tools/check_draft.py"""
import glob, json, os, re, subprocess, sys
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
ART = os.path.join(ROOT, "article")
LEDGER = json.load(open(os.path.join(ART, "packets", "numbers.json")))
WHITELIST = {"5.99", "0", "1", "2", "3", "4", "95"}          # chi2 quantile; small counts/orders; "95%" confidence
VALMAC = r"\\val(?:pmu|pm|u|range)?"


def braced(s, i):
    """Return (content, end) of the {...} group starting at s[i] == '{' (handles nesting)."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{": depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0: return s[i + 1:j], j + 1
    return s[i + 1:], len(s)


def strip_cmd(s, name):
    """Remove \\name{...} groups (brace-matched); return the stripped text and the removed contents."""
    out, got, k = [], [], 0
    for m in re.finditer(r"\\" + name + r"\s*\{", s):
        if m.start() < k: continue
        c, e = braced(s, m.end() - 1); got.append(c); out.append(s[k:m.start()]); k = e
    out.append(s[k:]); return "".join(out), got


GREEK = {"χ": "chi", "²": "2", "³": "3", "⁴": "4", "α": "alpha", "β": "beta", "ε": "epsilon", "σ": "sigma", "ρ": "rho", "η": "eta",
         "ν": "nu", "μ": "mu", "Υ": "upsilon", "≤": " le ", "≥": " ge ", "−": "-", "₀": "0", "ₙ": "n", "×": " times ", "π": "pi"}


def norm(t):
    for a, b in GREEK.items(): t = t.replace(a, " " + b + " ")
    names = {"chi": "chi", "alpha": "alpha", "beta": "beta", "epsilon": "epsilon", "varepsilon": "epsilon", "sigma": "sigma", "rho": "rho",
             "eta": "eta", "nu": "nu", "mu": "mu", "Upsilon": "upsilon", "upsilon": "upsilon", "pi": "pi", "geq": "ge", "leq": "le",
             "ge": "ge", "le": "le", "times": "times"}
    t = re.sub(r"\\([a-zA-Z]+)\*?", lambda m: " " + names.get(m.group(1), "") + " ", t); t = re.sub(r"[{}$\\^_~]", " ", t)
    return re.sub(r"[^0-9a-z]+", " ", t.lower()).strip()


def main():
    rep, fail = [], False
    r = subprocess.run([sys.executable, os.path.join(ART, "tools", "build_ledger.py"), "--check"], capture_output=True, text=True)
    ok1 = r.returncode == 0; fail |= not ok1
    rep.append(f"1. Ledger current: {'OK' if ok1 else 'FAIL'} ({r.stdout.strip()})")
    files = sorted(glob.glob(os.path.join(ART, "tex", "sec", "*.tex"))) + [os.path.join(ART, "tex", "main.tex")]
    prereg = " ".join(norm(open(os.path.join(ROOT, p), encoding="utf-8").read())
                      for p in subprocess.check_output(["git", "-C", ROOT, "ls-files"], text=True).split()
                      if ("PREREGISTRATION" in p.upper() or p.endswith("SCOPE-AND-PLAN.md")) and p.endswith(".md"))
    missing, badq, literals, used = [], [], {}, set()
    for f in files:
        s = re.sub(r"(?<!\\)%.*", "", open(f, encoding="utf-8").read())
        for m in re.finditer(VALMAC + r"\{([^}]*)\}", s):
            used.add(m.group(1))
            if m.group(1) not in LEDGER: missing.append((os.path.basename(f), m.group(1)))
        s, quotes = strip_cmd(s, "prerule")
        for q in quotes:
            if norm(q) and norm(q) not in prereg: badq.append((os.path.basename(f), q[:90]))
        s = re.sub(VALMAC + r"\{[^}]*\}", " ", s)
        for name in ("ref", "cref", "Cref", "eqref", "label", "cite", "citep", "citet", "textcite", "parencite", "autocite",
                     "testid", "pending", "url", "href", "input", "include", "includegraphics", "path", "texttt", "begin", "end"):
            s, _ = strip_cmd(s, name)
        s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)             # remaining command names and options
        hits = []
        for m in re.finditer(r"(?<![A-Za-z0-9_\-.])[−-]?\d[\d,]*(\.\d+)?(?![A-Za-z0-9_])", s):
            tok = m.group(0).lstrip("−-")
            if tok in WHITELIST: continue
            ctx = s[max(0, m.start() - 40):m.end() + 25].replace("\n", " ")
            if re.search(r"(Chapter|Ch\.|Phase|Stage|stage|Step|step|Table|Fig|Appendix|§|packet|D|C|n\s*=)\s*$", s[max(0, m.start() - 12):m.start()]): continue
            if re.search(r"(NGC|UGC|IC|DDO|Pal|Arp|PGC|Phase|M)~$", s[max(0, m.start() - 6):m.start()]): continue      # object names
            hits.append(f"`{tok}` … {re.sub(r'\s+', ' ', ctx).strip()}")
        if hits: literals[os.path.basename(f)] = hits
    fail |= bool(missing or badq)
    rep.append(f"2. Ledger keys used: {len(used)}; missing: {len(missing)}" + ("".join(f"\n   - {a}: {b}" for a, b in missing)))
    rep.append(f"3. \\prerule quotes not found verbatim (after markup stripping): {len(badq)}" + "".join(f"\n   - {a}: {b}" for a, b in badq))
    n = sum(len(v) for v in literals.values())
    rep.append(f"4. Literal numbers outside ledger macros (to check or whitelist): {n}")
    out = ["# Draft check", ""] + rep + [""]
    for f, hs in literals.items():
        out += [f"## {f} ({len(hs)})", ""] + [f"- {h}" for h in hs] + [""]
    os.makedirs(os.path.join(ART, "build"), exist_ok=True)
    open(os.path.join(ART, "build", "CHECK-DRAFT.md"), "w").write("\n".join(out))
    print("\n".join(rep)); print("details: article/build/CHECK-DRAFT.md")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
