#!/usr/bin/env python3
"""fix_html.py -- article agent. Post-process tex4ht MathML output (HTML route only; the PDF is untouched).
1. tex4ht splits decimals with a multi-digit integer part into <mn>59</mn><mo>.</mo><mn>6</mn>; MathJax then
   renders "59. 6". Merge them back into one <mn>59.6</mn>.
2. siunitx \\SI / \\valu emits the number and the unit as two adjacent <math> elements with no space between;
   insert a thin space before the unit.
Usage: fix_html.py file.html  (edits in place)."""
import re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
n1 = n2 = 0
pat = re.compile(r"<mn>(\d+)</mn><mo class='MathClass-punc' stretchy='false'>\.</mo><mn>(\d+)</mn>")
while True:
    s, k = pat.subn(r"<mn>\1.\2</mn>", s); n1 += k
    if not k: break
s, n2 = re.subn(r"(</mn></mrow></math>)((?:<!-- l\. \d+ -->)?)(<math display='inline'[^>]*><mstyle mathvariant='normal'>)",
                r"\1&#8201;\2\3", s)
open(p, "w", encoding="utf-8").write(s)
print(f"fix_html: merged {n1} split decimals, spaced {n2} units in {p}")
