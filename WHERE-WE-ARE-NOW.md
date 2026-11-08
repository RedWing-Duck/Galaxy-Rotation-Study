# Where We Are Right Now: Testing Helix Field Theory Against the Sky

*Status as of 8 November 2026. Prepared for John Holder. Theory by Clinton Desveaux.*

## The short version

(To be written after all chapters are in.)

## How the testing worked

### The theory in brief

Helix Field Theory (HFT), developed by Clinton Desveaux, says gravity carries an extra, twisting ("torsion") component, pictured as a helix (a spring shape).

In its original galaxy model ("H-01", constant pitch) the helix has a fixed pitch a. The extra pull makes the excess in squared rotation speed E(r) = Γ·a·r/(r²+a²). This excess rises to a single peak at r = a, then declines.

In the "worldline" version ("H-01W") the helix is each star's path through spacetime, with time as the third axis. That fixes the pitch and adds an extra inward acceleration v₀·v/r, where v₀ is the field's flow speed. Its rotation law is v² = v_b² + v₀·v, where v_b is the speed from visible matter alone. Two consequences are built in:

- A boost of about v₀/2 that never switches off, even in galaxy centres.
- "Handedness": matter rotating with the field is pulled more, matter rotating against it less. So in a galaxy with two disks spinning opposite ways, the co-rotating disk should outrun the counter-rotating one by exactly v₀.

A natural scaling is v₀ = (G·M_b·a₀)^¼. This follows the Tully–Fisher relation (total visible mass is proportional to rotation speed to the 4th power), with a₀ an acceleration scale. The standard value from MOND fits is 1.2×10⁻¹⁰ m/s².

### The method

The same method applies to everything that follows.

- **Written down first.** Predictions and pass/fail rules were written down and committed before any data were compared (pre-registration). If a rule had to change, the change and the reason were recorded.
- **Tested on unseen galaxies.** Universal constants were fitted on part of the galaxies and then used to predict galaxies the model had never seen (held-out cross-validation by galaxy, using five folds, meaning five separate splits of the sample).
- **Same benchmarks every time.** Every model was compared with visible matter alone, a standard dark-matter halo (NFW, the usual dark-matter profile), and MOND (the radial acceleration relation, with one universal a₀). MOND matters because it is the simplest existing formula that already describes galaxy rotation without dark matter. A new theory has to do at least as well and predict something MOND does not.

The framework's own decision rules:

- A model is an **observational candidate** if constants fixed on some galaxies predict others, the Tully–Fisher relation and inner rotation curves within uncertainties.
- It is a **failed candidate** if misfits persist, the inner v₀/2 boost is absent, or constants must be retuned per galaxy.

The four main checks used throughout:

1. **Held-out fit.** The average misfit per point (χ²/point; about 1 is a perfect fit) on unseen galaxies must be no more than 20% worse than MOND's.
2. **Inner boost.** Where visible matter dominates (baryonic acceleration, the pull from visible matter, above 10 × 1.2×10⁻¹⁰ m/s²), the observed speed must not fall short of the predicted boost by more than 3 standard errors.
3. **Tully–Fisher slope.** The slope must equal 4 within 2 standard errors.
4. **Persistent misses.** The share of galaxies with 2 or more neighbouring points missed by more than 3σ (three standard deviations) must not exceed MOND's share by more than 10 percentage points.

Results that came from ideas tried after seeing the data are labelled exploratory: they are leads, not evidence.

The principle throughout is a fair test, stating what supports the theory and what does not, with numbers. A null result is a result for that test only, not a verdict on the whole theory. No number is invented; anything uncertain is marked [UNVERIFIED].

### Data used across the whole project

| Data | What it is |
|---|---|
| SPARC | 175 nearby disk galaxies with rotation curves and Spitzer 3.6 μm photometry (Lelli, McGaugh & Schombert 2016); 153 used after quality cuts, 3,168 radial points. |
| Gaia DR3 Milky Way rotation curves | Ou et al. 2024 (6–27 kpc) and Jiao et al. 2023 (9.5–26.5 kpc); individual Gaia stars (RR Lyrae, classical Cepheids, giants). |
| APOGEE DR17 (+ astroNN distances) | Spectra of Milky Way giant stars. |
| Conroy et al. 2021 K giants | Distant halo stars (60–100 kpc). |
| Dwarf spheroidal galaxies | McConnachie 2012 catalogue (34 non-rotating dwarfs). |
| MaNGA (SDSS DR17) | About 10,000 nearby galaxies with velocity maps across each galaxy (integral-field spectroscopy, which records a spectrum at many points across a galaxy). |
| Galaxy Zoo 1 | Volunteer classifications of spiral-arm winding direction. |
| Galaxy group catalogue | Kourkchi & Tully 2017. |
| Cold gas surveys checked | HI-MaNGA, ALFALFA, xCOLD GASS, ALMaQUEST, MASCOT, Apertif. |

## 1. The original models against 153 galaxies

### The math and the test machinery (do these work before using them?)

**What the theory predicted.**
The framework's Proposition H-01 makes four claims about the constant-pitch excess E(r):

- It has one maximum, at r = a, of height Γ/2.
- Above any threshold below the peak, it exceeds that threshold on exactly one interval (r₋, r₊).
- r₋·r₊ = a².
- E ≈ Γa/r far out.

**What we tested it with.**

- Unit tests (small automatic checks of the code) on 50 random (a, Γ) pairs.
- The helix formulas: curvature κ = r/(r²+a²) and torsion τ = a/(r²+a²), with τ flipping sign with handedness.
- 18 mock galaxy samples (simulated data), 3 from each model, built from real radii, baryons (visible matter) and noise.

**What we found.**

- All four claims hold.
- In 18 of 18 mocks the pipeline picked the model the mock came from.
- Constants were recovered closely: H-01W v₀ 120.0 → 120.0 km/s (+0.01%); Tully–Fisher a₀ +0.14%; MOND a₀ +0.05%.
- The framework's caveat about using ordinary (Euclidean, flat-space) helix formulas on a spacetime curve was closed. Redone in proper relativistic (Minkowski/Lorentzian) form, curvature and torsion differ by a factor γ²(1+β²) ≈ 1 + 2β², a 1.1×10⁻⁶ correction at 220 km/s. Nothing that follows depends on the approximation.

**What it means.**
The mathematical pilot (the framework's first decision criterion) is met, and the tools find known answers.

### Does the always-on inner boost exist? (H-01W)

**What the theory predicted.**
Where visible matter dominates, stars should move about v₀/2 faster than visible matter alone explains.

**What we tested it with.**
91 points in 15 SPARC galaxies where baryonic acceleration exceeds 10 × 1.2×10⁻¹⁰ m/s².

**What we found.**

- Observed speeds sit on the visible-matter speed to within 2 ± 5 km/s.
- The Tully–Fisher version of H-01W predicts a 66 km/s boost there, which is 14σ off.
- The universal-v₀ version is 4.7σ short.
- Exploratory follow-up: giving each of 11 galaxies its own v₀, fitted to its outer points, needs a median v₀ = 112 km/s. That then over-predicts the inner curve by a median 78 km/s in all 11 of 11 galaxies.

**What it means.**
Not supported. The boost that never switches off is rejected; this is H-01W's decisive failure.

### Do universal constants predict unseen galaxies? (H-01W)

**What the theory predicted.**
One universal constant (v₀, or a₀ via Tully–Fisher) predicts held-out galaxies about as well as MOND.

**What we tested it with.**
Held-out cross-validation on 153 galaxies, with mass-to-light ratios (how much mass each unit of starlight represents) fixed at 0.5 for the disk and 0.7 for the bulge and, as a check, allowed to vary.

**What we found.**

| Model | Held-out χ²/point (lower is better) |
|---|---|
| Baryons only | 616 |
| H-01W, universal v₀ (57.7 km/s) | 328 |
| H-01W + Tully–Fisher | 138 |
| MOND (a₀ = 1.21×10⁻¹⁰ m/s²) | 60 |

- H-01W fits pushed a₀ down to 1.73×10⁻¹¹ m/s², about 7× below the value that makes outer speeds right, to shrink the inner boost.
- Persistent misses: 97% and 92% of galaxies for the two H-01W versions.
- A notable fingerprint: fitted to mock universes that obey MOND, H-01W returns v₀ = 59.8 km/s; fitted to real galaxies it returns 57.7 km/s. To H-01W, real galaxies look like a MOND universe.

**What it means.**
Not supported. Both H-01W versions are failed candidates by the framework's own rules.

### Is the Tully–Fisher scaling right?

**What the theory predicted.**
Visible mass ∝ (rotation speed)⁴, as v₀ = (G·M_b·a₀)^¼ requires.

**What we tested it with.**
SPARC galaxies: the slope of visible mass against flat rotation speed, and each galaxy's predicted flat speed using the standard a₀ = 1.2×10⁻¹⁰ m/s².

**What we found.**

- Measured slope 3.60 ± 0.10 (123 galaxies), so not 4 by the strict rule.
- Using the standard a₀ = 1.2×10⁻¹⁰ m/s², the scaling predicts each galaxy's flat speed to 0.068 dex (about 17%; dex is a step on a base-10 logarithmic scale).
- A single universal v₀ cannot reproduce the observed spread of flat speeds (0.40 dex).

**What it means.**
Partly supported. The scaling the theory needs is essentially right; the H-01W force built on it is what fails.

### Does the constant-pitch peak appear? (H-01)

**What the theory predicted.**
The excess E(r) = v_obs² − v_b² rises to a single peak at r = a and then declines (outer log-slope, the rate of change on logarithmic axes, tends to −1).

**What we tested it with.**
Per-galaxy fits, with two free constants, a and Γ, per galaxy.

**What we found.**

- It fits well (median χ²ν, the misfit per degree of freedom, 1.62 vs a dark-matter halo's 1.56). That proves nothing: with two free constants per galaxy it is mathematically the same as a dark-matter halo of finite mass.
- Its own signature is absent. Measured outer slopes have median +0.30 (125 galaxies), and 82% are still rising at the last point.
- No galaxy shows a closed single peak.
- The fitted peak lies beyond the last data point in 55% of galaxies.

**What it means.**
Not supported. A good fit, but the shape that would distinguish it is missing in all 153 galaxies.

**Chapter verdict:** The original rotation laws fail as written. What survives is the Tully–Fisher scaling and a clear requirement: the extra pull must switch off where visible matter is dense.

## 2. Our own galaxy, the Milky Way

### Which model fits the Milky Way's rotation curve?

**What the theory predicted.**
Clinton's article points to a change near ~15 kpc (kiloparsecs, the standard unit of distance within galaxies), which he calls "loss of coherence". H-01W, with its constant carried over from SPARC, should predict the curve without refitting.

**What we tested it with.**

- Two independent Gaia DR3 rotation curves: Ou et al. 2024 (6–27 kpc, Gaia + APOGEE red giants; error bars include an added 3% systematic, an allowance for errors that shift all points together) and Jiao et al. 2023 (9.5–26.5 kpc).
- Visible matter: model B2 of de Salas et al. 2019 (stellar disk 3.65×10¹⁰ M☉, bulge 1.55×10¹⁰ M☉, gas and dust; total 6.16×10¹⁰ M☉, where M☉ means masses of the Sun).
- An alternative thin+thick disk model as a check.

**What we found.**

- Both curves fall in the outer parts: −3.1 km/s per kpc from 19–27 kpc (Ou), −3.6 (Jiao).
- Constant pitch (H-01) gives the best fit of all models: reduced χ² (misfit per degree of freedom) 0.27 on Ou with B2, and it beats a dark-matter halo by 10–11 in BIC (a score that rewards fit and penalises extra free constants). Its peak sits at a = 15.7 kpc (range 14.1–17.1 kpc), close to Clinton's ~15 kpc.
- Caution: with its two free constants it is mathematically a finite-mass halo of 2.3×10¹¹ M☉. That matches published Gaia mass estimates (Jiao et al.: 2.06×10¹¹ M☉), so it reads equally well as a light dark-matter halo.
- H-01W fails. With its SPARC constant, χ²ν ≈ 56. Refitted, it needs v₀ ≈ 134 km/s and still misses (χ²ν 3.2), because it cannot be flat at 6–15 kpc and fall at 20–27 kpc.
- MOND with the SPARC a₀ also struggles with the decline (χ²ν 5.7). This is a known open problem for MOND, separate from HFT.

**What it means.**
The Milky Way is the one place constant pitch stands out, but that fit cannot be told apart from a dark-matter halo, and the same peak shape is absent in every SPARC galaxy. H-01W: Not supported.

### Is the Milky Way's outer drop real?

**What the theory predicted.**
Nothing fixed in advance; this was exploratory. The aim was to check whether the decline is a data artefact.

**What we tested it with.**

- The "extra drop": how much faster the observed curve falls beyond a galaxy's escape-point radius r* = 2·√(G·M_b/a₀) than its own visible matter says it should. MOND's formula was used as a neutral baseline.
- For the Milky Way, r* = 16.9 kpc.
- The measurement was repeated using only radii ≤ 22 kpc, where Gaia systematics are small.

**What we found.**

- Milky Way extra drop −0.31 (Ou, B2).
- With only R ≤ 22 kpc: −0.35 ± 0.13 (Ou) and −0.25 ± 0.15 (Jiao).
- That places the Milky Way in the steepest 1–9% of SPARC galaxies, about 2.5σ below the typical Milky-Way-like spiral.
- A coherent 3% systematic tilt could explain up to about a third of it, probably not all.

**What it means.**
The drop is real in clean data from two independent analyses.

### Is the drop a universal "edge" at the escape point?

**What the theory predicted.**
If the field fades where the visible matter's escape speed falls to the field speed, every galaxy should drop beyond its own r*. For the Milky Way r* = 16.9 kpc, right where the Gaia curve starts falling, with no fitting.

**What we tested it with.**

- 144 of 153 SPARC galaxies have data beyond their own r* (median 2.4× further out).
- A dropoff placed at r* (and at 5× the mass-scale radius) was fitted on SPARC.

**What we found.**

- Most SPARC galaxies stay flat beyond r*.
- SPARC χ²/point: dropoff at r* 249; dropoff at 5·√(G·M_b/a₀) 119; no dropoff 87.

**What it means.**
Not supported as a universal rule. It is the right radius for the Milky Way, but SPARC rejects it everywhere else.

### Does galaxy type explain it?

**What the theory predicted.**
Nothing fixed in advance; this was exploratory.

**What we tested it with.**
138 SPARC galaxies with ≥3 points beyond r*, grouped by Hubble type (the standard classification of galaxy shapes): S0–Sab, Sb–Sbc, Sc–Scd, Sd–Sm, Irregular/BCD. The Milky Way is a barred Sbc.

**What we found.**

| Hubble type | Median extra drop |
|---|---|
| S0–Sab | +0.02 |
| Sb–Sbc | −0.02 |
| Sc–Scd | −0.07 |
| Sd–Sm | −0.09 |
| Irregular/BCD | +0.02 |

- Extra drops are more common in small late-type disks (loosely wound, less centrally concentrated spirals); faster-rotating galaxies drop less.
- None of the Milky Way's 11 closest counterparts (Sb–Sc, 180–260 km/s) comes near −0.31; they range from −0.14 to +0.18.

**What it means.**
Not supported. Galaxy type does not explain the Milky Way's drop; if anything it points the other way.

### Does the environment explain it?

**What the theory predicted.**
From the "storm vs calm lake" idea, with rules fixed in advance: disturbed or grouped galaxies should show a more negative extra drop than isolated ones.

**What we tested it with.**

- SPARC matched to MaNGA environment catalogues found only 4 galaxies, too few to use.
- Substitute: the Kourkchi & Tully 2017 galaxy-group catalogue, giving 113 SPARC galaxies with both an extra drop and a group.
- Indicators were group richness (number of members), group mass, and the pull of the strongest neighbour.

**What we found.**

- Grouped minus isolated: +0.002 ± 0.041.
- Strong minus weak tidal neighbours (neighbours whose gravity distorts the galaxy): −0.034 ± 0.043.
- All differences are consistent with zero, with 95% within about ±0.1.
- The Milky Way's −0.31 is several times larger than anything environment allows.

**What it means.**
Not supported. Environment does not explain extra drops.

**Chapter verdict:** The Milky Way's outer decline is real and unusually steep, but it is not a universal edge, not a galaxy-type effect and not an environment effect. A Milky-Way-specific cause (for example the Large Magellanic Cloud, our largest satellite galaxy) remains the leading explanation, tested further in Chapter 6.
