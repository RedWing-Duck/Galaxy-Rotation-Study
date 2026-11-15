# Once-over item 2: Phase 4 with matched controls (2a); angular-momentum share in two-disk galaxies (2b). Pre-registration

Written 2026-11-15, before either analysis was run. Plan: `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md` item 2, approved.

## 2a. Phase 4 with morphology-matched controls

- **The concern:** the counter-rotating-gas hosts are mostly early types, while the aligned controls are mostly spirals. A difference that depends on gas share between the two populations could bias β.
- **The method:**
  - Each of the 89 HI-observed counter-rotating galaxies is matched to its **10 nearest aligned galaxies** in standardized (log M★, g − r, log n, log R_e) space, with replacement.
  - The matched aligned set (unique galaxies) is used as the control.
  - Model, design, sensitivity k and bootstrap are as in `PHASE4-PREREGISTRATION.md`.
- **Reading** (robustness of Phase 4, no new verdict):

| Reading | Condition |
|---|---|
| **Phase 4 stands** | the matched β is still below +3.0 by more than 3σ (combined errors) |
| **Phase 4 not robust** | otherwise. Phase 4's verdict is then downgraded to "cannot tell" in the documents. |

**Also reported:** matching quality (the median standardized distance) and β with 5 and 20 neighbours.

## 2b. A lever-arm-weighted share in two-disk galaxies

- **Why not the plain angular-momentum share:** J = M·v·R. A share built from each disk's **own measured** speed contains the speed difference being tested. A brighter disk that is slower automatically has a smaller J share, so a correlation with ε would be **circular**. That test is therefore not run.
- **The non-circular version:** each disk's light weighted by its lever arm, I_R = Σ(F_bright·R) − Σ(F_faint·R) over Σ(F·R), summed over the galaxy's annuli. This is the angular-momentum share at a common speed.
- **Data:** the **cleaned** wedges (once-over item 1) as primary, 89 galaxies. The uncleaned set is also reported.
- **Statistics:** partial Spearman ρ(ε, I_R | I) and ρ(ε, I | I_R).

| Verdict | Condition |
|---|---|
| **Lever-arm share is the better variable** | ρ(ε, I_R \| I) < 0 with p < 0.01, and ρ(ε, I \| I_R) has p > 0.05 |
| **Light split is the better variable** | the reverse |
| **Cannot separate them** | otherwise (they are expected to be strongly correlated) |

## Outputs

- **Code:** `onceover_2_robustness.py`.
- **Results:** `onceover_2_results.json`.
- **Report:** `ONCEOVER-2-REPORT.md`.
