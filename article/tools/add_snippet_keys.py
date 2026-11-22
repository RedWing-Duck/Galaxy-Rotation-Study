"""Add ledger keys from exact report snippets (coordinator helper, Phase B).
Input: a JSON file with a list of entries
  {"key": ..., "file": ..., "snippet": "text with [[n]] markers", "fields": ["value", "err"|"lo"|"hi", ...], ...extra spec fields}
Each [[...]] marker stands for one number in the snippet; the snippet must occur exactly once in the file, and the text
inside each marker must equal the number there (it is checked). Writes regex sources into packets/ledger-spec.json.
Usage: python3 article/tools/add_snippet_keys.py entries.json"""
import json, os, re, subprocess, sys
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
SPEC = os.path.join(ROOT, "article", "packets", "ledger-spec.json")
NUM = r"([−+-]?[0-9][0-9.,]*(?:e[−+-]?[0-9]+)?)"


def build(entry):
    text = open(os.path.join(ROOT, entry["file"]), encoding="utf-8").read()
    parts = re.split(r"\[\[(.*?)\]\]", entry["snippet"])
    lits, nums = parts[0::2], parts[1::2]
    plain = "".join(lits[i] + (nums[i] if i < len(nums) else "") for i in range(len(lits)))
    if text.count(plain) != 1: raise SystemExit(f"{entry['key']}: snippet occurs {text.count(plain)} times in {entry['file']}")
    regs = []
    for j in range(len(nums)):
        r = "".join(re.escape(lits[i]) + (NUM if i == j else re.escape(nums[i]) if i < len(nums) else "") for i in range(len(lits)))
        m = re.search(r, text)
        if not m or m.group(1) != nums[j]: raise SystemExit(f"{entry['key']}: marker {nums[j]} not recovered")
        regs.append(f"{entry['file']}#re:{r}")
    out = {k: v for k, v in entry.items() if k not in ("key", "file", "snippet", "fields")}
    for f, r in zip(entry.get("fields", ["value"]), regs):
        out["src" if f == "value" else f] = r
    return out


if __name__ == "__main__":
    spec = json.load(open(SPEC)); n = 0
    for e in json.load(open(sys.argv[1])):
        spec[e["key"]] = build(e); n += 1
    json.dump(spec, open(SPEC, "w"), indent=1); print(f"{n} keys added")
