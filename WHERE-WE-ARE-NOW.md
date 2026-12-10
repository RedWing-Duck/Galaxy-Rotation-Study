# Where We Are Right Now: Testing Helix Field Theory Against the Sky

*Update, 9 December 2026: the study is published — "Galaxy Rotation Curves and Their Extensions: Tests of Helix-Field, MOND-Type and Related Laws", Zenodo, DOI 10.5281/zenodo.25019350 (CC BY 4.0), with an article version at https://redwing-duck.github.io/Galaxy-Rotation-Study/article/. The record below stands as written on 21 November 2026.*

*Status as of 21 November 2026 (Chapters 18–23 added 18–21 November), including Chapter 18 steps 1–3, Phases 3a, 1d, 3b and 4, the once-over checks, the Chapter 16 gap checks and the Chapter 17 new-territory tests (first edition 8 November; Chapters 8–11 added 12 November; Chapters 12–14 added 13 November; replication and updated Lagrangian 14 November). Prepared for John Holder. Theory by Clinton Desveaux.*

## The short version

**Rotation laws**
- **The original laws fail on galaxy centres.** The always-on inner boost the worldline version requires is absent, and the constant-pitch peak shape is missing in galaxies.
- **The Tully–Fisher scaling those laws rely on is essentially right.**
- **A rebuilt version passes every rotation test** from the Solar System to dwarf galaxies, but behaves like MOND. It is a field sourced by every mass, with a strong-gravity switch-off. Checked from the inside, point by point, it holds up: its predicted speeds match the observed ones to within a few per cent in every range of pull.
- **The extra pull is sourced by all visible matter, gas included, not by starlight alone.** In gas-dominated dwarfs with independently measured star masses, a stars-only field predicts speeds about one-third too low. The gas counts with a weight of about 1, with a 95% range of 0.49–2.5.

**Handedness and the angle between gas and stars**
- **Handedness, HFT's distinguishing feature, has not been detected.** The cosmic version is below 0.07, and the local version lies between about −0.5 and +0.2 (corrected 13 November; see the erratum in Chapter 7). Not detected is not the same as disproved.
- **No angle shape survives the turbulence correction.** Gas rotating at an angle to its stars is slower, but neither a sin shape (peaking at 90°) nor a cos shape (growing to 180°) holds up once gas turbulence is corrected for. The cos "watch item" did not survive a split-sample check.
- **Settled gas at 90° shows no large slowdown.** In 15 polar-ring galaxies, any slowdown is under about 0.07 dex. That rules out the large raw slowdown (0.28 dex) seen in unsettled gas.

**Other signatures**
- **Disks do not settle at the switch-off point.** A second Russell-inspired idea, that disk densities gather at the balance point g_c, is not supported (Chapter 12).
- **The switch-off can be written as torsion.** In a weak field, torsion is the square of the pull, so "switch off above a critical torsion" is exactly the fitted switch-off (Chapter 13).
- **A handedness term that fits every null:** a simple gradient–rotation coupling would leave speeds untouched and push co- and counter-rotating material vertically apart. Not yet testable here. The exact relativistic form proposed vanishes for steady disks altogether (Chapter 13).
- **Evenly matched opposite disks do not cancel.** A third idea, that handedness cancels when two counter-rotating disks are equal, is not seen. The speed gap trends with the light split the opposite way. Mock spectra show the fitting does not create that trend, so its cause is unknown (Chapters 12 and 14).
- **A replicated two-disk effect that no term produces.** In galaxies with two counter-rotating star disks, the brighter disk rotates more slowly, in proportion to how unequal the disks are. Found in 17 galaxies and replicated in 104 new ones with the prediction fixed in advance (p ≈ 10⁻⁷). No ordinary cause found so far. Standard handedness predicts the opposite sign (Chapter 14).
  - **Update (Chapter 15): smaller than reported.** A quarter of the separated measurements (165 of 647 wedges) contained an unphysical broad component.
  - **With them removed:** the trend weakens to ρ = −0.32 (p = 0.002, 89 galaxies), and its size per unit of imbalance falls about fourfold.
  - **Still there:** it is real but modest, and independent teams still see the brighter disk slower in three galaxies.
  - **Final (Chapter 16):** a full refit with physical limits built in gives the same picture.
    - Strong in the 17 well-resolved original galaxies (ρ = −0.75).
    - Weak in 78 new ones (ρ = −0.20), so the replication now reads "partly".
    - Modest overall (ρ = −0.26, p = 0.010).
- **A direction-free twist (bitorsion) does not fit as one effect.** Two-disk galaxies and counter-rotating gas would need it with opposite signs (Chapter 14).
- **Handedness does not hide in growing or decaying galaxies.** An idea taken from Walter Russell's writings says handedness might cancel in balanced galaxies and show only in growing (star-forming) or decaying (quenched) ones. Tested separately in each group, it is not detected. In growing galaxies the limit is below 0.09 (Chapter 12).
- **The 8-dimensional extension of John's motor model adds nothing** until the theory says how the extra planes couple.
- **No corkscrew** in the Large Magellanic Cloud's wake.
- **No memory:** no sign that the field remembers a galaxy's history.
- **Where the model fails tells you what is wrong.** The shape of the misfit (classifying failures as in John's thesis) diagnoses what is wrong with a galaxy. And the small bumps in the visible matter show up in the rotation, but weaker than a point-by-point law predicts. This is open: most likely a limit of the mass models, possibly physics.

**Still open**
- **The Milky Way's steep outer drop is real and still unexplained.**
- **Next progress needs specific inputs from the theory:**
  - a rule for which way the field points;
  - a rule for how the 8D planes couple;
  - a field equation;
  - a law for how wakes form and fade;
  - a value for the flattening factor f.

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
| THINGS | Radio (HI) velocity maps of 13 nearby galaxies (Walter et al. 2008); rotation curves rebuilt here from the public maps. |
| LITTLE THINGS | 26 gas-rich dwarf galaxies with radio rotation curves and gas masses (Oh et al. 2015); 20 have star masses measured from their colours (Zhang et al. 2012), independently of their rotation. |
| ATLAS3D | 260 nearby early-type galaxies; radio (HI) maps of 166 (Serra et al. 2012), alignment of gas and stars (Serra et al. 2014), HI rotation speeds for 16 (den Heijer et al. 2015). |
| Polar-ring galaxies | Gas-rich rings orbiting at about 90° to their host's stars; HI speeds and masses for 15 (arXiv:2601.22222). |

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
  - Torsion-squared terms: in Einstein–Cartan-type theories they couple to intrinsic spin, which stars and gas don't carry in aggregate. In the teleparallel reading, the one the switch-off later used (Chapter 13), ½T_μT^μ is built from ordinary gravity and would modify gravity itself; it has not been tested separately.
  - The topological term ℒ_top, with constant Θ₈ = 8πn, is a total derivative, so as written it changes nothing in the field equations. It would act only if Θ₈ depended on φ. Clinton's link between it and the LMC's disturbance beyond about 15 kpc ("de-braiding") is therefore an idea still to be formulated and tested (Chapter 6).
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
- *Erratum, 13 November:* the random-motion correction used one wrong sign (+0.5·σ_R² where the Jeans equation gives −0.5·σ_R²), so every ring was over-corrected. With the corrected formula, ε_h = −0.25 ± 0.18 (95% range −0.51 to +0.18), still not detected. Details in `bitorsion-tests/THICKNESS-REPORT.md`.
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

*Update, 11 November:* the ATLAS3D maps turned out to be public, and published HI speeds exist for 16 of its galaxies. That test, together with 15 polar-ring galaxies, is in Chapter 11.

**Chapter verdict:** Handedness is not detected anywhere it can be measured. Cosmic handedness is essentially ruled out (|ε_h| < 0.07); local handedness is limited to roughly −0.5 to +0.2 (after the 13 November correction), and testing it further needs the theory to say what sets the field's direction.

## 8. Checking the equations from the inside

Fitting a whole rotation curve can hide which part of a formula is doing the work. These checks take the formulas apart and compare them with the data piece by piece.

### Solving each equation for each of its variables, point by point

**What the theory predicted.**
Rules were fixed before the run. If a law is right, a quantity it treats as a universal constant should come out the same at every data point, with no drift with radius or mass and no clusters.

**What we tested it with.**

- **Equations:** four, with 21 variables between them: constant pitch, worldline, switched bridge, and pitch field.
- **Method:** each variable was solved for on its own at every one of the 3,168 SPARC points, holding the others at their published values.

**What we found.**

- **The pitch-field exponent β is constant.**
  - It comes out at 0.509, varying by only 0.04 dex from galaxy to galaxy.
  - It shows no drift, no outlier galaxy and no clustering.
  - The inversion compresses scatter, so it looks steadier than the raw data are.
- **The switched bridge shows no drift that survives the checks.** Its strength varies from galaxy to galaxy by an amount that differences in mass-to-light ratio could produce.
- **The original laws fail through steady drift, not noise.**
  - Under constant pitch, the pitch each point requires rises with the mass enclosed, which is exactly the pitch-field law.
  - Under the worldline law, the required flow speed v₀ rises outward.
- **Three exact degeneracies:** the data measure only a combination of constants, not each one.
  - Constant pitch: only Γ·η₀/(1 + η₀²) is measured.
  - Pitch field: only Γ·M_x^(−β) is measured.
  - Switched bridge: only a₀·(1 + ε_h)² is measured.
  - The last one means **handedness cannot be read from ordinary galaxies at all**: it hides inside a₀. It can only be measured where something rotates the other way (Chapters 5, 7 and 11).
- **The switch-off threshold cannot be read from the data.** At 46–60% of points there is no solution, because across most of the range the switch is fully on or fully off.
- **One unexpected group: slow dwarfs** rotating at 18–48 km/s, such as UGC 7577, CamB, KK98-251, D564-8 and UGC 8837.
  - They show far less extra pull than any version of the theory, or MOND, allows.
  - They have few points (6–15 each) and SPARC's middle quality flag (2 of 3).
  - They survived every check that could be run.

**What it means.**
In plain terms: the working law holds together point by point, the original laws drift in exactly the way that points to the working law, and some things (handedness in ordinary galaxies, the exact switch-off threshold) cannot be measured from rotation curves at all.

Supported for the switched bridge and pitch field; not supported for the original laws. The slow dwarfs are unexplained, most likely by limits of the data for such slow galaxies (turbulence and tilt), which could not be tested here.

### Comparing predicted and observed speeds directly

**What the theory predicted.**
John asked whether, with the switch-off added, the model's speeds actually match the observed speeds, not only its average misfit score.

**What we tested it with.**
SPARC's 3,168 points, sorted into ranges by how strong the visible matter's pull is compared with the switch-off threshold. In each range, the median of observed minus predicted speed.

**What we found.**

- **Every range matches within a few per cent.** The median difference lies between −4.0 and +9.6 km/s (−2.9% to +3.5%), in weak-pull regions as well as strong.
- **Without the switch-off, the model is far too fast where the pull is strong:** by 8 to 29 km/s wherever the visible pull is near or above the threshold.
- **With visible matter alone, it is far too slow where the pull is weak:** by 38 to 51 km/s.

**What it means.**
In plain terms: the switched model gets the actual speeds right to a few per cent across the whole range, and the switch-off is what makes the dense inner regions come out right.

Supported.

### Is the switch-off tied to the right quantity? (exploratory)

**What the theory predicted.**
Nothing fixed in advance. John asked whether the switch-off might be set by the helix pitch, or by the share of "inert" (non-rotating, bulge) matter, rather than by the strength of the pull.

**What we tested it with.**
The switch-off refitted keyed to each candidate quantity, scored on held-out galaxies (lower is better).

**What we found.**

| What the switch-off responds to | Held-out score |
|---|---|
| Pull of visible matter (as published) | 60.1 |
| Orbital frequency of visible matter (equivalently, the worldline helix pitch) | 56.5 |
| Surface density | 58.3 |
| Pitch-field pitch angle or pitch length | 63.6–64.2 |
| Share of inert (bulge) matter | 65.0 |
| No switch-off | 63.6 |

- **Orbital frequency (the worldline pitch) looks better, but only because of two galaxies,** UGC 2953 and NGC 5055. Without them it scores 40.7 against 40.3 for the published switch.
- **Keying to the field's pitch, or to the inert share, does no better than no switch at all.**
- **Mixed galaxies say the same.** Bulge-plus-disk galaxies, where inert and spinning matter are mixed, show the same thing.

**What it means.**
In plain terms: the strength of the visible matter's pull is as good a trigger for the switch-off as anything that can be tested; pitch and inert-matter triggers don't help.

Not supported (pitch and inert keys); the published key stands.

### The three galaxies that dominate the misfit

**What we tested it with.**
UGC 2953, UGC 11914 and NGC 5055 together produce about 32% of the whole sample's misfit from under 7% of its points. Each was examined alone, with distance, tilt and mass-to-light ratio allowed to move within their catalogue uncertainties.

**What we found.**

- **NGC 5055:** its error bars are among the smallest in SPARC (median 1.2%).
  - Its misfit per point is 796.
  - With the standard 5% error floor this drops to 7.6, against MOND's 8.6.
  - A tilt within 1.5σ of the catalogue value gives 7.9.
- **UGC 11914:** a distance or tilt change of 1.1σ cuts its misfit per point from 86 to 1.7.
- **UGC 2953:** 115 points with 1.8% errors.
  - A distance change of 0.7σ, or a disk mass-to-light ratio 0.14 dex higher, cuts its misfit per point from 173 to 17–19.
  - With the 5% floor it scores 3.7, against MOND's 3.1.

**What it means.**
In plain terms: these three are not telling us something new about gravity; they combine very small error bars with distances and tilts that are slightly off, within their stated uncertainties.

Explained by the data, not the law.

### Other ways of graphing the same data

**What the theory predicted.**
John noticed that, graphed as speed against radius, no single predicted-versus-observed relation matches every galaxy. The question was whether another way of plotting the data shows one.

**What we tested it with.**
The same SPARC data shown several ways (figure: `mapping-views/mapping_views.png`).

**What we found.**

- **Observed pull against visible pull:** all 3,168 points fall on one relation (rank correlation 0.95).
  - The scatter is 0.13 dex, against measurement errors of about 0.035 dex.
  - The scatter splits almost evenly between galaxy-to-galaxy (0.15 dex) and within-galaxy (0.13 dex).
- **Outer speed divided by the speed the visible mass predicts:** this scatters by 0.09 dex, against 0.28 dex for the raw speeds.
- **Local steepness of each curve, observed against predicted:** these follow each other (correlation 0.79), with a scatter of 0.21 dex.
- **The model's strength solved at each point:**
  - the median is 7.8×10⁻¹¹ m/s², against the fitted 8.35×10⁻¹¹;
  - it scatters widely (0.57 dex) where the pull is weak.

**What it means.**
In plain terms: speed-against-radius graphs look different for every galaxy, but plotted as "pull observed" against "pull from visible matter", every galaxy falls on one curve. The leftover spread is larger than the measurement errors and is the size that errors in distance, tilt and mass-to-light ratio produce.

**Chapter verdict:** Taken apart piece by piece, the working law holds. Its speeds match to a few per cent, its switch-off is keyed to the right quantity, and its worst galaxies are explained by their data. Handedness cannot be measured in ordinary galaxies, and a group of slow dwarfs remains unexplained.

## 9. Reading the shape of where a model fails

John's thesis classifies the set of places where a filter fails (its "failure set") by shape. Applied along a galaxy's radius, the failure set is where the model misses the observed speed by more than a tolerance, and it falls into classes:

- an **inner ray**: failing from the centre outward;
- an **outer ray**: failing from some radius to the edge;
- a **window**: failing in a stretch touching neither end;
- **whole curve**, and **mixed**.

### Do the classes say anything? (three tests)

**What the theory predicted.**
Rules were fixed before the three tests ran. An exploratory first pass had been seen, and what it showed was recorded.

- **Test A:** if the switch-off's shape is wrong, the model's windows should cluster where the switch is acting.
- **Test B:** if the classes are useful, a galaxy's class should predict which single adjustment repairs it:
  - whole-curve by the overall speed scale (distance and tilt);
  - inner ray by mass-to-light;
  - windows by nothing.

**What we tested it with.**
SPARC under the switched bridge with its published constants, with a tolerance of 3σ and 2σ as a variant. MOND was run the same way as a control.

**What we found.**

- **Test A: no.**
  - 21% of the 43 windows sit in the switch-off's transition zone, against 17% expected by chance (p = 0.23).
  - MOND, which has no switch-off, does show clustering there (26% against 16%, p = 0.010). That is consistent with the switch-off removing a local failure MOND has; it was not a pre-registered claim.
- **Test B: the class is diagnostic** (p = 0.0001, 85 galaxies), but not in the way predicted.
  - **Windows** are the easiest to repair: 25 of 28 by one plausible adjustment, mostly the disk's mass-to-light ratio. This is the opposite of the prediction.
  - **Outer rays** are most often repaired by the speed scale (7 of 16). These galaxies have the largest distance uncertainties.
  - **Inner rays** (12 of 17) and **whole-curve** galaxies (8 of 12) are usually repaired by nothing within the allowed bounds. These 29 galaxies are the short list for individual attention.
  - The two directional predictions were right but had too few galaxies to tell.

**What it means.**
In plain terms: where a model fails along a galaxy tells you what kind of problem it is. Local failures are small mass-to-light errors, outer failures are distance errors, and failures from the centre or across the whole curve are problems no single adjustment fixes. The switch-off is not where the failures are.

Supported as a diagnostic; the switch-off's shape is not implicated.

### Do bumps in the visible matter show up in the rotation?

**What the theory predicted.**
Rules were fixed in advance.

- **A point-by-point law** (the switched bridge, MOND or the pitch field) ties the pull at each radius to the visible matter at that radius. So every bump or dip in the predicted curve should appear in the observed curve at the same place and the same height.
- **A smooth dark-matter halo** predicts weaker features.
- **A field with a wake or memory** predicts displaced features.

**What we tested it with.**

- **Galaxies:** the 45 SPARC galaxies with at least 25 points.
- **Features:** bumps and dips of at least 5 km/s in the predicted curve (31 in 21 galaxies).
- **Comparison:** a "smooth-halo" version built from each galaxy's own smoothed curve.
- **Second pass, fixed in advance after the first:**
  - mass-to-light ratios fitted per galaxy, to remove artificial bumps;
  - predicted curves blurred for telescope resolution;
  - each model calibrated with 200 simulated samples.

**What we found.**

- **Position: the features are there.** 45% of predicted features are matched in the observed curve, against 12% by chance (p = 0.0002).
- **Height: weaker than point-by-point predicts.**
  - Observed features are closer to the smooth-halo height in 23 of 31 cases (p = 0.011, just short of the 0.01 rule): cannot tell by the rule.
  - The second pass found the same: the real value (0.22) lies outside the point-by-point simulations' range (0.27–0.62) and inside the smooth-halo range (0.13–0.43).
  - The two simulated ranges overlap too much to decide, so the result is again "cannot tell".
- **Missing features:** 16 of 32 predicted features have no observed counterpart. That is more than either model allows (0–6 point-by-point; 4–11 smooth halo).
  - **Where the missing ones are:** mostly small inner bumps in galaxies with a bulge (13 of 16), at about 20% of the galaxy's extent. That is where the bulge hands over to the disk.
- **Lag:** too few matched features to tell.
- **More features from rebuilt curves:**
  - Rotation curves for 13 THINGS galaxies were rebuilt from the public radio maps, by fitting tilted rings (the disk treated as a set of concentric rings, each with its own tilt and orientation).
  - The rebuild passed its accuracy check against SPARC in 8 of 9 test galaxies. NGC 6946, nearly face-on, failed.
  - But the visible-matter models for those galaxies are smooth, giving only 8 predicted features against the 30 needed. The test stops there.

**What it means.**
In plain terms: the bumps in the visible matter do show up in the rotation at the right places, but often weaker than a strict point-by-point law says, or not at all. Three explanations remain:

1. The bulge/disk mass split in the visible-matter models is too lumpy (most likely; it fits where the misses are).
2. The telescopes blur more than assumed.
3. The extra pull genuinely smooths small features, as a halo or a field with some reach would.

Position: supported. Height: cannot tell. This is the open result most relevant to what kind of law this is. Deciding it needs disk-only galaxies with well-sampled features, or visible-matter models rebuilt at higher resolution.

**Chapter verdict:** The shape of a model's failure is a working diagnostic, and the switch-off is not where the model fails. Visible-matter features appear in the rotation at the right places but weaker than a strict point-by-point law predicts; whether that is the data or the physics cannot yet be told.

## 10. What sources the extra pull: starlight or all visible mass?

Chapter 3 showed the field cannot come from rotation alone. A sharper question followed from the "light" idea: is the extra pull produced by stars (light) only, with gas contributing just its ordinary gravity? Or is it produced by all visible mass, stars and gas together?

### Starlight against all mass on SPARC

**What the theory predicted.**
Rules were fixed in advance.

- **Light:** g = g_N + W(g★)·√(g★·a₀), where g★ is the pull of the stars alone. Ordinary gravity from all mass is unchanged.
- **Mass:** the same with g_N, the pull of stars and gas, in place of g★.
- **Both:** source g★ + α·g_gas, with the gas weight α fitted.
- **Deciding sample:** gas-rich galaxies, where the two differ.
- **"Light fails"** if, on the gas-rich galaxies, its misfit is more than 10% worse **and** its median speed more than 5% lower.

**What we tested it with.**
All 153 SPARC galaxies (66 gas-rich), every model refitted from scratch and scored on held-out galaxies.

**What we found.**

- **Gas-rich galaxies:** light scores 11.50 against 9.03 for mass (27% worse). Its median predicted speed is 0.905 of observed, against 0.976. **Light fails**, in all three versions of the sample.
- **Outer parts:** under light, gas-rich galaxies' outer parts come out 13.5% too slow, against 1.1% under mass.
- **Gas-poor galaxies:** the two tie, as they must, since there is little gas to tell them apart.
- **Gas weight α:** fitted, it comes out at 0.68–0.70. But on SPARC it is tangled up with the assumed star mass-to-light ratio, so it cannot be read as gas pulling less.
- **Same shape, different size:** the two models' predictions have the same shape (correlation 0.96–0.99). They differ by a small offset that grows with gas fraction. That is why the answer comes from adding up many gas-rich galaxies, not from any single one.

**What it means.**
In plain terms: if only stars produced the extra pull, gas-rich galaxies would rotate too slowly, and they don't.

Not supported (light-only field).

### Independent star masses in gas-dominated dwarfs

**What the theory predicted.**
Rules were fixed in advance.

- **Prediction:** light fails again, and the gas weight α lands near SPARC's 0.68.
- **Constants:** fixed from the SPARC fit, not refitted.

**What we tested it with.**

- **Galaxies:** 20 LITTLE THINGS dwarfs whose star masses were measured from their colours, independently of their rotation. Their median gas fraction is 0.82.
- **Predicted:** the speed at the outermost measured radius, from all mass treated as enclosed.

**What we found.**

| Model | Median predicted ÷ observed speed | Misfit per galaxy |
|---|---|---|
| All mass | 0.98 | 11.4 |
| Stars only | 0.68 | 18.2 |

- **Light fails** by the rule, in every version: flat curves only, without the galaxies shared with SPARC, the other star-mass estimate, and the gas counted the SPARC way.
- **Gas weight α = 1.10,** with a 68% range of 0.74–1.64 and a 95% range of 0.49–2.52.
  - Stars only (α = 0) is excluded.
  - Full weight (α = 1) and SPARC's 0.68 are both allowed.
  - Removing the two most influential galaxies leaves it at 1.1.
- **Individual galaxies still miss widely** (for example NGC 3738: 61 km/s predicted, 126 observed), because each is treated as a point mass. This affects both models alike.

**What it means.**
In plain terms: with star masses that do not depend on the rotation, gas has to pull about as much as stars do. The extra pull follows all visible matter, not just the light.

Not supported (light-only field); every-mass source confirmed.

**Chapter verdict:** The extra pull is sourced by all visible matter, gas included. A field sourced by starlight alone is ruled out on two independent samples.

## 11. Does the angle between gas and stars matter, and with what shape?

Chapter 5 found that gas rotating at an angle to its stars rotates slower, most of all near 90°, and that this tracks gas turbulence. This chapter asks whether any part of it is a property of the field.

The idea for the shape came from John's separate work on motor control ("reafference": a system sensing its own output). In an illustrative motor model, feedback coupled along the readout shifts timing by 3.4%, but feedback coupled at right angles to it shifts timing by 18.3%. By analogy, an effect could depend on geometry, largest at right angles. This is an analogy, not a prediction from Clinton's theory.

- **Sin shape:** peaks at 90°.
- **Cos (handed) shape:** grows steadily to 180°.

### Sin or cos?

**What the theory predicted.**
Rules were fixed in advance, including six conditions for a "watch item":

- strength under every turbulence control;
- both halves of the sample;
- a shuffled control;
- surviving removal of the strongest galaxies;
- no tilt artefact;
- a matched comparison.

The verdict rests only on the turbulence controls. The strongest is a pressure correction: random gas motions hold gas up like pressure, so turbulent gas rotates slower than gravity alone would make it, and the correction adds that support back with a strength k (k = 2 fixed in advance).

**What we tested it with.**
The same 3,781 MaNGA galaxies as Chapter 5.

**What we found.**

| Shape | Angle only | With a straight-line turbulence term | With the pressure correction (k = 2) | Outcome |
|---|---|---|---|---|
| Sin | 0.279 ± 0.023 | 0.323 ± 0.023 | 0.039 ± 0.014 (2.7σ) | Not supported |
| Cos | 0.204 ± 0.021 | 0.216 ± 0.021 | 0.051 ± 0.010 (5.0σ) | Watch item |

- **Sin collapses under the pressure correction.**
- **Cos passed every rule.** Counter-rotating gas stays about 7% slow after the correction, which would correspond to handedness ε_h ≈ +0.3.
  - That is above the +0.17 limit from the two-disk measurement.
  - The gas is almost all unsettled.
- **Follow-up (exploratory):** the sin coefficient is a smooth function of the correction strength alone, k_s(k) ≈ 0.294·exp(−k/1.18) − 0.023, crossing zero near k = 3. Nothing in the data fixes k independently, so the sin term has no value of its own.

**What it means.**
In plain terms: the 90° slowdown is turbulence; a leftover slowdown of counter-rotating gas survived, but in unsettled gas only.

Sin: not supported. Cos: watch item (later not confirmed; see below).

### The motor model itself, and its 8-dimensional extension

**What the theory predicted.**
Rules were fixed in advance.

- **Gate:** the motor model must reproduce the published 3.4% and 18.3% first.
- **8D:** extended literally to 8 dimensions, the six extra directions should give exactly 0%, because they never feed back into the rotating plane.

**What we tested it with.**
The model as written in John's note, run in 6 and 8 dimensions, with the coupling direction swept from 0° to 180°.

**What we found.**

- **Gate passed:** 3.37% and 18.33%.
- **Every extra 8D direction gives exactly 0%.** "8D adds nothing in this model."
- **The model's own angle curve is a sine** (correlation 0.998 with sin θ), with no handed part. So the analogy itself predicts the sin shape, which the data do not support after correction.

**What it means.**
In plain terms: making the motor model 8-dimensional changes nothing unless the theory says how the extra planes connect to the rotating one; and its angle shape is the one the data already rejected.

8D: blocked until a coupling rule is supplied.

### Which shape predicts galaxies it has not seen?

**What the theory predicted.**
Rules were fixed in advance.

- **Method:** each shape is fitted on one half of MaNGA (even-numbered plates) and used to predict the other half, then the halves are swapped.
- **Shapes:** cos, sin, sin + cos, the motor model's curve, and a "ladder" adding higher harmonics (sin 2θ, sin 4θ).
- **Pass rule:** a shape passes only if it beats "no angle effect" in both directions under every turbulence correction.

**What we found.**

- **Before the pressure correction,** every shape helps.
- **With it,** none passes.
  - The cos watch item improves the prediction in one half (2.4σ) but not the other (0.9σ). **It does not hold up.**
- **The motor curve and sin are indistinguishable.**
- **The ladder never beats sin + cos.**
- **No gain:** scaling the effect by each galaxy's star or gas fraction (1,048 galaxies with radio gas measurements) does not help.
- **No entanglement:** the angle effect is unrelated to whether the field is sourced by light or mass.

**What it means.**
In plain terms: once turbulence is accounted for, no angle shape predicts new galaxies better than no angle effect at all.

Not supported (every shape, including cos).

### Settled gas at large angles: polar rings and early-type galaxies

**What the theory predicted.**
Rules were fixed in advance.

- **The test:** gas that has settled at a large angle is the clean case Chapter 7 could not find in MaNGA.
- **The prediction:** if a sin-shaped slowdown were real, settled gas at 90° would rotate slower than aligned gas of the same mass.
- **Two reference sizes:**
  - 0.28 dex, the raw MaNGA offset at 60–120°;
  - about 0.03 dex, the sin term left after the pressure correction.
- **Comparison:** each galaxy against the mass–speed relation fitted on SPARC (scatter 0.06 dex).

**What we tested it with.**

- **Polar-ring galaxies:** 15 with HI speeds and masses (arXiv:2601.22222).
  - Their speeds assume the ring is seen edge-on.
  - A tilted ring is really faster, so this can only make them look slower than they are.
- **ATLAS3D early-type galaxies:** 16 with published HI rotation speeds (den Heijer et al. 2015), grouped by the published gas–star alignment (Serra et al. 2014).
  - The ATLAS3D maps were found to be public. They were not used for a rebuild, because the published speeds come from fuller data than the maps.

**What we found.**

- **Polar rings:**
  - The median offset is −0.012 dex (95% range −0.072 to +0.060).
  - Any slowdown is at most 0.072 dex (95% upper limit).
  - That rules out the large raw slowdown, robustly by the pre-set rule (limit below 0.20 dex).
  - It cannot test the small corrected one (0.03 dex).
- **Gas in the host's plane instead:** if the gas lay in the host's own plane instead of the ring, the rings would rotate far faster than the relation (+0.157 dex). That supports the gas being in the ring.

**ATLAS3D, by alignment group:**

| Alignment group | Galaxies | Median offset (dex) |
|---|---|---|
| Corotating | 7 | +0.001 |
| Counter-rotating | 3 | +0.008 |
| Polar | 2 | +0.096 |

- **Polar against corotating:** +0.075 ± 0.035 (faster, not slower).
- **Counter-rotating against corotating:** −0.026 ± 0.029.
- **Count rule:** every group is under 20 galaxies, so these are counts only.
- **Cross-check:** NGC 2685 is in both samples, and its two speeds agree (144 and 147 km/s).

**What it means.**
In plain terms: gas that has had time to settle at right angles to its stars orbits at the normal speed for its galaxy's mass. The big slowdown seen in MaNGA belongs to unsettled, churning gas, not to the field. Counter-rotating settled gas is not slow either, though the numbers are small.

Large angle effect: not supported. Small angle effect (about 0.03 dex): cannot tell. Deciding it would need about 20 settled galaxies per angle range with resolved radio or millimetre maps, which no current survey has.

**Chapter verdict:** No angle shape survives the turbulence correction or the split-sample test, the motor analogy predicts the shape the data reject, and settled gas at 90° shows no large slowdown. The cos watch item from the first angle test did not hold up. Any remaining angle effect is below about 0.07 dex.

## 12. Ideas taken from Walter Russell's octave picture

John noticed that Walter Russell's "octave" (four pairs of opposite tones, centred on a rest point, with paired words for inward and outward motion: gravitation and compression against radiation and expansion) is close to the structure he is reaching for. It is a balance of four on each side of a zero, rather than a ladder of eight steps.

Russell's work is not established physics. Only the structure of his ideas is used here, translated into statements the data can test. Three tests were chosen, to be run in the order John set: 4, then 2, then 3.

Two structural points were noted before testing:

- **The switch-off is already a mirror around a centre.** W(below the threshold) + W(the mirror point above) = 1. The earlier eight-step "staircase" was built as four steps on each side of the threshold, and eight was not special there (Chapter 4).
- **The mirror suggests a coupling rule for John's 8D model.** Any rotation in eight dimensions breaks into exactly four independent planes, each a pair of opposite spins around rest. The motor model run so far spun only one of the four (Chapter 11).

### Does handedness show only in galaxies out of balance?

**What the theory predicted.**
Rules were fixed in advance.

- **Russell's picture:** inward and outward motion balance in equilibrium. Translated, handedness cancels in balanced galaxies and appears only in growing (star-forming) or decaying (quenched) ones, possibly with opposite signs.
- **Why the pooled tests could have missed it:** if growing and decaying galaxies had opposite signs, mixing them would cancel the signal.
- **Groups,** by colour (NUV − r):
  - growing: below 4;
  - balanced (green valley): 4 to 5;
  - decaying: above 5.

**What we tested it with.**

- **Part A:** the cosmic-direction sample of Chapter 7 (1,959 galaxies), scanned separately for each group.
  - A "mirror" version gave growing galaxies +ε_h and decaying ones −ε_h along the same direction.
  - Each scan was checked against 5,000 shuffles.
  - The threshold was divided by the number of scans.
- **Part B:** counter-rotating gas against aligned gas within each group, from the MaNGA gas sample, with the pressure correction (k = 2).

**What we found.**

**Part A: not detected in any group.**

| Group | Galaxies | Chance probability | 95% limit on handedness, any direction |
|---|---|---|---|
| Growing | 1,609 | 0.34 | 0.088 |
| Balanced | 285 | 0.60 | 0.24 |
| Decaying | 65 | 0.84 | 0.61 |
| Mirror (growing +, decaying −) | 1,674 | 0.28 | 0.090 |

**Part B: cannot tell.** Counter-rotating gas compared with aligned gas in the same group:

| Group | Counter-rotators | Offset (dex) |
|---|---|---|
| Growing | 28 | −0.098 ± 0.029 (3.4σ) |
| Balanced | 51 | −0.009 ± 0.015 |
| Decaying | 30 | −0.056 ± 0.023 (2.4σ) |

- **The shape is the predicted one,** but the decaying group falls short of the 3σ rule. It also differs from the balanced group by only 1.7σ, where 2σ was required.
- **With gas turbulence added as a control, the pattern disappears.** All three groups agree, and by the rule it is not supported. Turbulence differs between the groups (median 77 to 131 km/s), and that drives part of the pattern.

**What it means.**
In plain terms: splitting galaxies into growing, balanced and decaying does not uncover a hidden left/right effect. Among star-forming galaxies, any direction-tied effect is below about 0.09. The one hint, in counter-rotating gas, has the predicted shape but does not meet the rule and fades when turbulence is controlled.

Not detected (cosmic); cannot tell, leaning not supported (local). There are too few quenched galaxies with measured outer gas rotation (65) to test the decaying side well.

### Do galaxy disks settle at the balance point?

**What the theory predicted.**
Rules were fixed in advance.

- **Russell's picture:** matter accumulates where inward and outward motion balance.
- **For the switched bridge,** the balance point is the switch-off threshold g_c, where the switch is exactly half on.
- **Prediction:** each disk's own characteristic pull should pile up at g_c and rarely exceed it.
  - "Pile-up": the most common value lies within g_c's uncertainty range, and is closer to g_c than to MOND's a₀.
  - "Ceiling": 95% of disks lie below the top of that range.
- **Stated in advance:**
  - earlier studies found disk densities clustering near MOND's scale instead;
  - g_c was fitted on these same galaxies, so a ceiling in the visible pull would be partly circular.

**What we tested it with.**

- **Primary measure:** each SPARC disk's central density turned into a pull (2πGΣ₀, mass-to-light ratio 0.5), for the 153 main galaxies.
- **Variants:**
  - all 175 galaxies;
  - the visible matter's own pull at 2.2 disk scale lengths, where a disk's rotation peaks (148 galaxies).

**What we found.**

| Measure | Most common value against g_c | Top 5% against g_c | Share above g_c | Reading |
|---|---|---|---|---|
| Disk central density (primary) | 0.71 dex below (about 5 times) | 1.06 dex above (about 11 times) | 44% | Not supported |
| Same, all 175 galaxies | 0.73 dex below | 1.05 dex above | 41% | Not supported |
| Visible pull at the rotation peak | 1.50 dex below | 0.08 dex below | 3% | Ceiling only |

- **Two groups of disks.** They fall into a large faint group, about 0.7 dex below g_c, and a dense group about 0.4 dex above it.
- **The ceiling is in the variant only,** and it is the one that is partly circular, as stated in advance.
- **Noticed afterwards, not tested:** the gap between the two groups falls near g_c. Only 2 galaxies sit just above g_c, against 5–8 in neighbouring bins. That is too few to count, and it is not a finding.

**What it means.**
In plain terms: disks do not gather at the switch-off point, and many are much denser than it. The working law handles those dense centres by switching the extra pull off there, as before.

Not supported. A possible gap near g_c between faint and dense disks could be tested separately on a larger, more complete sample.

### Do evenly matched counter-rotating disks cancel?

**What the theory predicted.**
Rules were fixed in advance (exploratory, because the two-disk measurements had already been seen).

- **Russell's picture:** opposed spirals cancel when they are equal.
- **Translated:** in a galaxy with two star disks spinning opposite ways, the handed effect is weighted by how unequal the disks are, ε_eff = ε_h × I.
  - I is the brighter disk's share of the light minus the fainter disk's share.
  - Two equal disks (I = 0) should show no effect, and the effect should grow as one disk dominates.
- **"Cancellation" required three things:**
  - this scaled effect being different from zero;
  - the scaled model fitting better than the original constant one;
  - each galaxy's effect shrinking toward zero as its disks become equal.

**What we tested it with.**
The 17 MaNGA galaxies with two separated star disks from Chapter 7 (88 rings). Their light splits range from 51/49 to 72/28, so I runs from 0.01 to 0.44.

**What we found.**

- **The speed gap does depend on the light split.**
  - The scaled model fits better than the constant one (misfit 789.5 against 861.4), in 96% of resamples.
  - Its scale factor is −1.35 (95% range −1.57 to −0.30).
- **But the pattern runs the wrong way for cancellation.**
  - In the most evenly matched galaxies, the slightly brighter disk is often much faster. Every galaxy with I below 0.13 has ε ≥ 0, and four are at the top of the fitted range.
  - In the most unequal galaxies, the brighter disk is slower. Every galaxy with I above 0.2 has ε < 0.
  - The size of the effect does not shrink toward balance (rank correlation −0.18, where a positive one was required).
- **Variants:** with different assumptions about star motions, or without the drift correction, the reading is the same "cannot tell" or "not supported".

**What it means.**
In plain terms: equal disks do not cancel. Instead, the measured speed difference flips from favouring the brighter disk to favouring the fainter one as the disks become more unequal. That is not what HFT's handedness predicts in any version.

A likely ordinary cause, not tested: when two disks are nearly equal, which one counts as "brighter" is almost arbitrary, and separating two nearly equal components is hardest.

Cannot tell (by the rule); cancellation not seen. The trend is worth checking as a property of the measurement method, using simulated two-disk galaxies with known speeds, before reading anything physical into it. It also means part of the scatter in the earlier two-disk result (ε_h = −0.18 ± 0.15) follows the light split rather than being random.

**Chapter verdict:** None of the three Russell-inspired ideas finds support in the data:

- handedness does not hide in growing or decaying galaxies;
- disks do not gather at the switch-off point;
- evenly matched opposite disks do not cancel.

Two leads came out of the tests, both noticed rather than tested:

- a possible gap near g_c between faint and dense disks;
- a trend of the two-disk speed difference with the light split.

The mirror structure of the switch-off, and the four paired planes of an 8D rotation, remain available for John's 8D coupling rule.

## 13. Closing gaps in the Lagrangian: torsion, plane coupling, handedness

After the Lagrangian was drawn up with every fix marked (`docs/hft_lagrangian_current.png`), John brought a set of suggestions aimed at three of its "still missing" items:

- writing the switch-off in the theory's own terms;
- a rule for coupling the four planes of the 8D model;
- a term that produces handedness.

Each was turned into a test with rules written in advance (A, B, C). Test B is exploratory, at John's request.

### Can the switch-off be written in terms of torsion?

**What the theory predicted.**
Rules were fixed in advance. The suggestion was to key the switch-off to teleparallel torsion, the quantity that carries gravity in Clinton's framework, instead of to the Newtonian pull.

- **First, a derivation:** in a weak gravitational field, the torsion scalar comes out as exactly (pull)²/c⁴, derived symbolically.
- **So a switch-off linear in torsion,** W = 1/(1 + T/T_c), is exactly the switch-off already fitted from galaxies, W = 1/(1 + (g/g_c)²).
- **A switch-off in torsion squared** would be much steeper, a fourth power.
- **Which pull the torsion sees:** torsion belongs to the whole field, so the switch might respond to the total pull rather than the visible pull alone. Both were tested.

**What we tested it with.**
SPARC, 153 galaxies, scored on unseen galaxies exactly as in the earlier switch-key test. The check passed: the current model reproduced its published score (60.13).

**What we found.**

| Switch-off | Score on unseen galaxies | Reading |
|---|---|---|
| Linear in torsion of visible matter (= current) | 60.13 | — |
| Torsion squared | 64.75 (+7.7%) | Worse |
| Linear in torsion of the total field | 59.33 (−1.3%) | Equivalent |

- **Steepness:** left free, the data choose 1.72, close to the 2 that linear torsion gives.
- **Total field:** its threshold is about 1.5 times higher (3.48×10⁻¹⁰ m/s²), and its small gain comes from two galaxies.
- **Critical torsion:** T_c = 6.5×10⁻⁵⁴ m⁻². That corresponds to a length c²/g_c of about 12.7 billion parsecs, the size of the observable universe. This echoes the known coincidence between MOND's scale and the cosmic expansion rate (noted, not tested).

**What it means.**
In plain terms: the switch-off can be stated in the theory's own language, as "the extra pull turns off when torsion exceeds a critical value", with no loss against the data. The square in the fitted formula is what torsion naturally gives.

Supported: one "still missing" item is closed in its simplest form. Two points remain for the theory:
- the result assumes the extra field affects time and space equally;
- a frame-independent version needs the covariant form of teleparallel gravity.

### Does a "pitch inside a pitch" coupling of the 8D planes produce anything? (exploratory)

**What the theory predicted.**
Nothing; this was a scan. In the motor model, the primary rotating plane was tipped into the other planes at a rate ζ. Four families were run:
- two planes;
- a chain of four planes;
- a chain with all planes spinning;
- a chain with the planes spinning in tones 1:2:3:4.

Two outcomes were looked for: whether the extra dimensions start to matter, and whether the angle curve gains a handed part.

**What we found.**

- **With no tipping,** the published motor results are reproduced exactly.
- **Once the planes are tipped,** the extra dimensions start to matter: feedback along them changes timing by 1–16%, and much more in the spinning chains. This happens by construction.
- **A cos-like part appears** in the angle curve, growing roughly as ζ². It is clear from a tip rate of about 0.2–0.3 of the primary spin.
- **But reversing the direction of the tip gives exactly the same curve.** So the 0°/180° difference is an asymmetry between positive and negative feedback, not a left/right handedness, and it does not say which way the field points.
- **At strong coupling,** the spinning chains behave erratically.
- **Square-root behaviour** (β ≈ 0.5) cannot be tested in this model, which has no mass.

**What it means.**
In plain terms: tipping the planes into each other makes all eight dimensions matter, but it cannot make the field prefer one rotation sense. A coupling rule built only from rotations of the four planes will not produce handedness. The rule would need something tied to the primary spin's direction.

Exploratory; no galaxy claim. Useful as a constraint on John's coupling rule.

### What would a "gradient aligned with rotation" term do?

**What the theory predicted.**
Rules were fixed in advance. The suggestion was a coupling between the field's gradient and the local rotation (∂φ·Ω), so the field picks a "north/south" sense relative to the rotation. Two concrete forms were worked out and checked by integrating orbits:
- a particle form;
- a fluid form.

A data test would follow only if the term predicted a first-order handed effect on something already measured.

**What we found.**

- **The term acts like a magnetic force:** always at right angles to the motion, so it never changes orbital energy.
- **In a perfectly round field it vanishes.**
- **In a flattened galaxy's mid-plane,** its force is purely vertical, so circular speeds are unchanged. Speed changes on inclined orbits are identical for both senses of rotation.
- **It predicts no handedness in rotation speeds,** which fits every null result so far.
- **It does produce a first-order handed effect: a vertical offset.** Co-rotating and counter-rotating material are pushed to opposite sides of the mid-plane. A circular orbit with a push along its axis is literally a pitch.

**What it means.**
In plain terms: this is the first handedness term found that does not contradict any measurement so far, because it hides handedness in vertical structure, not in speed. It also answers "which way the field points": relative to each orbit's own rotation.

No data test now: no quantity in this study measures vertical offsets. The observations that would test it are:
- the heights of the two disks in edge-on counter-rotating galaxies;
- the mean heights of prograde against retrograde stars in the Milky Way;
- offsets of inclined rings.

Each also needs a value for the coupling strength κ.

### Addendum: the suggestion's exact formulas

The formulas in the original suggestion had been lost from the pasted text, so A and C used readings of them. John later supplied the exact forms, checked here.

- **The switch-off,** W = 1/[1 + (√|T_μT^μ|/T_c)²], is exactly the version the data supported. √|T_μT^μ| equals the pull divided by c², so T_c = g_c/c² ≈ 2.6×10⁻²⁷ m⁻¹.
- **The handedness term,** ℒ_dir = f(φ)·ε^{μνρσ}·∂_μφ·T_ν·Ω_ρσ, was checked symbolically. It is **identically zero** for a steady, rotating, axisymmetric galaxy in a weak field.
  - So this exact form has no effect on ordinary disk galaxies: neither speeds nor vertical offsets.
  - It could act only in bars, spiral arms, warps or mergers, or through relativistic corrections about a thousand times smaller.
  - The vertical offset found above belongs to the simpler reading tested in C.

### Can one teleparallel term be the whole working law? (a derivation)

**What we did.**
Worked out whether a single modification of teleparallel gravity, F(T), can replace the separate scalar field, its kinetic term and the switch-off.

**What we found.**

- **Yes, in the weak-field, spherical case.** In a weak field F(T) gravity obeys a MOND-type equation, and one F reproduces the working law exactly:
  - ordinary gravity above about 10⁻⁹ m/s²;
  - deep-MOND behaviour below.
  - The switch-off becomes simply where F′ reaches 1.
- **The Born–Infeld and logarithmic forms suggested by an external search go the wrong way.** Their F′ falls with torsion, where the law needs it to rise.
- **An obstacle:** the expanding universe's own torsion is about 9–26 times the switch threshold. A function of the total torsion would switch the extra pull off everywhere.
  - **The fix:** use only the spatial part of the vector torsion, relative to a rest frame. That removes the cosmic part exactly, but needs a rest-frame vector field, as relativistic MOND theories do.
- **An erratum found on the way:** the torsion scalar T is 2(pull)²/c⁴, not (pull)²/c⁴. The switch-off uses the vector form, which was correct, so nothing above changes.

**What it means.**
In plain terms: the extra pull need not be a separate field. It can be gravity itself, modified as a function of torsion. But the theory then needs a preferred rest frame to keep the expanding universe from switching it off. That is a concrete question for Clinton.

**Chapter verdict:** One gap is closed: the switch-off is "linear in torsion", matching the data exactly. Pure rotations of the 8D planes cannot produce handedness. A gradient–rotation term can, but it would show up as a vertical offset between oppositely rotating material, not as a speed difference. That points the handedness search to a new kind of observation.

### Do "reversed" Born–Infeld and logarithmic forms work? (exploratory, John's question)

**What we did.** Took the complement of each suggested form's slope so that it rises with torsion, as the law needs. This turns Born–Infeld into MOND's "standard" function and the logarithmic form into MOND's "simple" function. Each was scored on unseen SPARC galaxies.

**What we found.**
- **Reversed Born–Infeld:** passes the Solar System but fits galaxies clearly worse (held-out misfit 71.8 against 60.1).
- **Reversed logarithmic:** fits galaxies as well (59.3), but leaves an extra pull at Saturn about 1000 times the limit.
- **The working law is essentially the reversed-log shape plus the switch-off.**

**What it means.** Reversal gives the right direction but neither form works alone. The F(T) derived above stays the candidate.

### Does the field of a galaxy's surroundings explain the slow dwarfs? (Phase 3a)

**What we did.**
- **The idea:** in a theory of this type (and the f(T) candidate is one), a galaxy sitting in its neighbours' gravitational field loses some of its extra pull. This is the "external field effect".
- **The data:** we took each SPARC galaxy's external field as published by Chae et al. 2020, computed from a galaxy survey without using rotation curves.
- **The test:** whether those fields explain the seven slow dwarfs from Chapter 8.
- **Pre-registered.** Disclosed in advance: Chae et al.'s own fits for these dwarfs had already been seen.

**What we found.**
- **The surroundings help every dwarf, but are too weak for most.** Only 2 of 7 dwarfs are explained (D564-8, UGC 4483). The other five would need fields 6–56 times stronger than their surroundings supply. **Verdict: not supported as the explanation.**
- **Across all 153 galaxies, including each galaxy's external field improves the working law:** held-out misfit 60.13 → 58.73 (−2.3%), with a₀ rising to 1.05×10⁻¹⁰ m/s².

**What it means.** The slow dwarfs remain open; turbulence and tilt are the leading explanations. The external field effect itself is favoured by the data and comes automatically with the f(T) form.

### Solving the full field equation for disk galaxies (Phase 3b)

**What we did.**
- **The solver:** wrote and checked a solver for the f(T) candidate's field equation in disk galaxies. It matches exact test cases within 0.3%, and halving its grid changes results by under 0.5%.
- **The fit:** solved 134 SPARC galaxies on a grid of the two constants and refitted them. 19 galaxies were excluded because the mass model differed from SPARC's disk curve by more than 5%.
- **Pre-registered.**

**What we found.**
- **Fit: slightly worse than point-by-point.** Held-out misfit 64.45, against 63.07.
  - **The cause:** near a disk, the field strength includes the disk's own vertical pull, so the switch-off removes more extra pull in the inner disk.
  - The refit needs a larger a₀, 1.12×10⁻¹⁰ m/s².
- **Features: not explained.** The full equation makes the visible-matter bumps slightly stronger, not weaker; 20 of 35 predicted features have no counterpart.

**What it means.** The f(T) candidate survives but is slightly less successful than the point-by-point law. The weak features most likely come from the mass models.

**Exploratory follow-up: can a different switch-off fix it?** Three variants were tried:
- the switch keyed to the in-plane field;
- QUMOND, a different field-equation form;
- QUMOND with the in-plane switch.

**None fixes it.** All fit 2.7–3.0% worse than the point-by-point law on the same mass models (62.89).
- **Not the mass models:** our reconstructed mass models agree with SPARC's.
- **The cause** is mainly the extra pull itself: in any field equation, it responds to the total field near a disk.
- **How significant:** the total-misfit difference is not significant, but most galaxies (81–87 of 134) prefer the point-by-point law (sign test p = 0.0007–0.02).
- **The implication:** the data mildly favour a law that acts on the matter's motion, which gives the point-by-point relation exactly, over a field equation such as f(T). That is a question for Clinton.

## 14. Bitorsion: a twist that does not care about direction

Test B showed that tipping the 8D planes into each other produces an effect that depends only on whether two rotations are with or against each other, not on which way either one turns. John asked whether such a direction-free "bitorsion" could explain galaxies with two counter-rotating components without having to pick a direction.

In galaxy terms, bitorsion means each component feels the extra pull scaled by the share of the galaxy's mass rotating against it: g = g_N + (1 + κ_b·s)·W·√(g_N·a₀), with s the opposed share. Flipping every rotation changes nothing, so it does not conflict with the cosmic-direction limit. In a two-disk galaxy, the fainter disk sees more opposed matter than the brighter one, so the gap between them should grow with the imbalance. That is the pattern seen in Test 3 (Chapter 12).

Three steps were run in order, each with rules written in advance.

### Is the two-disk trend made by the fitting?

**What we tested it with.**
- Mock spectra for all 152 separated wedges of the 17 two-disk galaxies, in which both disks feel identical gravity.
- They were run through the identical separation and analysis pipeline, in three independent noise realisations.

**What we found.**
- **Mock gaps come back near zero:** median 1–4.5 km/s.
- **No trend with the light split:** rank correlations of +0.15, −0.08 and +0.35, against −0.74 in the real galaxies.

**What it means.**
In plain terms: the separation method does not create the trend. It is a real pattern in the measurements, though template mismatch and errors in the random-motion correction remain possible ordinary causes. This replaces the earlier "likely a measurement effect" with "not made by the fitting; cause unknown".

### Can one bitorsion strength fit all the data?

**What we tested it with.**
The strength κ_b, estimated three independent ways:
- from the two-disk gaps;
- from settled HI in counter-rotating early-type galaxies (ATLAS3D);
- from MaNGA counter-rotating gas after the turbulence correction.

**What we found.**

| Estimate | κ_b |
|---|---|
| Two-disk galaxies | +3.0 (at the edge of the pre-set range; about +5 on a wider range) |
| Settled HI (ATLAS3D) | −0.25 ± 0.28 |
| MaNGA counter-rotating gas | −0.54 ± 0.18 |

- **The two-disk sign is opposite to both gas estimates,** at 4.4σ and 4.9σ.
- **Two problems in my own code** were found and fixed during the run, and both are recorded in the report:
  - a calculation that returned an invalid number for strongly negative κ_b;
  - an estimate sitting at the edge of the pre-set range.

**What it means.**
In plain terms: in two-disk galaxies the disk surrounded by more opposed matter is faster, while counter-rotating gas is slower or unchanged. One direction-free twist cannot do both.

Inconsistent, no single bitorsion strength. It would need to act differently on stars and gas, which needs a reason from the theory.

### Does the predicted angle shape match the angle data?

**What we tested it with.**
- The bitorsion strength was fixed by the MaNGA counter-rotating gas, which comes out 0.036 dex slow.
- Its predictions at other angles were compared with MaNGA's 30–60°, 60–120° and 120–150° gas, settled polar HI, and polar rings.
- Two kinds of shape:
  - the simple "opposed share" (1 − cos θ)/2;
  - the angle curves from the 8D plane-tipping scan.

**What we found.**

- **Most of the 8D-derived shapes are rejected.** They predict a large slowdown at 90°, but the two settled polar early-type systems are faster than their aligned neighbours (3.1–3.6σ).
- **The simple opposed-share shape is "cannot tell"** (2.4–2.6σ tensions).
- **The MaNGA gas does not follow any smooth shape.** Its slowdown peaks at 120–150° (−0.079 dex) and falls back at 150–180° (−0.036 dex).

**What it means.**
In plain terms: no bitorsion angle shape matches the gas data. The unsettled MaNGA gas pattern is not one smooth function of angle.

No shape consistent. The rejections rest on two settled polar galaxies.

### Is the two-disk trend caused by template mismatch or by the random-motion correction?

**What we tested it with.**
Rules were fixed in advance.

- **Template mismatch:** mock galaxies with equal gravity in both disks, built from two different stellar libraries:
  - XSL, made from different real stars, in three noise realisations;
  - FSPS, in one.
  - The fit still used its usual templates, so real stars and templates disagree, as in real galaxies.
- **The random-motion (drift) correction:** the real data reanalysed with the correction scaled from zero up to three times its standard size, for both disks together and for each disk separately.

**What we found.**

- **Template mismatch does not produce the trend:** rank correlations of +0.23, −0.15 and +0.64 for XSL, and −0.03 for FSPS, against −0.74 in the real galaxies. One XSL realisation even shows the opposite sign.
- **The drift correction can wash the trend out, but only if it is about twice too small:**
  - with the correction at its standard size or weaker, the trend stays (−0.53 to −0.74);
  - doubled, it disappears (about −0.2), mainly when the brighter disk's correction is doubled.
- **The trend follows the light split, not the difference in the disks' random motions.** Controlling for that difference, the correlation with the light split stays at −0.70.

**What it means.**
In plain terms: neither the fitting nor imperfect templates create the trend. It could only be a correction error if the standard correction is about half what it should be, and even then the trend's tie to light is unexplained.

Template mismatch: ruled out. Drift correction: possible only with a factor-2 error. The trend remains a measured pattern with no identified ordinary cause. It could be settled by measured disk thicknesses, or by two-disk galaxies with resolved gas, which needs no drift correction.

### Thickness, a corrected formula, and two classic counter-rotating galaxies

**What we found.**

- **An error in the random-motion correction.** It had one sign wrong (+0.5·σ_R² where the Jeans equation gives −0.5·σ_R²), so every ring was over-corrected.
  - With the formula fixed, local handedness is ε_h = −0.25 ± 0.18 (95% range −0.51 to +0.18), still not detected.
  - The two-disk trend survives (ρ = −0.69).
- **Thickness and anisotropy can't be measured for these 17 galaxies**, so they were varied over generous physical ranges.
  - With the same physics for both disks, the trend survives every one of 72 settings (ρ from −0.79 to −0.42).
  - It weakens only if, in every ring, the brighter disk is given the largest possible correction and the fainter the smallest. Even then it overshoots into an opposite effect instead of vanishing.
- **NGC 4550 and NGC 3593** (Coccato et al. 2013) both have ionized gas rotating with their secondary disk.
  - Both are consistent with the standard correction.
  - Their published dispersions are only ranges, so they cannot exclude a doubled one either: cannot tell.
  - NGC 4550's two disks have measured thicknesses: the main one is razor-thin, the secondary thicker. The thicker, hotter disk is the slower one, as ordinary random-motion lag predicts.

**What it means.**
In plain terms: the correction formula had a mistake, now fixed. It changes the handedness limits a little but not the conclusions. The two-disk trend survives every reasonable assumption about the disks' thickness. It would take the brighter disk being at the physical extreme of thickness or hotness in every galaxy to explain it away.

The trend remains unexplained. Settling it needs two-disk galaxies with resolved cold gas, mapped at MaNGA's resolution.

### Does the ionized gas say which disk is right?

**What we tested it with.**
Rules were fixed in advance. In 8 of the 17 two-disk galaxies, the ionized gas is calm enough (intrinsic dispersion 33–55 km/s) to give a third, independent estimate of the circular speed. Each disk's corrected speed was compared with it.

- **If the correction were wrong,** a disk's offset from the gas would follow the size of its own correction.
- **If the disks truly differ,** the offset would follow the light split.

**What we found.**

- **Both patterns appear,** so by the rule it is "cannot tell".
- **The correction-size pattern is partly built into how I defined the statistic.** Both quantities contain the same corrected speed. This was spotted after the run and is disclosed; that half cannot be trusted.
- **The light pattern does not share that flaw, and it survives:** controlling for correction size, the brighter disk sits lower against the gas when the light is unbalanced (partial correlation −0.69).
- **Corrected stellar speeds generally run above the gas,** by 20–30%. So the gas, if anything, says the corrections are too large, not too small. That is the opposite of what a drift explanation of the trend needed.

**What it means.**
In plain terms: the gas does not rescue the "correction error" explanation, and the trend's link to light shows up again against an independent tracer. But this is 8 galaxies with warm gas, so it is a pointer, not proof. The decisive check is replication on new two-disk galaxies (about 147 candidates are public).

### Does the two-disk trend replicate in new galaxies?

**What the theory predicted.**
Rules were fixed in advance, before any new galaxy was downloaded. The trend's direction and strength were fixed from the original 17. "Replicated" required at least 20 new galaxies, a correlation of −0.3 or stronger, and a clearly negative scaled effect.

**What we tested it with.**
All 153 further counter-rotating-disk candidates from two published MaNGA lists, run through the identical pipeline with the corrected formula. None failed to download or fit, and 104 qualified.

**What we found.**

- **The trend replicates:** correlation −0.48 (p ≈ 10⁻⁷); scaled effect 95% range −2.15 to −1.07.
- **The brighter disk rotates more slowly than the fainter one,** by an amount that grows with how unequal they are. 66 of 80 unbalanced new galaxies show it.
- **The earlier hint of a sign flip in nearly equal pairs did not replicate** (7 of 17).

**What it means.**
In plain terms: this is now a solid, measured pattern in 121 galaxies, not a fluke of 17. No ordinary cause tested so far explains it, and no term in the current Lagrangian produces it. Standard handedness predicts the opposite sign. It is the strongest lead in the study for an effect that depends on counter-rotation, and it needs a term from the theory. It is not yet evidence for HFT specifically.

Replicated.

### Is the two-disk effect ordinary disk physics?

After an external search suggested ordinary explanations, three were tested with rules fixed in advance on all 121 galaxies:
- an error in the random-motion correction tied to disk thickness;
- a heated, thickened bright disk;
- one-sided ("lopsided") distortions.

**What we found.**

- **Inclination:** the effect is the same in more and less tilted galaxies. A thickness-driven correction error would be strongest face-on, and it isn't. Independent of inclination.
- **Heated host:** the reverse is seen. The brighter disk is usually the colder one, and more so the more unequal the disks.
- **Lopsidedness:** unrelated to the light split, and it does not remove the effect.
- **Exploratory, after the fact:** the effect is already present in the raw, uncorrected speeds. The brighter disk is slower in 81% of galaxies, and the fainter disk is usually the hotter one. Ordinary physics makes a hotter disk lag, not lead.

**What it means.**
In plain terms: the ordinary explanations offered do not account for it, and the raw data make the anomaly sharper. In two-disk galaxies the brighter, colder disk rotates more slowly than the fainter, hotter one. Either something about how the two blended starlight components are separated produces this, or it is a genuine dynamical difference. The next check compares our measurements with the published ones for the same galaxies, independently of our pipeline.

**Independent check.** No published per-component tables exist for the MaNGA samples, so galaxies decomposed by other teams were used instead: IC 719, NGC 3593, and SDSS J0748+4441, which is our 8138-6102, modelled there with three methods including orbit modelling. In all three unbalanced cases the brighter disk rotates more slowly, as in our data. Balanced cases (NGC 4138, NGC 4550) are neutral. One caution: for 8138-6102 the independent study finds the two disks' dispersions comparable, while ours makes the fainter disk much hotter. Our decomposition may inflate the weaker disk's dispersion, which weakens the "brighter disk is colder" result but not the speed pattern.

### Is the brighter disk simply the older one? (Phase 1d, star ages)

**What we did.**
- **The fit:** refitted all 121 two-disk galaxies with the unchanged pipeline, now recording each disk's star age. The refit reproduces every stored speed exactly.
- **The question:** whether the speed effect follows the age difference rather than the light split.
- **A pre-registered check on the ages:** the gas should rotate with the younger disk in at least 60% of galaxies.

**What we found.**
- **The age check failed:** 53% (46 of 87). With our coarse four-age templates, the ages are not reliable enough, so **the verdict is inconclusive** by the rule.
- **Descriptively:**
  - the brighter disk is usually older (88 of 121, p = 6×10⁻⁷), as the standard formation picture expects;
  - holding age fixed leaves the light-split effect almost unchanged (ρ = −0.46, p = 2×10⁻⁷);
  - holding the light split fixed removes the age effect (−0.12, p = 0.18).
- **Exploratory:** the ages behave sensibly where the two disks differ by more than 0.1 dex (about 60% pass). The failure comes from near-equal ages.

**Part 2 (closes 1d): finer, regularized ages.** All 121 galaxies were refitted with the full template grid (24 ages × 6 metallicities) and smoothed weights. The disk speeds were held fixed.
- **The age check improved but still failed:** 56% (49 of 87). **Phase 1d closes as inconclusive.**
- **The light-split effect is unchanged:** ρ = −0.46, p = 1×10⁻⁷ with age held fixed.
- **With the finer ages, age adds a separate, smaller effect:** the older disk is slower (−0.34, p = 0.0002), the sign ordinary physics expects. It cannot be confirmed, because the ages failed the check.

**What it means.** Age does not explain the two-disk effect. It may add a smaller ordinary part. The pattern tied to the light split stands at full strength.

### Could bitorsion act on stars only? (Phase 4)

**What we did.**
- **The idea:** a "stars-only" bitorsion, strong enough to explain the two-disk galaxies (κ_b ≈ +3), predicts that stars in galaxies with counter-rotating gas rotate faster in proportion to the gas share. That is about 14% for a typical gas-rich case.
- **The test:** stars in 89 counter-rotating-gas galaxies were compared with stars in 2,440 aligned-gas galaxies, all with HI measurements. Pre-registered.

**What we found.**
- **Contradicted.** The measured strength is −2.6 ± 1.2, 4.0σ below +3. Every variant is more than 3σ below.
- **If anything, the stars are slightly slower** with more opposed gas, not significant. That is the same sign as the earlier gas tests.

**What it means.** Bitorsion does not explain the two-disk effect, either as one strength or acting on stars only. The two-disk effect remains a measured pattern with no term.

**Chapter verdict:** A direction-free twist is a clean idea and fits the cosmic null, but the data do not support it as one effect. The two-disk galaxies and the counter-rotating gas need it with opposite signs, and no angle shape fits the gas.

One useful result came out of it: the two-disk speed trend is not made by the fitting method, nor by template mismatch. It would need the random-motion correction to be about twice too small. It is now the best remaining lead for anything that depends on counter-rotation, but no model yet fits it.

## 15. Checks from an independent once-over of the study

A review of the whole study ("Study once-over", reviewed in `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`) suggested seven changes. Each was fact-checked first, then pre-registered and run as approved.

### A symbolic gate before testing new terms

Adopted (`docs/SYMBOLIC-GATE.md`). Before any proposed term is run on data, it must be shown to act (non-zero field-equation contribution), to be new (not just a rescaled a₀), and to have its constants fixed or bounded.

### Is the two-disk effect a blending artefact? (items 1a, 1b)

**What we did.**
- **Radial profile:** the two-disk gap was profiled with radius over all 121 galaxies.
- **Three-component refit:** we tried to refit every measurement with a third, non-rotating (bulge) component.

**What we found.**
- **The three-component refit is not identifiable:** a free third component always runs to the broadest allowed dispersion.
- **The original fits had the same problem.** In **165 of 647 separated wedges (25%), in 65 of 121 galaxies**, one "disk" has a dispersion above 300 km/s or a speed above 450 km/s. These are not disks.
- **Removing them weakens the two-disk trend:**
  - ρ = −0.32, p = 0.002 (89 galaxies), against −0.52 before;
  - its size falls about fourfold;
  - the apparent concentration in the inner rings disappears.

**What it means.** The two-disk effect is real but modest, not the strong effect reported in Chapter 14. All earlier two-disk sizes (including bitorsion's κ_b ≈ +3) are overstated. The pipeline's separation rules need a plausibility limit.

### Is Phase 3b's point-by-point preference structural? (item 3)

**What we did.**
- **The test:** checked whether galaxies where the field equation and point-by-point predict the most different curves prefer point-by-point most. Pre-registered.
- **Also:** fitted point-by-point on the same coarse grid as the field equation, for fairness.

**What we found.**
- **Not structural:** no correlation (p ≥ 0.58) in any version.
- **Even galaxies where the two laws nearly agree prefer point-by-point** (56–68%).
- **The grid is not the cause:** point-by-point fitted on the same grid still wins.

**What it means.**
- The preference is real but global. The field equation's inner-disk loss forces a larger a₀ that slightly hurts every galaxy.
- The motion-versus-field reading stays "mildly favoured", for that reason, not as a clean disk-shape signature.

### Does pressure support explain the slow dwarfs? (item 4)

**What we did.**
- **Source check first:** read each slow dwarf's source paper. Three of the seven SPARC curves (CamB, KK98-251, UGC 4483) were already corrected for gas pressure support.
- **The correction:** applied a correction with σ = 8 km/s (bracket 6–10) to the other four. Pre-registered.

**What we found.**
- **Not explained:** 2 of 7 are within 0.5 dex of the global a₀ (D564-8 after correction; UGC 4483 already).
- **The corrections are small** (≤ 4 km/s).
- **Two extreme cases remain:** UGC 7577 (2.1 dex low) and CamB (3.4 dex low).
- **Exploratory:** with the measured external field added as well, 3 of 7 pass and two more come close.

**What it means.** The slow-dwarf problem narrows to two galaxies, UGC 7577 and CamB, which need galaxy-by-galaxy checks of distance, tilt and non-circular motions.

### Robustness of the bitorsion tests (item 2)

**What we did.**
- **Phase 4 again:** reran Phase 4 with control galaxies matched in mass, colour, concentration and size.
- **A lever-arm share:** tested whether the two-disk effect follows each disk's light weighted by radius (its angular-momentum share at a common speed) rather than the plain light split. Pre-registered.

**What we found.**
- **Phase 4 stands:** −1.8 ± 1.2, 3.5σ below the +3 needed.
  - But that +3 is itself overstated (item 1). At the reduced strength the cleaned data suggest (about +0.75), stars-only bitorsion is no longer excluded.
- **Lever-arm share:** slightly better than the light split on the cleaned data (p = 0.007 against p = 0.050), but the two variables correlate at 0.975. A hint, not a result.

### Do prograde and retrograde stars sit at different heights? (item 6)

**What we did.**
- **The prediction:** Chapter 13's only surviving handedness mechanism predicts that stars orbiting in opposite directions are pushed to opposite heights.
- **The measurement:** we compared their mean heights in APOGEE with Gaia-based distances, matched in sky position, metallicity and speed. Pre-registered.

**What we found.**
- **No offset:** −57 ± 78 pc for disk-like orbits.
- **The bound:** the handed vertical push is below 1.9×10⁻¹¹ m/s² (about 0.16 a₀).
- **Weak:** only 44 suitable retrograde stars.

**What it means.** A strong handed vertical term is excluded; a weak one is allowed. A tighter test needs many more counter-rotating disk stars.

### Comparing laws with distance, tilt and mass-to-light allowed to vary (item 5)

**What we did.**
- **The method:** each galaxy's distance, inclination and mass-to-light ratios were allowed to move within their published uncertainties (Gaussian priors), for every law alike. All key comparisons were re-scored on unseen galaxies. Pre-registered.
- **A check:** with them fixed, the code reproduces every earlier score.

**What we found.**
- **Misfits fall about twelvefold,** from about 60 to about 5 χ²/point. The median galaxy is now at 1.8.
- **Full field equation against point-by-point:** clearly worse, +48% (2.6σ, sign test p = 0.012), sharper than before.
- **External field:** its improvement disappears (+4.7%, 1.4σ); it was absorbing distance and tilt errors.
- **Switch-off steepness:** no longer pinned to n = 2; n ≈ 2–4 are all consistent, with the free fit at 3.3. "Linear in torsion" is allowed, not preferred.
- **MOND's RAR form:** 7.7% better in total (1.6σ), but more galaxies prefer the working law. Equivalent.
- **Best-fit constants (working law):** a₀ = 1.0×10⁻¹⁰ m/s², g_c = 4.0×10⁻¹⁰ m/s².

**What it means.** The clearest structural result is now the point-by-point preference, which favours a law acting on motion over a field equation of the f(T) kind. Two earlier positive results soften:
- the external-field improvement;
- the "linear in torsion" switch.

### A new variable sweep, and three quick candidates (Phase 12b)

**What we did.**
- **The sweep:** re-ran the Phase 12 variable sweep for the working law, with each galaxy's distance, tilt and mass-to-light allowed to vary within their uncertainties.
- **The calibration:** mock galaxies were used to make sure real scatter is neither hidden nor invented.
- **Three quick candidates:**
  - the external field galaxy by galaxy;
  - what drives the cleaned two-disk effect;
  - whether a single bitorsion strength fits.
- **Pre-registered.**

**What we found.**
- **a₀ is not the same in every galaxy, or the catalogue uncertainties are underestimated.**
  - The spread stays at about 0.4 dex (95%: 0.31–0.52), and the method was shown to recover known spreads.
  - It tracks no galaxy property.
  - In weak fields this is degenerate with mass-to-light, so the data cannot say which.
- **The switch-off is gentler than "linear in torsion".**
  - Galaxies prefer steepness n ≈ 1.0–1.25 at g_c ≈ 1.9×10⁻¹⁰ m/s². n = 2 is excluded in this fit.
  - The Solar System excludes n ≤ 1.0. So the allowed best, n ≈ 1.25, is about the gentlest switch the Solar System permits.
- **External field galaxy by galaxy:** no correlation with the measured environment (p = 0.84). With item 5, there is no remaining evidence for it.
- **Two-disk drivers:** the light split suffices; dispersion, age, inclination, pull, bulge and mass add nothing.
- **Bitorsion:** on the cleaned data the estimates no longer conflict (two-disk +1.9 ± 1.5, gas −0.25 and −0.54, stars −1.8). Not detected rather than inconsistent.

**What it means.**
- **For Clinton,** two concrete numbers: a switch-off steepness near 1.25 (not 2), and an a₀ that is either not universal or masked by mass-to-light uncertainty.
- The external field and bitorsion both drop to "not detected".

## 16. Closing the gaps left by Chapters 12–15

A sweep of Chapters 12–15 found eight things not yet tried. All eight were pre-registered and run.

### Is the a₀ spread really mass-to-light? And what drives it? (gaps 1, 2)

**What we found.**
- **Not mass-to-light.**
  - The spread is just as large in the 35 gas-dominated galaxies (0.42 dex), where the stars hardly matter.
  - Mock galaxies show mass-to-light would need to scatter by a factor of 4 to produce the full-sample spread. Even then it would give only half the spread seen in gas-rich galaxies.
- **The one significant driver is a data property.**
  - Galaxies with more measured points have higher a₀ (p = 0.0001).
  - Quality flag, galaxy type and inclination lean the same way without passing the threshold.
  - Environment, gas fraction, distance and sky direction show nothing.

**What it means.** The a₀ spread is most likely in the data: distances and tilts worse than stated, or resolution effects. It is not likely a real variation of a₀, though that is not proven.

### How steep is the switch-off, really? (gaps 3, 4, 5A)

**What we found.**
- **On unseen galaxies,** gentler switches score 6–8% better than n = 2. Every training fold picks n between 0.95 and 1.34. But galaxy by galaxy the difference is not significant. **Suggestive, not confirmed.**
- **A sourced Solar System limit** (Iorio 2010): extra pull below about 10⁻¹⁴ m/s² at Saturn and 10⁻¹⁵ at Mars. This is tighter than the figure used until now.
  - n = 1.0 is excluded;
  - n = 1.25 is marginal;
  - n ≥ 1.5 is safely allowed.
- **The Milky Way,** which was in none of the fits, prefers n = 2 with the higher g_c.
  - χ²/point is 0.95 with the constants a₀ = 1.0×10⁻¹⁰ and g_c = 4.0×10⁻¹⁰ m/s², with nothing refitted.
  - Every gentle, low-g_c version scores 6–10.

**What it means.**
- The "n ≈ 1.25" result of Chapter 15 is withdrawn as a preference.
- Steepness from about 1.5 to 3 is allowed.
- "Linear in torsion" (n = 2) with a₀ ≈ 1.0×10⁻¹⁰ and g_c ≈ 4.0×10⁻¹⁰ m/s² is fully acceptable. It is the only version tested that also fits the Milky Way well.
- No version reproduces the Milky Way's steep outer decline.

### Does a gentler switch rescue the full field equation? (gap 5B)

**No.** With n = 1.25 the field equation is still worse than point-by-point:
- +3.1% with catalogue values fixed;
- +56% with distance, tilt and mass-to-light free;
- 85–90 of 134 galaxies prefer point-by-point (p = 0.002 and 0.00009).

The point-by-point preference has now held for every field-equation form and every switch shape tested.

### The two-disk results, redone cleanly (gaps 6, 7, 8)

**What we did.**
- **Recomputed on cleaned measurements:** every earlier two-disk result.
- **Tested the cleaning cut-offs:** how the trend depends on them.
- **Refitted all 170 candidate galaxies** with physical limits built into the fit.

**What we found.**
- **The refit agrees with the cleaning.** The unphysical wedges do not become clean two-disk fits; they pin at the limits and are excluded.
- **The two-disk effect:**
  - strong in the original 17 well-resolved galaxies (ρ = −0.75, p = 0.0005);
  - weak in the 78 new ones (ρ = −0.20). The pre-registered replication rule now reads **"partly"**, not "replicated".
  - Pooled: ρ = −0.26 (p = 0.010).
- **It fades as the cleaning tightens:** ρ from −0.32 at the cut-offs used to −0.19 (p = 0.09) at the strictest.
- **Local handedness tightens** to **−0.33 to +0.15** (95 galaxies). Not detected.
- **Withdrawn:** "the brighter disk is usually colder". It came from the bad wedges.
- **Downgraded:**
  - "independent of inclination" is now "cannot tell";
  - "not explained by lopsidedness" is now "mixed".

**What it means.** The two-disk effect is real in the best-resolved galaxies and unconfirmed elsewhere. It needs well-resolved two-disk galaxies outside the original 17 to be settled.

## 17. Three tests in new territory: star heights, weak lensing, wide binaries

Each was pre-registered, with a symbolic-gate check first (Chapter 15).

### Do prograde and retrograde stars sit at different heights? (Gaia DR3)

**What we did.** Repeated the Chapter 15 height test with Gaia's own radial velocities: 4,104 disk-like retrograde stars, where APOGEE had 44.

**What we found.**
- **No detected offset:** −16 ± 8 pc (2σ). It is carried by the northern sky only, which points to the disk's known asymmetries, not a handed force.
- **The bound is seven times tighter:** any handed vertical push is below 2.8×10⁻¹² m/s², about 2% of a₀.

**What it means.** The only handedness mechanism that survived every speed test (Chapter 13) is now limited to a very weak effect.

### Does the law predict weak lensing, far beyond rotation curves?

**What we did.**
- **The data:** published weak-lensing measurements (Brouwer et al. 2021) trace the pull around galaxies at 10 to 1,000 times weaker accelerations than rotation curves reach.
- **The test:** the working law was compared with them using its rotation-curve constants, with nothing adjusted.
- **The assumption:** light bends in the same potential that moves matter.

**What we found.**
- **For disk galaxies it works with no adjustment.**
  - The law matches the lensing signal (p = 0.60).
  - Lensing gives a₀ = 8.4×10⁻¹¹ m/s², against 8.35×10⁻¹¹ from rotation curves.
- **For the whole isolated sample it fails** ("inconsistent" by the rule). Bulge-dominated and red galaxies need about 2.2 times more pull (a 4–4.5σ difference).

**What it means.**
- This is the first confirmation of the law in a regime it was never fitted to, for the kind of galaxy it was built on.
- The early-type excess is either unseen hot gas, or underestimated stellar masses, or a real dependence on galaxy type that the law lacks.

### What does the law predict for wide binary stars?

**What we did.** Worked out the law's prediction for pairs of stars thousands of astronomical units apart, under three readings of which pull the law responds to. The predictions were compared with published measurements. Those measurements disagree with each other: one group finds orbits about 20% faster than Newton, another finds none.

**What we found.**
- **"The pair's own pull only" is excluded by every published result.** It predicts orbits 40–65% faster than Newton.
- **No reading matches either group completely.**

**What it means.** A real tension inside the law.
- Galaxies show no evidence that their surroundings' field matters (Chapters 15–16).
- Yet star pairs inside the Milky Way cannot follow the law on their own pull alone.
- The theory must say how a small system inside a larger one behaves. Either the extra pull acts only on galaxy-scale rotation, or an external field effect exists that our galaxy tests could not see.

### Does light bend like matter falls? (exploratory, John's question)

**What we did.**
- **The lensing efficiency:** measured how much of the law's extra pull light feels, using the lensing data with rotation-curve constants fixed.
- **Two follow-ups, assuming the answer is yes:** whether the early-type excess also appears in rotation curves, and whether lensing can test the external field effect. Pre-registered.

**What we found.**
- **For disk galaxies, light feels the full extra pull:** η = 0.96 ± 0.10 (1 = light bends like matter falls; 0 = light feels only visible matter).
  - This answers question 3 with data, for disks.
  - Early types show *more* lensing than predicted (η ≈ 1.45), the 2.2× excess.
- **Rotation curves show the same early-type excess** (+0.33 ± 0.11 dex, against +0.37 in lensing), but only with each galaxy's distance, tilt and mass-to-light free. With them fixed, there is none. Fragile.
- **Lensing cannot test the external field effect:** galaxies near neighbours show more lensing (+0.14 dex at low pull), because of the neighbours' own mass.

**What it means.**
- Whatever makes the extra pull must also bend light. A pure "modified inertia" (a force on matter only) is excluded for disks.
- The remaining candidates are field theories that reproduce the point-by-point relation more closely than the field equations tested so far.
- The galaxy-type question is open on both fronts; the wide-binary tension is unchanged.

## 18. The helix field as geometry, and the cosmic background as its reference

Two ideas from John, planned together (`docs/COMBINED-PLAN-MAGNETIC-AND-COSMIC-FRAME.md`):
- the helix field as a "magnetic" field matter lines up with and light does not;
- the rest frame not as a break of relativity, but as what makes teleparallel gravity matter.

Steps 1–3 done (`phase2-fT/STEPS-1-3-REPORT.md`).

**What we found.**
- **A field that acts only on matter cannot produce the measured lensing.**
  - The gravity of the field's own energy bends light at most a millionth as much as observed.
  - Its coupling to the electromagnetic field bends no light at all.
  - So HFT's extra pull must be part of spacetime's geometry (as in the f(T) candidate), or couple to light directly.
- **The cosmic background can be the reference without any extra field.**
  - For an expanding universe containing a galaxy, the frame-independent twist quantity T_μT^μ contains both the cosmic expansion (9H²) and the galaxy's own pull.
  - Measuring the local twist against the cosmic part compares the galaxy's pull with the universe's own scale, 3cH.
  - This rests on one open assumption: that the cosmic background term persists inside bound galaxies.
- **The constants sit at that scale:**
  - a₀ is 0.12–0.15 of c·H₀ (close to the often-quoted 1/2π);
  - g_c is 0.2–0.6 of it.

**What it means.** John's reading removes the "relativity break" the f(T) candidate seemed to need. And it makes a prediction with no free parameter: galaxies at redshift 1–2 should rotate faster at the same visible mass (log v higher by 0.06 at z = 1, 0.12 at z = 2). That is the next step.

### Do the constants grow with the expansion rate? (step 4)

`phase2-fT/STEP4-REPORT.md`; pre-registered.

**The test.**
- **Data:** 100 massive disk galaxies at redshift 0.6–2.5 (RC100, Nestor Shachar et al. 2023). Their table was transcribed by hand and checked against the paper's text.
- **What was compared:** for each galaxy, the dark-matter fraction the working law predicts, against the one the authors measured.
- **How:** the constants were scaled as a₀, g_c ∝ E(z)^p, with E(z) = H(z)/H₀. p = 0 means fixed constants; p = 1 means John's cosmic-frame reading.

**What we found.**
- **The constants do not grow with the expansion rate.**
  - Best p = 0.07 (−0.00 to 0.15).
  - p = 1 is excluded at 11.6σ: 4.7σ in the lower half of the redshift range and 11.4σ in the upper half.
  - Pre-registered reading: **"the constants are fixed."**
- **With today's constants and nothing refitted, the law matches the high-redshift dark-matter fractions** (χ²/dof ≈ 1.2). With constants ∝ H(z), it predicts about 0.2 more apparent dark matter at z ≈ 2 than is seen.
- **Exploratory checks:**
  - **A uniform calibration error could rescue p = 1:** RC100's visible masses would have to be too high by about 0.16 dex.
  - **But letting the overall level float** (so any such constant error cancels) still gives p = 0.02 ± 0.25, with p = 1 disfavoured at 3.8σ. RC100 by itself prefers constants within 5% of today's.
  - **Only a redshift-dependent mass error of about 0.2 dex could undo it.**
- **Published Tully–Fisher evolution** (reported, not scored):
  - Übler et al.'s same-survey change from z ≈ 0.9 to 2.3 goes the opposite way to the prediction (+0.17 ± 0.06 dex in mass at fixed speed, against 0 to −0.31);
  - the offsets from z = 0 point the predicted way but compare different regimes.
- **This agrees with what we had read before the test:** Milgrom 2017, and a 2008 test of a₀ ∝ cH.

**What it means.**
- **The link to the *changing* expansion rate is excluded.** Chapter 18's construction, as written, fails: it measures the switch-off against the local cosmic torsion 3cH(z).
  - Per the plan, the next steps build on plain f(T), with the reference frame as an ingredient again.
- **John's broader idea is not excluded:** that the cosmic background sets the scale. A reference that does not change with time would agree with the data. The natural one is the cosmological constant's part of the expansion.
  - a₀ is 0.154 of c·H₀√Ω_Λ, close to 1/2π = 0.159. That was noticed after the result, so it is a coincidence, not evidence.
- **The working law passed a new regime:** the high-redshift dark-matter fractions, with nothing adjusted.

### A cosmic reference that does not change with time (step 4b)

`phase2-fT/STEP4B-REPORT.md`; pre-registered. John asked to look at this first.

**The idea.** A bound galaxy does not take part in the expansion driven by the universe's matter. It does still feel the cosmological constant Λ, which is present everywhere. So the reference would be the Λ part of the expansion, H_Λ = H₀√Ω_Λ, which never changes.

**What we found.**
- **The exact calculation works cleanly.** For a single mass in a universe with Λ (the Schwarzschild–de Sitter spacetime), the torsion invariant is exactly the cosmic term −9H_Λ² plus the local pull, and nothing else.
  - The switch-off therefore compares each system's pull with 3cH_Λ ≈ 1.6×10⁻⁹ m/s². That reproduces today's law and leaves the Solar System unchanged.
  - Nothing changes with time, which agrees with step 4.
  - It also removes a small term (2Φ/c²) that step 2's approximate form contained, for any bound object.
- **The torsion itself does not choose the reference.** For a mass in an expanding universe, the invariant takes whatever expansion rate the local spacetime has, and that choice depends on two assumptions:
  1. **A bound region feels Λ but not the matter-driven expansion.** This is the Einstein–Straus picture in GR, an idealisation.
  2. **The field equations select the "expanding" tetrad (the freely falling family).** A static one gives no reference at all. Not yet checked.
- **The 1/2π match is not evidence.** a₀ = 0.142–0.184 × c·H_Λ, which includes 1/2π = 0.159. But a band as wide as our measured spread would contain some "simple number" 59% of the time by chance.

**What it means.**
- **John's cosmic-reference idea survives in this form,** and it is cleaner than the H(z) version.
- **It predicts nothing new inside galaxies:** there it is the same as fixed constants.
- **Its testable consequences:**
  - no effect of motion relative to the CMB (step 8 should find nothing);
  - possibly larger effective constants beyond a galaxy's bound region (about 1 Mpc), which weak lensing could probe, though neighbouring galaxies make that hard.
- **The remaining theory question:** whether the field equations select the expanding tetrad.

### Does the field equation allow that "expanding" tetrad? (step 4c)

`phase2-fT/STEP4C-REPORT.md`; pre-registered.

**The check.** In teleparallel f(T) gravity, extra equations decide which tetrads (sets of reference directions) are allowed. We tested both tetrad types around a mass in a Λ universe, with self-checks of the method first.

**What we found.**
- **The expanding tetrad is not allowed.** The extra equations fail by the full size of their own terms, whatever function is used. The failure is structural: it comes from space expanding while the galaxy's own field changes with radius.
- **The static tetrad is allowed,** and it carries no cosmic term. In it, the twist quantity is simply the galaxy's own pull, (g/c²)², with Λ corrections of about 10⁻⁵.

**What it means.**
- **Step 4b's time-independent reference is not what the equations do.**
- **They solve the original problem more simply.** Around a bound mass, the cosmic twist that switched the extra pull off everywhere in Phase 2 is simply absent from the allowed tetrad.
  - No rest-frame field and no cosmic reference are needed. Chapter 13's torsion form of the switch-off works as written.
  - The constants are plain constants, which agrees with step 4.
- **John's cosmic-frame idea survives in a different role.** On cosmic scales the expanding tetrad is allowed, and there the cosmic twist switches the extra pull off. So the cosmic background decides *where* the extra pull operates (inside bound systems), not how strong it is. This is close to John's picture: small bound systems don't feel the cosmic background; the universe at large does.
- **Open:**
  - how the tetrad changes from static to expanding between a galaxy and the cosmic flow;
  - whether that switches the extra pull off beyond a galaxy's bound region (about 1 Mpc), which is a possible lensing test.

### Can "lining up" set how strongly matter produces the extra pull? (steps 5–7)

`phase2-fT/STEP5-REPORT.md`, `STEPS-6-7-REPORT.md`; pre-registered.

**What we tested.** The surviving part of John's "magnetic" idea: that matter's alignment sets how much extra pull a system produces. Four options:
- all mass (today's law);
- ordered motion;
- rotation;
- "collective" (a system needs many bodies).

**What we found.**
- **First, a correction to the Lagrangian (step 5).** We worked out how light bends in the f(T) framework.
  - **If the extra pull is built from the torsion scalar T,** light bends exactly as matter falls (η = 1).
  - **If it is built from the vector quantity T_μT^μ** (which Chapters 13 and 18 used for the switch-off), the extra pull acts on matter but light never sees it (η = 0, excluded by the measured 0.96 ± 0.10).
  - **So the switch-off must be written with T.** For rotation curves the two are identical, so no earlier result changes.
- **Alignment can only weight the source, not act where the pull is felt.** A factor applied at the field point would leave empty space, where lensing is measured, with no extra pull.
- **"Lines up through motion" and "lines up through rotation" are excluded (step 6):**
  - non-rotating dwarf spheroidals would have essentially no extra pull (8.8× too slow in median, against 1.75× for today's law);
  - a star pair's orbit is perfectly ordered, so it would get the full extra pull that every published wide-binary result excludes.
- **"Collective" survives only conditionally (step 7).**
  - If Banik et al. 2024 are right (star pairs are Newtonian), no setting works: pairs need the threshold N₀ ≥ 2,600 bodies, but the faintest dwarf (Segue 1, about 700 stars) needs N₀ ≤ about 360.
  - If Chae's low-pull results are right, N₀ ≈ 7–18 works.
  - It has a free parameter and no proper field-theory form.

**What it means.** The "lining up" idea does not work as formulated. Its only surviving form is a rule for few-body systems, which re-describes the wide-binary dispute rather than explaining anything new. That points back to the open question from Chapter 17: a rule for small systems inside larger ones.

### Does motion relative to the cosmic background matter? (step 8)

`phase2-fT/STEP8-REPORT.md`; pre-registered.

**What we found.**
- **No effect.**
  - The 0.35 dex sky pattern in a₀ points 73° away from the CMB dipole; its component along that direction is 0.10 ± 0.10 dex (p = 0.32).
  - For 107 galaxies with Cosmicflows-4 peculiar velocities, a₀ does not track speed (ρ = 0.04, p = 0.71).
- **This agrees with step 4c's prediction.**
- **But the test is weak.** An alternative in which each galaxy's own motion acts like an external field would shift a₀ by only about −0.16 dex per 1000 km/s, inside the measured range (−0.43 to +0.77).

### Does the extra pull switch off at the edge of a galaxy's bound region? (lensing, 1 Mpc test)

`phase2-fT/EDGE-LENSING-REPORT.md`; pre-registered.

**The question.** Step 4c implies the extra pull is on inside bound systems and off in the cosmic expansion. The natural place for the switch is the edge of each galaxy's bound region: 0.35–0.65 Mpc using the cosmic matter density, or 0.65–1.2 Mpc using the baryon density. Beyond that edge, the lensing signal would fall about 100× to the visible mass alone.

**The data.** Lensing around isolated galaxies (Brouwer et al. 2021) at radii from 0.035 to 2.6 Mpc, in four mass bins, plus the spectroscopic GAMA sample.

**What we found.**
- **No edge.**
  - Beyond 0.3 Mpc the signal is 150–200× above what an edge allows. That holds at 13–17σ even if half of it came from neighbouring galaxies.
  - GAMA excludes both edge versions (Δχ² = 12–17).
  - **Any switch-off must lie beyond about 2 Mpc** for a 6×10¹⁰ M☉ galaxy.
- **Inside 0.3 Mpc the test could not tell either way,** as the pre-registered power check found beforehand.
- **A sharp edge causes a numerical artefact** (a spike just inside the edge). A disclosed robustness check that averages over each radial bin gives the same readings.
- **The signal beyond 0.3 Mpc is about 30–35% above the law,** which is the satellite contamination the authors estimated.

**What it means.** The change from "extra pull on" to "off" cannot happen at the bound-region edge. If it happens at all, it is further out, gradual, or not set by the expansion locally. Step 4c's picture needs this extra condition.

### Does it switch off at the turnaround radius? And what rule do wide binaries follow? (two threads)

`phase2-fT/TURNAROUND-AND-EFE-REPORT.md`; pre-registered.

**Thread A: the turnaround radius.**
- **The idea.** Step 4c's equations imply the extra pull must be off wherever space expands. The natural boundary is the turnaround radius, where infalling matter gives way to the cosmic flow. Computed with the law's own pull, it is 0.9–1.5 Mpc for these galaxies.
- **What we found.**
  - **A sharp switch-off there is excluded:** the lensing signal beyond it is about 10σ too strong, even allowing half of it to come from neighbours.
  - **A gradual switch-off reaching zero only at about 2–3 Mpc** is marginally disfavoured, not robustly.
- **What it means.** Any switch-off must be gradual and extend past the reach of the data (2.6 Mpc).

**Thread B: the rule for small systems inside larger ones.**
- **The idea.** HFT's f(T) field equation has the same form as AQUAL. That form contains a definite external-field rule: a small system inside a strong outside field feels an extra pull set by the *outside* field, and it depends on direction.
- **What we found.**
  - For wide binaries near the Sun, the rule predicts about 1.35× Newton on average (published constants): 1.58× along the Galaxy's field and 1.25× across it.
  - That agrees with all three low-pull Chae results and is excluded by Banik et al.'s Newtonian result (12.7σ).
  - With the profiled constants one Chae point is 3.5σ off.
- **What it means.**
  - The theory now has a derived rule for small systems inside larger ones, and the wide-binary dispute tests it directly.
  - **A sharper test is possible:** wide binaries aligned with the Galactic field should show more extra pull than those across it.

### Four consequences of the external-field rule and the law's reach

`phase2-fT/FOUR-TESTS-REPORT.md`; pre-registered.

**What we tested.** The new external-field rule, and how far the law's pull reaches, in four places. A new solver for the full equation was checked against published values first (within 5%).

**What we found.**
- **The Local Group's turnaround radius is predicted 2× too large:** 2.05–2.31 Mpc against the measured 0.96 Mpc. Matching it would need 20× less visible mass.
- **Dwarf satellites get worse with the rule:** the median miss grows from 3.7× to 9.3×.
- **The Solar System rules the rule out.** The Milky Way's field should distort the Sun's gravity slightly (a "tide" on the planets). For this law it comes out about 16 times larger than Cassini allows (5×10⁻²⁶ against (3 ± 3)×10⁻²⁷ s⁻²). The cause is that the working law is MOND's "simple" form, which is known to fail this test.
- **Wide binaries, solved in full, still match Chae's results** (1.32–1.34× Newton) and contradict Banik's.

**What it means.**
- **As it stands, the f(T) form with the working law fails the Solar System by about 16σ,** even though it suits Chae's wide binaries.
- **Two ways out:**
  - **a steeper switch-off** (μ reaching 1 faster above about 2a₀), a quick test with the new solver;
  - **a field equation that is not AQUAL.** Phase 3b already found the AQUAL equation fits galaxies worse than the point-by-point law, and the Solar System tide is absent in "modified inertia" versions. But lensing requires the extra pull to bend light, which pure modified inertia does not.
- **Reconciling these is now the central question for the theory.**

### Can a steeper switch-off save it? (no)

`phase2-fT/STEEP-SWITCH-REPORT.md`; pre-registered.

**What we tested.** 140 combinations of where the switch-off acts and how sharp it is. For each: the galaxy fit (153 galaxies) and the Solar System tide (with the validated solver).

**What we found.**
- **No combination that fits the galaxies passes Cassini.**
  - The best-fitting ones give a tide about 10 times too large.
  - Over the range Chapter 16 allowed, the tide is 2.9–6.0×10⁻²⁶ s⁻², and it grows as the switch gets sharper.
- **The combinations that do pass Cassini fit the rotation curves far worse than acceptable:** more than 100 times the acceptance margin.
- **The sharpest switches make the law unphysical:** the pull would fall as mass rises.
- **One rule in the pre-registration was corrected (disclosed):** it was one-sided, but the tide can come out with the opposite sign. The corrected rule gives the same answer.

**What it means.**
- **With the working law's shape, an AQUAL-type field equation cannot fit both galaxies and the Solar System.**
- **The way forward is a field equation that responds more locally,** so the Galaxy puts no tide on the planets. It must still bend light like matter falls, and also handle wide binaries, dwarfs and the Local Group.

### Would a different shape of the law work? (exploratory; no)

`phase2-fT/SHAPES-EXPLORATION-REPORT.md`; plan fixed in advance.

**What we tested.** Fourteen different shapes for how the law moves from the deep regime to Newton, including MOND's standard forms and McGaugh's RAR form. Each was scored against eight earlier findings.

**What we found.**
- **No shape passes even the galaxy check:** none fits the 153 galaxies as well as the current law. The closest, McGaugh's RAR form, is 12 units worse against a margin of 6.
- **Rotation curves need a gentle transition; Cassini needs a sharp one.** The four shapes sharp enough for Cassini fit galaxies 1,500–2,000 units worse.
- **Under the AQUAL-type equation,** the shapes that pass Cassini predict ordinary Newtonian wide binaries (Banik's camp). The only shape matching Chae's binaries fails Cassini and the planets' orbits.
- **The current law itself cannot fit both SPARC and the Milky Way with one set of constants.** Its SPARC-best setting fits the Milky Way at 6.1 per point; its Milky Way setting is about 100 units off on SPARC. No shape fixes this.

**What it means.**
- **Both AQUAL-type routes are now closed** for the shapes tested: a steeper switch, and a different shape.
- **The remaining route is a local field equation,** which is automatically safe with Cassini. It still has to explain the SPARC–Milky Way difference, wide binaries, the dwarfs and the Local Group.

### Is the Milky Way really at odds with the other galaxies? (no)

`phase2-fT/MW-TENSION-REPORT.md`; pre-registered.

**What we tested.** Whether the Milky Way's preference for different constants is real, or normal galaxy-to-galaxy variation. Checked with two Milky Way rotation curves and two models of its visible mass.

**What we found.**
- **The Milky Way is an ordinary galaxy for this law.**
  - Its own a₀ lies well inside the spread of the 153 SPARC galaxies (within half a standard deviation, in every version).
  - With SPARC's best constants, its rotation curve is matched to about 3–5%, better than 85–90% of SPARC galaxies.
- **The apparent conflict came from two things:** the Milky Way's very small error bars, and holding its stellar mass fixed. Allowing the stellar mass to move within its usual uncertainty removes it.
- **The earlier "the Milky Way prefers a sharper switch at g_c ≈ 4×10⁻¹⁰" (Chapter 16) depends on that fixed stellar mass,** and is not robust.

**What it means.** One item is crossed off the list a local field equation must explain.

### A simple local force law (step L1)

`phase2-fT/L1-REPORT.md`; pre-registered.

**What we tested.** A law where a system's internal pull is boosted according to the *total* Newtonian pull at that point, including any outside field. Nothing is summed over the surroundings.

**What we found.**
- **It passes the Solar System** (no Galactic tide; planets fine).
- **Its external-field effect makes the dwarf satellites 2.7× worse.** It also makes galaxies in measured environments much worse, if those environment fields are taken as Newtonian. If they are "observed" fields, there is no effect.
- **Wide binaries:** 1.55–1.67× Newton (Chae's camp with SPARC's best constants).
- **A naive version,** where every body feels the law separately, breaks the Solar System: the planets would drift away from the Sun.
- **A method problem was found and fixed.** The galaxy fits depended slightly on the order in which they were run, by up to about 30 units of the acceptance scale. Rerun with a fit that doesn't depend on order, no earlier conclusion changes.

**What it means.**
- **The trouble is the external-field effect itself, built either way.** Chae's wide binaries need one; the dwarf satellites and galaxies in environments get worse with one; without one, wide binaries come out far too fast.
- **This three-way conflict is now the sharpest open problem.**
- **Two loopholes to check first:** what the environment fields really measure, and whether the faintest dwarfs are in equilibrium.

### The two loopholes (checked)

`phase2-fT/LOOPHOLES-REPORT.md`; pre-registered.

**What we tested.** Two loopholes in step L1's result:
- what the environment fields of Chae et al. actually measure;
- whether the dwarfs that hurt the law are out of equilibrium.

**What we found.**
- **The environment fields are the *full* outside pull** (computed with dark matter included), not the Newtonian part. That is the reading under which the galaxies are unaffected. The robust fits give +0.1 acceptance units, and +0.3 with the upper e_env.
  - **One weakness:** if the outside field lies along each disc's pull (the extreme orientation), the fit gets worse: +27 units, or +11 with SPARC's best constants.
- **Dwarfs:** keeping only dwarfs that are massive, have reliable dispersions and are safe from tides, the outside field makes them only ×1.39 worse. That is inside the pre-set limit of 1.5.
  - **Caveat:** the dwarfs counted as unsafe from tides are exactly the ones where the outside-field effect is largest, so this cannot separate "out of equilibrium" from "the effect is wrong".

**What it means.**
- **The local force law survives L1, weakly.** It is the only form still standing: the AQUAL form fails Cassini.
- **Still open:** each galaxy's field direction, a proper tidal calculation, and a 2× mass shortfall in the dwarfs even without any outside field.

### Can the local force law come from a real theory? (step L2)

`phase2-fT/L2-REPORT.md`; pre-registered; theory exploration.

**What we tested.**
- Whether the local force law is itself consistent: whether it conserves energy and momentum.
- Whether any of three kinds of theory can produce it: modified inertia, a vector field (aether), or a local f(T).

**What we found.**
- **The law does not conserve energy when an outside field is present.**
  - In a wide binary inside the Milky Way's field, it pumps the orbit apart within about 10 million years, in every orientation tried.
  - A control version that conserves energy keeps the binary bound.
  - Planets and disc stars are unaffected.
- **Making it energy-conserving brings the Galactic tide back,** at the same size as AQUAL's: about 5×10⁻²⁶ s⁻², excluded by Cassini.
- **Modified inertia** (in its simple form) makes the Sun and the planets fall differently, which is excluded.
- **The aether theory and every local f(T) reduce to the AQUAL type,** so they inherit its tide.

**What it means.**
- **No theory class produces a local law that conserves energy, has an outside-field effect and leaves no Galactic tide.** In every form we computed, those three conflict.
- **The local route has no field-theory realisation yet.** This is now a main open problem alongside large scales.
- **Remaining ideas (untested):** an extra field that is screened where gravity is strong, or laws that are non-local in time.


## 19. Theory exploration: the Planck scale as reference, or as one step in time

> **THEORY EXPLORATION.** Not a pre-registered test; no data compared. `planck-exploration/PLANCK-EXPLORATION.md`.

**John's question.** Could the Planck length be HFT's frame of reference, or the Planck time one step in time, or both?

**What we found.**
- **The Planck scale alone is about 61 orders of magnitude too large to set a₀.**
  - Combined with the size or age of the universe, it gives exactly c·H₀, and the Planck quantities cancel.
  - So, as a reference, it leads back to the cosmic reference already tested (Chapter 18).
- **As a step in time it does nothing to galaxies:** one tick is 10⁻⁶⁰ of an orbit.
- **Its only measurable form is a slight energy dependence of the speed of light.**
  - The simplest version, linear and at the Planck scale, would delay a 31 GeV photon from the burst GRB 090510 by about 1.2 s. Fermi's published timing excludes that unless the effect is at least 7.6× weaker.
  - The quadratic version is far too small to test this way.
- **One genuinely new combination:** √(Planck length × cosmic radius) ≈ 0.05 mm, which laboratory gravity experiments reach. Speculative: nothing in HFT produces it yet.

**What it means.** Neither reading changes anything for galaxies. Testing either needs a formula from the theory for how the Planck tick, or the Planck-unit helix, enters. It may connect to Phase 10's still-missing "flattening factor".

**Proposed tests (not run):** `planck-exploration/PLANCK-TESTS-PROPOSAL.md`.
- **Light:** time of flight, handed light, gravity against light, and direction dependence.
- **The 0.05 mm length:** short-range gravity, Planck-scale position jitter (Holometer), and clock noise.
- **Two simple versions are already excluded by published limits:**
  - a light-speed change proportional to energy at Planck strength (LHAASO);
  - a gravity-strength force with a range of 47–88 μm (Eöt-Wash 2020).
- **A new link:** the 0.05 mm length is the dark-energy length (88 μm) up to a factor of 1.87.

**Step 0 and the low-effort tests (exploration, pre-registered).** `planck-exploration/STEP0-AND-LOW-EFFORT-REPORT.md`.
- **A light step proportional to energy is excluded at Planck strength:**
  - in field theory such a step must treat left- and right-handed light differently, and burst polarisation limits that to below 10⁻¹⁶ of Planck strength;
  - burst timing excludes it too (below 0.1).
- **A step proportional to energy squared is still allowed:** timing is about 14 orders too weak to test it.
- **A force at 47 μm or 88 μm is excluded at gravity strength.** It is allowed only if weaker than about 0.5 or 0.04 of gravity. In HFT it would need the helix scalar to have a mass of 2–4 meV, the dark-energy scale.
- **Planck-scale position jitter:**
  - the shear type is excluded (Holometer);
  - **the rotational type, the natural one for a helix, has not been tested.**

**Next steps 1–4 (exploration, pre-registered).** `planck-exploration/NEXT-STEPS-REPORT.md`.
- **The rotational type has now been tested.** The rebuilt Holometer (2021) excludes single-axis rotational Planck jitter (strength below 0.25 of the Planck value). Only jitter entangled in all three directions remains untested.
- **HFT's classical equations cannot predict any jitter.**
- **The helix scalar's mass is not fixed by the theory.** A force at 0.05 mm needs 2–4 meV and a coupling below 0.15–0.51 of gravity. Such a field could not also carry the galaxy pull, which fits Chapter 18's picture, where that pull is geometric.
- **A Planck step in gravitational waves is untestable** (26 orders too small). f(T) gives waves at exactly light speed, consistent with GW170817.
- **HFT's own constants with Planck's constant give natural lengths of 0.13 and 0.30 mm.** A gravity-strength force there is excluded by 100–300×, and no term of the classical theory produces those lengths.

**So far, every Planck-strength form that can be measured is excluded.** What remains is untestable or not yet derived from the theory.

## 20. Theory exploration: Clinton's "field underneath", and a whole-field rule

`clinton-field/`; **theory exploration**; part 2 pre-registered.

**What prompted it.** A recent statement from Clinton:
- gravity is "what the twist looks like from the outside";
- collisions "pluck" an underlying field;
- the field responds as "a retuning of the whole instrument at once", like strings sharing a guitar body.

**What we did.**
1. **Translated his statement into eight precise claims** (`CLAIMS-TRANSLATION.md`):
   - **"Gravity is twist"** is already HFT's basis (teleparallel gravity).
   - **"The field responds instantly everywhere"** in its literal form conflicts with measurements. Gravitational waves arrived with light from a merger 130 million light-years away (speed equal to light's to about 10⁻¹⁵), and the Hulse–Taylor pulsar loses energy exactly as finite-speed gravity predicts.
   - **"Collisions build up twist"** conflicts with cosmic rays, which have produced higher-energy collisions than CERN's for billions of years.
   - **A resonance tuned to CERN's precise timing** is still open, and is noted as a future study (`CERN-RESONANCE-FUTURE-STUDY.md`).
2. **Tested the "whole instrument" idea** as a precise rule (W). Each bound system is treated as one instrument. It feels its surroundings only as a strength, a single number, never as a direction.

**What we found.**
- **Rule W passes every measured check computed in this study,** for both choices of shape and both constant sets:
  - energy conserved (a wide binary stays bound for 1 Gyr);
  - **no Galactic tide** (zero to numerical precision);
  - planets fine;
  - galaxies in their environments unchanged;
  - the dwarfs within the limit on the clean subset (×1.39–1.46);
  - wide binaries 1.48–1.67× (Chae's camp with SPARC's best constants).

**What it means.**
- **This removes the conflict step L2 found.** The tide came from the surroundings' *direction*; using only their *strength* removes it while keeping the outside-field effect.
- **The cost is that the rule must know which masses form "a system".** That definition, and making it respect the speed of light and bend light correctly, is now the concrete open problem.
- **A testable difference from the AQUAL type:** wide binaries should get the same boost in every orientation to the Galactic field (Gaia test, step L3).

### Do wide binaries feel the Galaxy's pull with a direction? (step L3)

`l3-gaia/L3-REPORT.md`; pre-registered.

**What we tested.**
- **The AQUAL type** (HFT's present f(T) form) predicts that wide binaries separated *along* the Milky Way's pull move about 8% faster than those separated *across* it.
- **The whole-field rule W** (Chapter 20) and Newton predict no difference.
- **The data:** about 15,700 clean Gaia wide binaries from El-Badry et al.'s catalogue.

**What we found.**
- **The ratio in the weak-pull bin is 1.01 ± 0.09,** from 172 binaries per group. That is consistent with both "no difference" and AQUAL's 1.08.
- **Tight binaries** (where every theory predicts 1) give 0.98 ± 0.02. So the method has no large built-in bias.
- **Disclosed:** the data were analysed before all the predictions had finished computing. A background job ran early; nothing in the predictions was changed.

**What it means.**
- **Not decisive yet:** the weak-pull sample is too small to separate an 8% effect.
- **A clear answer needs about 5–20 times more weak-pull binaries:**
  - looser but still clean cuts;
  - combining bins;
  - a future Gaia release.
- **This remains the cleanest way to tell HFT's present form from the whole-field rule.**

**The larger repeat (L3b, `l3-gaia/L3B-REPORT.md`, pre-registered).**
- **The sample:** looser but still clean cuts (out to 1 kpc), chosen by counts alone, giving 2,321 weak-pull binaries. Predictions were run first this time, as planned.
- **The result:** the ratio is **1.00 ± 0.03**. AQUAL predicts 1.08 (published constants; 2.3σ away) or 1.06 (profiled; 1.7σ). The control is clean (1.004 ± 0.009).
- **What it means:**
  - **This weakly favours "no direction effect"**: the whole-field rule W, or Newton.
  - **It holds only if hidden triple stars are few,** because they would dilute a real effect. That is not yet modelled.

### Large scales under the whole-field rule: the Local Group (R8-1)

`r8-large-scales/R8-1-REPORT.md`; pre-registered (plan: `R8-PLAN.md`, approved by John).

**What we tested.** Whether W fixes the Local Group's turnaround radius, which the law alone predicts 2.1× too large.
- **How:** under W, the Local Group's boost is tuned by the strength of the large-scale field around it. That field is taken from Chae et al.'s values for 24 nearby galaxies.

**What we found.**
- **The predicted turnaround drops from 2.05–2.31 Mpc to 1.20–1.41 Mpc.** The measured value is 0.96 ± 0.03.
- **Matching 0.96 would need an outside field about 3 times stronger** than the sources give.
- **Disclosed:** a code bug in the first run (a numerical tolerance) was found and fixed before this reading.

**What it means.**
- **W roughly halves the Local Group problem but does not solve it.**
- **It is the first large-scale result where W does better than the law alone.**

### Large scales under the whole-field rule: lensing (R8-2)

`r8-large-scales/R8-2-REPORT.md`; pre-registered.

**What we tested.** W predicts that a galaxy's extra pull stops growing where its own pull falls below the outside field's. Does that conflict with the weak-lensing measurements around isolated galaxies?

**What we found.**
- **With the outside field typical of SPARC galaxies,** W makes the fit to the KiDS lensing data worse by Δχ² = 23.5. On GAMA it changes almost nothing.
- **With a field one-third as strong,** W is consistent with both.
- **At the field the Local Group would need (R8-1),** KiDS excludes W outright (Δχ² = 162).

**What it means.**
- **Within W, with sourced fields, the Local Group and the lensing pull in opposite directions,** by a factor of about 15–20 in the outside field strength.
- **That is a real tension for W at large scales.** It is not decisive, because the lens galaxies' own surroundings are not measured.

### The expansion of the universe (R8-3)

`r8-large-scales/R8-3-REPORT.md`; pre-registered; theory with sourced numbers (Planck 2018, DESI 2024).

**What we tested.** What the candidate f(T) does to the expansion of the universe, and whether it can stand in for dark matter there.

**What we found.**
- **Today's expansion corresponds to an "acceleration" of about 5 g_c,** so the extra pull is mostly switched off. But not entirely: **H changes by about 2% today, falling to 0.2% by z = 3.** Most of that acts like a small change in the cosmological constant.
- **The leftover term is small (4–6% of H₀²) and has the opposite sign to dark matter's.**
- **A universe with only baryons** (Ω_m = 0.049) **is about 16σ away from DESI's measured 0.295 ± 0.015.**

**What it means.**
- **The present HFT candidate cannot reproduce the measured expansion history without dark matter or some other matter-like component.**
- **This is the sharpest large-scale problem found so far.**

### Galaxy clusters and the growth of structure (R8-4, R8-5)

`r8-large-scales/R8-4-REPORT.md` and `R8-5-REPORT.md`; pre-registered.

**What we tested.**
- The masses of 10 relaxed X-ray clusters (Vikhlinin et al. 2006), against the law.
- How strongly gravity acts on cosmic perturbations in the candidate.
- How much structure can grow after the universe became transparent.

**What we found.**
- **Clusters:** the law predicts about **1.9× too little mass** at r₅₀₀. Every cluster falls short, by 1.6–2.1×. The shortfall is still 1.6× with a generous allowance for stars, and about 3× further in. Rule W makes no difference.
- **Perturbations:** gravity on cosmic scales is ordinary to within 1% today and exactly ordinary at early times. So the candidate behaves like ordinary gravity with only ordinary matter.
- **Growth:** at most **42%** of what the standard model gives, from recombination to today. That is a lenient comparison, so the true shortfall is larger.
- **The microwave background (run after John approved installing CAMB; `R8-5B-REPORT.md`):** at recombination the candidate is ordinary gravity with only ordinary matter. That spectrum puts the first peak at ℓ ≈ 294 instead of 220 and misses Planck's data by Δχ² ≈ 72,800 (ΛCDM: χ² = 79 for 83 bins). **Excluded.**

**What it means.**
- **At cluster and cosmic scales, the present candidate needs an extra matter-like component.** That is the main open problem at large scales.

### John's density-to-heat idea (screening table; theory exploration)

`clinton-field/HEAT-RATIO-REPORT.md`; pre-registered.

**What we tested.**
- **The idea:** couple gravity's extra pull to a density-to-heat ratio; also, a twist could repel "while still going forward".
- **The test:** does a single ratio separate the places where gravity must stay ordinary (Earth, Sun, the first minutes) from the places that need more (galaxies, clusters, the early universe), and where does today's cosmic repulsion sit?

**What we found.**
- **The ratio separates them, by 10 orders of magnitude.** Density alone does even better (15); temperature alone fails. So it works as a density switch.
- **With the ratio, today's cosmic repulsion sits among the attraction cases.** With density alone, it sits just below all of them. That leaves room for a twist that attracts at middle densities and repels at the very lowest.

**What it means.**
- **A density-based switch is not ruled out, and unlike the present switch it would turn on in the early universe.**
- **The next hurdles:** the Bullet Cluster, the microwave background, and star-dominated galaxies.

**Closing note: does this point to a density switch naturally?** (`clinton-field/DENSITY-SWITCH-NOTE.md`; exploration)
- **Yes, in one natural place.** HFT's framework can be extended so the twist couples to matter's "trace" (density minus three times the pressure). That combines density and heat, and it switches off by itself for radiation, the hottest case.
- **In practice the trace equals the density everywhere we checked** (heat changes it by under 0.01%).
- **The obstacle:** a switch that reads the local density would turn on in the near-vacuum between the planets. The known fix is "screening", where dense bodies hide the extra field from their neighbourhood.
- **A screened, trace-coupled twist field is therefore the natural next form,** if pursued. Nothing further is planned until John decides.

**Chameleon masking (exploration; `clinton-field/CHAMELEON-REPORT.md`; pre-registered).**
- **Masking by a body's own potential is impossible.** The Moon (3×10⁻¹¹) and Earth (7×10⁻¹⁰) have shallower potentials than every one of 170 galaxies, dwarfs and clusters that need the extra pull.
- **Masking by surrounding density is possible but does nothing useful.** Every place that needs more pull already sits far below any sensible threshold, and masking can only remove pull.
- **The real lever is HFT's acceleration switch (g_c).** It turns the extra pull off in the expanding universe because the expansion itself carries torsion equivalent to about 5 g_c today.
- **The concrete open question:** can the switch respond only to bound structures' torsion, not the expansion's?

**Can the switch ignore the expansion's twist? (S1, `clinton-field/S1-BLIND-SWITCH-REPORT.md`; pre-registered; sympy)**
- **No, not within HFT's own twist quantities.**
- **Why:** for light to bend as matter falls, the switch must be the present twist scalar T (up to a constant factor). And the expanding universe has T = 6H².
- **Ways that remain need a new ingredient:**
  - a preferred cosmic frame (tightly limited by tests of Lorentz symmetry);
  - second-derivative terms;
  - a different choice of tetrad.
- **The plan's later steps stop here** unless John re-plans.

**A cosmic reference for the switch (E1, E3, E5b; `clinton-field/E1-E3-E5B-REPORT.md`; pre-registered).**
- **The rest frame of the microwave background works as a reference.** A switch that leaves out the expansion-type part of the twist (as seen from that frame) ignores the expansion, keeps light bending, and depends on motion only at the level (v/c)², about 3×10⁻⁵ at 1,000 km/s. That is negligible in the approximation used.
- **The cosmological-constant reference does not help the early universe.** It turns the switch into a reading of the matter density, which was high then. It switches on only late (strongly in a baryons-only universe).
- **John's "negative pull as dark energy" passes a first, weak check.** If the repulsion's rate is set by a₀ (as 2π·a₀/c), the study's rotation-curve a₀ values predict Ω_Λ = 0.61–0.91, against the measured 0.685. That form was chosen after the coincidence was noticed.
- **With the rest-frame reference, the switch is on at recombination (E2, `clinton-field/E2-REPORT.md`; pre-registered; CAMB).**
  - Without dark matter, the fluctuations' pull at recombination is about a₀ itself (1.02 a₀ across the acoustic band), so the extra pull switches on: about 2.5× on large scales and far more on small ones. In ΛCDM the pull is about 17 a₀ (off).
  - **So the microwave-background exclusion (R8-5B) does not apply to this variant.** Deciding it needs a nonlinear modified-gravity calculation.
- **The missing-matter budget (E4, `clinton-field/E4-REPORT.md`; pre-registered; GAMA and ALFALFA sources).**
  - Galaxies hold only 4.6% of all baryons. With rule W's far-out boost (about 24×), their extra mass is Ω = 0.054, **a fifth of the missing matter (fails the pre-set test).**
  - **The budget would balance if about 22% of all baryons sat in bound systems with that boost.** A sourced census of where the baryons are decides whether this is a failure or a near-miss.
  - **The census settles it as a near-match (E4b, `clinton-field/E4B-CENSUS-REPORT.md`; pre-registered).** Shull et al. 2012 put 18 ± 4% of baryons in galaxies, groups, clusters and the gas around galaxies. With W's boost, that gives **about 80% (63–99%)** of the missing matter, right on the pre-set pass line.
    - **Caveats:** it assumes structures' extra mass acts like matter in the expansion; the cluster boost may be overstated (clusters came out 2× short locally); and bound structures form late, so this cannot supply the early universe. There the switch's boost on the fluctuations (E2) has to do the work.
- **John's masked "negative pull" as dark energy (E5a, E5c, E5d; `clinton-field/E5ACD-REPORT.md`; pre-registered).**
  - **No masking window (E5a).** The extra attraction around galaxies extends (in lensing) to 2–3 Mpc, where the density of ordinary matter is about the cosmic average. So a density mask cannot separate it from the average universe, where the repulsion should act.
  - **Voids not yet testable (E5c):** an on/off repulsion behaves like the cosmological constant.
  - **No loss of boost in the emptiest environments (E5d);** if anything slightly more (1.4σ), in rule W's direction.
  - **What survives:** the a₀–Ω_Λ coincidence (E5b), and a uniform, cosmological-constant-like version of the repulsion.







## 21. Next phase: the a₀ coincidence, and acceleration or density switch

Plan: `next-phase/A0-AND-SWITCH-PLAN.md` (approved by John).

### Is a₀ tied to a cosmic rate? (A3, A2; `next-phase/A3-A2-REPORT.md`; pre-registered)

**What we tested.**
- **A3:** whether a₀ follows today's changing expansion rate or a constant one (like the cosmological constant's). This used Chapter 18's existing high-redshift test.
- **A2:** whether a₀'s closeness to c·H_Λ/2π is surprising.

**What we found.**
- **A3:** a₀ tied to the changing rate is **excluded** (11.6σ; 3.8σ in the calibration-proof check). A constant tie is consistent.
- **A2:** a₀ is actually 3.3% from c·H_Λ/2π. A random galaxy-scale value matches at least one of 84 simple cosmic combinations within ±3% **62% of the time**, so **the closeness is not surprising.**

**What it means.**
- **The a₀ coincidence is not evidence on its own.** Only a derivation from HFT's geometry, fixing the factor in advance, could change that.
- **What is robust:** a₀ has not changed over the last 10 billion years.

### Can HFT's geometry fix a₀? (A4, exploratory; `next-phase/A4-REPORT.md`; pre-registered)

**What we tested.** Five geometric ways of turning the cosmological constant's rate into an acceleration, and whether HFT's own equations single one out.

**What we found.**
- **The construction HFT's equations single out** (the point where a system's twist equals the twist of a Λ-only universe) **gives 9.4×10⁻¹⁰ m/s²:** 11× a₀ and 2.4–4.9× g_c. **No match.**
- **Only helix constructions with free choices match:** a₀ as c·H_Λ/2π, and g_c as c·H_Λ/2.

**What it means.**
- **The geometry does not fix a₀;** Part A closes.
- **One flagged curiosity, noticed after the results:** the same helix would make g_c/a₀ = π, and the measured ratio (2.3–4.0) brackets π. It is worth keeping as a direction, not as a result.

### Acceleration switch or density switch? (B1, B2, B3; `next-phase/B1-B2-B3-REPORT.md`; pre-registered)

**What we tested.**
- **B1:** whether the switch-off in galaxies follows acceleration or density (or potential depth), with 153 SPARC galaxies.
- **B2:** where the two kinds of switch would disagree.
- **B3:** globular clusters, using Baumgardt's catalogue of 165 Milky Way clusters.

**What we found.**
- **Galaxies: the switch follows acceleration.** Every density or potential version is worse by 100–160 units of the acceptance scale. Most of them can do no better than having no switch at all. The best switch point is about g_c.
- **Only wide binaries and globular clusters could tell the two apart.** In galaxies, galaxy clusters and the early universe, both say "on".
- **Globular clusters fit ordinary gravity far better than either switch.** The diffuse outer-halo clusters (Pal 3, Pal 4, Pal 14, Crater, Eridanus) should be boosted 5–8× even allowing for the Milky Way's field. Instead their mass-to-light ratios are ordinary (0.7–1.7).

**What it means.**
- **The switch is an acceleration switch; the density version does not describe galaxies.**
- **Globular clusters are a new problem for the working law itself:** the extra pull is missing where the law says it should be strong. **A direct fit of their velocity profiles is the next check.**

**Correction after the direct test (B3b, `next-phase/B3B-REPORT.md`; pre-registered).**
- **What we did:** fitted the measured velocity spreads of 9 diffuse outer globular clusters directly, against Newton (stars only) and the law.
- **What we found:**
  - five have spreads *above* what their stars give under Newton (the law explains them);
  - two (Pal 4, Pal 14) have spreads *below* the law's prediction;
  - neither model fits all nine.
- **The catalogue's masses for these clusters do not reproduce their measured spreads.** So the earlier "globular clusters fit Newton far better" was not a test of their dynamics.
- **Globular clusters are therefore not shown to lack the extra pull.** Pal 4 and Pal 14 remain specific tensions. Small samples and binary stars limit what these data can say.

### The acceleration switch as a theory (B4; `next-phase/B4-REPORT.md`; pre-registered; sympy)

**What we tested.** Writing the rest-frame switch (blind to the expansion, E1) as a full action, and gating it. The gate included a new check: the speed of gravitational waves.

**What we found.**
- **The construction is consistent** (it matches E1 exactly), and **it keeps galaxies and light bending.**
- **But it makes gravitational waves travel at √μ times the speed of light,** where μ is the switch's value. In the weak fields between galaxies that is 0.1–0.65 c. **GW170817 limits any difference to about 10⁻¹⁵.**
  - **The reason:** ignoring the expansion means ignoring time-changing twist, and a passing gravitational wave is time-changing twist.
  - **The original twist switch keeps waves at exactly c,** as a control.
- **It also inherits the Solar System tide problem** as a local theory.

**What it means.**
- **Both routes to a switch that ignores the expansion fail:** the twist alone cannot do it (S1), and adding the rest frame slows gravitational waves (B4).
- **A working version would have to leave gravitational waves untouched** while ignoring the smooth expansion. That would be new structure.




## 22. Combined plan, stage 2: the switch's form and rule W's inputs

`next-phase/STAGE2-AC-REPORT.md`; pre-registered. Plan: `next-phase/COMBINED-PLAN.md`; data status: `STAGE1-DATA-STATUS.md`.

**What we tested.**
- Whether any switch can leave gravitational waves alone.
- Whether g_c/a₀ = π.
- How lensing compares with rotation.
- **And the measurements that decide rule W:** the size of the wide-binary boost, the missing-matter budget, and the remote clusters Pal 4 and Pal 14.

**What we found.**
- **No switch built from HFT's twist can reproduce galaxies, ignore the expansion and leave gravitational waves alone.**
- **g_c/a₀ is about 2.2 (or about 4.0), not π.**
- **Lensing sees 1.4–1.8× more extra pull than rotation curves at large radii,** with a significant trend.
- **The wide binaries' boost is at most 1.135 ± 0.031** (an upper bound). **Rule W predicts 1.56, excluded at 13.5σ.**
- **The law overshoots the published velocity spreads of Pal 4 and Pal 14 by 6–9σ.**
- **The missing-matter budget falls to 63% if groups and clusters sit in stronger surroundings.**

**What it means.**
- **Rule W fails the pre-set viability check on three of four counts. It is recorded as a working rule, not pursued as a theory.**
- **The extra pull the law needs in galaxies is missing in the weakest-pull systems inside the Milky Way.** That is now the sharpest small-scale problem.

## 23. Combined plan, stages 2b and 4: cosmic matter from a trace coupling, and the CERN decision

`next-phase/STAGE2B-REPORT.md` (pre-registered), `next-phase/STAGE4-CERN-DECISION.md`.

**What we tested.**
- Whether coupling gravity to the trace of matter (f(T, 𝒯)) can supply the missing cosmic matter. Radiation is traceless, so such a coupling switches off "at high heat", as John suggested.
- Whether the CERN resonance study is still needed, by the rule fixed in advance.

**What we found.**
- **A linear trace coupling only relabels G.** For ordinary matter it rescales gravity by the same factor in the expanding universe and around a static mass. Since G is measured locally, it adds no cosmic matter; it only changes how radiation gravitates.
- **The universe needs matter about 6 times the baryons.** DESI DR2 alone gives Ω_m = 0.2975 ± 0.0085, matching DESI's published value, so k = 5.03.
- **A density-dependent version would have to boost diffuse gas about sixfold.** SPARC rotation curves reject that overwhelmingly: χ² rises from 152,044 to 1,004,991, and re-fitting a₀ still leaves it three times worse.
- **The CERN study is not needed now.** No surviving part of the theory has a global response that a resonance could act on.

**What it means.**
- **No HFT ingredient tested here supplies the universe's missing matter.** A separate ingredient that behaves like cold matter would be new structure (not tested).
- **The CERN note stays as a future study,** to be planned only if a concrete prediction is supplied first: which frequency, which quantity, and what size.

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
| Is there handedness? | Not detected anywhere: local −0.33 to +0.15 (clean refit, Ch. 16); cosmic below 0.07 | Ch. 5, 7, 16 |
| Does the working law hold point by point? | Yes: speeds match to a few per cent in every range of pull; worst galaxies explained by their data; slow dwarfs unexplained | Ch. 8 |
| Is the switch-off keyed to pitch or to inert matter? | No; the pull of visible matter is as good a key as any | Ch. 8 |
| Does the shape of a model's failure diagnose the problem? | Yes (p = 0.0001); failures do not sit at the switch-off | Ch. 9 |
| Do visible-matter bumps show up in the rotation? | At the right places, yes; at full height, cannot tell (weaker than point-by-point predicts) | Ch. 9 |
| Is the extra pull sourced by starlight alone? | No; all visible mass, gas weight about 1 (95%: 0.49–2.5) | Ch. 10 |
| Does an 8D motor model add anything? | Not without a rule for coupling the extra planes | Ch. 11 |
| Does the gas–star angle change the pull? | No shape survives the turbulence correction; settled polar gas shows no slowdown above 0.07 dex | Ch. 11 |
| Does handedness show only in growing or decaying galaxies (Russell's balance)? | Not detected; below 0.09 in growing galaxies; counter-rotating gas hint does not meet the rule | Ch. 12 |
| Do disks settle at the switch-off balance point g_c? | No; disks split into a faint group below g_c and a dense group above it | Ch. 12 |
| Do evenly matched counter-rotating disks cancel? | No; the speed gap trends with the light split the opposite way, likely a measurement effect (untested) | Ch. 12 |
| Can the switch-off be written in terms of torsion? | Yes: linear in torsion equals the fitted switch-off; torsion squared is worse; total-field torsion equivalent | Ch. 13 |
| Does tipping the 8D planes into each other produce handedness? | No: extra dimensions matter and a symmetric cos part appears, but no left/right preference | Ch. 13 |
| What would a gradient–rotation handedness term do? | No speed effect; a vertical offset between co- and counter-rotating material, untested | Ch. 13 |
| Is the two-disk speed-gap trend made by the fitting? | No; mocks with equal gravity show no trend. Cause unknown | Ch. 14 |
| …or by template mismatch, or the random-motion correction? | Not mismatch; only a correction about twice too small could remove it, and the trend follows light, not dispersion | Ch. 14 |
| …or by disk thickness or anisotropy? | Not with the same physics for both disks; only at the physical extreme for the brighter disk in every ring | Ch. 14 |
| Does the ionized gas point to a correction error? | No: it suggests corrections, if anything, too large; the light-tied pattern survives against the gas (8 galaxies, diagnostic) | Ch. 14 |
| Does the two-disk trend replicate in new galaxies? | **Yes:** 104 new galaxies, correlation −0.48 (p ≈ 10⁻⁷). The brighter disk is slower in proportion to the imbalance | Ch. 14 |
| Is the two-disk effect inflated by bad decompositions? | **Yes:** 25% of separated wedges held an unphysical broad component. Without them: ρ = −0.32, p = 0.002; about 4× smaller | Ch. 15 |
| Is the point-by-point preference structural (per galaxy)? | No: it does not follow the predicted difference between the laws (p ≥ 0.58); it is global, through the fitted a₀ | Ch. 15 |
| Does pressure support explain the slow dwarfs? | No (2 of 7); three curves were already corrected. With the external field too, 3 of 7. UGC 7577 and CamB remain far off | Ch. 15 |
| Does Phase 4 survive matched controls? | Yes (3.5σ below +3), but the +3 target is overstated; at the cleaned strength stars-only bitorsion is not excluded | Ch. 15 |
| Do prograde and retrograde stars sit at different heights? | No offset (−57 ± 78 pc); handed vertical push < 0.16 a₀ (weak bound, 44 stars) | Ch. 15 |
| With distance, tilt and mass-to-light free, what changes? | Field equation clearly worse (+48%, 2.6σ); external-field gain disappears; switch steepness n ≈ 2–4 all allowed; working law ≈ MOND | Ch. 15 |
| Is a₀ universal (with distance, tilt, mass-to-light free)? | No, or mass-to-light varies more than assumed: 0.42 dex spread (mock-validated), no driver | Ch. 15 |
| How steep is the switch-off? (in-sample, superseded by Ch. 16) | In-sample fit preferred n ≈ 1.0–1.25; not confirmed on unseen galaxies or the Milky Way | Ch. 15 |
| External field galaxy by galaxy? | No correlation with measured environment (p = 0.84) | Ch. 15 |
| Is the a₀ spread mass-to-light? | No: as large in gas-dominated galaxies (0.42 dex). Its one significant driver is the number of data points, a data property | Ch. 16 |
| How steep is the switch-off? (final) | n ≈ 1.5–3 allowed. Unseen galaxies lean gentle (not significant); Solar System excludes n ≤ 1.0; the Milky Way prefers n = 2 with g_c ≈ 4×10⁻¹⁰ | Ch. 16 |
| Does a gentler switch rescue the field equation? | No: still +3% (fixed) and +56% (free nuisance) worse; most galaxies prefer point-by-point | Ch. 16 |
| Does the two-disk effect survive a clean refit? | Partly: strong in the original 17 (ρ = −0.75), weak in 78 new (−0.20); pooled −0.26 (p = 0.010) | Ch. 16 |
| Local handedness (clean refit, 95 galaxies)? | Not detected: −0.33 to +0.15 | Ch. 16 |
| Vertical handedness, Gaia DR3 (4,104 retrograde stars)? | No offset (−16 ± 8 pc, north only); handed vertical push < 0.023 a₀ | Ch. 17 |
| Does the law predict weak lensing? | Yes for disk galaxies, with nothing adjusted (a₀ 8.4 against 8.35×10⁻¹¹); no for the whole sample: early types need about 2.2× more | Ch. 17 |
| Wide binary stars? | "Own pull only" is excluded by all published results (predicts 40–65% faster orbits); the law needs a rule for systems inside larger ones | Ch. 17 |
| Does light bend like matter falls? | Yes for disks: lensing efficiency 0.96 ± 0.10 (1 = yes, 0 = no); pure modified inertia excluded | Ch. 17 |
| Can the helix field act on matter only? | No: its energy bends light about a million times too weakly; it must be geometry or couple to light | Ch. 18 |
| Does the f(T) rest frame break relativity? | Not necessarily: the cosmic background can be the reference through the invariant T_μT^μ (one open assumption) | Ch. 18 |
| Are a₀ and g_c at the cosmic scale c·H₀? | Yes: a₀ ≈ 0.12–0.15·cH₀; g_c ≈ 0.2–0.6·cH₀ | Ch. 18 |
| Do a₀ and g_c grow with the expansion rate H(z)? | **No:** RC100 at z = 0.6–2.5 gives p = 0.07 ± 0.08 in a₀, g_c ∝ E(z)^p; p = 1 excluded at 11.6σ (3.8σ trend-only). Today's constants fit the high-z dark-matter fractions with nothing adjusted | Ch. 18 |
| Can the cosmic reference be time-independent (the Λ part, H₀√Ω_Λ)? | Yes, exactly for a mass in a Λ universe: torsion invariant = −9H_Λ² + local pull. Same as fixed constants inside galaxies; two open assumptions (bound regions feel only Λ; the expanding tetrad). The a₀ ≈ cH_Λ/2π match is not evidence (59% chance) | Ch. 18 |
| Does the f(T) field equation allow the expanding tetrad around a bound mass? | **No** (antisymmetric equations violated at full size). The static tetrad is allowed and has no cosmic torsion, so inside bound systems no reference or rest frame is needed and the constants are plain constants; the cosmic background switches the extra pull off only on cosmic scales | Ch. 18 |
| Must the f(T) switch-off use the torsion scalar T or T_μT^μ? | **T:** built from T, light bends fully (η = 1, no slip); built from T_μT^μ, light sees none of the extra pull (η = 0, excluded) | Ch. 18 |
| Does "lining up" (motion, rotation) set the strength of the extra pull? | **No:** excluded by dwarf spheroidals (8.8× too slow) and wide binaries. Only a phenomenological "needs many bodies" rule survives, and only if Chae's wide-binary results are right (N₀ ≈ 7–18; excluded if Banik's are) | Ch. 18 |
| Does motion relative to the CMB affect a₀? | Not detected: dipole 73° from the CMB direction (p = 0.32); no correlation with peculiar velocity (p = 0.71, 107 galaxies). Weak: a plausible effect would fit inside the errors | Ch. 18 |
| Does the extra pull switch off at a galaxy's bound-region edge (≈ 0.35–1.2 Mpc)? | **No:** lensing beyond 0.3 Mpc is 13–17σ above an edge (even allowing 50% satellites); GAMA excludes both versions (Δχ² 12–17). Any switch-off lies beyond ≈ 2 Mpc | Ch. 18 |
| Does it switch off at the turnaround radius (0.9–1.5 Mpc)? | **Not sharply:** lensing beyond it is ~10σ too strong (even with 50% satellites). A gradual taper to ~2–3 Mpc is only marginally disfavoured | Ch. 18 |
| What rule do small systems inside larger ones follow (wide binaries)? | **Derived from the f(T) equation (AQUAL-type external field):** ⟨γ⟩ = 1.35 (published constants), 1.58 along / 1.25 across the Galactic field. Consistent with Chae's low-pull results; excluded if Banik's Newtonian result holds (12.7σ). Profiled constants: one Chae point off by 3.5σ | Ch. 18 |
| Does the law predict the Local Group's turnaround radius? | **No:** 2.05–2.31 Mpc predicted vs 0.96 ± 0.03 measured (2.1×) | Ch. 18 |
| Does the whole-field rule W fix the Local Group's turnaround? | **Improves, does not fix (R8-1):** 1.20–1.41 Mpc (sourced outside field) vs 0.96 ± 0.03 measured; isolated law 2.05–2.31. Would need about 3× stronger surroundings than sourced | Ch. 20 |
| Is W consistent with weak lensing around isolated galaxies? | **Disfavoured by KiDS at the SPARC-typical outside field (Δχ² +23.5; GAMA +0.7); consistent if the lenses' field is about 3× weaker (R8-2).** At the Local Group's required field, Δχ² +162: W cannot satisfy both with sourced fields | Ch. 20 |
| Can the candidate f(T) reproduce the cosmic expansion without dark matter? | **No (R8-3):** the modification is about 2% in H today, nearly constant (absorbed by Λ) and of the opposite sign to dark matter. Baryons only (Ω_m = 0.049) vs DESI 0.295 ± 0.015: about 16σ | Ch. 20 |
| Does the law predict galaxy-cluster masses? | **No (R8-4):** 1.9× too little at r₅₀₀ (10 clusters, all 1.6–2.1×); 1.6× with 30% stars; about 3× at r₂₅₀₀. W no help | Ch. 20 |
| Can the candidate grow structure without dark matter? | **Not enough (R8-5):** gravity on cosmic perturbations is ordinary (G_eff/G = 1.011 today, 1 at recombination); growth after recombination at most 42% of ΛCDM (lenient) | Ch. 20 |
| Does the candidate fit the cosmic microwave background? | **No (R8-5B):** at recombination it is GR with baryons only. Δχ² ≈ 72,800 against Planck's binned TT spectrum (first peak at ℓ 294 vs 220). Only the amplitude was fitted | Ch. 20 |
| Could a density/heat switch decide where the extra pull acts? | **Not excluded by a screen:** ρ/T separates ordinary from needs-more by 10 decades (density alone 15; temperature alone fails). Today's cosmic repulsion sits below all attraction cases by density only. Untested: Bullet Cluster, CMB, star-dominated galaxies | Ch. 20 |
| Can chameleon-type masking help? | **No:** body masking has no window (Earth and Moon shallower than every galaxy, overlap 6 decades); density masking has a window but only removes pull, while R8's failures need more. The lever is the acceleration switch's response to the expansion's torsion | Ch. 20 |
| Can HFT's switch be made blind to the expansion's twist? | **No, within its twist invariants (S1):** light bending (η = 1) forces the switch to be ∝ T around static masses, and then it equals 6H²κ on the expanding universe. A preferred frame, second-derivative terms or other tetrads would be needed | Ch. 20 |
| Can a cosmic reference make the switch blind to the expansion? | **Rest frame: yes (E1)**, light bending kept, frame effect −3β²/(1+3β²) ≈ 3×10⁻⁵ at 1,000 km/s (no frame-dragging terms yet). **Λ reference: stays off early (E3)**, on only late. **a₀ predicts Ω_Λ 0.61–0.91 vs 0.685 (E5b, post-hoc form)** | Ch. 20 |
| Is the rest-frame switch on at recombination? | **Yes, strongly (E2):** fluctuation pull 1.02 a₀ (band rms, baryons-only), boost 2.5; small scales down to 0.006 a₀ (nonlinear). R8-5B's CMB exclusion does not apply to this variant; needs a nonlinear MG calculation | Ch. 20 |
| Does the extra mass of bound structures add up to the missing matter? | **Roughly yes, on the line (E4, E4b):** galaxies alone 0.20 of Ω_c; with the census's 18 ± 4% of baryons bound (Shull et al. 2012), Ω_ph = 0.21 = 0.81 Ω_c (0.63–0.99). Assumes averaging; late-forming, so not for the early universe | Ch. 20 |
| Can the repulsion be masked by local density (twist-made dark energy)? | **No (E5a, E5d):** lensing shows extra attraction at 1–2× the cosmic mean baryon density, so no window; the emptiest SPARC environments show +0.04 ± 0.03 dex more boost (not less). Voids untestable for an on/off rule (E5c) | Ch. 20 |
| Is a₀ tied to a cosmic rate? | **Not to the changing H(t)** (excluded at 11.6σ / 3.8σ, step 4); **the closeness to c·H_Λ/2π (3.3%) is not surprising** (62% chance among 84 simple combinations) | Ch. 21 |
| Does HFT's geometry fix a₀ or g_c from Λ? | **No (A4, exploratory):** the singled-out twist-equality scale √3·c·H_Λ is 11× a₀ and 2.4–4.9× g_c; only free-choice helix forms match. Curiosity: helix forms imply g_c/a₀ = π, inside the measured 2.3–4.0 | Ch. 21 |
| Does the switch follow acceleration or density? | **Acceleration (B1):** density/potential versions worse by 100–160 s in SPARC, best switch point ≈ g_c | Ch. 21 |
| Do globular clusters show the extra pull? | **Not settled (B3, corrected by B3b):** catalogue M/L favoured Newton, but for diffuse clusters those M/L do not follow their measured spreads. Direct fits: law fits 7/9, Newton 6/9, both excluded overall; Pal 4 and Pal 14 sit below the law, five sit above Newton | Ch. 21 |
| Can the rest-frame (expansion-blind) switch be a theory? | **No (B4):** as an action it gives gravitational waves speed √μ·c (0.1–0.65 c in intergalactic fields), excluded by GW170817; the original T-switch keeps c | Ch. 21 |
| Does the wide-binary boost match rule W? | **No (stage 2, B2):** L3b upper bound γ_rel = 1.135 ± 0.031; W predicts 1.56 (13.5σ) | Ch. 22 |
| Is g_c/a₀ = π? | **No (B1):** best 2.15 (n = 2) / 2.28 (n = 1.5); secondary minimum near 4.0; π at the worst part of the scan | Ch. 22 |
| Is rule W viable as a theory? | **No (stage 3 decision):** fails on wide binaries, Pal 4/Pal 14 (6–9σ), switch form; budget marginal | Ch. 22 |
| Can a trace coupling f(T, 𝒯) supply the missing cosmic matter? | **No (stage 2b):** the linear form rescales G equally in the cosmos and locally; a gas-only sixfold boost (k = 5.03 from DESI DR2, Ω_m = 0.2975 ± 0.0085) is rejected by SPARC (Δχ² ≈ 853,000) | Ch. 23 |
| Is the CERN resonance study still needed? | **Not now (stage 4):** no surviving global mechanism; kept as a future study pending a concrete prediction | Ch. 23 |
| Does the external-field rule help the dwarf spheroidals? | **No, it worsens them:** median miss 3.7 → 9.3 | Ch. 18 |
| Does the Solar System allow the external-field tide? | **No:** Q₂ = 5×10⁻²⁶ s⁻² predicted vs Cassini (3 ± 3)×10⁻²⁷ (≈16σ); the f(T)/AQUAL form with this μ is excluded unless the switch is steeper or the equation is not AQUAL | Ch. 18 |
| Can a steeper or shifted switch pass Cassini while fitting galaxies? | **No:** galaxy-acceptable switches give Q₂ = 2.9–6.0×10⁻²⁶ (rising with steepness); the 25 that pass Cassini are rejected by galaxies at Δχ²/s ≥ 137 | Ch. 18 |
| Can a different law shape fit galaxies and pass Cassini? *(exploratory)* | **No:** 14 shapes (MOND μ_α, ν̄_α, exponential RAR); none fits SPARC as well as the current law (best: RAR, +12 vs margin 6). Cassini-passing shapes are 1,500–2,000 worse and imply Newtonian wide binaries. SPARC and Milky Way prefer different constants for every shape | Ch. 18 |
| Do SPARC and the Milky Way really need different constants? | **No:** the Milky Way's a₀ is within 0.5σ of SPARC's spread; at SPARC's best constants its curve is matched to 3–5% (better than ~88% of SPARC). The apparent tension came from its small error bars with mass-to-light fixed | Ch. 18 |
| Does a local force law (no Galactic tide) fit everything? | **Weakly yes, after the two loopholes:** passes the Solar System. With Chae's environment fields read correctly (as the full outside pull), SPARC galaxies are unaffected (+0.1; +27 if the field lies along each disc). Equilibrium-safe dwarfs are ×1.39 worse (limit 1.5; the cut is partly circular). Wide binaries 1.55–1.67×. Only form still standing (AQUAL fails Cassini) | Ch. 18 |
| Can the local force law come from a consistent theory? | **No (step L2).** As a bare law it is not energy-conserving: wide binaries are pumped apart in about 10 Myr. Its energy-conserving version brings back the Galactic tide (−4.9×10⁻²⁶, about AQUAL's). Modified inertia = the naive law (excluded); the aether and local f(T) reduce to AQUAL. No class passes | Ch. 18 |
| Can a 'whole-field' rule (Clinton's 'retune the whole instrument') fix the local route? | **Yes, as a rule (Ch. 20; exploration):** surroundings enter only as a strength per bound system. Energy conserved, no Galactic tide (Q₂ = 0), SPARC environments unchanged (+0.02 to +0.06), clean dwarfs ×1.39–1.46, wide binaries 1.48–1.67. Open: defining 'a system', causality, light, large scales | Ch. 20 |
| Do wide binaries get a direction-dependent boost (AQUAL type) or the same boost every way (W, Newton)? | **Weakly isotropic (L3b):** ratio along/across 1.00 ± 0.03 (2,321 weak-pull binaries); AQUAL predicts 1.06–1.08 (2.3σ / 1.7σ away), isotropic 1.00; control 1.004 ± 0.009. Caveat: hidden triples would dilute a real effect (not modelled). L3 (smaller, 1.01 ± 0.09) is a subset | Ch. 20 |
| Wide binaries, full nonlinear solution? | ⟨γ⟩ = 1.32–1.34: Chae camp consistent, Banik excluded (published constants) | Ch. 18 |
| Could the Planck length or Planck time be HFT's reference or time step? *(theory exploration)* | Not for galaxies: alone it is 61 orders too large; with the cosmic scale it gives exactly c·H₀ (already tested). As a time step, its only measurable trace is light dispersion; the simple linear Planck-scale version is disfavoured by Fermi burst timing. Needs a formula from the theory | Ch. 19 |
| Which Planck-scale light/length effects survive published limits? *(theory exploration)* | Linear (necessarily handed) light step: excluded (polarisation < 10⁻¹⁶; timing < 0.1). Quadratic step: allowed. 47/88 μm force: allowed only below ~0.5/0.04 of gravity. Shear jitter: excluded; rotational (helix-like) jitter: untested | Ch. 19 |
| Is helix-like (rotational) Planck jitter, a meV helix scalar, or a GW step allowed? *(theory exploration)* | Single-axis rotational jitter: excluded (Holometer 2021, < 0.25 t_P); 3D-entangled: untested. Helix-scalar mass undetermined; a 0.05 mm force needs 2–4 meV and coupling < 0.15–0.51 of gravity. GW step: untestable; f(T) gives c_g = c | Ch. 19 |
| Can one teleparallel F(T) be the working law? | Yes in weak, spherical fields. But the cosmic background torsion exceeds the threshold, so it needs a rest-frame (spatial) projection | Ch. 13 |
| Do "reversed" Born–Infeld or log forms work? | No: one fits galaxies worse, the other breaks the Solar System; the working law is the reversed-log shape plus the switch-off | Ch. 13 |
| Does the surroundings' external field explain the slow dwarfs? | No (2 of 7); but including it improves all galaxies' fit by 2.3% | Ch. 13 |
| Is it ordinary disk physics (thickness, heating, lopsidedness)? | No: independent of inclination; the brighter disk is usually colder, not hotter; not lopsidedness. Already present in raw speeds | Ch. 14 |
| Is the brighter disk just the older one (star ages)? | Inconclusive (age check 56% < 60%, after a finer refit). The light split keeps its full effect with age held fixed (p = 1×10⁻⁷); age may add a smaller ordinary part | Ch. 14 |
| Does solving the full field equation change the fit, or explain the weak features? | Fits slightly worse (+2.2% held-out misfit): near disks the switch-off reacts to the disk's vertical pull. Features become slightly stronger, not weaker | Ch. 13 |
| Does keying the switch to the in-plane field, or using QUMOND, fix it? | No (exploratory): all field-equation versions fit 2.7–3.0% worse; most galaxies prefer the point-by-point law (p ≤ 0.02) | Ch. 13 |
| Can a direction-free twist (bitorsion) explain counter-rotation? | No single strength: two-disk galaxies and counter-rotating gas need opposite signs; no angle shape fits | Ch. 14 |
| Could bitorsion act on stars only? | No: stars in counter-rotating-gas galaxies are not faster with more opposed gas (−2.6 ± 1.2 against the +3 needed; 4.0σ) | Ch. 14 |

- **What is established:** a MOND-like extra pull, sourced by every mass, gas included, fits galaxies, dwarfs, the Milky Way and the Solar System. It scales with visible mass and switches off in strong gravity. It holds point by point.
- **A rule for a small system inside a larger one** (Chapter 17): star pairs inside the Milky Way cannot follow the law on their own pull alone, while galaxies show no external field effect. Needs a statement from the theory.
- **What is not established:** anything that makes HFT different from MOND. Handedness, corkscrew wakes, memory, discrete classes, timing effects, angle effects and the 8D extension have all come back not detected, not supported or blocked.
- **"Not detected" is not "disproved":**
  - the local handedness range is still open;
  - an angle effect below about 0.07 dex is still allowed;
  - several tests are blocked on inputs only the theory can supply.
- **The Milky Way's steep outer decline** remains the one unexplained observation that first drew attention to the theory, with no cause yet identified.
- **Two smaller open observations:** the slow dwarfs that show too little extra pull (the surroundings' external field explains only 2 of 7), and the visible-matter features that appear weaker in the rotation than a point-by-point law predicts (the full field equation does not explain them; it makes them slightly stronger).

## What is still open

- **Which way the field points in a galaxy with two opposite disks** (brighter disk? gas? net spin?). Needs a statement from the theory; it decides the sign of local handedness.
- **A rule for how the extra planes of the 8D model couple to the rotating plane.** John is working on this. Without it the 8D model predicts nothing new.
- **A written field equation (action) in closed form, and a law for how wakes form and fade.** Needed for:
  - any simulation of the LMC wake;
  - predictions for the Rubin Observatory;
  - gravitational-wave/gamma-ray timing.
- **A value for the flattening factor f and where it applies.** Needed for any timing test.
- **An independent prediction of the Milky Way's ~15 kpc feature from the field itself (not fitted).** Needed before that fit counts as evidence.
- **Ou et al. 2024's own star distances** (John is obtaining them). Needed for the toward/away-from-LMC rotation split.
- **Data:**
  - **A small angle effect (about 0.03 dex):** settled gas at large angles is needed, about 20 galaxies per angle range with resolved radio or millimetre maps. No current survey has them.
  - **Feature heights:** disk-only galaxies with well-sampled features, or visible-matter models rebuilt at higher resolution, would show whether the weak features are the data or the physics.
  - **The slow dwarfs:** now narrowed to UGC 7577 and CamB. Pressure support and the external field together explain at most 3 of 7 (Chapter 15). The next step is distance, tilt and non-circular-motion checks for those two.
  - **A gradient–rotation handedness term (Chapter 13):** now bounded below 0.023 a₀ by Gaia DR3 (Chapter 17). Edge-on counter-rotating galaxies would be an independent check.
  - **The two-disk speed difference against the light split (Chapters 12, 14):**
    - neither the separation fitting nor template mismatch makes it;
    - it would need the random-motion correction to be about twice too small;
    - deciding checks: measured disk thicknesses or anisotropies, or two-disk galaxies with resolved gas, which needs no drift correction.
  - **A possible gap near g_c between faint and dense disks (Chapter 12):** a pre-registered test on a larger, more complete disk sample.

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
| Failure set, ray, window | From John's thesis: the set of places where a model misses by more than a tolerance. Along a galaxy, a ray runs from the centre outward (inner) or to the edge (outer); a window touches neither end. |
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
| Harmonics ("ladder") | Adding higher-frequency versions of a shape (sin 2θ, sin 4θ) to a fit. |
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
| LITTLE THINGS | A radio survey of gas-rich dwarf galaxies with rotation curves. |
| LMC | Large Magellanic Cloud, the Milky Way's largest satellite galaxy. |
| MaNGA | A survey (part of SDSS) that made velocity maps of about 10,000 nearby galaxies. |
| MASCOT | A single-dish survey of molecular (CO) gas in MaNGA galaxies. |
| Mass-to-light ratio | How much mass corresponds to each unit of starlight; needed to turn a galaxy's brightness into its mass. |
| Mock | A simulated data set made from a known model, used to check that the tools find the right answer. |
| MOG | John Moffat's modified gravity (scalar–tensor–vector gravity); HFT's closest existing relative. |
| Moment map | A map made from a radio data cube: total gas (moment 0) or average velocity (moment 1) at each point. |
| MOND | Modified Newtonian Dynamics, proposed by Mordehai Milgrom in 1983: gravity follows a modified rule at very weak pulls, set by a₀. |
| Motor model (reafference) | From John's work on motor control: a system feeling the effect of its own output. Used here only as an analogy for an angle-dependent effect. |
| NFW | The standard mathematical shape assumed for a dark-matter halo, named after its authors' initials. |
| NGC 3593, NGC 4550 | Two nearby galaxies, each with two counter-rotating star disks (NGC numbers come from a standard catalogue of galaxies). |
| Nonsymmetric tensor | A mathematical object describing the geometry of spacetime that is allowed to be lopsided; Einstein's last unified-field approach used it. |
| Parity-odd | Mirror-asymmetric: behaving differently from its mirror image. |
| Persistent misses | Galaxies where a model misses two or more neighbouring points by more than 3σ. |
| Pitch | How tightly a helix is wound: how far apart its coils are. |
| Planck mass (M_Pl) | A fundamental, very large mass scale in physics; dividing by it makes an effect tiny. |
| Polar-ring galaxy | A galaxy with a ring of gas and stars orbiting at about 90° to the host's own stars. |
| pPXF | A standard method for fitting galaxy spectra; used here to separate two star disks. |
| Pre-registration | Writing down predictions and pass/fail rules before looking at the data. |
| Pressure support | Random gas motions holding gas up like pressure, so turbulent gas rotates slower than gravity alone would make it. |
| r* (escape-point radius) | The radius where the escape speed from a galaxy's visible matter falls to the field speed. |
| Radial acceleration relation | The observed one-to-one link, point by point in galaxies, between the pull expected from visible matter and the pull actually measured; MOND's curve. |
| Rotation curve | A graph of how fast stars and gas orbit at each distance from a galaxy's centre. |
| RR Lyrae | Old pulsating stars used as distance markers. |
| Scalar field | A field with a single value at each point, like temperature in a room. |
| SDSS | The Sloan Digital Sky Survey, the large survey that includes APOGEE and MaNGA. |
| SED stellar mass | A star mass worked out from a galaxy's colours across many wavelengths, independently of its rotation. |
| Shuffled control | The same analysis run on randomly reassigned data, to show how often a pattern turns up by luck. |
| Sigma (σ) | Standard deviation: how many units of uncertainty a result lies from "nothing there". 2σ arises by chance about 1 time in 20, 3σ about 1 time in 370. |
| Sin and cos shapes | Two ways an effect could depend on the gas–star angle: sin peaks at 90°; (1 − cos)/2 grows steadily to 180° (handed). |
| Single-dish | A radio telescope that observes a whole galaxy at once, giving the total gas but no map. |
| Solar mass (M☉) | The mass of the Sun, used as a unit. |
| Spacetime | Space and time treated together, as in Einstein's relativity. |
| SPARC | A catalogue of 175 nearby disk galaxies with rotation curves and Spitzer 3.6 μm photometry (brightness measured in infrared light). |
| Switch-off | A factor that makes the extra pull fade where visible-matter gravity is strong, such as galaxy centres and the Solar System, where visible matter alone already matches observations. |
| Switched bridge | The rebuilt HFT version of Chapter 4: an every-mass field with a nonlinear kinetic term, a switch-off and an optional handed term. |
| Systematic error | An error that shifts many measurements the same way, rather than scattering them randomly. |
| Teleparallel gravity | A formulation of gravity in which torsion, not curvature, carries gravity; Clinton named it as HFT's setting. |
| THINGS | A radio survey that mapped hydrogen gas in nearby galaxies at high resolution. |
| Tidal | Relating to the stretching pull of a neighbouring galaxy. |
| Tilted rings | Fitting a galaxy's velocity map as a set of concentric rings, each with its own tilt and orientation, to get its rotation curve. |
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
| Ch. 8 | `phase12-variable-isolation/` (`PHASE12-VARIABLE-ISOLATION-REPORT.md`, `PHASE12-OUTLIER-TABLES.md`), `once-over-checks/` (speed comparison, switch-off keys, the three galaxies), `mapping-views/` (`mapping_views.png`) |
| Ch. 9 | `failure-set-classes/` (`FAILURE-SET-TESTS-REPORT.md`, `FEATURE-HEIGHTS-2-REPORT.md`), `things-rebuild/` (`README.md`) |
| Ch. 10 | `phase14-8d-light/PHASE14-8D-LIGHT-REPORT.md` (light against mass), `decisive-tests/DECISIVE-TESTS-REPORT.md` (Test 1) |
| Ch. 11 | `phase13-reafference-angle/`, `phase13b-exploratory-sin/`, `phase14-8d-light/PHASE14-8D-LIGHT-REPORT.md` (motor model, held-out shapes), `decisive-tests/DECISIVE-TESTS-REPORT.md` (Test 2) |
| Ch. 12 | `russell-tests/` (`TEST4-PREREGISTRATION.md`, `TEST4-REPORT.md`, `TEST2-PREREGISTRATION.md`, `TEST2-REPORT.md`, `TEST3-PREREGISTRATION.md`, `TEST3-REPORT.md`) |
| Ch. 13 (f(T) derivation) | `phase2-fT/` (`PHASE2-PLAN.md`, `PHASE2-REPORT.md`, `fT_numeric.py`, `torsion_scalar_check.py`, `REVERSED-FORMS-EXPLORATORY.md`), `torsion-tests/ERRATUM-SCALAR-T.md` |
| Ch. 13 (full field equation) | `phase3b-solver/` (`PHASE3B-PREREGISTRATION.md`, `PHASE3B-REPORT.md`, `aqual.py`, `massmodel.py`, `phase3b_run.py`, `phase3b_analyse.py`; exploratory switch variants: `SWITCH-FIX-EXPLORATORY-PLAN.md`, `SWITCH-FIX-EXPLORATORY-REPORT.md`, `aqual_variants.py`, `diag_massmodel.py`) |
| Ch. 13 (external field, slow dwarfs) | `phase3a-efe/` (`PHASE3A-PREREGISTRATION.md`, `PHASE3A-REPORT.md`, `phase3a_efe.py`, Chae et al. 2020 table in `data/chae2020/`) |
| Ch. 13 | `torsion-tests/` (`A-`, `B-`, `C-PREREGISTRATION.md` and `-REPORT.md`; `tegr_weak_field.py`), `docs/hft_lagrangian_current.png` |
| Lagrangian and breakdown | `docs/hft_lagrangian_v10.png` (current: v9 plus Chapter 18; source `docs/hft_lagrangian_v10_source.html`), `docs/hft_lagrangian_v9.png` (v8 plus the light-bending test), `docs/hft_lagrangian_v8.png` (v7 plus the Chapter 17 tests), `docs/hft_lagrangian_v7.png` (v6 corrected and extended with the Chapter 16 gap checks), `docs/hft_lagrangian_v6.png` (v5 plus the Phase 12b sweep; its "n ≈ 1.25" switch claim is superseded), `docs/hft_lagrangian_v5.png` (v4 plus the once-over checks), `docs/hft_lagrangian_v4.png` (v3 plus the full field-equation test), `docs/hft_lagrangian_v3.png` (v2 plus the f(T) candidate in teal and the external field result), `docs/hft_lagrangian_v2.png` (checked by an independent review against the data files; red = crossed out, amber = not galaxy rotation or unproven, purple = measured effect without a term), `docs/BREAKDOWN.md` (every test grouped by Lagrangian term) |
| Ch. 14 | `bitorsion-tests/` (`REPLICATION-PREREGISTRATION.md`, `REPLICATION-REPORT.md`, `PHASE1-ORDINARY-PHYSICS-PREREGISTRATION.md`, `PHASE1-ORDINARY-PHYSICS-REPORT.md`, `PHASE1D-AGES-PREREGISTRATION.md`, `PHASE1D-AGES-REPORT.md`, `PHASE1D-FINE-PREREGISTRATION.md`, `PHASE1D-FINE-REPORT.md`, `PHASE4-PREREGISTRATION.md`, `PHASE4-REPORT.md`, `STEP1–3-PREREGISTRATION.md` and `-REPORT.md`, `CAUSES-PREREGISTRATION.md`, `CAUSES-REPORT.md`, `THICKNESS-PREREGISTRATION.md`, `THICKNESS-REPORT.md`, `GAS-ANCHOR-PREREGISTRATION.md`, `GAS-ANCHOR-REPORT.md`, mock fits in `mock_results/`) |
| Ch. 15 | `docs/STUDY-ONCE-OVER-REVIEW-AND-PLAN.md`, `docs/SYMBOLIC-GATE.md`, `bitorsion-tests/ONCEOVER-1A-PREREGISTRATION.md`, `ONCEOVER-1B-PREREGISTRATION.md`, `ONCEOVER-1-REPORT.md`; `phase3b-solver/ONCEOVER-3-PREREGISTRATION.md`, `ONCEOVER-3-REPORT.md` |
| Ch. 16 | `phase12b-sweep/GAPS-REPORT.md` (gaps 1–5, with `GAPS-1-2-` and `GAPS-3-4-PREREGISTRATION.md`, `phase3b-solver/GAP5-PREREGISTRATION.md`), `bitorsion-tests/GAPS-6-7-REPORT.md`, `BOUNDED-REFIT-REPORT.md` (and their pre-registrations) |
| Ch. 17 | `torsion-tests/GAPS-9-11-REPORT.md`, `GAP9-PREREGISTRATION.md`; `phase12b-sweep/GAP10-PREREGISTRATION.md`, `GAP11-PREREGISTRATION.md`, `LIGHT-PREREGISTRATION.md`, `LIGHT-REPORT.md`; `data/lensing/brouwer2021/` |
| Ch. 18 | `docs/MAGNETIC-TORSION-PLAN.md`, `docs/COSMIC-FRAME-PLAN.md`, `docs/COMBINED-PLAN-MAGNETIC-AND-COSMIC-FRAME.md`, `phase2-fT/STEPS-1-3-PREREGISTRATION.md`, `STEPS-1-3-REPORT.md`, `steps_1_3.py`, `STEP4-PREREGISTRATION.md`, `STEP4-REPORT.md`, `step4_highz.py`, `step4_sensitivity.py`, `step4_trend_only.py`, `STEP4B-PREREGISTRATION.md`, `STEP4B-REPORT.md`, `step4b_lambda.py`, `STEP4C-PREREGISTRATION.md`, `STEP4C-REPORT.md`, `step4c_tetrad.py`, `STEPS-5-8-PREREGISTRATION.md`, `STEP5-REPORT.md`, `step5_alignment.py`, `STEPS-6-7-PREREGISTRATION.md`, `STEPS-6-7-REPORT.md`, `steps_6_7.py`, `STEP8-REPORT.md`, `step8_cmbframe.py`, `EDGE-LENSING-PREREGISTRATION.md`, `EDGE-LENSING-REPORT.md`, `edge_lensing.py`, `edge_lensing_binavg.py`, `TURNAROUND-AND-EFE-PREREGISTRATION.md`, `TURNAROUND-AND-EFE-REPORT.md`, `turnaround_lensing.py`, `efe_wide_binaries.py`, `FOUR-TESTS-PREREGISTRATION.md`, `FOUR-TESTS-REPORT.md`, `lg_turnaround.py`, `dwarfs_efe.py`, `aqual_efe.py`, `solar_q2_binaries.py`, `STEEP-SWITCH-PREREGISTRATION.md`, `STEEP-SWITCH-REPORT.md`, `steep_switch.py`, `steep_switch_post.py`, `SHAPES-EXPLORATION-PLAN.md`, `SHAPES-EXPLORATION-REPORT.md`, `shapes_harness.py`, `shapes_run.py`, `MW-TENSION-PREREGISTRATION.md`, `MW-TENSION-REPORT.md`, `mw_tension.py`, `LOCAL-EQUATION-PLAN.md`, `L1-PREREGISTRATION.md`, `L1-REPORT.md`, `l1_local_force_law.py`, `LOOPHOLES-PREREGISTRATION.md`, `LOOPHOLES-REPORT.md`, `loopholes.py`, `L2-PREREGISTRATION.md`, `L2-REPORT.md`, `l2_gate.py`, `l2_projection.py`, `l2_controls.py`, `robust_profile.py`, `robust_recheck.py`; `data/cf4/` (Cosmicflows-4); `data/highz/` (RC100 Table 3, `SOURCE.md`) |
| Ch. 19 (exploration) | `planck-exploration/` (`PLANCK-EXPLORATION.md`, `planck_numbers.py`, `PLANCK-TESTS-PROPOSAL.md`, `STEP0-AND-LOW-EFFORT-PREREGISTRATION.md`, `STEP0-AND-LOW-EFFORT-REPORT.md`, `step0_low_effort.py`, `s1_readoff.py`, `NEXT-STEPS-PREREGISTRATION.md`, `NEXT-STEPS-REPORT.md`, `next_steps.py`) |
| Whole study in one document | `HFT-STUDY-COMPLETE-OVERVIEW.md` (with every formula), `HFT-STUDY-DATA-APPENDIX.md` (data sources; written 10 November) |
| Ch. 20 | `clinton-field/` (claims, whole-field rule W, heat ratio, chameleon, S1, E1–E5), `r8-large-scales/` (R8-1 to R8-5B), `l3-gaia/` (L3, L3B) |
| Ch. 21–23 | `next-phase/` (A0-AND-SWITCH-PLAN, A3-A2, A4, B1–B4, COMBINED-PLAN, STAGE1-DATA-STATUS, STAGE2-AC, STAGE2B, STAGE4-CERN-DECISION); `data/desi_dr2/` |
| Formal consolidated status (stage 5) | `WHERE-WE-ARE-NOW-FORMAL.md` |
| Results we have not checked | `external/2026-11-06-simulations-handoff/` |
