# Field memory ("wake") test — pre-registration

Written and committed **before** the test below was run on the MaNGA measurements. The environment and
Galaxy Zoo catalogues were downloaded and their column names checked; no residual was computed against them.

## Idea

So far every model has an *instantaneous* field: it is set only by where the visible matter is now. The proposal
(J. Holder, 5 Nov 2026) is that the field also carries its **history**: a tiny cosmic residual, wakes from past
mergers, and wakes from passing neighbours or clusters.

Simplest form: the field relaxes toward the field today's matter would produce, with a memory time τ:

    ∂φ/∂t = −(φ − φ_eq[ρ_b(t)]) / τ      ⇒      φ(t) = ∫ φ_eq(t′) · e^{−(t−t′)/τ} dt′/τ

φ_eq is the switched-bridge field (report Appendix F). In a galaxy that has been quiet for much longer than τ,
φ = φ_eq and every SPARC result is unchanged. A galaxy with a recent merger or interaction, or living among
neighbours whose wakes pass through it, carries **extra** field, so it should rotate **faster** than the
Tully–Fisher relation of quiet galaxies predicts. A uniform cosmic residual exerts no force and is not tested.

## Data

The 5,621 MaNGA DR17 galaxies with gas rotation speeds from the handedness test (`data/manga/kinematics.csv`),
with the same Tully–Fisher variables (stellar mass, g − r, Sérsic n, Rₑ). Environment and history indicators:

1. **Recent merger / disturbance (history wakes):** Galaxy Zoo (MaNGA_gz-v2_0_1) debiased
   p(odd) × [p(disturbed) + p(merger)].
2. **Current tidal interaction (passing neighbour):** GEMA 2.0.2 tidal strength Q_nn within 1 Mpc
   (all neighbours); sentinel values (−999) excluded.
3. **Group / cluster environment (accumulated wakes):** GEMA 2.0.2 large-scale-structure halo mass log M_h
   (galaxies with M_h > 0).

## Sample (settled gas only)

Same quality cuts as the handedness test (inclination > 40°, both kinematic gradients > 5σ), plus:
* gas aligned with stars: ΔPA < 30°;
* **settled gas:** median observed Hα dispersion below the sample median **and** V_gas / σ_gas > 1.5.

(Unsettled gas rotates slower, the opposite of the predicted effect, so it is removed rather than modelled.)

## Analysis

1. Tully–Fisher baseline on the settled sample, as before:
   log V_gas = c₀ + c₁·log M★ + c₂·(g − r) + c₃·log n + c₄·log Rₑ, 3σ clipped. Residual Δ for each galaxy.
2. For each indicator: Spearman rank correlation of Δ with the indicator, and the difference in median Δ
   between the top and bottom quartile of the indicator (2000 bootstrap resamples for its error).
3. Robustness: repeat with the observed gas dispersion added as an extra term in the baseline.

## Decision rules

* **Memory detected** if at least one indicator shows a **positive** correlation with p < 0.0033
  (0.01 / 3 indicators) **and** a top-minus-bottom quartile difference > 0 at ≥ 3σ, and the sign survives the
  robustness step.
* **Contradicted** if any indicator shows a **negative** correlation meeting the same thresholds.
* **No detectable memory** otherwise; report the 95 % upper limit on the top-minus-bottom difference, in dex
  and as a percentage of rotation speed.
