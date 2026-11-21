# A4 (exploratory): can HFT's geometry fix a₀ (or g_c) from the cosmological constant? Pre-registration

Written 2026-11-21, before the code below was written or run. John: "Try a4 marked as exploratory before moving on to B." Plan: `A0-AND-SWITCH-PLAN.md`, step A4. **Theory exploration.**

**Disclosed:** while preparing this I worked out roughly what the simplest constructions give. **This is therefore a structured exploration, not a blind test.**

## The question

A2 found that a₀'s closeness to c·H_Λ/2π is not surprising on its own. **It would become meaningful only if HFT's own equations single out one construction, factor included, before any comparison with data.**

## Constructions (fixed now), and how each is "singled out"

| # | Construction | Origin | Singled out by HFT's equations? |
|---|---|---|---|
| **C1** | **Twist equality:** the extra pull turns on (or off) where a bound system's own twist equals the twist of a universe containing only Λ: T_local = 2g²/c⁴ = T_Λ = 6H_Λ²/c², so **g = √3·c·H_Λ** | the T-scalar and the de Sitter twist (R8-3 mapping) | **yes:** it uses only the theory's own scalar, with no extra factor. Two readings: as a₀, or as g_c |
| C2 | **Helix of one turn per Hubble length** (radius c/H_Λ), centripetal acceleration v²/R with v = c: **c·H_Λ** | helix picture | no: the radius and speed are choices |
| C3 | **The same helix counted per radian or per turn:** c·H_Λ·2π or **c·H_Λ/2π** | helix picture | **no:** ×2π and ÷2π are equally natural; that ambiguity is the point |
| C4 | **Helix at maximum twist** (pitch = radius, where a helix's torsion is largest, 1/(2R)) with R = c/H_Λ: c²/(2R) = **c·H_Λ/2** | helix geometry | partly: fixed by a geometric maximum, but R is a choice |

**Compared with:**
- **a₀:** 8.13–9.96 ×10⁻¹¹ (published, SPARC-best, robust, profiled);
- **g_c:** 1.90–3.99 ×10⁻¹⁰ (SPARC-best, published, profiled).
- H_Λ = H₀√Ω_Λ with Planck values.

## Reading rule

| Reading | Condition |
|---|---|
| **Geometry fixes the scale** | a construction singled out by HFT's equations (C1) matches a₀ or g_c within the study's own range of values |
| **Not fixed by the geometry** | only constructions that involve a free choice (C2–C4) match |

**Stated now:** by A2, a match from C2–C4 is expected by chance and does not count.

## Outputs

- **Code:** `next-phase/a4_geometry.py`.
- **Results:** `a4_results.json`.
- **Report:** `A4-REPORT.md`.
