# HFT "physical bridge" proposal — pre-registration of a test

Written and committed **before** the model below was fitted to any data. Source: the proposal pasted on
5 Nov 2026 (scalar φ coupled to torsion via λ·W(x)·φ·T_μT^μ, f(T, φ), and Θ₈·ε·T·T). The proposal gives no
field equations or explicit W(x), so the minimal assumptions needed to obtain a prediction are fixed here.

## Derivation (weak field, static, spherical approximation)

1. Teleparallel weak field: torsion vector T_i ∝ ∂_iΦ, so T_μT^μ = k·g², with g = |∇Φ|.
2. Scalar equation from ½(∂φ)² + λ·W·φ·T_μT^μ, with V₈ flat on galactic scales (light field):
   ∇²φ = −σ·W·g²  (σ = λk > 0). Spherical solution, with ψ ≡ φ/σ:
   ψ(r) = (1/r)·∫₀^r W g² s² ds + ∫_r^∞ W g² s ds.
3. Tetrad equation: the λ·W·φ·T² term rescales the torsion-scalar coefficient, so the Poisson equation becomes
   ∇·[(1 − K·W·ψ)∇Φ] = 4πGρ, i.e. in spherical symmetry  g = g_N / (1 − K·W·ψ)  (solved self-consistently;
   1 − K·W·ψ is floored at 0.05).
4. Switch-off: W = 1 / (1 + (g_N/g_c)²).
5. g_N(r) = v_b²/r from the baryonic model (enclosed-mass approximation). Inside the first data point g_N ∝ r;
   beyond the last point g_N is Keplerian, integrated out to 100× the last radius.

Universal constants: **K** and **g_c** (2 for all galaxies).

**Handed (parity-odd) part**, from a φ·(Nieh–Yan) coupling, added as an extra magnetic-style term:
   v² = g·r + h·ε_h·W·v₀·v,  with v₀ = (G·M_b·a₀)^¼, a₀ = 1.2×10⁻¹⁰ m/s², h = +1 for a galaxy's main disk.
ε_h is fitted on SPARC with K and g_c held fixed. For a counter-rotating disk (h = −1) the predicted speed gap is
ε_h·W·v₀ at the measured radius.

## Data and procedure

Identical to the main analysis: SPARC (153 galaxies after cuts), fixed mass-to-light ratios 0.5 / 0.7, 5-fold
cross-validation by galaxy (seed 20261105), Milky Way predicted with no refit (Ou 2024, Jiao 2023; B2 and CM),
the 34 McConnachie (2012) dwarf spheroidals, and NGC 4550 / NGC 3593.

Dwarfs: Plummer sphere with scale radius = r_h and mass M★; predicted M_dyn(≤ r_h) = 0.5·M★·(g/g_N) at r_h.

## Pass/fail rules (same thresholds as the main pre-registration)

* Held-out SPARC χ²/point within 20 % of MOND's (59.6).
* Inner boost: median (observed − predicted) at g_b > 10 a₀ not below −3 standard errors.
* Persistent-window share not above MOND's (71 %) + 10 points.
* Milky Way (no refit): report χ²ν and outer slope; "good" if χ²ν < 2 on Ou B2.
* Dwarfs: median observed/predicted mass within a factor 2 of 1 counts as consistent.
* Handed part: report ε_h and whether the predicted counter-rotation gaps are within 2σ of the observed ones.

**Outcome:** "viable bridge" only if all SPARC rules pass and dwarfs are consistent; otherwise "not viable as
specified", with the failing rule named.
