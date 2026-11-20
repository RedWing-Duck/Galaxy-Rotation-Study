# The two loopholes in step L1's result. Pre-registration

Written 2026-11-20, before the code below was written or run. John: "Yes, might as well check the loopholes before continuing." These are the two loopholes named in `L1-REPORT.md`, for the local force law D2: a_int = ν(|g_N,int + g_N,ext|)·g_N,int.

## Loophole (a): what Chae et al.'s environment field measures

### What I read before writing this (disclosed)

**Source:** Chae et al. 2020, arXiv:2009.11525 v3, read from the arXiv LaTeX source (`ms_r2.tex`), §2.2 and §2.3. Quotations are verbatim.

1. **How e_env is computed (§2.3):**
   - "We perform this calculation within the standard ΛCDM context."
   - "Our calculation of g_env starts with the total dynamical masses of the galaxies in the all-sky 2M++ survey … using abundance matching. We then use N-body simulations in ΛCDM to populate the surrounding regions with halos … Finally, we add mass in long-wavelength modes of the density field according to the inferences of the BORG algorithm."
   - "The ΛCDM calculation, however, is a good first-order approximation for MOND and other modified gravity theories …, up to some systematic uncertainty."
   - **So g_env is the Newtonian pull of *all* matter (baryons plus dark matter halos).** It is not the pull of baryons alone. In a theory without dark matter, that corresponds to the *full* (boosted) outside field, not its Newtonian (baryonic) part.
2. **How e enters their formula (§2.2, Eq. 5–6):** e ≡ g_ext/g†, used in the Famaey–McGaugh one-dimensional formula. I checked numerically that their Eq. 6 is reproduced exactly only if g_ext is the full outside field: the Newtonian part is obtained by inverting the law, g_law(g_Ne) = g_ext.
   - For e = 0.03, ν_e(z) at z = 0.01, 0.1 and 1 is 7.986, 3.420 and 1.589. That matches the full-field reading to all digits.
   - The Newtonian-field reading gives 3.214, 2.425 and 1.464 instead.
   - Phase 3a had already made the same check (`PHASE3A-PREREGISTRATION.md`), and Phase 3a and once-over 5 used the full-field reading.

**What this means:** L1's "observed-field reading" (LO) is the one that matches the source. L1's primary reading (e_env taken as the Newtonian outside field) does not.
- **This was found after L1's results were seen.** L1's pre-registration had flagged the ambiguity ("may overstate it") but chose the Newtonian reading as primary.
- **The change of primary is therefore a correction of an input, made after the fact, and is labelled as such.** L1's original reading is kept and reported alongside.

### What will be computed

Every fit uses the robust (multi-start) profile in `robust_profile.py`, with a₀ profiled. Both constant sets are used (published primary; SPARC-best secondary). Each result is reported against the isolated fit.

| Code | e_env | Orientation |
|---|---|---|
| **LO** (primary; L1's existing numbers, +0.1 and −0.2, reused) | median, full-field reading | perpendicular |
| **LOC** | median, full-field reading | colinear (adds the fields directly; the strongest effect) |
| **LO84** | 84th percentile, full-field reading | perpendicular |

**Reading for (a):**

| Reading | Condition |
|---|---|
| **Loophole (a) holds** | LO, LOC and LO84 are all "not worse" (Δχ² ≤ 5.99·s, s = 5.137), for the published constants |
| **Holds only for the median, perpendicular case** | LO is not worse but LOC or LO84 is worse |
| **Closed** | LO is worse (cannot happen, given L1's numbers; listed for completeness) |

## Loophole (b): are the dwarfs that drive R6 out of equilibrium?

L1's report said the faintest dwarfs "dominate the R6 change". **That was an expectation, not a measured fact. It is tested here.**

### The subsets

The cuts are fixed now, before any per-dwarf ratio is examined. Only the input columns (stellar mass, dispersion, size, host distance) have been seen. There are 34 dwarfs, from `dwarfs_efe_results.json` and `explore/dwarfs_results.json` (McConnachie 2012).

| Cut | Rule | Why |
|---|---|---|
| **C, classical** | M_* ≥ 10⁵ M_⊙ | Excludes the ultra-faints, which are most exposed to tides and to binary stars |
| **S, binary-safe** | σ ≥ 5 km/s | Unresolved binary stars add a few km/s of apparent dispersion; low-σ systems are most affected. **The threshold is our choice**, not taken from a source. [UNVERIFIED — check source] for any specific published threshold |
| **T, tidally safe** | r_J ≥ 3·r_h | **Our Newtonian-equivalent approximation:** r_J = D·[m/(3·M_h,eff)]^(1/3), with m = 2·M_pred (the law's mass with the host field, doubled from the half-light value) and M_h,eff = ν(g_N,host)·M_host |
| **Clean (primary)** | C and S and T | — |

**Also reported (secondary sweep):** σ ≥ 4 and ≥ 6 km/s; r_J ≥ 2·r_h and ≥ 5·r_h; each cut on its own; a per-dwarf table.

**Statistic:** as in L1, the factor = median(observed/predicted, with the host field) ÷ median(observed/predicted, isolated). The fraction of dwarfs within 3× is also reported.

### Reading for (b)

Published constants (primary); SPARC-best also reported.

| Reading | Condition |
|---|---|
| **Inconclusive** | fewer than 8 dwarfs in the clean subset |
| **Loophole (b) holds** | factor ≤ 1.5 on the clean subset. The R6 failure then comes from systems likely out of equilibrium |
| **Loophole (b) closed** | factor > 1.5 on the clean subset. R6 fails on the clean dwarfs too |

## Combined reading for D2 (L1 re-read)

| (a) | (b) | D2 after the loopholes |
|---|---|---|
| holds | holds | **survives L1 with corrections.** Go to L2 with D2 as the target behaviour |
| holds | closed | **fails L1 on the dwarfs only.** The conflict narrows to wide binaries (need an outside-field effect) against dwarf spheroidals (worse with one) |
| otherwise | — | stated as found |

## Limits stated now

- The tidal radius uses a Newtonian-equivalent effective mass. A full calculation in the theory's own field equation (which does not exist yet) could differ.
- The host masses and distances are as in `dwarfs_efe.py`.
- The ΛCDM-based e_env is, in the authors' words, only "a good first-order approximation" to the full field in a theory without dark matter.

## Outputs

- **Code:** `loopholes.py`.
- **Results:** `loopholes_results.json`.
- **Report:** `LOOPHOLES-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN, and the L1 summary line.
