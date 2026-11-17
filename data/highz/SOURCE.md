# data/highz: source notes

## rc100_table3.csv

**Source:** Nestor Shachar et al. 2023, "RC100: Rotation Curves of 100 Massive Star-Forming Galaxies at z = 0.6–2.5 Reveal Little Dark Matter on Galactic Scales", arXiv:2209.12199, Table 3.

**How it was obtained (2026-11-17):**
- The arXiv e-print is a PDF, and Table 3 is given only as images (pages 27–29).
- The pages were rendered to PNG at 2× and transcribed by hand.
- Only these columns were transcribed: name, z, log M_baryon ± err, R_e (kpc) ± err, f_DM(<R_e) ± err, V_c(R_e) (km/s) ± err.
- Each quoted ± is taken as symmetric, as printed.

**Checks (all passed):**
- **Rows:** 100, numbered 1–100. Redshift is non-decreasing, as in the table.
- **Each row read twice:** rows 1–40 and 41–80 from two different renders; rows 81–100 from the 2× crops, then again from the full-page render.
- **Bin counts match the paper's text:** 33 galaxies at z = 0.6–1.2 (z ≤ 1.2) and 67 at z = 1.2–2.5.
- **Medians match the paper's text:**
  - f_DM: 0.38 (low-z bin) and 0.27 (high-z bin); the text gives 0.38 and 0.27.
  - R_e: 5.6 kpc; the text gives 5.5.
- **The V_c error is 19–20% of V_c in every row.** The authors used a uniform 20% error, so this is an internal consistency check.

**Columns:**

| Column | Meaning |
|---|---|
| `row` | Table 3 row number |
| `name` | galaxy |
| `z` | redshift |
| `logMbar`, `e_logMbar` | log₁₀ M_baryon/M☉ |
| `Re_kpc`, `e_Re` | effective radius |
| `fDM`, `e_fDM` | dark-matter fraction within R_e, V²_DM/V²_circ |
| `Vc_kms`, `e_Vc` | circular velocity at R_e, corrected for pressure support |

**Stated limits:**
- f_DM and V_c come from the authors' disk-plus-halo modelling, including pressure support and beam smearing.
- Their gas masses come from scaling relations.
