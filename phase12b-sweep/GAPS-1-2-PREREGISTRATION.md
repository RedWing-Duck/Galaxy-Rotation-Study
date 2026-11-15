# Gaps 1 and 2: is the a₀ spread mass-to-light? And more possible drivers. Pre-registration

Written 2026-11-15, before either analysis was run. John approved gaps 1–8.

**Known when writing:**
- Phase 12b's result: σ_int = 0.42 dex over 153 galaxies.
- The count of gas-rich galaxies: 35 with f_gas > 0.7, 66 with f_gas > 0.5.
- No subsample spread had been computed.

## Gap 1: the a₀ spread in gas-dominated galaxies

**The idea.** In weak fields v⁴ ∝ (M_gas + Υ·M★)·a₀. In a gas-dominated galaxy the stellar mass-to-light Υ hardly matters. So:
- if the 0.42 dex spread is really mass-to-light variation, it should **shrink** in gas-dominated galaxies;
- if a₀ itself varies, or distances and tilts are worse than stated, it should **stay**.

**Data:**
- Phase 12b's per-galaxy log a₀ and errors (nuisance profiled; `sweep_results.json`);
- f_gas = 1.33·M_HI / M_b at the pipeline mass-to-light.

**Samples:**
- **gas-rich:** f_gas > 0.7 (35 galaxies);
- **star-dominated:** f_gas ≤ 0.5 (87).

**Statistic:** σ_gas, the intrinsic spread (maximum likelihood with per-galaxy errors) in the gas-rich sample. Also reported for the star-dominated and f_gas > 0.5 samples.

**Calibration by mocks.** Each hypothesis is put through the identical pipeline (the Phase 12b mock machinery), 20 realisations each:
- **H_Υ, "it is mass-to-light":**
  - a₀ is universal;
  - the true Υ_disk and Υ_bulge scatter by s dex, while the fit keeps its 0.1 dex prior and ± 0.3 dex bounds;
  - s is chosen from {0.2, 0.3, 0.4, 0.5, 0.6} as the value whose mocks give a full-sample recovered spread closest to 0.42.
- **H_a, "a₀ varies":** true a₀ spread 0.42 dex; Υ scatter 0.1 dex, as the prior.

Each hypothesis gives a 95% range for σ_gas.

| Verdict | Condition |
|---|---|
| **Mass-to-light explains the spread** | the real σ_gas lies inside H_Υ's range and outside H_a's |
| **a₀ varies (or distances/tilts are worse than stated)** | the real σ_gas lies inside H_a's range and outside H_Υ's |
| **Cannot tell** | otherwise (inside both or neither) |

**If no s reproduces 0.42 within 0.08,** that is reported: mass-to-light variation alone cannot produce the observed spread under these bounds. The closest s is used.

## Gap 2: more possible drivers of the per-galaxy a₀

Spearman correlations of the per-galaxy log a₀ with:
1. inclination;
2. SPARC quality flag;
3. Hubble type;
4. distance;
5. number of data points;
6. measured environment e_env (Chae et al.);
7. f_gas;
8. the per-galaxy error itself.

Plus a **sky dipole:** a least-squares fit log a₀ = c + **d**·**n̂** over sky positions (NED coordinates), with significance from 2000 permutations of the a₀ values.

**Threshold:** p < 0.01/9 for each (Bonferroni over 9 tests).

**Readings:**
- a significant correlation with inclination, quality, number of points or the error is read as a **data systematic**;
- with type, distance, environment, f_gas or sky direction, as a **candidate physical or catalogue driver**. It is reported, not interpreted further.

## Outputs

- **Code:** `gaps_1_2.py`.
- **Results:** `gaps_1_2_results.json`.
- **Report:** `GAPS-REPORT.md`.
