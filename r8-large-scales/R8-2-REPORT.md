# R8-2: does the whole-field rule W spoil the weak-lensing signal around isolated galaxies? Report

Written 2026-11-21. Pre-registration: `R8-2-PREREGISTRATION.md` (committed before the code).

**Files:**
- **Code:** `r8_2_lensing_w.py`.
- **Numbers:** `r8_2_results.json`.

## Reading (pre-registered rule): **W DISFAVOURED BY LENSING** (KiDS, with the sourced median outside field)

**It depends strongly on the outside field assumed for the lens galaxies, and on the survey.**

**The baseline is already poor:** the law alone does not fit the KiDS isolated relation well (χ² = 31.8 for 7 points, p = 2×10⁻⁵). That is gap 10's known result: lensing wants a₀ ≈ 1.5×10⁻¹⁰, higher than rotation curves give.
- **Δχ² measures how much worse W makes it** relative to the law.

## Results (W-Q primary; W-A secondary; a₀ profiled in every fit)

**The outside field E:** Chae et al.'s e_env over the 153 SPARC galaxies has 16th/50th/84th percentiles 0.024 / 0.033 / 0.041 (full field). Inverted to Newtonian, E = 0.93 / 1.72 / 2.60 ×10⁻¹³ m/s².

| E | KiDS isolated, g_bar ≥ 10⁻¹³ (7 points): Δχ² W-Q (W-A) | GAMA isolated, g_bar ≥ 10⁻¹³: Δχ² W-Q (W-A) |
|---|---|---|
| p16 (0.93×10⁻¹³) | +8.6 (+1.8) | +0.1 (0.0) |
| **median (1.72×10⁻¹³; primary)** | **+23.5** (+13.1) | +0.7 (−0.2) |
| p84 (2.60×10⁻¹³) | +41.5 (+31.7) | +1.8 (+0.3) |
| median ÷ 3 | +3.5 (+0.6) | 0.0 (0.0) |
| median × 3 | +85.7 (+80.6) | +5.5 (+4.5) |
| **what the Local Group needs (R8-1): 1.28×10⁻¹²** | **+162** (+168) | +12.5 (+12.8) |

**The four KiDS stellar-mass bins, fitted jointly,** give the same: +23.5 at the median.

**All bins, including g_bar < 10⁻¹³** where neighbouring galaxies add signal (not clean):
- KiDS +458;
- GAMA +9.7.

**The fitted a₀ rises under W** (KiDS: from 1.52 to 1.64×10⁻¹⁰ at the median E), as it tries to make up the lost boost.

## What it means

1. **With the outside field typical of SPARC galaxies, W's fall-off at weak pulls is disfavoured by KiDS** (Δχ² +23.5), though not by GAMA (+0.7).
   - **KiDS is the more precise data set.**
   - **The KiDS lenses were selected as isolated,** so their real outside field may be weaker than SPARC's typical value.
   - **With a field one-third of the median, W is consistent with both** (+3.5 and 0.0).
2. **W is pulled in opposite directions by two observations:**
   - **the Local Group (R8-1)** needs a strong outside field, about 1.3×10⁻¹² m/s², to bring its turnaround down to 0.96 Mpc;
   - **the lensing around isolated galaxies** allows at most about 0.6–1×10⁻¹³ (Δχ² ≤ 4 at about median/3 to p16 for W-Q).
   - **That is a factor of about 15–20.**
   - **At the field the Local Group needs, KiDS lensing excludes W outright** (Δχ² +162).
   - So **within W, with sourced fields, the Local Group and the lensing cannot both be satisfied**, unless the Local Group's surroundings are about 10–20 times stronger than those of the isolated lens galaxies.
   - The Local Group's measured surroundings (e_env ≈ 0.033 from nearby galaxies) are not that strong.
3. **Neither result is decisive about W alone**, because both depend on the outside field strength, which is only estimated (ΛCDM-based e_env). **Together they are a real tension for W at large scales.**

## Stated limits

- The lens galaxies' outside field is not measured; it is assumed from SPARC's distribution.
- Below g_bar = 10⁻¹³ the data include neighbours' signal.
- The law's own poor fit to KiDS (gap 10) is the baseline.
- E is held fixed while a₀ is profiled.
