# Once-over item 3: is the point-by-point preference structural? Pre-registration

Written 2026-11-15, before the per-galaxy quantities below were correlated. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 3, approved.

## Question

In Phase 3b, most galaxies preferred the point-by-point law over the full field equation. Do the galaxies where the two laws **predict the most different curves** also show the **strongest preference**? If so, the preference is structural rather than noise.

## Quantities (134 galaxies passing V1; variant A, the 3b baseline)

- **Preference:** Δχ²ᵢ = held-out χ²/point of the full equation minus held-out χ²/point of point-by-point on the same reconstructed Newtonian curve. Both come from `diag_massmodel.py`, same folds. Positive means point-by-point wins.
- **Predicted difference:** Dᵢ = the median over the galaxy's points of |v_full/v_pp − 1|, at the same constants (a₀ = 1.04 × 8.35×10⁻¹¹, g_c = 1.41 × 2.30×10⁻¹⁰). v_pp is the point-by-point law on the same reconstructed Newtonian curve.
- **Secondary:**
  - disk share 1 − B/T, with B/T = L_bul/L_[3.6] from SPARC;
  - disk thinness R_d/z₀, with z₀ = 0.196·R_d^0.633. This is a monotonic function of R_d, stated here.

## Decision rule

The primary statistic is Spearman ρ(Δχ²ᵢ, Dᵢ).

| Verdict | Condition |
|---|---|
| **Structural preference for point-by-point** | ρ > 0, p < 0.01 |
| **Structural preference for the field equation** | ρ < 0, p < 0.01 |
| **Not structural** | otherwise |

**Secondary (reported, no verdict):** ρ(Δχ²ᵢ, 1 − B/T) and ρ(Δχ²ᵢ, R_d/z₀). The same for variants B, C and D.

**Stated limit:** a structural preference would favour a law acting on the matter's motion over a field equation of this type. It would not prove any specific "worldline" law.

## Outputs

- **Code:** `onceover_3_structural.py`.
- **Results:** `onceover_3_results.json`.
- **Report:** `ONCEOVER-3-REPORT.md`.
