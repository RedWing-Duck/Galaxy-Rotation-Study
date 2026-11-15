# Phase 3a: does the external field effect explain the slow dwarfs? Results

Done 2026-11-15, following `PHASE3A-PREREGISTRATION.md` (committed before the code ran). Code: `phase3a_efe.py`; numbers: `phase3a_results.json`. External fields from Chae et al. 2020 (arXiv:2009.11525, corrected Table 2), computed from the galaxy survey 2M++ independently of rotation curves.

## Verdict: NOT SUPPORTED as the explanation of the slow dwarfs (2 of 7 explained)

But the external field helps every one of them, and it improves the working law across all 153 galaxies.

## In plain words

- **The surroundings pull in the right direction, but not hard enough.**
  - Adding each dwarf's measured external field lowers its misfit in all seven cases.
  - To fit them fully, five of the seven need an external field **6 to 56 times stronger** than their surroundings supply.
- **Two dwarfs are explained** within the allowed factor of 3: D564-8 (needs 2× its field) and UGC 4483 (needs 4×, within the tolerance once the uncertainties are counted).
- **The other five are not:** UGC 7577 (29×), CamB (56×), KK98-251 (7×), UGC 8837 (8×) and UGC 7559 (6×).
  - The worst two, UGC 7577 and CamB, would need external fields as large as the internal fields of a large spiral galaxy, which no plausible environment provides.
- **Across all galaxies, adding the external field helps.** The held-out misfit falls from 60.13 to 58.73 (−2.3%), passing the pre-registered "improves" threshold of 1%.
  - **What this echoes:** Chae et al.'s detection of the external field effect, now for our working law.
  - **The fitted a₀ rises from 8.35×10⁻¹¹ to 1.05×10⁻¹⁰ m/s².** The external field takes away some extra pull in the outskirts, so a slightly stronger law compensates.
  - **The improvement is concentrated in some galaxies:** 73 of the 146 non-dwarf galaxies fit better and 73 fit worse.

## Per-dwarf results

| Dwarf | Points | Required e (68% range) | Surroundings' e_env (84th pct) | Ratio | χ²/pt: none → with e_env → best e | Explained? |
|---|---|---|---|---|---|---|
| UGC 7577 | 9 | 0.97 (0.66–1.34) | 0.033 (0.040) | 29 | 14.6 → 9.9 → 0.20 | no |
| CamB | 9 | 1.68 (1.27–≥20) | 0.030 (0.037) | 56 | 97.0 → 76.2 → 4.97 | no |
| KK98-251 | 15 | 0.22 (0.20–0.25) | 0.031 (0.037) | 7.2 | 23.7 → 13.8 → 0.49 | no |
| D564-8 | 6 | 0.060 (0.042–0.084) | 0.031 (0.038) | 2.0 | 12.4 → 4.2 → 2.67 | **yes** |
| UGC 8837 | 8 | 0.33 (0.27–0.41) | 0.041 (0.047) | 8.0 | 31.4 → 18.5 → 1.60 | no |
| UGC 4483 | 8 | 0.13 (0.11–0.15) | 0.032 (0.037) | 4.0 | 8.7 → 4.1 → 0.32 | **yes** (0.106 ≤ 3 × 0.037) |
| UGC 7559 | 7 | 0.22 (0.17–0.28) | 0.036 (0.043) | 6.0 | 8.5 → 4.7 → 0.42 | no |

e is the external field in units of 1.2×10⁻¹⁰ m/s².

**Comparison with Chae et al.'s own fits:** they let distance, inclination and mass-to-light ratios float and used MOND's simple function, and found e = 0.07–0.46 for these dwarfs. Our fixed-mass-to-light fits need larger fields for UGC 7577 and CamB (0.97, 1.68 against 0.43, 0.46) and similar ones for the rest. Either way, the needed fields are well above the surroundings' for five of the seven.

## Why the verdict is firm

- **The approximation favours the idea.** The one-dimensional approximation used here overstates the external field effect compared with full solutions, and it still falls short.
- **The tolerance is generous.** The factor of 3 on the 84th-percentile field covers distance and mass-estimate errors.

## What remains for the slow dwarfs

- **The two remaining explanations from Phase 12 stand:**
  - gas turbulence (pressure support) making measured speeds fall below the true circular speed;
  - uncertain tilts. Five of these galaxies have i ≈ 59–63° in Chae et al.'s fits. UGC 8837 is near edge-on, where warps and thickness matter.
- **What would settle it:** published gas velocity dispersions for these galaxies (asymmetric-drift corrections), and independent tilt measurements.
- **For the theory, the external field effect is not a free choice in an AQUAL-type theory, and the data favour it.** If Clinton's f(T) is adopted, it comes automatically.

## What this changes

- **No change to the working law** for isolated galaxies.
- **A recommended addition when comparing with data:** each galaxy's measured external field (+2.3% better held-out fit, with a₀ = 1.05×10⁻¹⁰ m/s² when it is included).
- **The slow dwarfs** stay listed as open, with the external field ruled out as their main explanation.
