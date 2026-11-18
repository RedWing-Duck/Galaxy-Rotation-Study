# Can a steeper switch-off pass Cassini and still fit galaxies? Pre-registration

Written 2026-11-18, before any calculation below. John: "Yes, test the steeper switch."

**Follows:** `FOUR-TESTS-REPORT.md`. With the working law (n = 2, g_c = 2.3×10⁻¹⁰), the AQUAL-form external-field tide is Q₂ ≈ 5×10⁻²⁶ s⁻², about 16σ above Cassini.

## The family

g = g_N + W·√(g_N·a₀), with W = 1/[1 + (g_N/g_c)ⁿ].
- Larger n means a sharper switch.
- Lower g_c means the switch acts at smaller pulls.

**The grid:**
- g_c ∈ {0.5, 0.6, 0.75, 0.9, 1.1} ×10⁻¹⁰ (new) plus the 9 Phase 12b values from 1.5 to 10 ×10⁻¹⁰: 14 values;
- n ∈ {1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10}.

**For each (g_c, n):**
1. **Galaxy fit:** a₀ and χ² from the Phase 12b profiled fit (`sweep.bpoint`: 153 SPARC galaxies, distance/tilt/mass-to-light profiled, law "L2").
   - **Consistency check:** the 72 original grid points must reproduce the stored Phase 12b χ² to within 0.1%.
2. **Solar System tide:** Q₂ from the validated solver (`aqual_efe.py`). Inputs: η = g_e/a₀, g_e = 2.14×10⁻¹⁰ m/s², and that point's μ (g_c/a₀ and n). Primary shell 0.03–0.25 R_M; the alternative shell is reported.

## What counts as "fits galaxies"

| Criterion | Definition |
|---|---|
| **(G1) SPARC, Phase 12b's own rule** | χ² ≤ χ²_min + 5.99·s, with s = χ²_min/(N_pts − 3), recomputed over the extended grid |
| **(G2) The Chapter 16 range** | 1.5 ≤ n ≤ 3 and 2 ≤ g_c ≤ 4 ×10⁻¹⁰ m/s². This combines held-out SPARC, the Milky Way and the Solar System (Iorio) |

**Both are reported for every point,** as Δχ²/s.

## Readings

| Reading | Condition |
|---|---|
| **A steeper switch rescues the AQUAL form** | at least one grid point has Q₂ ≤ 9×10⁻²⁷ s⁻² (within Cassini's 2σ) **and** satisfies G1 or G2. Which criterion is stated |
| **No galaxy-acceptable switch passes Cassini** | otherwise |

**Also reported:**
- the smallest Q₂ on the grid;
- the (g_c, n) region where Q₂ ≤ 9×10⁻²⁷, and the galaxy Δχ²/s there;
- the smallest Δχ²/s among points that pass Cassini.

## Stated limits

- **Only this switch family is tried.** Other shapes for how the law approaches Newton are not.
- **A Cassini pass at the 2σ level is the criterion;** a 3σ version (Q₂ ≤ 1.2×10⁻²⁶) is also reported.

## Outputs

- **Code:** `steep_switch.py`.
- **Results:** `steep_switch_results.json`.
- **Report:** `STEEP-SWITCH-REPORT.md`.
- **Documents:** WHERE-WE-ARE-NOW, BREAKDOWN, and the Lagrangian image if anything changes.
