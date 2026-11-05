# Handedness gas test (MaNGA) — pre-registration

Written and committed **before** the full MaNGA measurement was run. Only six galaxies were measured beforehand,
to check the counter-rotation detector (four known gas counter-rotators from Beom et al. 2022 gave stellar–gas
angles of 167–178°; two ordinary galaxies gave 4–9°). No rotation-speed comparison was looked at.

## Idea

In the switched HFT bridge (report Appendix F), g = g_N + (1 + h·ε_h)·W·√(g_N·a₀), with h = +1 for matter
rotating with the galaxy's field and −1 against it. In the local case the field is set by the galaxy's dominant
(stellar) spin. Gas is cold, so its rotation traces gravity directly. Gas that counter-rotates relative to the
stars (h = −1) should therefore rotate **slower** than co-rotating gas in otherwise similar galaxies when
ε_h > 0, and faster when ε_h < 0.

## Data

MaNGA DR17 (DAP v3_1_1 / 3.1.0, VOR10-MILESHC-MASTARSSP MAPS; DRPall v3_1_1 for NSA photometry and masses).

Per galaxy (code: `explore/manga_measure.py`):
* stellar and Hα gas kinematic directions from weighted plane fits within 1.5 Rₑ; angle between them, ΔPA;
* gas rotation speed V_gas: median deprojected |v − v_sys| / (sin i·|cos θ|) for gas bins at 0.8–1.5 Rₑ within
  ±45° of the gas kinematic major axis; inclination from NSA elliptical-Petrosian b/a with q₀ = 0.2.

## Sample cuts

* One entry per MaNGA-ID (first plate-IFU), NSA stellar mass > 0, DRP quality without the critical bit, DAPQUAL = 0.
* Measurement OK, inclination > 40°, ≥ 10 stellar and ≥ 10 gas bins, ≥ 4 bins in the V_gas window.
* Both kinematic gradients significant at > 5σ.
* **Counter-rotators (CR):** ΔPA > 150°. **Controls:** ΔPA < 30°. Galaxies in between are not used.

## Analysis

1. **Tully–Fisher baseline from controls:** least-squares fit
   log V_gas = c₀ + c₁·log M★ + c₂·(g − r) + c₃·log n + c₄·log Rₑ(kpc), with 3σ clipping.
   (M★ = NSA elpetro mass / h², h = 0.7; g − r and Sérsic n from NSA; Rₑ = elpetro half-light radius.)
2. **Residuals** Δᵢ = log V_gas − baseline for every CR galaxy.
3. **Prediction per CR galaxy** (relative to co-rotating gas):
   Δ_pred(ε) = ½·log₁₀[(g_N + (1−ε)·W·√(g_N·a₀)) / (g_N + (1+ε)·W·√(g_N·a₀))]
   at R = 1.15 Rₑ, with g_N = G·0.55·M★/R², W = 1/(1 + (g_N/g_c)²), a₀ = A_disk/(1+ε)², and A_disk, g_c from
   the switched-bridge SPARC fit (A_disk = 2578 (km/s)²/kpc, g_c = 7082 (km/s)²/kpc).
4. **ε_h** = value minimizing Σ(Δᵢ − Δ_pred,i(ε))² over CR galaxies (3σ-clipped), bounded to [−0.9, 0.9];
   68 % and 95 % intervals from 2000 bootstrap resamples of CR galaxies.
5. **Null check:** the same fit on 200 random subsets of controls (same size as the CR sample) treated as if
   counter-rotating; the spread of ε gives the systematic floor of the method.
6. **Secondary (robustness):** repeat restricted to galaxies with median observed gas dispersion below the
   sample median (more regular, disk-like gas).

## Decision rules

* **Handedness detected** if the 95 % bootstrap interval excludes 0 **and** |ε_h| exceeds twice the
  null-check spread.
* **Consistent with no handedness** otherwise; report the 95 % upper bound on |ε_h|.
* Known main systematic, stated in advance: counter-rotating gas is usually recently accreted and may be less
  settled than co-rotating gas, which would bias its V_gas low (mimicking ε_h > 0). The secondary analysis and
  the null check are the guards; a detection that disappears in the secondary analysis will be reported as
  not robust.
