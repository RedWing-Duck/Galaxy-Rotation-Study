"""S1 read-off (exploration): lower edge of the excluded (yellow + green) region in Eot-Wash 2020 Fig. 5 (arXiv:2002.11761, fig5b1.pdf).
Axes: lambda from 2e-6 m (left frame edge) to 1e-3 m (right), |alpha| from 1e6 (top) to 1e-3 (bottom), as printed on the figure.
Frame located from the longest black horizontal/vertical pixel runs. Precision is limited by rendering (stated in the report)."""
import sys, json
import numpy as np
import pymupdf
pdf, out = sys.argv[1], sys.argv[2]
LAMS = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [38.6e-6, 47.1e-6, 88.1e-6]
pix = pymupdf.open(pdf)[0].get_pixmap(dpi=600)
im = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].astype(int)
black = (im.sum(axis=2) < 150)
rows = black.sum(axis=1); cols = black.sum(axis=0)
H, W = black.shape
# frame: the two longest horizontal rows and two longest vertical columns
top = int(np.argmax(rows[: H // 2])); bot = H // 2 + int(np.argmax(rows[H // 2:]))
left = int(np.argmax(cols[: W // 2])); right = W // 2 + int(np.argmax(cols[W // 2:]))
yellow = (abs(im[:, :, 0] - 255) < 25) & (abs(im[:, :, 1] - 255) < 25) & (abs(im[:, :, 2] - 128) < 40)
green = (im[:, :, 0] < 60) & (im[:, :, 1] > 200) & (im[:, :, 2] < 60)
excl = yellow | green
def x_of(lam): return left + (np.log10(lam) - np.log10(2e-6)) / (np.log10(1e-3) - np.log10(2e-6)) * (right - left)
def alpha_of(y): return 10 ** (6 - (y - top) / (bot - top) * 9)
res = dict(frame_px=dict(top=top, bottom=bot, left=left, right=right), dpi=600)
for lam in LAMS:
    vals = []
    for dx in (-2, -1, 0, 1, 2):
        x = int(round(x_of(lam))) + dx
        ys = np.where(excl[top:bot, x])[0]
        vals.append(alpha_of(top + ys.max()) if len(ys) else None)
    res[f"lambda_{lam*1e6:.1f}um"] = dict(alpha_max_allowed=float(np.median([v for v in vals if v])), spread=[float(min(v for v in vals if v)), float(max(v for v in vals if v))])
json.dump(res, open(out, "w"), indent=1); print(json.dumps(res, indent=1))
