import json, numpy as np, inert_spin as s
m = (s.gN > s.SWG) & (s.fb >= 0.1) & (s.fb <= 0.5); d = (s.vo - s.vsw)
rows = []
for i in np.unique(s.gid[m]):
    mi = m & (s.gid == i); rows.append((s.iso.NAMES[i], int(mi.sum()), float(np.median(d[mi])), float(np.median((s.vo - s.vns)[mi])), float(np.median(s.fb[mi])), float(np.median(s.r[mi])), float(s.gals[i].inc), int(s.gals[i].Q)))
rows.sort(key=lambda x: -x[1]); [print(x) for x in rows]
gm = np.array([x[2] for x in rows]); print("per-galaxy median of medians", np.median(gm), "n pos", (gm > 0).sum(), "of", len(gm), "mean", gm.mean(), "se", gm.std() / np.sqrt(len(gm)))
# same per-galaxy view for the other two classes
for lab, mk in (("spin", s.fb < 0.1), ("inert", s.fb > 0.5)):
    mm = (s.gN > s.SWG) & mk; g = np.array([np.median(d[mm & (s.gid == i)]) for i in np.unique(s.gid[mm])]); print(lab, len(g), np.median(g), g.mean(), g.std() / np.sqrt(len(g)), (g > 0).sum())
json.dump(dict(mixed_rows=rows), open("mixed_check_results.json", "w"), indent=1)
