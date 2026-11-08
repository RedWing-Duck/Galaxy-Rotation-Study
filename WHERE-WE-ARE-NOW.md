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
