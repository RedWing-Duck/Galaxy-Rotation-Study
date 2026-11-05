"""Mock injection-recovery check of the pipeline (pre-registration section 6)."""
from __future__ import annotations

import numpy as np

from .core import A0_UNITS, UPS_B, UPS_D
from .fit import MODELS, PER_GAL, UNIVERSAL, bic_table, run_all, vmodel

INJECT_UNIVERSAL = {"M2": 120.0, "M3": A0_UNITS, "M5": A0_UNITS}


def inject_params(model, g):
    vmax = max(np.max(g.vobs), 10.0)
    if model == "M1":
        return [0.5 * g.r.max(), 2.0 * vmax ** 2]
    if model == "M4":
        return [1.2 * vmax, 10.0]
    if model in INJECT_UNIVERSAL:
        return [INJECT_UNIVERSAL[model]]
    return []


def make_mock(model, gals, seed):
    rng = np.random.default_rng(seed)
    return [vmodel(model, g, inject_params(model, g), UPS_D, UPS_B) + rng.normal(0, g.err)
            for g in gals]


def run_validation(gals, n_real=3, seed0=1000):
    rows = []
    for mi, m in enumerate(MODELS):
        for k in range(n_real):
            vobs = make_mock(m, gals, seed0 + 100 * mi + k)
            out = run_all(gals, "A", vobs_list=vobs)
            bt = bic_table(out, gals)
            tot = {mm: float(np.sum(bt[mm])) for mm in MODELS}
            chosen = min(tot, key=tot.get)
            wins = {mm: 0 for mm in MODELS}
            for i in range(len(gals)):
                wins[min(MODELS, key=lambda mm: bt[mm][i])] += 1
            rec = {mm: out[mm]["param"] for mm in UNIVERSAL}
            rows.append(dict(injected=m, realization=k, chosen=chosen, total_bic=tot,
                             wins=wins, recovered=rec))
            print(f"  mock {m}#{k}: chosen={chosen}  rec={ {kk: round(v, 2) for kk, v in rec.items()} }",
                  flush=True)
    return rows
