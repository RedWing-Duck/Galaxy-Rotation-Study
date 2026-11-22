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
# 3. alt text: tex4ht writes alt='PIC'; take each figure's \\figalt{...} text from the LaTeX sources.
import glob, html as _h, os as _os
TEXDIR = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "tex", "sec")
alts = {}
for f in glob.glob(_os.path.join(TEXDIR, "*.tex")):
    for env in re.findall(r"\\begin\{figure\}(.*?)\\end\{figure\}", open(f, encoding="utf-8").read(), re.S):
        g = re.search(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", env); a = re.search(r"\\figalt\{(.*?)\}\s*$", env, re.S | re.M)
        if g and a:
            alts[g.group(1)] = re.sub(r"\s+", " ", a.group(1)).strip()
n3 = 0
for name, alt in alts.items():
    s, k = re.subn(r"<img alt='PIC'([^>]*src='[^']*%s\.png')" % re.escape(name), "<img alt='%s'\\1" % _h.escape(alt, quote=True).replace("\\", ""), s); n3 += k
open(p, "w", encoding="utf-8").write(s)
print(f"fix_html: merged {n1} split decimals, spaced {n2} units, alt text for {n3} figures in {p}")
css = _os.path.splitext(p)[0] + ".css"
if _os.path.exists(css):
    c = open(css, encoding="utf-8").read().replace("color:rgb(0,0,255)", "color:rgb(0,128,255)")
    open(css, "w", encoding="utf-8").write(c)
