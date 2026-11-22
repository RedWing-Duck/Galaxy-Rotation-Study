#!/usr/bin/env bash
# build.sh -- article agent. Builds PDF + page images + HTML + HTML screenshots for visual checks.
# Usage: article/tools/build.sh [main|smoke]   (run from anywhere; writes only under article/build/)
set -euo pipefail
DOC=${1:-main}
A=$(cd "$(dirname "$0")/.." && pwd)
B="$A/build"; mkdir -p "$B/pages" "$B/web-shots"
# 1. PDF (latexmk + biber), aux files kept in build/aux
( cd "$A/tex" && latexmk -r latexmkrc -pdf -interaction=nonstopmode "$DOC.tex" > "$B/$DOC.latexmk.log" 2>&1 ) || { echo "PDF build failed: see $B/$DOC.latexmk.log"; exit 1; }
grep -nE '^!|undefined|Overfull \\hbox \(([2-9]|[1-9][0-9])' "$B/aux/$DOC.log" || true
# 2. page images
rm -f "$B/pages/$DOC"-*.png; pdftoppm -r 110 -png "$B/$DOC.pdf" "$B/pages/$DOC"
# 3. HTML (tex4ht MathML rendered by MathJax) from a copy of the sources
rm -rf "$B/web-src" "$B/web"; mkdir -p "$B/web-src"; cp -r "$A"/tex/. "$B/web-src/"; cp "$A"/refs.bib "$B/" 2>/dev/null || true
[ -d "$A/figures/out" ] && cp -r "$A/figures/out" "$B/web-src/" || true
( cd "$B/web-src" && pdflatex -interaction=nonstopmode "$DOC.tex" >/dev/null 2>&1; biber "$DOC" >/dev/null 2>&1 || true
  make4ht -d "$B/web" "$DOC.tex" "mathml,mathjax" > "$B/$DOC.web.log" 2>&1 ) || echo "HTML build reported errors: see $B/$DOC.web.log"
python3 "$A/tools/fix_html.py" "$B/web/$DOC.html"
# 4. HTML screenshots at desktop and phone widths
for W in 1280 390; do
  timeout 90 google-chrome --headless --no-sandbox --disable-gpu --hide-scrollbars \
    --virtual-time-budget=15000 --window-size=$W,3000 \
    --screenshot="$B/web-shots/$DOC-$W.png" "file://$B/web/$DOC.html" >/dev/null 2>&1 || echo "screenshot $W failed"
done
echo "done: $B/$DOC.pdf, $B/pages/, $B/web/$DOC.html, $B/web-shots/"
