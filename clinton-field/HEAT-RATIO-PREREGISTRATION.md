# Can a density-to-heat ratio separate where gravity must be ordinary from where it needs help? Pre-registration

Written 2026-11-21, before the code below was written or run. John:
- "Can the density/heat ratio be coupled to the mass to gravity? … the ratio could be shut off at high heat?"
- then: "Yes … what I meant by switch off was a twist that in a multidimensional twist you can have a repelling force while still going forward?"

**Theory exploration.** A screening table, not a theory.

**Disclosed:** while planning, I made rough mental order-of-magnitude estimates for a few rows (Sun's core, recombination, cluster gas). No code was run.

## The question

Is there a value of ρ/T (mass density ÷ temperature) that cleanly separates three groups of environments?

| Group | Environments | Why |
|---|---|---|
| **O, must stay ordinary** | the Sun's core; the Earth; the epoch of Big Bang nucleosynthesis (T = 10⁹ K) | gravity is measured or tightly limited there |
| **A, needs extra attraction** | galaxy outskirts (SPARC); cluster gas (Vikhlinin et al. 2006, R8-4); the early universe at matter–radiation equality and at recombination (R8-3, R8-5) | the extra pull is needed there |
| **R, shows repulsion** | today's universe on the largest scales (the cosmic acceleration) | "a repelling force while still going forward" |

## Values (sources; computed in the code)

| Environment | Density | Temperature |
|---|---|---|
| Sun's core | 162.2 g/cm³ | 1.571×10⁷ K (NASA Sun fact sheet) |
| Earth | mean 5.513 g/cm³ | average 288 K (NASA Earth fact sheet) |
| Nucleosynthesis | baryon density from Planck 2018 (Ω_b h² = 0.0224, H₀ = 67.4), scaled as (T/T₀)³ with T₀ = 2.72548 K (Fixsen 2009) | 10⁹ K, a standard round value for when nuclei formed |
| Equality and recombination | Planck 2018 baryon density at z_eq (computed from Ω_m and the radiation density for T₀ = 2.72548 K and N_eff = 3.046) and at z = 1,090 | T₀(1+z) |
| Cluster gas (10 clusters, R8-4) | mean gas density within r₅₀₀ = f_g·M₅₀₀ / (4π/3·r₅₀₀³) | T_spec |
| Galaxy outskirts (153 SPARC galaxies) | mean enclosed baryon density at the last measured radius, M_bar = V_bar²·R/G, with mass-to-light 0.5 (disc) and 0.7 (bulge) | 300 K and 10⁴ K (the cold and warm phases' upper bounds, Wolfire et al. 2003) |
| Today's universe | mean baryon density | 2.72548 K (radiation); also 10⁴ K as an illustrative gas temperature [UNVERIFIED] |

## Readings

| Question | Reading | Condition |
|---|---|---|
| **Separation** | **"ρ/T separates O from A"** | every O value is above every A value, or every O value is below every A value. The gap is reported in decades |
| | otherwise | "no clean separation" |
| **Repulsion** | **"R sits inside A's range"** | R's ρ/T lies between A's lowest and highest. Then **a single ρ/T switch cannot give both the extra attraction and the repulsion** |
| | otherwise | "R lies outside A's range" (it is stated on which side) |

**Also reported:** the same test for ρ alone and for T alone.

## Stated limits

- ρ/T is only one possible combination.
- **Local versus mean densities:** galaxy and cluster values are averages, not local values at the point where the extra pull acts.
- **Whether the coupling would belong to the source matter or to the place** is not decided here.
- **This is a screen.** Passing it would only make the idea worth building, then testing against the Bullet Cluster and, with CAMB, the microwave background.

## Outputs

- **Code:** `clinton-field/heat_ratio.py`.
- **Results:** `heat_ratio_results.json`.
- **Report:** `HEAT-RATIO-REPORT.md`.
