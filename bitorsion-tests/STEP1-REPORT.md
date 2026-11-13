# Bitorsion, step 1: does the two-disk fitting create the trend by itself? Results

Run 2026-11-13, following `STEP1-PREREGISTRATION.md` (commit cec21cd). Code: `step1_mock_two_disks.py`, `step1_analyse_mocks.py`. Numbers: `step1_results.json`, mock fits in `mock_results/r0–r2/`.

**One technical fix, not a rule change:** the analysis script failed on its first run (a missing file-path variable when loading the Test 3 functions) and was fixed before any result was produced.

## In plain words

**The fitting does not produce the trend** (pre-set reading, met in 2 of 3 realisations, with the third also showing no trend).

- **The mocks:** both disks in every ring were given the **same** gravity, and the spectra were run through the identical pipeline (separation rules, labelling, drift correction, Test 3 analysis).
- **Gaps come back near zero:** median 1–4.5 km/s per ring.
- **No trend with the light split.** The per-galaxy gap does **not** trend with the split:
  - mocks: ρ = +0.15, −0.08 and +0.35;
  - real data: **−0.74**.
- **The scaled fit finds nothing** in any mock; every 95% range includes zero.

So the strong trend in the real two-disk galaxies is **not** something the separation method manufactures, at least when the templates match the stars perfectly. That removes the suspicion raised in Test 3 that it was "likely a measurement effect". It stays an **unexplained real pattern** in the measured gaps.

## Results

| Realisation | Galaxies | Wedges mocked / separated | Rings | Median gap (km/s) | Scaled ε_h, 95% range | ρ(I, ε) | Trend reproduced? |
|---|---|---|---|---|---|---|---|
| r0 | 17 | 152 / 122 | 69 | +2.8 | −0.54 to +2.15 | +0.15 (p = 0.56) | no (absent) |
| r1 | 16 usable | 152 / 128 | 71 | +1.1 | −0.62 to +2.15 | −0.08 (p = 0.78) | no (absent) |
| r2 | 17 | 152 / 125 | 71 | +4.5 | −0.01 to +2.15 | +0.35 (p = 0.16) | no |
| **Real data** | 17 | 194 / 152 | 88 | — | **−1.57 to −0.30** | **−0.74 (p < 0.001)** | — |

- **Mean gaps** are +9 to +15 km/s, pulled up by a few rings. The fitter does bias individual wedges, mostly pulling the fainter disk toward the systemic velocity, by up to tens of km/s. But the bias does not line up with the light split.
- **Separation rate:** about 80% of mocked wedges pass the separation rules. This is lower than the real data's pass rate for the same wedges (by definition 100%), partly because only 30 noise trials were used.

## What this does not rule out (as stated in advance)

- **Template mismatch:** the mocks use the pipeline's own templates, so mismatch between real stellar populations and the templates is not simulated.
- **The drift-correction model:** the null was built with the analysis's own drift correction run in reverse. An error in that correction is invisible to this test. Such an error could correlate with the light split, for example if the brighter disk systematically has a different thickness or anisotropy.
- **Narrower light splits:** the recovered splits in the mocks are close to the real ones on average (median difference −0.003 to −0.04), but scatter around them (correlation 0.55). Fewer mock galaxies have large imbalance: 3–6 with I > 0.2, against 8 in the real data. The mocks still span the range where the real trend changes sign (I ≈ 0.13–0.2).

## What this means for bitorsion

- **E1 stays in step 2.** By the pre-set rule, step 1 did not read "artefact", so the two-disk estimate (E1) is used in the agreement test.
- **The trend is still not shown to be physical.** Template mismatch and drift-correction errors remain possible ordinary causes. But the most direct ordinary cause, the separation fitting itself, is not producing it.
