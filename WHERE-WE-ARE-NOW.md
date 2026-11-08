# Where We Are Right Now: Testing Helix Field Theory Against the Sky

*Status as of 8 November 2026. Prepared for John Holder. Theory by Clinton Desveaux.*

## The short version

- The original helix rotation laws fail on galaxy centres: the always-on inner boost the worldline version requires is absent, and the constant-pitch peak shape is missing in galaxies.
- The Tully–Fisher scaling those laws rely on is essentially right.
- A rebuilt version (a field sourced by every mass, with a strong-gravity switch-off) passes every rotation test from the Solar System to dwarf galaxies, but behaves like MOND.
- HFT's distinguishing feature, handedness, has not been detected: the cosmic version is below 0.07, and the local version lies between about −0.4 and +0.2. Not detected is not the same as disproved.
- There is no corkscrew in the Large Magellanic Cloud's wake, and no sign that the field remembers a galaxy's history.
- The Milky Way's steep outer drop is real and still unexplained.
- Next progress needs specific inputs from the theory: a rule for which way the field points, a field equation, a law for how wakes form and fade, and a value for the flattening factor f.

## Background: the puzzle this theory is trying to solve

A galaxy is a vast, slowly spinning collection of stars, gas and dust. A **rotation curve** is a graph of how fast the stars and gas orbit at each distance from the galaxy's centre. Astronomers measure these speeds from the light the stars and gas give off.

If the only thing pulling on a galaxy were the matter we can see (its stars and gas), orbital speeds should fall off far from the centre. Our Solar System works this way: planets farther from the Sun orbit more slowly than those close in, because almost all the mass sits in the middle.

That is not what is observed. In most disk galaxies, speeds stay roughly flat far out, well beyond where most of the visible matter ends. Something is pulling harder than the visible matter can account for. This is known as the "missing mass" problem.

There are two standard answers:

- **Dark matter:** unseen mass, arranged in a halo around each galaxy, supplies the extra pull. This is the mainstream view.
- **MOND (Modified Newtonian Dynamics):** proposed by Mordehai Milgrom in 1983, it keeps only the visible matter but changes the rule for gravity when the pull becomes very weak. Where that change sets in is fixed by a single acceleration scale, a₀, the same for every galaxy.

HFT proposes another possibility. Gravity has an extra, twisting component, pictured as a helix, which adds pull beyond what visible matter gives. In some versions this extra pull has a "handedness": it treats matter spinning one way differently from matter spinning the other way.

Because MOND already describes galaxy rotation well with one constant, fitting rotation curves is not enough on its own to support HFT. The key question throughout this document is whether HFT predicts something MOND does not, and whether the sky shows it.

## How the testing worked

### The theory in brief

Helix Field Theory (HFT), developed by Clinton Desveaux, says gravity carries an extra, twisting ("torsion") component, pictured as a helix (a spring shape). Torsion is the mathematical measure of twist: how much a curve, like the coil of a spring or the thread of a screw, turns out of a flat plane as it goes along.

In its original galaxy model ("H-01", constant pitch) the helix has a fixed pitch a. The pitch describes how tightly the helix is wound, that is, how far apart its coils are; in this model it is a length. The extra pull makes the excess in squared rotation speed E(r) = Γ·a·r/(r²+a²). E(r) is how much the square of the observed rotation speed exceeds what visible matter alone gives, at distance r from the centre. This excess rises to a single peak at r = a, then declines.

In the "worldline" version ("H-01W") the helix is each star's path through spacetime, with time as the third axis. Spacetime means space and time treated together, as in Einstein's relativity, and a worldline is an object's track through it. A star on a circular orbit goes round and round in space while moving steadily forward in time, so its worldline is a helix: a circle stretched out along the time direction. That fixes the pitch and adds an extra inward acceleration v₀·v/r, where v₀ is the field's flow speed. Its rotation law is v² = v_b² + v₀·v, where v_b is the speed from visible matter alone. Visible matter means stars and gas; physicists call ordinary matter "baryonic", so "baryons" and the subscript b (as in v_b and M_b) both refer to it. Two consequences are built in:

- A boost of about v₀/2 that never switches off, even in galaxy centres.
- "Handedness": matter rotating with the field is pulled more, matter rotating against it less. Picture a current flowing round a circular pool: it helps swimmers going one way and slows those going the other. So in a galaxy with two disks spinning opposite ways (counter-rotating disks: rare galaxies in which two sets of stars, or stars and gas, orbit the same centre in opposite directions), the co-rotating disk should outrun the counter-rotating one by exactly v₀.

A natural scaling is v₀ = (G·M_b·a₀)^¼. This follows the Tully–Fisher relation (an observed rule linking a galaxy's visible mass to how fast it rotates: total visible mass is proportional to rotation speed to the 4th power), with a₀ an acceleration scale (a fixed value of acceleration built into the formula). The standard value from MOND fits is 1.2×10⁻¹⁰ m/s².

### The method

The same method applies to everything that follows.

- **Written down first.** Predictions and pass/fail rules were written down and committed before any data were compared (pre-registration). If a rule had to change, the change and the reason were recorded.
- **Tested on unseen galaxies.** Universal constants were fitted on part of the galaxies and then used to predict galaxies the model had never seen (held-out cross-validation by galaxy, using five folds, meaning five separate splits of the sample).
- **Same benchmarks every time.** Every model was compared with visible matter alone, a standard dark-matter halo (NFW, the usual mathematical shape assumed for a dark-matter halo), and MOND (in the form of the radial acceleration relation: an observed one-to-one link, at every point in a galaxy, between the pull expected from visible matter and the pull actually measured, described with one universal a₀). MOND matters because it is the simplest existing formula that already describes galaxy rotation without dark matter. A new theory has to do at least as well and predict something MOND does not.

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

### Reading the numbers

A few kinds of number appear again and again. Here is how to read them.

- **"±".** A value such as 2 ± 5 km/s means the best estimate is 2 km/s and its uncertainty (one standard deviation) is 5 km/s.
- **σ ("sigma", standard deviations).** How surprising a result would be if nothing were really there, counted in units of its own uncertainty. A 2σ result arises by chance about 1 time in 20; a 3σ result about 1 time in 370. This work required 3σ for most detections. Example: the worldline version's predicted inner boost is 14σ away from what is observed, far too large to be bad luck.
- **χ²/point and χ²ν ("chi-squared").** How far a model misses the data, measured in error bars and averaged over the data points (χ²ν is the same idea, adjusted for the number of free constants). About 1 means the model fits within the error bars. A value like 60 means it misses by far more than the errors. That is typical of all models on this data, including MOND, because some galaxies have very small error bars, so the useful comparison is between models on the same data. Example: on unseen SPARC galaxies MOND scores 60 and the original worldline version (with Tully–Fisher) 138.
- **dex.** A step on a base-10 logarithmic scale, used to express ratios. 0.1 dex ≈ 26%; 0.074 dex ≈ 16%. Example: counter-rotating gas rotates a median −0.074 dex slower than normal gas, about 16% slower.
- **Held-out (cross-validation).** Like testing a student on questions they have not seen. The model's constants are set using some galaxies, then it is scored on galaxies it never saw. Five folds means this is done five times with different splits, so every galaxy is tested once as an unseen one.
- **Pre-registered.** The predictions and pass/fail rules were written down before looking at the data, so the result cannot be bent afterwards to fit what was found.
- **kpc (kiloparsec).** The usual unit of distance inside galaxies. 1 kpc is about 3,260 light years. The Sun is about 8 kpc from the Milky Way's centre and orbits at about 230 km/s.
- **The 95% range.** The band of values the data allow with 95% confidence. Example: the direct measurement of handedness gives a 95% range of −0.38 to +0.17. Zero lies inside it, so "no handedness" is allowed.
- **Outcome words.** Supported: the test's rule was passed. Not supported: it was failed. Not detected: a signal was looked for and not found, which limits its size but does not disprove it. Inconclusive: the data could not decide. Blocked: the test could not be done with available data or inputs.

### Data used across the whole project

| Data | What it is |
|---|---|
| SPARC | 175 nearby disk galaxies with rotation curves and Spitzer 3.6 μm photometry (Lelli, McGaugh & Schombert 2016); 153 used after quality cuts, 3,168 radial points. |
| Gaia DR3 Milky Way rotation curves | Ou et al. 2024 (6–27 kpc) and Jiao et al. 2023 (9.5–26.5 kpc); individual Gaia stars (RR Lyrae, classical Cepheids, giants). |
| APOGEE DR17 (+ astroNN distances) | Spectra of Milky Way giant stars. |
| Conroy et al. 2021 K giants | Distant halo stars (60–100 kpc). |
| Dwarf spheroidal galaxies | McConnachie 2012 catalogue (34 non-rotating dwarfs). |
| MaNGA (SDSS DR17) | About 10,000 nearby galaxies with velocity maps across each galaxy (a velocity map shows, point by point across a galaxy's image, how fast the material there is moving toward or away from us; it is made with integral-field spectroscopy, which records a spectrum, the light split into its colours, at many points across a galaxy at once). |
| Galaxy Zoo 1 | Volunteer classifications of spiral-arm winding direction: members of the public voted on whether each galaxy's spiral arms wind clockwise or anticlockwise on the sky. Combined with a velocity map, the winding direction helps pin down which way a galaxy spins in three dimensions. |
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
In plain terms: the formulas behave as the theory says, and the testing tools correctly identify which model produced a simulated data set, so later results reflect the data rather than the tools.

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
In plain terms: in the bright centres of galaxies, stars move just as fast as visible matter alone explains, leaving no room for the extra speed this version insists on.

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
In plain terms: with one set of constants, this version predicts unseen galaxies much worse than MOND, and it does best when its constants are pushed toward imitating MOND.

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
In plain terms: the link between a galaxy's visible mass and its rotation speed, which the theory relies on, holds well; the specific force law built on it is what does not work.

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
In plain terms: the model can be bent to fit each galaxy, but the rise-then-fall it predicts never shows up; galaxies' extra speed keeps rising or stays flat out to the last measured point.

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
In plain terms: the original constant-pitch helix fits our own galaxy best, with its peak near where Clinton expected, but the same fit can equally be read as a modest dark-matter halo, so it does not single out HFT.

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
In plain terms: the Milky Way's rotation genuinely slows in its outer parts, more steeply than almost any comparable galaxy, and this is not a quirk of one data set.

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
In plain terms: a cut-off at that radius matches the Milky Way's drop but makes the fit worse for other galaxies, which keep rotating steadily beyond it.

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
In plain terms: galaxies in crowded groups rotate the same way as galaxies on their own, so surroundings cannot explain the Milky Way's drop.

Not supported. Environment does not explain extra drops.

**Chapter verdict:** The Milky Way's outer decline is real and unusually steep, but it is not a universal edge, not a galaxy-type effect and not an environment effect. A Milky-Way-specific cause (for example the Large Magellanic Cloud, our largest satellite galaxy) remains the leading explanation, tested further in Chapter 6.

## 3. Looking for the missing piece

After the original laws failed, several fixes and comparisons were tried to find what the theory needs. All are exploratory unless stated.

### Three home-made fixes to the H-01W force

**What the theory predicted.**
Nothing fixed in advance; this was exploratory (designed after seeing the results). Constants were still fitted on SPARC with held-out galaxies, and the Milky Way was then predicted with no refitting.

**What we tested it with.**

1. "Local source": the field grows with the visible mass enclosed so far, v₀(r) = (G·M_enc(r)·a₀)^¼.
2. "Coherence switch-off": the effect fades where visible gravity is strong, multiplied by 1/(1 + g_b/g†), where g_b is the pull of visible matter and g† is a fitted switch-off scale. A switch-off is needed because in dense galaxy centres, and in the Solar System, gravity is strong and visible matter alone already matches the observations, so any extra pull must fade away there.
3. Switch-off plus an outer "coherence radius" cutoff.

**What we found.**

| Model | SPARC held-out χ²/point | Inner-boost error | Milky Way χ²ν (Ou / Jiao) |
|---|---|---|---|
| H-01W + Tully–Fisher | 138 | −65 km/s | 9.3 / 19.3 |
| MOND | 60 | 0 | 5.7 / 10.8 |
| Local source | 91 | −40 | 4.5 / 8.4 |
| Switch-off | 105 | −6 | 7.3 / 14.5 |

- Local source was the best Milky Way predictor of all at that point, better than MOND, but it still over-boosts centres by 40 km/s.
- Switch-off fixes the inner boost, with g† = 1.87×10⁻¹⁰ m/s².
- The coherence radius collapsed back to the switch-off version, because SPARC pushed the radius to infinity.

**What it means.**
In plain terms: turning the extra pull off near dense centres is clearly needed, but a force that depends on each star's speed puts the extra pull in the wrong places. Fixing that means giving up the left/right feature that would set HFT apart.

The switch-off is needed and works for galaxy centres. The deeper problem: a force proportional to the star's speed is strongest where stars move fastest (inner regions), so fits drag a₀ down 3–7× and leave outskirts under-boosted. The data want an extra pull that weakens as visible gravity strengthens, which is the radial acceleration relation (MOND's curve). A purely speed-proportional force can't do that, and dropping it costs the built-in handedness. That is a trade-off the theory must address.

### Comparison with MOG, the closest existing relative

**What the theory predicted.**
Nothing fixed in advance; this was exploratory. MOG was added after the rules were fixed, as a benchmark, not a verdict.

**What we tested it with.**

- Clinton said HFT needs a nonsymmetric basic tensor (a mathematical object describing the geometry of spacetime, here allowed to be lopsided; this was Einstein's last unified-field approach). John Moffat's MOG (scalar–tensor–vector gravity, a modified-gravity theory) descends from that line and has published galaxy fits, so it was run as a benchmark.
- MOG's pull: a(r) = G·M/r² × [1 + α − α·e^(−μr)(1 + μr)]. It is Newtonian close in and stronger far out.
- MOG was run with its published constants and refitted on SPARC.

**What we found.**

| MOG version | SPARC held-out χ²/point | Inner boost | Milky Way χ²ν (Ou / Jiao) |
|---|---|---|---|
| Published constants (α = 8.89, μ = 0.042/kpc) | 249 | +1 ± 6 km/s | 12.8 / 26.1 |
| Refitted on SPARC (α = 2.41, μ = 0.155/kpc) | 201 | +0 ± 6 km/s | 1.9 / 4.2 |

- The refitted version gives a Milky Way outer slope of −2.8 km/s per kpc vs the measured −3.1. This was the best SPARC-calibrated Milky Way prediction in the whole project at that point.
- MOG has no handedness, so it predicts no gap between counter-rotating disks. The observed gaps (NGC 4550: 33 ± 23 km/s; NGC 3593: −22 ± 23) are both within about 1.5σ of zero.

**What it means.**
In plain terms: the closest existing theory gets right what HFT's first version got wrong, and the other way round; a working HFT would need the strengths of both.

MOG and H-01W fail in opposite places. H-01W gets the Tully–Fisher scaling but over-boosts centres; MOG gets centres and the Milky Way decline right but cannot scale across galaxy sizes (one switch radius ≈ 6.4 kpc can't suit dwarfs and giants). An HFT version would need both: a strong-gravity switch-off and a strength that scales with each galaxy's mass, plus handedness to differ from MOG.

### What does the field come from: rotation, time, or both?

**What the theory predicted.**
Three readings were fixed before the comparison:

- (A) Rotation only: systems with no net spin should show no extra mass.
- (B) Time only: every mass sources the field through its motion through time, with no handedness, and strength following MOND's relation.
- (A+B) Both, which is Clinton's reading. With no net rotation the handed part averages out, so here it predicts the same as B.

**What we tested it with.**
34 dwarf spheroidal galaxies (small satellites of the Milky Way and Andromeda held up by random star motions, not rotation) from the McConnachie 2012 catalogue, with a stellar mass-to-light ratio of 1 in the V band (visible light).

**What we found.**

- (A): observed mass is 77× the prediction (median), ranging from 4× to 6,600×. Rejected.
- (B): median observed/predicted is 3.1×, with half within a factor of 3. Brighter dwarfs fit well (Fornax 1.1×, Leo I 1.3×). The faintest are under-predicted 10–100×; this is a known problem for MOND-like laws too, and tides and binary stars may inflate their speeds.
- (A+B): same as B here.

**What it means.**
In plain terms: small galaxies that do not spin still show extra pull, so the field must come from mass itself, not only from rotation.

The field cannot come from rotation alone; a part sourced by every mass is required. That supports Clinton's "both at once" reading, and it means HFT's distinctive, testable signature is its handed (rotation) part.

### What Clinton's added theory pieces would need

**What the theory predicted.**
Nothing fixed in advance; this was a review.

**What we tested it with.**
No data; a review of the theory pieces Clinton added.

**What we found.**

- **Teleparallel gravity** (gravity carried by torsion with zero curvature, which Clinton named as HFT's setting). Its standard form is equivalent to General Relativity, so on its own it gives ordinary rotation curves that still need dark matter; HFT needs a modification with its own rotation law. Its torsion (of spacetime) is also different from the helix torsion of each star's path, and a derivation must connect them.
- **Nonsymmetric tensor.** Its antisymmetric part has the six-component structure of an electromagnetic field, so it could supply the velocity-dependent "magnetic-style" force H-01W needs. Still needed: how ordinary matter couples to it, and the strong-gravity switch-off. Early nonsymmetric theories were shown unstable (Damour, Deser & McCarthy 1993), so an HFT version must avoid that.
- **Clinton's Lagrangian terms** (the terms in the master equation from which the theory's laws follow):
  - The parity-odd (mirror-asymmetric) φRR̃ term is suppressed by 1/M_Pl (one over the Planck mass, a tiny factor) unless its coupling is enormous.
  - Torsion-squared terms couple to intrinsic spin, which stars and gas don't carry in aggregate.
  - The "Bott periodicity" statement as written was incorrect; the correct form is KO(X) ≅ KO(S⁸∧X).

**What it means.**
In plain terms: the mathematical ingredients Clinton named do not yet add up to a specific force law that can be tested against data.

None of these change any test result; each names a piece the field equations must still supply.

**Chapter verdict:** The data point to a definite target: an extra pull sourced by every mass, scaling with each galaxy's visible mass (Tully–Fisher), switching off in strong gravity, with any handedness as a separate, smaller part.

## 4. Building a version that works

### The proposed scalar–torsion "bridge", as written

**What the theory predicted.**
A proposal shared on 5 November 2026 said that coupling HFT's scalar field φ (a field with a single value at each point) to torsion through a "witness" term λ·W(x)·φ·T_μT^μ, with W(x) switching the effect off in dense regions, "satisfies the physical bridge requirement". That requirement is a field equation that produces the force, sets a₀, and switches off in strong gravity.

**What we tested it with.**

- A review of each claim.
- Its weak-field consequences, derived and fitted on SPARC under rules fixed in advance: switch-off W = 1/(1 + (g_N/g_c)²), with a handed part added separately with strength ε_h (the strength of handedness, explained in the next test).

**What we found.**

Review:

- The switch-off idea is right, but W(x) was described, not defined.
- No field equations or force law were given.
- The torsion-squared term is mirror-symmetric, so it cannot produce handedness.
- A constant "Θ₈" topological term (a term depending only on the global shape of spacetime) has no effect on the field equations.
- The claimed "de-braiding beyond 15 kpc from the LMC" (Large Magellanic Cloud) is unsupported.

Fit:

- The witness coupling is inert. The best fit sets it so weak it boosts outer speeds by only 0.1% (SPARC held-out χ²/point 776, worse than visible matter alone). This is because a field sourced by gravitational field energy falls off too fast to give flat curves, and runs away if made stronger.
- Dwarfs: 77× under-predicted, the same as no field.
- With the handed part fitted on all SPARC (ε_h = 0.61, not held-out): χ²/point 122, twice MOND's.

**What it means.**
In plain terms: the proposal as written does not produce a measurable effect, but working through it showed what kind of equation would.

Not supported as written. What it taught: the every-mass part of the field needs a nonlinear kinetic term (the part of the equations describing how the field changes in space; here a function of (∂φ)²/a₀² instead of the ordinary one). That makes its pull fall off as 1/r with strength √(G·M_b·a₀), and makes a₀ a constant of the field instead of being inserted by hand.

### The switched bridge: nonlinear scalar + switch-off + handed term

**What the theory predicted.**
Rules were fixed before fitting. The acceleration of a star is g = g_N + (1 + h·ε_h)·W·√(g_N·a₀), with W = 1/(1 + (g_N/g_c)²), where:

- g_N is the Newtonian pull of visible matter;
- h = +1 for matter rotating with the field and −1 against it;
- ε_h is the strength of handedness. Read the formula this way: the extra pull is multiplied by (1 + ε_h) for matter going with the field and by (1 − ε_h) for matter going against it. ε_h = 0 means no left/right difference at all. In the swimming-pool picture, ε_h is how strong the current is.

Rotating disks feel strength a₀·(1 + ε_h)²; non-rotating dwarfs feel a₀ alone, because the handed part averages out. So comparing disks with dwarfs measures ε_h, and counter-rotating disks check it.

**What we tested it with.**

- SPARC held-out galaxies, the inner-boost test and persistent misses.
- The 34 dwarfs.
- The Milky Way, predicted without refitting.
- The Solar System.
- The two counter-rotating galaxies NGC 4550 and NGC 3593 (speeds from Coccato et al. 2013, per-disk uncertainty ±15 km/s assumed, not corrected for the lag of hot stellar disks).

**What we found.**

- SPARC held-out χ²/point 60.1 vs MOND 59.6; persistent misses 68% vs MOND 71%. Fitted constants: disk strength 8.35×10⁻¹¹ m/s², switch-off threshold g_c = 2.30×10⁻¹⁰ m/s², stable across the five folds.
- Inner boost +1 ± 6 km/s (passes).
- Dwarfs: all 34 at a median 1.38× the prediction (passes).
- Solar System: extra acceleration at Saturn 9.15×10⁻¹⁹ m/s², far below detectability (passes).
- Milky Way: better than MOND (χ²ν 3.4 vs 5.7 on Ou), but the decline is still too shallow (−1.2 vs −3.1 km/s per kpc).
- Handedness: brighter dwarfs want a₀ = 2.54×10⁻¹⁰ m/s², disks 8.35×10⁻¹¹, giving ε_h = −0.43 (−0.48 to −0.31).
- Counter-rotating disks: NGC 3593 agrees (predicted gap −12, observed −22 ± 23 km/s); NGC 4550 does not (predicted −26, observed +33 ± 23, 2.6σ off), failing the 2σ rule.
- Sensitivity check (done after the verdict): the dwarf mass-to-light ratio assumed (1 in V band) is low for old stars (1.5–3 typical).

| Dwarf mass-to-light ratio | ε_h | NGC 4550 gap off by |
|---|---|---|
| 1.0 (as assumed) | −0.43 | 2.6σ |
| 1.5 | −0.29 | 2.0σ |
| 2.0 | −0.16 | 1.7σ |
| 3.0 | +0.06 | 1.3σ |

**What it means.**
In plain terms: this rebuilt version works as well as MOND everywhere it was tested, but so far it is essentially MOND with a particular switch; the one part that would make it distinctly HFT, the left/right effect, was not seen.

Supported on every test except one handedness rule, and that failure disappears with realistic dwarf mass-to-light ratios. This is the first HFT-derived model to pass every galaxy, dwarf and Solar System test, but its success comes from the parts it shares with MOND. Without the handed term it is a MOND-type theory with a particular switch-off. Handedness is not detected; the data limit it to roughly |ε_h| ≲ 0.4. Whether HFT is a distinct theory rests on ε_h.

### Pitch as a property of the field

**What the theory predicted.**
Nothing fixed in advance; this was exploratory. Clinton clarified that the helix pitch is a property of the field (it may vary from place to place) rather than set by each star's orbit. The force then returns to the original form with pitch supplied by the field: v² = v_b² + Γ·η/(1 + η²), where η is the tangent of the local pitch angle. This version has no handedness, because the force no longer depends on the star's velocity.

**What we tested it with.**

- Inverting 2,640 reliable SPARC points to find the pitch the field must have.
- Three pitch laws run through the full held-out pipeline.

**What we found.**

- Required pitch angles are small (median 3.5°, middle half 1.4–8.3°) and follow the square root of the enclosed visible mass (scatter 0.24 dex; local gravity adds nothing).

| Pitch law | SPARC held-out χ²/point | Milky Way χ²ν (Ou / Jiao) | Outcome |
|---|---|---|---|
| Constant pitch angle | 496 | 95.9 / 235.0 | Fails |
| Pitch set by local gravity | 335 | 39.8 / 90.3 | Fails |
| Pitch set by enclosed mass, with switch-off | 64 | 3.1 / 4.9 | Passes |

- The enclosed-mass law passes the inner boost (+1 ± 6), matches MOND's persistent-miss rate (71%), and predicts the Milky Way better than MOND.
- Its exponent came out 0.51 without being imposed.
- Its constants combine into an acceleration scale of 1.05×10⁻¹⁰ m/s², close to the standard 1.2×10⁻¹⁰, with switch-off g_c = 2.23×10⁻¹⁰ m/s².

**What it means.**
In plain terms: if the helix pitch is set by how much mass lies inside each orbit, the theory reproduces galaxy rotation well, but in a way rotation data cannot tell apart from MOND.

Supported as a description: a field pitch growing as √(enclosed mass) independently recovers the Tully–Fisher scaling and MOND's acceleration scale. But without handedness, rotation curves cannot tell it from MOND.

### Is there room for eight discrete classes (Clinton's eightfold/"Bott" structure)?

**What the theory predicted.**
Nothing fixed in advance; this was a preliminary check and is reported here for the first time.

**What we tested it with.**
Replacing the smooth switch-off with a "staircase" of N steps (N = 4, 6, 8, 10, 12, 16), each fitted on SPARC and scored on held-out galaxies.

**What we found.**

- Every staircase scored somewhat better on held-out galaxies than the smooth switch (held-out χ² about 182,600–189,000 vs 192,200).
- Eight steps was not special: N = 4 scored best, and N = 8 was in the middle (184,400).
- Each staircase improved only about half the individual galaxies (45–55%).

**What it means.**
In plain terms: splitting the switch into steps helps a little, but eight steps does no better than other numbers, so the data give no preference for Clinton's eightfold structure.

Inconclusive, leaning not supported: the data leave room for some step structure but give no preference for eight classes.

**Chapter verdict:** A version built from the lessons so far (an every-mass scalar with a nonlinear kinetic term, a strong-gravity switch-off, and an optional handed term) passes every rotation test, but behaves like MOND. The theory's distinct signature is now its handedness, ε_h.

## 5. First searches for handedness and for a field with memory

### Does gas rotating against its galaxy feel a weaker pull?

**What the theory predicted.**
Rules were fixed before the full survey. Under the switched bridge, gas rotating against its galaxy's stars feels (1 − ε_h) of the extra pull; gas rotating with them feels (1 + ε_h). Gas is cold, so its rotation traces gravity directly. If ε_h > 0, counter-rotating gas should rotate slower than gas in similar normal galaxies. The rules also named the main risk in advance: counter-rotating gas is usually recently captured and may not have settled.

**What we tested it with.**

- MaNGA velocity maps for 8,904 galaxies; 5,621 gave usable star and gas (Hα, the red glow of hydrogen) measurements, and 3,781 passed all cuts.
- For each galaxy: the angle between the star and gas rotation directions, and the gas speed at 0.8–1.5 effective radii (the radius containing half the galaxy's light).
- The detector was first checked on four counter-rotators confirmed by Beom et al. 2022; all gave 167–178°.
- A Tully–Fisher baseline (scatter 0.083 dex) was fitted on 3,417 normal galaxies (angle below 30°), and 109 counter-rotators (angle above 150°) were compared with it.

**What we found.**

- Counter-rotating gas rotates a median −0.074 dex slower (about 16%), and the fitted ε_h hit its upper bound, +0.9. By the letter of the rule, that is a "detection".
- First warning sign: even ε_h = 0.9 can only produce −0.072 dex at these radii, because the switch-off suppresses the field in dense inner parts. The deficit is larger than HFT can make.
- Second warning sign: the named risk applied.
- The deciding check (designed after seeing the result): a real handed effect must grow steadily with the angle, zero when aligned, about half at 90°, largest at 180°. Measured offsets:

| Angle between star and gas rotation | Galaxies | Speed offset (dex) |
|---|---|---|
| 0–30° | 3,417 | 0.00 |
| 30–60° | 118 | −0.11 ± 0.03 |
| 60–120° | 93 | −0.28 ± 0.07 |
| 120–150° | 44 | −0.26 ± 0.07 |
| 150–180° | 109 | −0.07 ± 0.02 |

- Gas turbulence rises from 80 km/s (aligned) to 120 km/s (perpendicular).
- The largest handed effect the model allows at 60–120° is −0.02 dex.

**What it means.**
In plain terms: gas spinning the wrong way in a galaxy does move slower, but the pattern matches recently captured, still-churning gas rather than a left/right force.

Not supported. The deficit peaks for perpendicular gas (about 48% slower), not at 180°, and tracks turbulence: this is unsettled captured gas, not a handed force. Gas speeds alone cannot measure ε_h unless the gas is demonstrably settled.

### Does the field remember past mergers and neighbours?

**What the theory predicted.**
Rules were fixed in advance. If the field relaxes toward today's value only over a memory time τ, galaxies with recent mergers, close neighbours or crowded surroundings carry extra field and should rotate faster than quiet galaxies of the same mass. This could also explain cluster missing mass and the Bullet Cluster offset.

**What we tested it with.**
848 MaNGA galaxies with settled gas rotating with their stars (baseline scatter 0.052 dex), against three history indicators:

- recent merger or disturbance (Galaxy Zoo votes, 812 galaxies);
- tidal pull of the nearest neighbour (693);
- group/cluster halo mass (272).

**What we found.**

- No indicator shows faster rotation.
- All correlations are slightly negative and none is significant (e.g. merger rho −0.005, p = 0.90; rho is a rank correlation, and p is the chance of a result at least this large arising by luck).
- At 95% confidence, any extra speed from inherited wakes is below about 1–2% (about 2–5% of the gravitational pull).

**What it means.**
In plain terms: galaxies that have recently merged or have close neighbours rotate no faster than quiet ones, so there is no sign that the field carries a lasting imprint of past events.

Not supported: no detectable memory. A memory long enough to explain the Bullet Cluster (τ of at least about 150 million years) should have shown up. Caveat: violent mergers rarely have settled gas, so the strongest wakes may be under-sampled.

### Can the switched bridge explain the Bullet Cluster?

**What the theory predicted.**
Nothing fixed in advance; this was a preliminary look.

**What we tested it with.**
The Bullet Cluster (two colliding galaxy clusters). There, the mass seen through gravitational lensing (the bending of background light by mass) sits with the galaxies, not with the hot gas that holds most of the visible mass.

**What we found.**

- With an instant field, the switched bridge puts the mass with the gas, and the clusters come out short of mass by about 2.5×.
- Adding an "undertow" memory could in principle fix the position but not the amount, and the memory test above finds no supporting wake.

**What it means.**
In plain terms: in this pair of colliding clusters, the rebuilt version puts the extra pull in the wrong place and gives too little of it.

Not supported, preliminary.

**Chapter verdict:** The first handedness search was swamped by unsettled gas, and the field shows no memory of a galaxy's history; neither rescues cluster-scale missing mass.

## 6. The Large Magellanic Cloud's wake and signals in time

The Large Magellanic Cloud (LMC), the Milky Way's largest satellite galaxy, about 50 kpc away, is moving through our galaxy's outskirts now and leaves a gravitational wake (detected by Conroy et al. 2021). Its gravity gathers a trail of slightly crowded stars behind it in the halo (the thin, roughly round cloud of old stars surrounding the Milky Way's disc), like the wake behind a boat. If HFT's field is handed or carries a "corkscrew", the wake could twist with distance or differ left from right. That is a signature rotation curves cannot see.

All tests below had their predictions and rules fixed in advance. None measures time or travel time directly.

### Can the Milky Way's rotation curve be rebuilt facing toward and away from the LMC?

**What the theory predicted.**
If the LMC causes the Milky Way's outer drop, the rotation curve should differ between the side facing the LMC and the opposite side.

**What we tested it with.**

- APOGEE DR17 giant stars with Gaia motions, following Ou et al.'s method.
- Ou's own distances sit in a journal supplement that could not be downloaded here (John is trying to obtain them), so substitute distances (astroNN) were used.
- A gate: the rebuilt curve must reproduce Ou's 37 published points (90% within 2σ) before any wedge comparison (a comparison between pie-slice sectors of the disc) counts.

**What we found.**

- The gate failed: 63% of points within 2σ, and the curve stops near 19 kpc.
- Coverage is the decisive problem. Beyond 19 kpc APOGEE has only 13 stars in the LMC-facing wedge and 15 in the opposite wedge.
- Run anyway as a substitute (with John's approval):
  - the LMC-facing and opposite wedges end near 15 kpc;
  - no winding (+1.3°/kpc vs a shuffled control spread of ±27; a shuffled control is the same analysis on randomly reassigned data, showing what chance alone gives, much as shuffling a deck of cards shows how often an apparent pattern turns up by luck);
  - the extra drop reappears on the Sun's side (−0.41 ± 0.10 beyond 16.9 kpc).

**What it means.**
In plain terms: there are not yet enough well-measured distant stars on each side of the galaxy to make this comparison.

Blocked. The direction split cannot be done with accessible data; it waits on Ou's distances.

### Does the LMC's wake in the outer halo twist like a corkscrew?

**What the theory predicted.**
The wake is a density excess of halo stars. A corkscrew would show as the wake's position shifting steadily with distance (winding). A handed field would show as lopsidedness across the LMC's orbital plane (asymmetry A).

**What we tested it with.**
Two independent halo samples, each with shuffled controls:

- Gaia DR3 RR Lyrae stars (old pulsating stars used as distance markers): 23,814 after masks, 20–90 kpc, with the wake tracked at 50–90 kpc.
- Conroy et al.'s own 1,301 K giants (cool, bright evolved stars): 60–100 kpc.

**What we found.**

| Measure | RR Lyrae | K giants |
|---|---|---|
| Wake density excess δ | +0.49 ± 0.13 vs shuffled control +0.31 (not replicated at the threshold) | +1.04 ± 0.18 (Conroy's wake reproduced) |
| Winding | +0.5 ± 1.0° per 10 kpc | +1.6 ± 1.4° per 10 kpc |
| Helical flow | not measured | +7 ± 13 km/s |
| Asymmetry | −0.12 ± 0.06 | −0.15 ± 0.06 (about 2.3σ) |

**What it means.**
In plain terms: the trail of stars the LMC gathers behind it is clearly there, but it does not twist with distance as a corkscrew field would.

Not supported. The wake is real, but there is no corkscrew and no helical flow. One watch item: both samples show the wake slightly lopsided in the same direction (each about 2σ, below the 3σ rule). Even if confirmed, ordinary gravity could produce it; only a standard-gravity simulation compared with an HFT prediction could tell.

### Does the Milky Way's disc rotate differently toward the LMC?

**What the theory predicted.**
An LMC-tied handed effect would make disc rotation differ between the LMC-facing and opposite sides, growing outward, possibly winding.

**What we tested it with.**

- Gaia DR3 classical Cepheids (young pulsating stars with precise distances), mapped in all directions out to about 20 kpc.
- Gaia-only giants (coverage only about 80° of the disc beyond 13 kpc, distorted by distance errors).

**What we found.**

- Cepheids: the LMC-facing side rotates faster, +31 ± 4 km/s at 12–20 kpc, but already +26 ± 3 at 6–10 kpc, where the LMC cannot matter. Winding is within the shuffled spread.
- Giants: no winding beyond the shuffled control.

**What it means.**
In plain terms: one side of our galaxy's disc does rotate faster, but by about as much close in, where the LMC has no effect, so the difference has another cause.

Not supported. The difference is not tied to the LMC.

### Can a timed signal test the theory?

**What the theory predicted.**
One idea is that signals cross space faster by a "flattening factor" f (travel time = f·D/c; f < 1 means earlier arrival).

**What we tested it with.**

- A calculator of arrival-time shifts for f = 0.999 to 0.5, over distances from 10 kpc to 46.5 billion light years.
- The best existing timing precision, from the neutron-star merger GW170817 / GRB 170817A (Abbott et al. 2017): gamma rays arrived +1.74 ± 0.05 s after the gravitational wave, so gravity and light speeds differ by between −3×10⁻¹⁵ and +7×10⁻¹⁶ of c (the speed of light).

**What we found.**

- No test is possible without a value for f and a statement of where it applies.
- For scale, f = 0.999 would be a 10⁻³ difference, 12 orders of magnitude larger than the GW170817 bound. So any f < 1 that affects one messenger but not the other along that line of sight is already excluded.
- The bound says nothing about an f that affects all signals equally.

**What it means.**
In plain terms: existing measurements already show gravity and light travelling at the same speed to extraordinary precision; testing HFT here needs the theory to say exactly how large its timing effect is and where it applies.

Blocked: waiting on a value for f from the theory.

**Chapter verdict:** The LMC's wake is real, but no corkscrew, helical flow or LMC-tied direction effect is seen. The Milky Way's steep drop stays unexplained, and timing tests wait on a number from the theory.

## 7. Measuring handedness directly

By this point the only feature that could separate HFT from MOND is handedness, ε_h: how much more strongly matter rotating with the field is pulled than matter rotating against it. Earlier estimates (|ε_h| ≲ 0.4) depended on an assumed dwarf mass-to-light ratio. These tests measure it directly.

### Two star disks spinning opposite ways in the same galaxy

**What the theory predicted.**
Rules were fixed before any fitting, including a detection rule.

- At any radius, the switched bridge with its fitted constants (g_c = 2.30×10⁻¹⁰ m/s², disk strength 8.35×10⁻¹¹ m/s², not refitted) predicts a speed gap between the co-rotating and counter-rotating disk, set by ε_h.
- ε_h = 0 gives zero gap everywhere. ε_h = +0.4 gives 0.1–32 km/s across the measured rings (median 9.5 km/s), smallest at inner radii where the switch-off suppresses the field.
- "Co" was defined in advance as the brighter disk.
- A detection required ε_h inconsistent with zero at 3σ, the same sign in at least two-thirds of galaxies, and no galaxy more than 3σ the other way.

**What we tested it with.**

- 17 MaNGA galaxies whose two counter-rotating stellar disks are spectroscopically separable (their light can be split into two sets of stars by their spectra; Bevacqua et al. 2022).
- NGC 4550 was dropped before fitting: the only available file was a single spectrum, not a map.
- Each galaxy's map was cut into rings and wedges along its major axis (its long axis on the sky). Each wedge's spectrum was fitted with two stellar components (pPXF, a standard spectrum-fitting method, with 100 noise trials per wedge).
- Each disk's speed was corrected for its own random-motion lag (asymmetric drift), using its own dispersion (spread of star speeds) and light profile. Asymmetric drift is the effect that hot, jostling stars orbit a bit slower than the true circular speed, like a crowd that cannot all walk in the same lane; correcting for it recovers the speed gravity actually sets.

**What we found.**

- In all 17 galaxies the two disks separated in at least two rings: 88 rings in total, 0.38–2.12 effective radii; 152 of 194 usable wedges separated.
- Joint result: ε_h = −0.18 ± 0.15 (error from resampling galaxies), 95% range −0.38 to +0.17; consistent with zero at 1.2σ. Same-sign fraction 53%; 3 galaxies beyond 3σ the other way. The detection rule was not met on any count.
- Variants: anisotropy (the balance of star motions in different directions) β = −0.3: −0.21 ± 0.14; β = +0.3: −0.105 ± 0.15; no drift correction: −0.325 ± 0.19. None detected.
- The measured gaps between disks (median |43| km/s, both signs) are much larger than any handed effect the theory allows (median 9.5 km/s at ε_h = +0.4). They come mostly from the two disks being different star populations with different thickness and random motions. The error quoted includes that galaxy-to-galaxy scatter; the narrower formal ±0.03 is not trustworthy.
- If "co" is defined instead as the disk the ionised gas follows: ε_h = +0.45 ± 0.28 (14 galaxies), the opposite sign, still not detected. In 10 of those 14 the gas follows the fainter disk. The two definitions disagree and are reported separately, not averaged.
- Checks chosen after seeing the result: errors inflated to match scatter, −0.05 ± 0.11; dropping one galaxy with an unphysical fit, −0.17 ± 0.14; only rings beyond 1 effective radius, −0.11 ± 0.17.
- Measured circular speeds sit a median 1.42× above the model's prediction from stellar mass, likely from inclination errors (errors in the tilt of the galaxy to our line of sight) in these round galaxies and from the drift correction [UNVERIFIED — no independent inclinations obtained].

**What it means.**
In plain terms: in galaxies where two star disks spin opposite ways, neither disk moves faster in the way handedness would require; any left/right effect must be small or absent.

Not detected; the allowed range tightens, mostly on the positive side (about −0.4 < ε_h < +0.2). This is the first direct measurement free of any dwarf mass-to-light assumption. Two lessons for the theory:

1. It must say which disk sets the field's direction in a galaxy with two opposite disks.
2. If the field follows a galaxy's net spin, these galaxies largely cancel themselves (light split 51–72% vs 28–49%), which would shrink the predicted effect to roughly 0.02–0.44 of the tabulated values [estimate, not fitted].

### Galaxies spinning with or against one cosmic direction, at their outer edges

**What the theory predicted.**
Rules were fixed before measuring. Handedness has two possible meanings:

- "Local": the field follows each galaxy's own spin. Then ordinary galaxies are all h = +1 and the effect hides inside a₀, untestable without counter-rotating matter.
- "Cosmic": one fixed direction in the universe. Galaxies spinning with it should rotate faster at their outer radii than those spinning against it.

Outer radii are where the switched bridge allows the largest effect. With ε_h = 0.2, the split would be a median 0.05 dex (about 12%), which would stand out at about 15σ in this sample. The direction is unknown, so 2,000 directions were scanned. A detection needed a chance probability below 0.00135 after accounting for scanning the whole sky, confirmation in two independent halves, and survival with a looser spin cut.

**What we tested it with.**

- Outer gas rotation speeds for 4,262 MaNGA galaxies (gas aligned with stars), measured at a median 1.45 effective radii, where the switch-off is almost fully off (median W = 0.98).
- 3-D spin direction for 1,959 of them, from their velocity maps plus Galaxy Zoo 1 arm-winding votes (the volunteers' clockwise/anticlockwise calls on the spiral arms; 760 with a clear winding) or, for 1,199 edge-on galaxies, from the velocity map alone.
- Significance calibrated with 2,000 shuffled versions of the data.
- The meaning of Galaxy Zoo's clockwise/anticlockwise labels could not be confirmed, so both readings were run [UNVERIFIED — check source].

**What we found.**

- The best direction stands out at 3.5σ, but shuffled data typically reach 3.9σ: chance probability 0.67 (baseline). No version came close (lowest 0.21).
- The best direction jumps around the sky between versions, as noise does.
- For any cosmic direction, |ε_h| < 0.073 at 95% (variants 0.062–0.081; 0.13–0.17 using only the 760 clear-winding galaxies).
- Control (spin toward vs away from us, which should be zero): +0.02 ± 0.02.

**What it means.**
In plain terms: across thousands of galaxies, those spinning one way relative to any direction on the sky do not rotate faster than those spinning the other way; any universe-wide left/right effect must be very small.

Not detected; cosmic handedness is limited to |ε_h| < 0.07, about 5× tighter than the counter-rotating disks. Caveat: this uses stellar mass only; adding gas mass would loosen the limit to about 0.085 [estimate, not refitted]. MaNGA reaches 1–2.5 effective radii, not the 5–10 that radio (HI, neutral hydrogen) rotation curves reach.

### Can settled cold gas give an independent check?

**What the theory predicted.**
The plan: use only gas that is demonstrably settled (calm, regular, beyond the switch-off), measured in radio (HI) or molecular (CO, carbon monoxide) maps, and test whether the speed offset grows steadily with the gas–star angle as handedness predicts. About 20 settled galaxies per angle range are needed.

**What we tested it with.**
A search of every reachable cold-gas survey against the misaligned and counter-rotating MaNGA galaxies:

- HI-MaNGA, ALFALFA, xCOLD GASS: single-dish (one radio dish pointed at the whole galaxy), so no maps and no rotation direction.
- ALMaQUEST: ALMA CO maps, 46 + 5 galaxies; data page unreachable (HTTP 503).
- MASCOT: single-dish CO, 186 galaxies.
- Apertif: resolved HI cubes (maps with velocity information) over about 1,000 square degrees; 13,604 cubes queried.

**What we found.**

- Only 7 counter-rotating and 13 misaligned MaNGA galaxies have settled gas at all, and zero of them have resolved cold-gas maps in any survey.
- ALMaQUEST: 0 overlap with any misaligned set.
- Apertif covers 7 stellar counter-rotators, 7 gas counter-rotators and 37 misaligned galaxies, but 0 settled ones, and those covered are only about 2 beams (the telescope's smallest resolvable patch) across.
- Outside MaNGA, the ATLAS3D survey (Serra et al. 2014) has radio maps of about 36 settled HI discs in early-type galaxies (smooth, mostly older galaxies), roughly 3–5 of them counter-rotating [approximate, from the paper's percentages]. Whether its data are public was not confirmed.

**What it means.**
In plain terms: the right kind of gas maps for this check are not available in any survey that could be reached.

Blocked: ruled out with existing reachable data. A small direct test on the few ATLAS3D counter-rotating HI discs (which reach tens of effective radii) is possible in principle if their data can be obtained.

**Chapter verdict:** Handedness is not detected anywhere it can be measured. Cosmic handedness is essentially ruled out (|ε_h| < 0.07); local handedness is limited to roughly −0.4 to +0.2, and testing it further needs the theory to say what sets the field's direction.

## Where things stand

| Question | Answer | Where |
|---|---|---|
| Do the original helix rotation laws (constant pitch, worldline) fit galaxies? | No: the always-on boost is absent (14σ), and constant pitch's peak shape is missing everywhere | Ch. 1 |
| Is the Tully–Fisher scaling the theory needs right? | Yes, essentially (flat speeds predicted to 17%) | Ch. 1 |
| Is the Milky Way's outer drop real? | Yes, and unusually steep (steepest 1–9%), but not universal, not by type, not by environment | Ch. 2 |
| Does the field come from rotation alone? | No; a part sourced by every mass is required | Ch. 3 |
| Is there a version that passes all rotation tests? | Yes: the switched bridge (and the field-pitch version), but both behave like MOND | Ch. 4 |
| Eight discrete classes? | No preference for eight found (preliminary) | Ch. 4 |
| Does the field remember a galaxy's history? | No detectable memory (≤ 1–2% in speed) | Ch. 5 |
| Does the LMC's wake twist like a corkscrew? | No; one ~2σ lopsidedness to watch | Ch. 6 |
| Is there handedness? | Not detected anywhere: local −0.4 to +0.2; cosmic below 0.07 | Ch. 5, 7 |

- **What is established:** a MOND-like extra pull, sourced by every mass, scaling with visible mass and switching off in strong gravity, fits galaxies, dwarfs, the Milky Way and the Solar System.
- **What is not established:** anything that makes HFT different from MOND. Handedness, corkscrew wakes, memory, discrete classes and timing effects have all come back not detected or blocked.
- **"Not detected" is not "disproved":** the local handedness range is still open, and several tests are blocked on inputs only the theory can supply.
- **The Milky Way's steep outer decline** remains the one unexplained observation that first drew attention to the theory, with no cause yet identified.

## What is still open

- **Which way the field points in a galaxy with two opposite disks** (brighter disk? gas? net spin?). Needs a statement from the theory; it decides the sign of local handedness.
- **A written field equation (action) in closed form, and a law for how wakes form and fade.** Needed for any simulation of the LMC wake and for predictions for the Rubin Observatory and for gravitational-wave/gamma-ray timing.
- **A value for the flattening factor f and where it applies.** Needed for any timing test.
- **An independent prediction of the Milky Way's ~15 kpc feature from the field itself (not fitted).** Needed before that fit counts as evidence.
- **Ou et al. 2024's own star distances** (John is obtaining them). Needed for the toward/away-from-LMC rotation split.
- **Data.** ATLAS3D radio maps of the few counter-rotating settled HI discs (access not confirmed) would allow a small direct handedness test at large radii. Deeper radio maps of misaligned MaNGA galaxies would enable the settled-gas test.

## Results we have not checked

[UNVERIFIED — derived externally, verify later] John ran eight further simulations outside this work, described in a hand-off document dated 6 November 2026. These eight external tests were saved as provided and are not verified or counted in any verdict here. Their stated conclusions: no steep switch; no pitch clusters or harmonics; no stepped variable; no vortex "lipping" that carries over to new galaxies; no shared external pitch; no eight-step classifier in gravity, speed, mass or radius; removing two outlier galaxies rescues nothing; and turbulence does not explain the poorly fitting tail.

## Glossary

| Term | Plain meaning |
|---|---|
| a₀ | An acceleration scale: a fixed, extremely weak value of acceleration built into MOND and several HFT versions. The standard value from MOND fits is 1.2×10⁻¹⁰ m/s². |
| ALFALFA | A radio survey of hydrogen gas made with a single dish; it measures how much gas a galaxy has but gives no map. |
| ALMA, ALMaQUEST | ALMA is a large array of radio dishes that maps molecular gas; ALMaQUEST is a survey that used it on MaNGA galaxies. |
| Anisotropy (β) | The balance of star motions in different directions (round and round versus in and out). |
| Apertif | A radio survey producing hydrogen-gas maps with velocity information (data cubes) over part of the sky. |
| APOGEE | A survey (part of SDSS) that recorded detailed spectra of Milky Way giant stars; DR17 is its 17th data release. |
| Asymmetric drift | Hot, jostling stars orbit a bit slower than the true circular speed, like a crowd that cannot all walk in the same lane. Correcting for it recovers the speed gravity sets. |
| astroNN | A published set of distance estimates for APOGEE stars, used here as a substitute for Ou et al.'s own distances. |
| ATLAS3D | A survey of nearby early-type galaxies that includes radio maps of their hydrogen gas. |
| Baryons, baryonic, visible matter | Ordinary matter: stars, gas and dust. The subscript b (as in v_b, M_b, g_b) refers to it. |
| BCD | Blue compact dwarf: a small, compact galaxy that is actively forming stars. |
| Beam | The smallest patch a radio telescope can distinguish; a galaxy only a few beams across is barely resolved. |
| BIC | A score that rewards a good fit and penalises extra free constants; lower is better. |
| Bott periodicity | A result in pure mathematics about a pattern that repeats in cycles of eight; linked by Clinton to a possible eightfold structure. |
| Bullet Cluster | Two galaxy clusters that have collided; their mass, seen through lensing, sits with the galaxies rather than with the hot gas. |
| Cepheids (classical) | Young pulsating stars whose pulsation reveals their distance precisely. |
| Chi-squared (χ²/point, χ²ν) | How far a model misses the data, in units of the error bars, per data point (χ²ν also allows for the number of free constants). About 1 is a fit within the errors; lower is better. |
| CO | Carbon monoxide; its radio glow traces cold molecular gas. |
| Counter-rotating | Rotating in the opposite direction to the rest of a galaxy, for example a second disk of stars or a disk of gas. |
| Cross-validation | See "Held-out". |
| Dark matter | Proposed unseen mass that supplies extra gravity, usually pictured as a halo around each galaxy. |
| Dex | A step on a base-10 logarithmic scale, used for ratios; 0.1 dex ≈ 26%. |
| DR (DR3, DR17) | Data release: a numbered public version of a survey's data. |
| Dwarf spheroidal | A small, faint, roughly round galaxy, held up by random star motions rather than rotation; many orbit the Milky Way and Andromeda. |
| Early-type galaxy | A smooth galaxy, mostly made of older stars, without prominent spiral arms. |
| Effective radius | The radius containing half a galaxy's light; used as a galaxy-sized ruler. |
| Epsilon h (ε_h) | The strength of handedness: the extra pull is multiplied by (1 + ε_h) for matter moving with the field and (1 − ε_h) for matter moving against it. 0 means no handedness. |
| Exploratory | A result from an idea tried after seeing the data; a lead, not evidence. |
| g_c, g† | Switch-off thresholds: the strength of visible-matter pull above which the extra pull fades away. |
| g_N, g_b | The pull of visible matter alone, calculated with ordinary (Newtonian) gravity. |
| Gaia | A space telescope that measures the positions, distances and motions of Milky Way stars; DR3 is its third data release. |
| Galaxy Zoo | A project in which members of the public classify galaxy images; used here for the winding direction of spiral arms. |
| Gravitational lensing | The bending of background light by mass, used to weigh things that cannot be seen directly. |
| GW170817 / GRB 170817A | A merger of two neutron stars seen both as a gravitational wave (GW) and as a gamma-ray burst (GRB); the near-simultaneous arrival shows gravity and light travel at almost exactly the same speed. |
| H-01 | Clinton's original constant-pitch helix galaxy model. |
| H-01W | The "worldline" version, in which the helix is each star's path through spacetime. |
| H-alpha (Hα) | The red glow of hydrogen; used to measure how ionised gas moves. |
| Halo (stellar) | The thin, roughly round cloud of old stars surrounding the Milky Way's disc. |
| Handedness | A left/right preference: matter rotating with the field is pulled more than matter rotating against it, like a current in a pool that helps swimmers going one way and slows those going the other. |
| Held-out | Fitting a model's constants on some galaxies and scoring it on galaxies it has never seen (cross-validation); done here in five folds, meaning five different splits. |
| HI | Neutral atomic hydrogen gas; its radio glow traces gas far out in galaxies. |
| HI-MaNGA | A single-dish radio survey of hydrogen gas in MaNGA galaxies. |
| Hubble type | The standard classification of galaxy shapes (S0, Sa, Sb, Sc, Sd, Sm, irregular). |
| Inclination | The tilt of a galaxy's disk to our line of sight; needed to turn measured speeds into true rotation speeds. |
| Integral-field spectroscopy | Recording a spectrum at many points across a galaxy at once, which gives a velocity map. |
| K giants | Cool, bright, evolved stars that can be seen at large distances. |
| Kinetic term (nonlinear) | The part of a field's equations describing how the field changes in space; "nonlinear" means it does not follow the simplest standard form. |
| kpc | Kiloparsec, the usual unit of distance in galaxies; about 3,260 light years. |
| Lagrangian (action) | The master expression from which a theory's equations follow. |
| Late-type disk | A loosely wound, less centrally concentrated spiral galaxy. |
| LMC | Large Magellanic Cloud, the Milky Way's largest satellite galaxy. |
| MaNGA | A survey (part of SDSS) that made velocity maps of about 10,000 nearby galaxies. |
| MASCOT | A single-dish survey of molecular (CO) gas in MaNGA galaxies. |
| Mass-to-light ratio | How much mass corresponds to each unit of starlight; needed to turn a galaxy's brightness into its mass. |
| Mock | A simulated data set made from a known model, used to check that the tools find the right answer. |
| MOG | John Moffat's modified gravity (scalar–tensor–vector gravity); HFT's closest existing relative. |
| MOND | Modified Newtonian Dynamics, proposed by Mordehai Milgrom in 1983: gravity follows a modified rule at very weak pulls, set by a₀. |
| NFW | The standard mathematical shape assumed for a dark-matter halo, named after its authors' initials. |
| NGC 3593, NGC 4550 | Two nearby galaxies, each with two counter-rotating star disks (NGC numbers come from a standard catalogue of galaxies). |
| Nonsymmetric tensor | A mathematical object describing the geometry of spacetime that is allowed to be lopsided; Einstein's last unified-field approach used it. |
| Parity-odd | Mirror-asymmetric: behaving differently from its mirror image. |
| Persistent misses | Galaxies where a model misses two or more neighbouring points by more than 3σ. |
| Pitch | How tightly a helix is wound: how far apart its coils are. |
| Planck mass (M_Pl) | A fundamental, very large mass scale in physics; dividing by it makes an effect tiny. |
| pPXF | A standard method for fitting galaxy spectra; used here to separate two star disks. |
| Pre-registration | Writing down predictions and pass/fail rules before looking at the data. |
| r* (escape-point radius) | The radius where the escape speed from a galaxy's visible matter falls to the field speed. |
| Radial acceleration relation | The observed one-to-one link, point by point in galaxies, between the pull expected from visible matter and the pull actually measured; MOND's curve. |
| Rotation curve | A graph of how fast stars and gas orbit at each distance from a galaxy's centre. |
| RR Lyrae | Old pulsating stars used as distance markers. |
| Scalar field | A field with a single value at each point, like temperature in a room. |
| SDSS | The Sloan Digital Sky Survey, the large survey that includes APOGEE and MaNGA. |
| Shuffled control | The same analysis run on randomly reassigned data, to show how often a pattern turns up by luck. |
| Sigma (σ) | Standard deviation: how many units of uncertainty a result lies from "nothing there". 2σ arises by chance about 1 time in 20, 3σ about 1 time in 370. |
| Single-dish | A radio telescope that observes a whole galaxy at once, giving the total gas but no map. |
| Solar mass (M☉) | The mass of the Sun, used as a unit. |
| Spacetime | Space and time treated together, as in Einstein's relativity. |
| SPARC | A catalogue of 175 nearby disk galaxies with rotation curves and Spitzer 3.6 μm photometry (brightness measured in infrared light). |
| Switch-off | A factor that makes the extra pull fade where visible-matter gravity is strong, such as galaxy centres and the Solar System, where visible matter alone already matches observations. |
| Switched bridge | The rebuilt HFT version of Chapter 4: an every-mass field with a nonlinear kinetic term, a switch-off and an optional handed term. |
| Systematic error | An error that shifts many measurements the same way, rather than scattering them randomly. |
| Teleparallel gravity | A formulation of gravity in which torsion, not curvature, carries gravity; Clinton named it as HFT's setting. |
| Tidal | Relating to the stretching pull of a neighbouring galaxy. |
| Topological term | A term depending only on the global shape of spacetime. |
| Torsion | The mathematical measure of twist: how much a curve or space turns like a corkscrew. |
| Tully–Fisher relation | The observed rule that a galaxy's visible mass is proportional to its rotation speed to the 4th power. |
| v₀ | The field's flow speed in the worldline version. |
| Velocity map | A map showing, at each point across a galaxy, how fast its material moves toward or away from us. |
| Wake (of the LMC) | A trail of slightly crowded halo stars gathered behind the LMC by its gravity, like the wake behind a boat. |
| Worldline | An object's track through space and time together. |
| xCOLD GASS | A single-dish survey of cold gas in nearby galaxies. |

## Where the details live

| Chapter | Detailed reports and code |
|---|---|
| How the testing worked, Ch. 1–2 (main tests, Milky Way) | `report/phase9_report.html` (and `.pdf`), `report/phase9_passfail.md`, `PREREGISTRATION.md`, `run_phase9.py` |
| Ch. 2 extras, Ch. 3–5 | `explore/` (missing_piece, escape_point, by_type, mw_inner22, mog, dwarfs, bridge, switched, pitch_field, bott_check / bott_prelim, gas_test, memory_test, plus `BRIDGE_`, `SWITCHED_`, `GAS_TEST_` and `MEMORY_PREREGISTRATION.md`) |
| Ch. 2 environment, Ch. 6 | `phase10-time-data/` (`SCOPE-AND-PLAN.md` and the PHASE10 reports) |
| Ch. 7 | `phase11-handedness/` (`SCOPE-AND-PLAN.md`, `PHASE11-STEP1-STELLAR-DISKS-REPORT.md`, `PHASE11-STEP3-COSMIC-AXIS-REPORT.md`, `STEP2-SETTLED-GAS-SEARCH.md`, `PHASE11-STEP2-SETTLED-GAS-REPORT.md`, `STEP1-IMPLEMENTATION-PREREGISTRATION.md`, `OUTER-SPIN-PREREGISTRATION.md`) |
| Results we have not checked | `external/2026-11-06-simulations-handoff/` |
