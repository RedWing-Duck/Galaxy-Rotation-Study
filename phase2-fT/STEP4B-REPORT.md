# Step 4b: a cosmic reference that does not change with time. Report

Written 2026-11-17. Pre-registration: `STEP4B-PREREGISTRATION.md` (committed before the work). Code: `step4b_lambda.py`. Numbers: `step4b_results.json`.

## The question

**Step 4 excluded** a reference that follows the cosmic expansion rate H(z): a₀, g_c ∝ H(z) is out at 11.6σ.

**John asked to look at a reference that does not change with time.** The candidate is the cosmological-constant part of the expansion, H_Λ = c√(Λ/3) = H₀√Ω_Λ.
- **The physical reading:** a bound galaxy does not take part in the matter-driven expansion, but Λ is present everywhere, so the only cosmic scale it feels is H_Λ.
- **A published precedent:** Milgrom 1999 (astro-ph/9805346) builds a MOND-like inertia from Unruh radiation in de Sitter space, with T ∝ √(a² + a₀²) and a₀ = (Λ/3)^{1/2}. That is the same quadrature structure as our background-referenced invariant.

## G1. Exact calculation: one mass in a Λ universe

**The spacetime:** Schwarzschild–de Sitter, written as McVittie's metric with constant H, in isotropic comoving coordinates. The tetrad is the diagonal one of the freely falling (expanding) family.
- **Check that it is the right spacetime:** Ricci = 3H²·g, verified numerically to 10⁻⁵⁰ at random points. So it is a vacuum with Λ = 3H², i.e. Schwarzschild–de Sitter.

**Results** (exact; the numerical identity check has residual 2×10⁻⁴⁹):
- **The time component of the torsion vector is exactly T_t = −3H·N,** where N is the lapse. So the background term in the invariant is **exactly −9H_Λ²/c²**, for any mass and at any radius.
- **The rest of the invariant is purely the local pull:**

  T_μT^μ = −9H_Λ²/c² + (g/c²)²·[1 − 4GM/(Rc²) + 8(GM/Rc²)² + …]

  Here g = GM/R² and R is the physical radius.
- **So the comparison John described comes out exactly:**

  x² ≡ 1 + c²T_μT^μ/(9H_Λ²) = (g/3cH_Λ)²·(1 + O(GM/Rc²))

  - The corrections are about 10⁻⁶ for a galaxy and 10⁻⁸ for the Sun's pull at Earth.
- **A correction to step 2.** Step 2's perturbative form contained a term 2Φ/c² (about 10⁻⁶), which would compete with the local term below g ≈ 2×10⁻¹² m/s².
  - That form used a potential fixed in *comoving* coordinates, i.e. one that expands with the universe.
  - For a bound object (fixed in physical radius), the exact solution has **no such term.**
  - So the background-referenced comparison holds down to arbitrarily weak pulls.

**Contrast case (McVittie with a general a(t)):** the background term is −9H(t)², again exactly.
- **The invariant takes whatever expansion rate the local spacetime has.** The torsion does not choose between H(z) and H_Λ.
- That choice is entirely about what the local spacetime is: G3 below.

**A static tetrad** (time-independent components) gives T_t = 0 and no background term at all. **The reference exists only for the freely falling, expanding family of tetrads.**

## G2. Gate checks

| Check | Result |
|---|---|
| (a) Today's law | **Yes:** x = g/(3cH_Λ) to 10⁻⁶, so g_c = κ_Λ·c·H_Λ and a₀ = λ_Λ·c·H_Λ with fixed numbers reproduce it exactly |
| (b) Solar System | **Unchanged:** same constants, corrections ~10⁻⁸ |
| (c) Time dependence | **None:** H_Λ is constant, so p = 0 exactly, as step 4 found |
| (d) The 2Φ/c² term | **Absent** for a bound object (exact). Step 2's term was a feature of a comoving potential, so x² cannot go negative |
| (e) Frame | **The tetrad must be the freely falling, expanding family centred on the mass.** In a Λ-only region that family is fixed by the mass itself, so motion relative to the CMB has no local meaning. **Prediction: step 8 (CMB-dipole test) should find nothing.** This is an argument, not a derivation. |

**Gate reading: PASSES**, with the two open assumptions below.

## G3. What it costs

**Open assumption 1: a bound region feels Λ, but not the matter-driven expansion around it.**
- **In GR this is the Einstein–Straus picture.**
  - A spherical mass embedded in an expanding universe sits in a vacuole whose interior is Schwarzschild (Λ = 0) or Schwarzschild–de Sitter (Λ > 0), by Birkhoff's theorem.
  - The paper read, Schücker 2008 (0807.0380), studies exactly this solution with Λ > 0. The statement that its interior is Kottler is **[from memory — not in the abstract; to be checked in the paper body]**.
- **The idealisation:** real galaxies are not isolated spheres in empty vacuoles. That is the idealisation the assumption rests on.

**Open assumption 2: the tetrad is the expanding one.**
- In f(T) gravity the tetrad is not fixed by the metric alone. Its antisymmetric field equations select it.
- **Not checked:** whether the expanding diagonal tetrad above satisfies them for the working-law F(T). This is the teleparallel form of Phase 2's "rest-frame" question. It is now a question about which tetrad, not an added field.

**Λ doing two jobs.** If one constant sets both the cosmic acceleration and the torsion scale, the theory has a real link between a₀, g_c and Λ.
- **But it saves no free parameter:** the two dimensionless numbers λ_Λ ≈ 0.15 and κ_Λ ≈ 0.42 are still fitted, not derived.

## N. The numbers (reported, not tests)

**H_Λ = H₀√Ω_Λ** (Ω_Λ = 0.685 ± 0.007), so c·H_Λ = 5.42×10⁻¹⁰ m/s² (Planck H₀) or 5.87×10⁻¹⁰ (SH0ES).

| Quantity | Against c·H₀ (step 3) | Against c·H_Λ |
|---|---|---|
| λ = a₀ / scale | 0.118–0.152 | **0.142–0.184** |
| κ = g_c / scale | 0.21–0.61 | 0.26–0.74 |
| x_c = g_c/(3·scale) | — | 0.09–0.25 |

- **The measured spread dominates the error.** H₀ and Ω_Λ add only 1–1.5%.

**Look-elsewhere estimate** (list of simple numbers fixed in the pre-registration):

| Band | Simple numbers inside | Chance a band this wide, placed at random (log-uniform over 0.05–2), contains one |
|---|---|---|
| λ against c·H₀ | 1/8 | **59%** |
| λ against c·H_Λ | 1/2π, 1/6 | **59%** |
| κ (either) | five or six | 96% |

**The match a₀ ≈ c·H_Λ/2π (0.154 against 0.159) carries no evidential weight.** A band as wide as our measured spread catches a "simple number" more often than not.

## What this means

- **John's cosmic-reference idea survives in a time-independent form,** and it works more cleanly than the H(z) version:
  - For a mass in a Λ universe, the exact torsion invariant splits into −9H_Λ² plus the local pull, with no other terms.
  - The switch-off then compares each system's pull with 3cH_Λ ≈ 1.6×10⁻⁹ m/s², a constant set by the cosmological constant.
  - The prediction p = 0 agrees with step 4 by construction.
- **It adds no new galaxy-scale prediction:** inside bound systems it is identical to fixed constants. Its value is theoretical:
  1. it explains why the constants sit near the cosmic scale without making them change with time;
  2. it turns Phase 2's added rest-frame field into a statement about which tetrad the field equations select;
  3. it removes step 2's 2Φ/c² term for bound objects.
- **Where it could be tested** (not run; each needs a pre-registration and John's approval):
  - **D1. Step 8 should be null.** Motion relative to the CMB has no local meaning inside a bound region. A detected CMB-aligned dipole in a₀ would count against this form.
  - **D2. A change at the edge of the bound region.** Outside a galaxy's bound region (the Einstein–Straus radius, about 0.9–1.6 Mpc for 10¹¹ M☉ of visible matter, depending on whether the cosmic matter or baryon density is used), the local background would be the full matter-driven H(z), not H_Λ.
    - That predicts effective constants larger by H(z)/H_Λ ≈ 1.2–1.4 at the redshifts of the KiDS lenses.
    - Weak lensing reaches those radii.
    - **But** neighbouring galaxies dominate the signal there (Chapter 17), and the edge of a real galaxy's bound region is not sharp. **Likely weak.**
  - **The open theory item:** check whether the expanding tetrad solves the f(T) antisymmetric equations for the working-law F(T) (symbolic, no data).

## Stated limits

- **G1 is exact for one spherical mass in a pure-Λ region.** Real galaxies are not spherical and sit among other matter. The step from "bound" to "Λ only" is the Einstein–Straus idealisation.
- **The frame argument in (e) is reasoned, not derived.**
- **The Λ scale is used with Planck's flat ΛCDM value of Ω_Λ.** In a theory without dark matter, the background fit itself would need redoing [not done].
