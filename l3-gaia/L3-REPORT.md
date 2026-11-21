# Step L3: do wide binaries feel the Galaxy's pull with a direction? Report

Written 2026-11-21. Pre-registration: `L3-PREREGISTRATION.md` (committed before the catalogue was downloaded and before the code was written).

**Files:**
- **Code:** `l3_mocks.py` (predictions) and `l3_data.py` (data).
- **Numbers:** `l3_mocks_results.json` and `l3_data_results.json`.
- **Data:** El-Badry, Rix & Heintz 2021 (Zenodo record 4435257, `all_columns_catalog.fits.gz`, 1,419,826,533 bytes, sha256 `6d67d12b…c9c13bacf`; recorded in `data/SOURCE.md`; the file itself is gitignored). Masses from Mamajek's dwarf table, version 2022.04.16.

## Reading (pre-registered rule): **NOT DECISIVE.** The data allow both the isotropic rules and the AQUAL type

**The sample is too small after the quality cuts** to separate an 8% effect.
- **This was anticipated in the pre-registration** as a possible power limit.
- **It is not support for either side.**

## Results

**R = median(normalised velocity, separation along the Galactic field) ÷ median(across).**

| Bin (internal pull) | Data R (binaries aligned / across) | AQUAL, published | AQUAL, profiled | W (whole-field) | Newton |
|---|---|---|---|---|---|
| **low, 10⁻¹¹–10⁻¹⁰ m/s² (primary)** | **1.011 ± 0.087** (172 / 172) | **1.079 ± 0.004** | 1.061 ± 0.004 | 0.996 ± 0.003 | 0.997 ± 0.003 |
| mid, 10⁻¹⁰–10⁻⁹ | 0.998 ± 0.033 (757 / 766) | 1.018 | 1.008 | 0.994 | 1.002 |
| **control, > 10^−8.5** (all theories predict 1) | **0.980 ± 0.017** (3,393 / 3,486) | 1.000 | 1.000 | 1.004 | 1.011 |

**Applying the readings** (low bin, published constants):
- **control:** within 1.2σ of 1, so the test is **interpretable**;
- **isotropic:** z_iso = +0.13;
- **AQUAL:** z_AQ = −0.77 (profiled −0.57);
- **both within 2σ, so "not decisive".**

**The power limit stated in advance:** |R_AQUAL − 1| = 0.079 is smaller than 2σ = 0.175, so the test was expected to be undecided.

**Pipeline checks:** the isotropic mocks (W and Newton) give R = 1 within ±0.005 in the low bin (0.996 and 0.997), as required. In the control bin, Newton's mock is 1.011 ± 0.005, about 2σ, consistent with mock noise. That check was set for the low bin.

**Sample after each cut:**

| Cut | Binaries left |
|---|---|
| catalogue | 1,817,594 |
| parallax > 5 mas, parallax/error > 10 (both stars) | 113,230 |
| chance alignment < 0.01 | 108,784 |
| RUWE < 1.2 | 63,343 |
| separation > 2″ | 53,699 |
| main sequence | 32,226 |
| velocity error < 10% of v_N | 21,815 |
| field mostly in the sky plane | **15,676** |

Of these, 503 fall in the low bin.

**Also seen (not scored):** the overall normalised velocity rises from 0.55 (control and mid bins) to 0.60 (low bin). Mass calibration and hidden third stars are not modelled here, so this is not interpreted.

## Disclosures

1. **Order of running.**
   - The pre-registration said the predictions would be computed before the data were analysed.
   - **The data analysis ran before all the mock predictions had finished.** A background job meant to wait for the download alone was not stopped as intended, and it ran the data step as soon as the download completed.
   - The mock code and settings were fixed and the mocks already running before the data step started. **Nothing in the mocks was changed afterwards.**
   - The data step was run again after the mocks finished, with identical results (seeded).
2. **A code fix before any data run:** the Mamajek table reader first took the wrong column for mass. It was fixed before the data step (commit 04151ab).
3. **Mock size:** the number of mock orbits was not fixed in the pre-registration. It was raised from 4,000 to 24,000 before any result was seen, so that the ±0.005 check would be meaningful.

## What it means

- **The orientation test cannot yet separate the AQUAL type from the isotropic rules.** HFT's present f(T) form is of the AQUAL type; the whole-field rule W and Newton are isotropic.
  - **The predicted difference is about 8%** (6–8% depending on the constants).
  - **The data's uncertainty in the primary bin is about 9%.**
- **The data are consistent with both:**
  - R = 1.01 sits 0.1σ from "no direction effect" and 0.8σ from AQUAL's 1.08.
- **What would make it decisive:**
  - **For a 2σ separation** the uncertainty must fall to about 0.04. That needs about 4–5 times more binaries in the low bin (about 2,300).
  - **For 4σ** it must fall to about 0.02, needing about 19 times more (about 9,500).
  - **Possible routes,** each needing a new pre-registration:
    - looser but still clean cuts (for example a larger distance range, or a lower threshold for the field lying in the sky plane);
    - combining the low and mid bins;
    - a future Gaia data release with more precise proper motions. Its timing is [UNVERIFIED — check source].
- **The control bin's agreement with 1** (0.98 ± 0.02 from about 6,900 tight binaries) shows the method has no large built-in direction bias. That is useful for a larger repeat.

## Stated limits

- The field direction is taken toward the Galactic centre; its vertical part is neglected.
- Binaries are treated as test particles.
- The mock orbit population is a choice.
- Perspective effects are not corrected.
- Masses come from a mean main-sequence table.
