# Chameleon-type masking of the extra field above a threshold. Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Explore the chameleon setup where it masks the field over the threshold." **Theory exploration;** order-of-magnitude screening of the two standard chameleon masking mechanisms.

## The two masking mechanisms (standard chameleon behaviour; general form only, no specific model)

| Mechanism | What decides masking | The rule we use |
|---|---|---|
| **M1, body (thin-shell) masking** | A body hides its own extra field if its surface Newtonian potential Φ = GM/(Rc²) is above a threshold Φ_thr | masked if Φ > Φ_thr |
| **M2, surroundings (ambient-density) masking** | In dense surroundings the field becomes short-ranged and its effect is cut off | masked if the ambient density ρ > ρ_thr |

## What must be masked and what must not

From the study so far.

| Group | Members | Measure used |
|---|---|---|
| **Must be masked** (ordinary) | **M1:** Sun, Earth, Moon. Lunar laser ranging needs the Earth and Moon to fall alike toward the Sun and the Galaxy; if one were masked and the other not, they would feel the Galaxy's extra pull differently. **M2:** the Earth's interior, the Sun's core, the epoch of nucleosynthesis (heat-ratio table) | M1: Φ from the NASA GM and radius. M2: ρ (heat-ratio table) |
| **Must not be masked** (needs extra pull) | **M1:** SPARC galaxies (Φ ≈ V_flat²/c², an order-of-magnitude depth); dwarf spheroidals (Φ ≈ σ²/c²); clusters (Φ ≈ 3kT/(μm_p c²), μ = 0.6). **M2:** galaxy outskirts, cluster gas, equality, recombination (heat-ratio table) | as stated |

## Readings

| Question | Reading |
|---|---|
| **Q1. Is there an M1 window?** | "window exists" if every must-be-masked Φ is above every must-not Φ (the gap is reported). Otherwise "no M1 window", with the size of the overlap |
| **Q2. Is there an M2 window?** | the same, with ρ (the heat-ratio table already showed a density gap of about 15 decades; restated here as M2) |
| **Q3. Does masking address R8's failures?** (argument, written after the numbers) | for the expansion (R8-3), the microwave background (R8-5) and clusters (R8-4): state whether masking changes the reason each failed |

## Outputs

- **Code:** `clinton-field/chameleon.py`.
- **Results:** `chameleon_results.json`.
- **Report:** `CHAMELEON-REPORT.md`.
