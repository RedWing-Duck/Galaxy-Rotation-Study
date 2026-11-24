# Revision checks, round 2 (G1, G2, G4): pre-registration

**Written and committed before any code for these checks exists or runs.** Requested by the Google deep review of Final-Draft-2 and approved by John on 24 November 2026 (items G1, G2, G4 of `article/PHASE-F-CHECKLIST.md`; G7 is a figure only and needs no rule).

**Status: post-review.** Every data set below has been analysed before in the study, and the reviewers have seen the results. These are robustness and out-of-sample checks of existing results; no earlier verdict is rewritten. Seeds: 20261124.

Code: `revision-checks/g1_dwarfs_range.py`, `g2_twodisk_interior.py`, `g4_littlethings.py`. Results: `revision-checks/g*_results.json`.

---

## G1. Dwarf spheroidals with ε_h inside the measured local range

**Inputs.**
- `explore/dwarfs_results.json` (34 Local Group dwarfs: M★, r_h, M_dyn).
- The switched law exactly as in `explore/switched.py`:
  - plummer_boost;
  - predicted M_dyn = 0.5·M★·boost at r_h;
  - bare a₀ = A_disk/(1+ε_h)², with the published A_disk and g_c.

**Report.**
1. **Held-out check of the original fit:** the median observed/predicted mass ratio on the 15 dwarfs with M★ < 10⁵ M☉, which were not used to fit ε_h, at the fitted ε_h = −0.426.
2. **The median over all 34 at ε_h = −0.33, 0 and +0.15.** These are the two ends of the local 95 % range (HAND-CLEAN) and zero.

**Rule (decided now).**
- **"Dwarfs pass with ε_h inside the measured range"** if the 34-dwarf median lies in [0.5, 2] at ε_h = −0.33, the end of the range most favourable to the dwarfs.
- **Otherwise: "the dwarf pass requires ε_h outside the measured range."**
- The held-out median is reported against the same [0.5, 2] band, with no verdict attached.

---

## G2. Two-disk trend and local ε_h without the galaxies at the fit limits

**Inputs.** The committed bounded refit, run through the same functions as `bitorsion-tests/bounded_analyse.py` (S1.system, corrected, t3, summarize, S1.joint), on `bitorsion-tests/bounded_refit_final/`.

**Subset.** The interior systems: per-galaxy |ε| < 0.95, which drops the 31 at ±0.95 found in the pooled refit.

**Report.**
- Spearman ρ and p between ε and the light split I on the interior subset:
  - pooled;
  - new galaxies only (with the one-sided p as in the original rule).
- The joint local ε_h and its 95 % bootstrap interval, refitted on the interior subset with `S1.joint`.

**Rule (decided now).**
- **The trend is "robust to the fit limits"** if the pooled interior ρ < 0 with one-sided p < 0.05; otherwise **"not robust to the fit limits"**.
- **The local ε_h interval is reported without a verdict.** The article states whether zero remains inside it.

---

## G4. Switched law against MOND on LITTLE THINGS galaxies outside SPARC

**Data.** `data/littlethings/` (Oh et al. 2015).
- **Observed curves:** `rotdmbar.tsv`, physical R = R·R0.3 and V = V·V0.3, error e_V·V0.3.
- **Dark-matter curves:** `rotdm.tsv`, scaled the same way with its own R0.3 and V0.3, interpolated linearly to the observed radii. Points outside the dark-matter curve's radial range are dropped.
- **Visible-matter curve:** V_bar² = V_obs² − V_DM², so it inherits Oh et al.'s 3.6 µm stellar mass-to-light ratios. Where V_bar² ≤ 0, g_N is set to 0, exactly as the SPARC code clips it.

**Sample.**
- The 26 LITTLE THINGS galaxies, minus every galaxy whose name, normalised by removing "_" and leading zeros, matches any SPARC rotmod file, whether or not it passed SPARC's cuts.
- Also dropped: inclination < 30° (the SPARC cut) and galaxies with fewer than 5 usable points.

**Models (frozen; nothing is fitted).**
- **Switched law:** published A_disk and g_c, n = 2 (`explore/switched.py::v_model`).
- **MOND, RAR form:** `hft9.core.v_mond`, with the full-sample SPARC a₀ (`results/results.json` → `runA/M5/param`).

**Report.**
- Pooled χ²/point for each law.
- The ratio R = χ²(switched) / χ²(MOND).
- A paired bootstrap over galaxies: 10,000 resamples, 95 % interval, and the fraction with R ≤ 1.
- Per-galaxy χ² for both laws.

**Rule (decided now).**
- **"Met the 20 % criterion out of sample"** if R ≤ 1.2, and **"robust"** if the bootstrap's 97.5th percentile is ≤ 1.2.
- **Otherwise "did not meet it out of sample".**
- The ordering between the two laws is reported without a verdict.

**Disclosed in advance.**
- This is not a blind test: 20 of these galaxies were used in DT1-LIGHT, as point masses at R_max only.
- The visible-matter curves inherit Oh et al.'s mass model.
