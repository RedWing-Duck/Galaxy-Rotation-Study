# HFT "switched bridge" — pre-registration

Written and committed **before** the model below was fitted to any data. This is the completed bridge suggested
by Appendix E of the report: a nonlinear-kinetic scalar, the witness switch-off, and a φ-coupled topological
(parity-odd) term for handedness.

## Model (weak field, enclosed-mass approximation)

1. Scalar with nonlinear kinetic term (AQUAL-type), sourced by mass. In spherical symmetry its pull is
   g_φ = √(g_N·a₀), where g_N = v_b²/r is the Newtonian acceleration of the visible matter.
2. Witness switch-off: W = 1 / (1 + (g_N/g_c)²).
3. Handed part from a φ-coupled topological term: matter rotating with the field (h = +1) feels (1 + ε_h)·g_φ,
   against it (h = −1) feels (1 − ε_h)·g_φ; in systems with no net rotation the handed part averages out.

   g = g_N + (1 + h·ε_h)·W·√(g_N·a₀)

Rotating disks (SPARC main disks, the Milky Way; local case, h = +1) therefore depend on
A_disk ≡ a₀·(1 + ε_h)², while non-rotating dwarfs depend on a₀ alone.

## Procedure

1. **SPARC**: fit universal A_disk and g_c with 5-fold cross-validation by galaxy (seed 20261105), fixed
   mass-to-light ratios 0.5 / 0.7. Same tests as the main analysis: held-out χ²/point, inner boost
   (g_b > 10 a₀_std), persistent windows.
2. **Dwarfs → ε_h**: using the 20 dwarfs with M★ ≥ 10⁵ M☉ from McConnachie (2012) (the ultra-faints are
   excluded in advance because of their known tidal and binary-star systematics), choose ε_h so that the median
   observed / predicted dynamical mass equals 1. Model: Plummer sphere, scale radius r_h, mass M★;
   predicted M_dyn(≤ r_h) = 0.5·M★·(g/g_N) at r = r_h, with a₀ = A_disk/(1 + ε_h)².
   All 34 dwarfs are reported as well.
3. **Counter-rotating disks** (independent check of ε_h): predicted speed gap at the measured radius R,
   gap = 2·ε_h·W·√(g_N·a₀)·R / (v_co + v_counter), with g_N = G·M_b/R² and M_b = half the dynamical mass, as before.
4. **Milky Way**: predicted with A_disk and g_c, no refit (Ou 2024, Jiao 2023; B2 and CM).
5. **Solar System**: report the extra acceleration predicted at Earth's and Saturn's orbits.

## Pass / fail rules

* Held-out SPARC χ²/point within 20 % of MOND's (59.6).
* Inner boost: median (observed − predicted) at g_b > 10 a₀ not below −3 standard errors.
* Persistent-window share not above MOND's (71 %) + 10 points.
* Dwarfs (all 34) median observed/predicted between 0.5 and 2 after fixing ε_h on the 20 classical dwarfs.
* Counter-rotating disks: both predicted gaps within 2σ of the observed ones.
* Milky Way: report χ²ν; "good" if χ²ν < 2 on Ou B2.
* Solar System: extra acceleration at Saturn below 10⁻¹³ m/s².

**Outcome:** "viable candidate" if all SPARC rules, the dwarf rule, the counter-rotation rule and the Solar
System rule pass; otherwise "not viable", naming the failing rules.
