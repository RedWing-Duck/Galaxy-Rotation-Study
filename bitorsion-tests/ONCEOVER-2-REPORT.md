# Once-over item 2: Phase 4 with matched controls; lever-arm share. Results

Done 2026-11-15, following `ONCEOVER-2-PREREGISTRATION.md`. Code: `onceover_2_robustness.py`; numbers: `onceover_2_results.json`.

## 2a. Phase 4 with morphology-matched controls: PHASE 4 STANDS

- **The matching:** each counter-rotating-gas galaxy was compared with its 10 most similar aligned galaxies (mass, colour, concentration, size), 424 unique controls, instead of all 2,440.
- **The result:** the stars-only bitorsion strength is **β = −1.8 ± 1.2**, still **3.5σ below the +3 needed** for the two-disk galaxies.

| Neighbours per galaxy | β | Below +3 (E1) |
|---|---|---|
| 5 | −1.4 ± 1.2 | 3.2σ |
| 10 (primary) | −1.8 ± 1.2 | **3.5σ** |
| 20 | −1.8 ± 1.2 | 3.5σ |

**Reading:**
- Matching moves β toward zero, from −2.6 to −1.8. Part of Phase 4's negative value came from the morphology difference.
- It does not rescue stars-only bitorsion.
- **One more consideration:** after once-over item 1, the two-disk value of +3 is itself overstated, roughly fourfold. A smaller target (about +0.75) would be consistent with the matched β at about 2σ.
  - **So the honest summary:** stars-only bitorsion at the originally required strength is excluded. At the reduced strength the cleaned two-disk data now suggest, it is not excluded.

## 2b. Lever-arm-weighted share: "lever-arm share better" by the rule, but fragile

| Data | ρ(I, I_R) | ρ(ε, I_R \| I) | ρ(ε, I \| I_R) | Verdict |
|---|---|---|---|---|
| **Cleaned wedges (primary, 89 galaxies)** | 0.975 | **−0.29, p = 0.007** | +0.21, p = 0.050 | **lever-arm share better** |
| Uncleaned (121) | 0.975 | −0.20, p = 0.025 | +0.07, p = 0.47 | cannot separate |

- **What it suggests:** the effect follows each disk's light weighted by its radius (its share of angular momentum at a common speed) slightly better than the plain light split.
- **Why it is fragile:** the two variables correlate at 0.975, and the light split's partial p (0.050) sits exactly at the rule's threshold.
- **Status:** a hint that the outer light matters more, not a firm result.
- **The circular version was not run.** An angular-momentum share using each disk's own measured speed would build the answer in (see the pre-registration).
