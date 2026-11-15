# Independent check of the two-disk pattern against published decompositions

Done 2026-11-15, at John's request, before Phase 2 ("please do a check first to confirm"). This is a confirmation check, not a pre-registered test. The question was whether the pattern found by our pipeline (the brighter of two counter-rotating disks rotates more slowly) also appears when other teams separate the disks with their own instruments and methods.

## Published per-component tables for our MaNGA samples

None found:
- **Bevacqua et al. 2021/2022** (arXiv:2107.09528) flag which galaxies are separable, but leave the per-component speeds to future work (their section 7).
- **The 2026 MaNGA list paper** (arXiv:2603.04044) classifies galaxies from single-component maps only.

So the check uses individual galaxies decomposed by other teams. Sources: arXiv LaTeX sources, read 2026-11-15. Values are quoted from the papers' text; where only figures exist, the papers' qualitative statements are used.

## Results

| Galaxy | Source and method | Brighter disk | Speeds (brighter vs fainter) | Dispersions (brighter vs fainter) | Brighter disk slower? |
|---|---|---|---|---|---|
| **SDSS J0748+4441 = our 8138-6102** | arXiv:2401.11179 (MaNGA). Three methods: pPXF two-component fit, Ca II λ8542 double-Gaussian fit, and a Schwarzschild orbit-superposition model | "primary disk" (higher flux) | "overall lower than that of the secondary disk" | 84 vs 79 km/s (comparable) | **yes** |
| IC 719 | Pizzella et al. 2018, arXiv:1804.03569 (MUSE, Ca II triplet decomposition) | main disk; the secondary contributes 35% of the light | ±150 vs 180 km/s at about 2 kpc | main hotter: ~70→50 vs ~50→30 km/s | **yes** |
| NGC 3593 | Coccato et al. 2013, arXiv:1210.7807 (VIMOS) | main disk; it dominates the light beyond about 15″, and speeds are quoted at 20″ | 80 vs 100 km/s (line of sight) | both 30–80 km/s (not given separately) | **yes** |
| NGC 4138 | Pizzella et al. 2014, arXiv:1409.3086 (long slit) | balanced: each about 50% of the light at about 20″ | main mean about 135 vs secondary about 126 km/s | — | roughly equal (balanced) |
| NGC 4550 | Coccato et al. 2013 (VIMOS) | balanced: equal luminosity | main (more massive) 140 vs secondary 110 km/s | main colder | main faster (balanced; the main disk is defined by mass, not light) |

## Reading

- **Every unbalanced case agrees.** In all three galaxies where one disk clearly dominates the light, other teams find the brighter disk rotates more slowly, using different instruments (MUSE, VIMOS, MaNGA) and different methods, including an orbit-based dynamical model that does not rely on separating the spectra.
- **The balanced cases are neutral.** NGC 4138 and NGC 4550 show no consistent sign. That is in line with the replicated pattern, which predicts little effect when the light is balanced.
- **Our own galaxy agrees on speed.** 8138-6102 is decomposed independently by three methods, and the speed ordering matches ours.

## A caution this check uncovered

- **The dispersions disagree for 8138-6102.** For this galaxy, our pipeline finds the brighter disk **121 km/s colder** than the fainter one. The independent study finds the two **comparable** (84 vs 79 km/s).
- **What that suggests:** our decomposition may inflate the fainter component's dispersion, at least in some galaxies.
- **This weakens the dispersion result of test 1b** (the brighter disk "usually colder").
- **The speed pattern is unaffected.** It is confirmed independently, and it appears in the raw speeds.
- **Knock-on effect:** an inflated dispersion for the fainter disk would also enlarge its random-motion correction. So the size of the corrected effect could be overstated, though not its sign or existence, since it is present before correction.
- **IC 719 also differs from our 1b picture:** there the brighter (main) disk is the hotter one.

## What this means

- **The pattern is not a quirk of our pipeline.** Independent teams, instruments and methods see the brighter disk rotating more slowly in every unbalanced case available, including one of our own galaxies modelled with orbits.
- **Its size after correction, and the dispersion pattern, need care:** our two-component dispersions may be biased for the weaker component.

Sources are in the session scratchpad (arXiv e-prints 1804.03569, 1409.3086, 2401.11179, 1210.7807, and others); they are cited by arXiv number here.
