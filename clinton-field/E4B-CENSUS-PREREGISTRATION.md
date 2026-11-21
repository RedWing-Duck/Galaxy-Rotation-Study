# E4b: settle E4 with a sourced baryon census. Pre-registration

Written 2026-11-21, before the census source was fetched or read. John: "Do the baryon census to settle E4." Background: `E4-REPORT.md`.
- **E4's result:** galaxies hold 4.6% of baryons, giving 0.20 of Ω_c (fails).
- **The budget balances** if about 22% of all baryons are in bound systems with rule W's far-out boost (⟨ν(E) − 1⟩ = 24.0).

## Source (fixed now)

**Primary:** Shull, Smith & Danforth 2012, "The baryon census in a multiphase intergalactic medium" (ApJ 759, 23; arXiv:1112.2706), which partitions the baryons among phases.
- **If its abstract does not give the fractions,** the paper's arXiv source is read for its census table.
- **If neither can be obtained,** the failure is reported and nothing is substituted.
- **Before writing this I only remembered that the paper exists. Its numbers have not been looked at.**

## Classification (fixed now)

| Counted as bound (gets W's boost) | Not bound |
|---|---|
| galaxies (stars and cold gas) | the photoionised intergalactic medium (Lyman-α forest) |
| the circumgalactic medium (gas in galaxy halos) | the warm–hot intergalactic medium (filaments) |
| hot gas in groups and clusters | any "missing" share |

**If the census labels a phase differently,** it is assigned by whether the source describes it as within halos, groups or clusters (bound) or as intergalactic (not bound). The assignment is stated.

## The calculation

**Ω_ph = Ω_b × f_bound × ⟨ν(E) − 1⟩,** with Ω_b = 0.0493 and ⟨ν(E) − 1⟩ = 24.0 (E4, published constants; 23.4 with SPARC-best).

## Readings (E4's rules)

| Reading | Condition |
|---|---|
| **Can supply the missing matter** | Ω_ph ≥ 0.8·Ω_c (≥ 0.211), i.e. f_bound ≥ 17.8% |
| **Fails** | Ω_ph < Ω_c/3 (< 0.088), i.e. f_bound < 7.4% |
| **Partial** | otherwise |

**Also reported:** the range when the census's stated uncertainties are used.

**The averaging assumption** from E4 still applies.

## Outputs

- **Report:** `E4B-CENSUS-REPORT.md`.
- **Numbers:** `e4b_results.json`.
- **Source notes:** `data/SOURCE-census.md`.
