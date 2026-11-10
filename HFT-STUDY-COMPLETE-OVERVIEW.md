# Testing Helix Field Theory Against the Sky: The Complete Study

*Covers all work from 5 to 10 November 2026. Prepared for John Holder. Theory by Clinton Desveaux.*

*Companion document: `HFT-STUDY-DATA-APPENDIX.md` lists every dataset, sample size, source and results file. This document explains the study and gives every formula used, exactly. It does not repeat the data tables.*

---

## How to read this document

- **Part 1** is a two-page summary of everything.
- **Part 2** explains the puzzle the theory addresses, for a reader with no astronomy background.
- **Part 3** sets out the theory's equations.
- **Part 4** explains how every test was run.
- **Parts 5 to 11** go through the study by question, not by date. Each test says what was predicted, what was done, what came out and what it means.
- **Part 12** says where things stand and what is still open.
- **Part 13** is a short timeline of the order the work was done in.
- **Part 14** is the complete formula reference: every equation in one place, with every symbol defined and every fitted constant.
- **Part 15** is a glossary.

Outcome words are used consistently:

- **Supported:** the test's rule, written down in advance, was passed.
- **Not supported:** it was failed.
- **Not detected:** a signal was looked for and not found. This limits its size but does not disprove it.
- **Cannot tell:** the data are unable to decide.
- **Blocked:** the test could not be run with the data or inputs available.
- **Exploratory:** an idea tried after seeing data. It is a lead, not evidence.

---

## Part 1. Summary

**What the theory says.** Helix Field Theory (HFT) proposes that gravity carries an extra, twisting component, pictured as a helix. In galaxies this would add pull beyond what the visible stars and gas supply, which is the job usually given to dark matter. In some versions the extra pull is "handed": it treats matter spinning one way differently from matter spinning the other way.

**What was done.** The theory's rotation laws were tested against 153 galaxies with measured rotation curves, the Milky Way, 34 non-rotating dwarf galaxies, the Solar System, about 5,600 galaxies with velocity maps, and several samples of Milky Way stars. Rules for passing and failing were written down before each main test.

**What came out, in nine points.**

1. **The two original rotation laws fail.**
   - The "worldline" law predicts a speed boost in galaxy centres that never switches off. The data show no such boost: speeds there match the visible matter to 2 ± 5 km/s where the law predicts 66 km/s.
   - The "constant pitch" law fits galaxies only because it has two free constants per galaxy. Its own distinctive shape appears in none of the 153 galaxies.
2. **The scaling the theory relies on is right.** A galaxy's outer speed follows its visible mass to the one-quarter power, to about 17%.
3. **The field cannot come from rotation alone.** Dwarf galaxies with no net rotation show the largest extra pull of all, so every mass must source the field.
4. **A rebuilt version passes every rotation test.** Called the "switched bridge", it has:
   - an extra pull sourced by every mass;
   - a strength that follows the visible mass;
   - a switch-off where the pull from visible matter is strong.

   It matches galaxies as well as the leading alternative (MOND), and passes the dwarfs, the Milky Way and the Solar System. A second route, treating the helix pitch as a property of the field, arrives at nearly the same law.
5. **That working version behaves like MOND.** Rotation curves alone cannot tell the two apart. What could tell them apart is handedness.
6. **Handedness has not been detected.**
   - **Cosmic handedness** (one fixed direction in the universe): |ε_h| < 0.07.
   - **Local handedness** (each galaxy's field follows its own spin): −0.38 to +0.17 from the direct two-disk measurement.
   - **Watch item:** counter-rotating gas remains about 7% slow after the best available turbulence correction. That gas is unsettled, so this is not a detection.
7. **Other proposed signatures were not found:** no memory of a galaxy's past, no corkscrew in the wake of the Large Magellanic Cloud, no discrete steps or classes, and no angle effect peaking at 90° that survives the turbulence correction.
8. **The Milky Way's steep outer decline is real and unexplained.** It is steeper than in 91–99% of comparison galaxies, and is not explained by galaxy type or surroundings.
9. **Further progress needs inputs from the theory:**
   - a rule for which way the field points in a galaxy with two opposite disks;
   - a written field equation;
   - a law for wakes;
   - a value for the proposed signal-speed factor.

**One unexpected item.** A group of very slow dwarf galaxies (rotating at 18–48 km/s) shows far less extra pull than any version of the theory, or MOND, allows. It survived every check that could be run. The likely explanations are limits of the data for such slow galaxies, which could not be tested here.

---

## Part 2. The puzzle

A galaxy is a slowly rotating collection of stars and gas. A **rotation curve** is a graph of orbital speed against distance from the galaxy's centre.

If the visible matter were all there is, speeds should fall off far from the centre, as the planets farther from the Sun move more slowly. Instead, in most disk galaxies the speeds stay roughly flat far beyond where most of the visible matter ends. Something pulls harder than the visible matter can.

There are two standard answers.

- **Dark matter.** An unseen halo of mass surrounds each galaxy. This is the mainstream view.
- **MOND** (Modified Newtonian Dynamics, Milgrom 1983). Only the visible matter exists, but gravity follows a different rule when the pull becomes very weak. One constant, the acceleration a₀, says where the change sets in.

MOND describes galaxy rotation well with that single constant. For a new theory, fitting rotation curves is therefore not enough: it has to predict something MOND does not, and the sky has to show it. That question runs through the whole study.

**The quantities used throughout.** At a point a distance r from a galaxy's centre:

```
g   = v² / r            the actual inward pull (acceleration), from the observed speed v
g_N = v_b² / r          the pull the visible matter alone would give ("Newtonian" pull)
E   = v² − v_b²         the excess in squared speed that needs explaining
```

Here v_b is the speed the visible matter (stars and gas, also called baryons) would produce on its own.

---

## Part 3. The theory's equations

### 3.1 The helix

A helix is the shape of a spring. Two numbers describe how it bends and twists: curvature κ and torsion τ. For a helix of radius r whose coils advance at a rate set by the pitch a:

```
κ = r / (r² + a²)
τ = a / (r² + a²)
```

Torsion changes sign when the helix changes from right-handed to left-handed. That sign is where handedness enters the theory.

### 3.2 Constant pitch ("H-01")

The original model gives the helix one fixed pitch a for a whole galaxy and adds an inward pull proportional to torsion:

```
g_H = Γ · τ
v²  = v_b² + Γ · a · r / (r² + a²)
E(r) = Γ · a · r / (r² + a²)
```

Γ is the coupling strength, in (km/s)². The framework's "Proposition H-01" states four properties of E(r):

```
1. E has one maximum, at r = a, of height Γ/2.
2. For any threshold below the peak, E exceeds it on exactly one interval (r₋, r₊).
3. r₋ · r₊ = a².
4. E ≈ Γ·a / r far from the centre.
Also: E(r) = E(a²/r).
```

So the signature of this model is a single peak in the excess, then a decline.

### 3.3 Worldline ("H-01W")

The second version identifies the helix with each star's path through space and time. A star on a circular orbit, drawn with time as a third axis, traces a helix:

```
X(t) = (c·t,  r·cos ωt,  r·sin ωt)        ω = v / r
pitch:  a = c / ω
```

That fixes the pitch from the orbit itself and adds an inward acceleration proportional to the star's own speed:

```
extra acceleration = v₀ · v / r           with  v₀ = Γ / c
v² = v_b² + v₀ · v
v  = v₀/2 + √( v₀²/4 + v_b² )            (the positive solution)
```

v₀ is the field's flow speed. Two consequences follow directly.

- **An inner boost that never switches off.** Where visible matter dominates, v ≈ v_b + v₀/2.
- **Handedness.** Matter rotating against the field is pushed outward instead:

```
co-rotating:       v² = v_b² + v₀ · v
counter-rotating:  v² = v_b² − v₀ · v
gap between two opposite disks at the same radius:  v_co − v_counter = v₀
```

Written as a Lagrangian (the compact form from which equations of motion follow), with h = +1 or −1 for the two senses:

```
L = (m/2)·(ṙ² + r²·φ̇²) − m·Φ_b − h·m·v₀·r·φ̇
```

**Check of the derivation.** The framework used ordinary (Euclidean) helix formulas on a path through spacetime. Redone in proper relativistic form, with β = v/c and γ = 1/√(1 − β²):

```
                Euclidean (framework)      Relativistic (Lorentzian)     Leading order
curvature κ     r·ω² / (c² + v²)           γ²·v² / (r·c²)                v² / (r·c²)
torsion τ       c·ω / (c² + v²)            γ²·ω / c                      v / (r·c)
ratio of the two forms:  γ²·(1 + β²) ≈ 1 + 2β²
```

At 220 km/s the difference is 1.1 × 10⁻⁶, so nothing in the tests depends on the approximation.

### 3.4 The scaling with mass

The natural choice for the flow speed ties it to the galaxy's total visible mass M_b:

```
v₀ = (G · M_b · a₀)^(1/4)
```

This is the **Tully–Fisher relation**: visible mass proportional to the fourth power of rotation speed. The standard value of the acceleration constant, from MOND fits, is a₀ = 1.2 × 10⁻¹⁰ m/s².

### 3.5 The field equation Clinton supplied

Clinton's field equation (Lagrangian) arrived after the main rules were fixed. Its terms, and what each could and could not do:

| Term | What it could supply | What is still missing |
|---|---|---|
| −¼·Z(φ)·F_μν·F^μν | The speed-dependent force of H-01W (a field with A_φ = h·v₀) | A coupling to matter proportional to mass |
| (λ/M_Pl)·φ·R·R̃ | Handed (mirror-asymmetric) gravity | A value for λ; the 1/M_Pl factor makes it negligible unless λ is enormous |
| ½·T_μ·T^μ and (Θ₈/32π²)·ε·T·T | Torsion dynamics and a topological charge | Torsion of this kind couples to intrinsic spin, which stars and gas do not carry in bulk |
| λ·W(x)·φ·T_μ·T^μ | The switch-off the data require | A definition of W(x) in terms of something measurable |
| V₈(φ) | Structure in the particle sector | No role in rotation curves |

Three further points from Clinton, and what they imply:

- **Teleparallel gravity** (gravity carried entirely by torsion). Its standard form gives the same predictions as General Relativity, so on its own it produces no extra pull. HFT needs a modified version with its own rotation law.
- **A nonsymmetric basic tensor.** Its antisymmetric part has the same six-component structure as an electromagnetic field, so it could supply the speed-dependent force. The coupling to ordinary matter and the switch-off are still needed. Early theories of this kind were unstable (Damour, Deser and McCarthy 1993).
- **Eightfold ("Bott") structure.** The periodicity statement as written was incorrect. The correct form is KO(X) ≅ KO(S⁸∧X).

---

## Part 4. How the tests were run

### 4.1 The rules

- **Written down first.** For every main test, the prediction and the pass/fail rule were committed before the data were compared. Changes were recorded with their reasons.
- **Tested on unseen galaxies.** Constants meant to be universal were fitted on four-fifths of the galaxies and then used, unchanged, to predict the remaining fifth. This was repeated five times so every galaxy was predicted once.
- **Same benchmarks every time.** Every model was compared with visible matter alone, a standard dark-matter halo, and MOND.
- **Two kinds of error kept apart.** In the later work every finding had to survive two checks: (A) the data being unable to tell, and (B) the analysis creating a pattern that is not in the physics.
- **No invented numbers.** Anything uncertain is marked as unverified.

### 4.2 The visible matter

For each galaxy the catalogue supplies the speeds its stellar disk, bulge and gas would each produce alone. They combine as:

```
v_b² = Υ_d · v_disk·|v_disk| + Υ_b · v_bul·|v_bul| + v_gas·|v_gas|
M_b  = Υ_d · L_disk + Υ_b · L_bul + 1.33 · M_HI
```

Υ is the mass-to-light ratio: solar masses of stars per unit of starlight. The main run fixes Υ_d = 0.5 (disk) and Υ_b = 0.7 (bulge) at 3.6 μm. A second run lets each galaxy's ratios vary within a shared 0.1-dex spread. The factor 1.33 adds helium to the hydrogen gas.

### 4.3 The benchmarks

```
Visible matter only:   v = v_b

Dark-matter halo (NFW):
    v² = v_b² + V₂₀₀² · m(c·x) / ( x · m(c) )
    m(y) = ln(1 + y) − y / (1 + y)
    x = r / r₂₀₀ ,   r₂₀₀ = V₂₀₀ / (10 · H₀) ,   H₀ = 73 km/s/Mpc
    free per galaxy: V₂₀₀ (characteristic speed), c (concentration)

MOND (radial acceleration relation):
    g = g_N / ( 1 − exp( −√(g_N / a₀) ) )
    v = √(g · r)
    one constant for all galaxies: a₀
```

### 4.4 The four main checks

1. **Unseen-galaxy fit.** The average miss per data point on unseen galaxies must be no more than 20% worse than MOND's.
2. **Inner boost.** Where visible matter dominates (g_N above 10 × 1.2 × 10⁻¹⁰ m/s²), the observed speed must not fall short of the predicted boost by more than 3 standard errors.
3. **Mass scaling.** Visible mass must scale as speed to the power 4, within 2 standard errors.
4. **Persistent misses.** The share of galaxies with two or more neighbouring points missed by more than 3σ must not exceed MOND's share by more than 10 percentage points.

### 4.5 Reading the numbers

```
χ² = Σ ( (v_model − v_obs) / error )²        the total miss, in units of the error bars
χ²/point = χ² / (number of points)           about 1 means "fits within the error bars"
χ²ν = χ² / (points − free constants)
BIC = χ² + k · ln N                          k free constants, N points; lower is better
```

- **σ (sigma)** measures how surprising a result is if nothing is there. About 1 in 20 results reach 2σ by chance; about 1 in 370 reach 3σ. Most detections here required 3σ.
- **dex** is a step of a factor of ten on a logarithmic scale. 0.1 dex is about 26%.
- **ρ (rho)** is a rank correlation from −1 to +1.
- **kpc** (kiloparsec) is about 3,260 light years. The Sun is about 8 kpc from the Milky Way's centre.
- Scores near 60 per point are typical for every universal model on this data, MOND included, because a few galaxies have very small error bars. The useful comparison is between models on the same data.

---

## Part 5. Do the original laws work?

### 5.1 The math and the machinery

**Predicted.** The four properties of E(r) in section 3.2.

**Done.** Numerical checks on 50 random choices of a and Γ; 18 simulated galaxy samples built from each model with real radii and noise.

**Found.** All four properties hold. In 18 of 18 simulated samples the pipeline identified the model that made them, and recovered the constants to within 0.3%.

**Means.** The mathematics is sound and the tools find known answers.

### 5.2 The always-on inner boost (worldline law)

**Predicted.** Stars in galaxy centres should move about v₀/2 faster than visible matter explains.

**Done.** 91 points in 15 galaxies where visible matter dominates.

**Found.** Observed speeds match the visible matter to 2 ± 5 km/s. The mass-scaled worldline law predicts 66 km/s there, 14σ away. In a follow-up, 11 galaxies were each given their own v₀ fitted to their outer parts. That v₀ then over-predicted the inner curve by a median 78 km/s in all 11.

**Means.** Not supported. No single v₀ fits both the inside and the outside of the same galaxy. This is the decisive failure of the worldline law.

### 5.3 Universal constants on unseen galaxies (worldline law)

**Predicted.** One constant predicts unseen galaxies about as well as MOND.

**Found.** Scores on unseen galaxies (lower is better): visible matter only 616; worldline with one v₀ 328; worldline with mass scaling 138; MOND 60. To shrink the inner boost, the fits pushed a₀ about 7 times below the value that makes outer speeds right.

**Means.** Not supported.

### 5.4 The mass scaling

**Found.** The measured power is 3.60 ± 0.10, not exactly 4. With the standard a₀, the scaling still predicts each galaxy's outer speed to 0.068 dex (about 17%).

**Means.** Partly supported. The scaling is essentially right; the force built on it is what fails.

### 5.5 The constant-pitch peak

**Predicted.** The excess E rises to one peak at r = a and then falls.

**Found.** The law fits well galaxy by galaxy, but with two free constants per galaxy it is mathematically the same as a dark-matter halo of finite mass, so a good fit proves nothing. Its own shape is absent: in 82% of galaxies the excess is still rising at the last measured point, and no galaxy shows a closed single peak.

**Means.** Not supported.

**Where Part 5 leaves things.** The original laws fail as written. Two things survive: the mass scaling, and a clear requirement that the extra pull must switch off where visible matter is dense.

---

## Part 6. The Milky Way

### 6.1 Which model fits our galaxy?

**Done.** Two independent rotation curves from the Gaia satellite (Ou et al. 2024; Jiao et al. 2023), with a standard model of the Milky Way's visible matter.

**Found.**

- Both curves fall in the outer parts, by about 3.1 to 3.6 km/s per kpc beyond 19 kpc.
- Constant pitch gives the best fit of all models, with its peak at a = 15.7 kpc. Clinton's article points to about 15 kpc.
- With its two free constants, that fit is mathematically a dark halo of finite mass 2.3 × 10¹¹ solar masses, matching published estimates. It cannot be told apart from a light dark-matter halo.
- The worldline law fails here too. MOND also struggles with the decline, which is a known open problem for MOND.

**Means.** The Milky Way is the one place constant pitch stands out, but the fit is not distinctive. It would count as evidence only if the 15 kpc radius were predicted from the field instead of fitted.

### 6.2 Is the outer drop real, and what explains it?

A measure called the **extra drop** was defined for this. It compares how fast the observed curve falls with how fast the visible matter says it should, beyond a natural radius:

```
r* = 2 · √( G · M_b / a₀ )                         the "escape-point" radius
extra drop = (d ln v / d ln r) observed − (d ln v / d ln r) expected from visible matter
             (expected slope taken from the MOND formula as a neutral baseline)
```

For the Milky Way r* = 16.9 kpc, which is where the decline begins, with nothing fitted.

| Question | Result | Outcome |
|---|---|---|
| Is the drop real? | −0.31 overall; still −0.35 ± 0.13 and −0.25 ± 0.15 using only the cleanest data. Steeper than 91–99% of comparison galaxies | Real |
| Is it a universal edge at r*? | 144 of 153 galaxies have data beyond their own r*, and most stay flat | Not supported |
| Is it tied to galaxy type? | The 11 galaxies most like the Milky Way range from −0.14 to +0.18 | Not supported |
| Is it tied to surroundings? | Grouped and isolated galaxies differ by +0.002 ± 0.041 | Not supported |

**Means.** The decline is real and unusually steep, and none of the general explanations works. A cause specific to our galaxy remains the leading idea. The most obvious candidate, the Large Magellanic Cloud, is tested in Part 9.

---

## Part 7. What the extra pull has to look like

### 7.1 Three attempted repairs (exploratory)

Three changes to the worldline force were tried:

```
1. Local source:        v₀(r) = ( G · M_enc(r) · a₀ )^(1/4)
2. Switch-off:          v₀ multiplied by  1 / (1 + g_N / g†)
3. Outer cutoff added:  also multiplied by  1 / (1 + (r / R_c)²) ,  R_c = k · √(G · M_b / a₀)
```

**Found.** The switch-off removes the inner-boost failure. The outer cutoff is rejected: the fit pushes R_c to infinity, because many galaxies stay flat far beyond where the Milky Way starts to fall. None of the three matches MOND overall.

**Means.** A force proportional to the star's own speed is strongest where stars move fastest, in the inner parts. The data want the opposite: an extra pull that weakens as the visible pull strengthens. Giving up the speed-proportional form costs the built-in handedness, a trade-off the theory has to address.

### 7.2 Comparison with MOG (benchmark)

MOG (Moffat's scalar–tensor–vector gravity) descends from the nonsymmetric-tensor line Clinton pointed to. Its pull around a mass M is:

```
a(r) = (G · M / r²) · [ 1 + α − α · exp(−μ·r) · (1 + μ·r) ]
published constants: α = 8.89 ,  μ = 0.042 per kpc
refitted here:       α = 2.41 ,  μ = 0.155 per kpc
```

**Found.** MOG passes the inner-boost test and, refitted, predicts the Milky Way's decline well. It fits the galaxy sample poorly overall, because one fixed switch radius cannot suit both dwarfs and giants.

**Means.** MOG and the worldline law fail in opposite places. A working version needs both a switch-off and a strength that scales with each galaxy's mass.

### 7.3 Where does the field come from? Non-rotating dwarfs

Three readings of the theory were set out:

- **A, rotation only.** Systems with no net spin should show no extra pull.
- **B, time only.** Every mass sources the field through its motion through time.
- **A + B, both.** Clinton's reading. With no net rotation the handed part cancels, so here it predicts the same as B.

Dwarf spheroidal galaxies are held up by random star motions, not rotation. The mass their motions imply, and reading B's prediction for the random speed σ, are:

```
M_dyn = 580 · r_h · σ²                 (solar masses; r_h in parsecs, σ in km/s)
σ⁴ = (4/81) · G · M★ · a₀              reading B's prediction
```

**Found.** Under A, the observed mass is a median 77 times the prediction. Under B, it is a median 3.1 times, with the brighter dwarfs close (Fornax 1.1 times, Leo I 1.3 times) and the faintest under-predicted by 10 to 100 times, a known difficulty for MOND-like laws too.

**Means.** The field cannot come from rotation alone. A part sourced by every mass is required. That leaves the handed, rotation-linked part as the theory's distinctive signature.

---

## Part 8. Building a version that works

### 8.1 The proposed "bridge" as written

**Proposed.** Couple the scalar field φ to torsion through a "witness" term, with W(x) switching it off in dense regions.

**Done.** Its consequences for weak gravity were derived and fitted:

```
∇²φ = −σ · W · g²                       the scalar is sourced by gravitational field energy
g = g_N / (1 − K · W · φ)               the scalar rescales gravity
W = 1 / (1 + (g_N / g_c)²)              the switch-off
handed part added separately:  h · ε_h · W · v₀ · v
```

**Found.** The witness coupling is inert: the best fit boosts outer speeds by 0.1%. A field sourced this way falls off too fast to keep rotation curves flat, and it runs away if made stronger.

**Means.** Not supported as written. The lesson: the every-mass part needs a different kind of field equation, one whose pull falls off as 1/r with strength √(G·M_b·a₀). In field-theory terms, that means a kinetic term that is a function of (∂φ)²/a₀² instead of the ordinary ½(∂φ)².

### 8.2 The switched bridge

Putting the three required pieces together gives the model that works:

```
g = g_N + (1 + h·ε_h) · W · √(g_N · a₀)
W = 1 / (1 + (g_N / g_c)²)
v = √(g · r)
```

- g_N is the pull of visible matter.
- W is the switch-off: close to 1 where the visible pull is weak, close to 0 where it is strong.
- g_c is the threshold where the switch-off acts.
- h is +1 for matter rotating with the field and −1 against it.
- ε_h is the strength of handedness.

Rotating disks feel an effective strength a₀·(1 + ε_h)². Non-rotating dwarfs feel a₀ alone, because the handed part cancels over random orbits. So comparing disks with dwarfs gives one estimate of ε_h.

**Fitted constants** (on the galaxy sample, stable across the five splits):

```
disk strength  A_disk = a₀·(1 + ε_h)² = 8.35 × 10⁻¹¹ m/s²  =  2,578 (km/s)²/kpc
switch-off     g_c                    = 2.30 × 10⁻¹⁰ m/s²  =  7,082 (km/s)²/kpc
```

**Found.**

| Test | Result | Outcome |
|---|---|---|
| Unseen galaxies | 60.1 per point; MOND 59.6 | Pass |
| Inner boost | +1 ± 6 km/s | Pass |
| Persistent misses | 68% of galaxies; MOND 71% | Pass |
| Dwarfs | Median 1.38 times the prediction | Pass |
| Solar System | Extra acceleration at Saturn 9.15 × 10⁻¹⁹ m/s² | Pass |
| Milky Way | Better than MOND, though the decline is too shallow | Pass |
| Two counter-rotating galaxies | NGC 4550 is 2.6σ off | Fail |

The one failure depends on an assumed mass-to-light ratio for the dwarfs. With realistic values (1.5 to 3 instead of 1) the implied ε_h moves from −0.43 to between −0.29 and +0.06, and the failure disappears.

**A later check of the switch-off itself.** Observed and predicted speeds were compared zone by zone, from switch fully on to fully off. Every zone matches to within about 1–3%. Without the switch-off, the model overshoots by 15 to 29 km/s in the dense zones.

**Means.** This is the first HFT-derived model to pass every galaxy, dwarf and Solar System test. Its success comes from the parts it shares with MOND. Without the handed term it is a MOND-type theory with a particular switch-off. Whether HFT is a distinct theory rests on ε_h.

### 8.3 Pitch as a property of the field (exploratory)

Clinton clarified that the helix pitch belongs to the field and may vary from place to place. Writing the local pitch as a multiple of the radius:

```
a = η · r                               η = tan ψ, the tangent of the local pitch angle ψ
v² = v_b² + Γ · η / (1 + η²)            the extra squared speed can never exceed Γ/2
```

This form has no handedness, because the force no longer depends on the star's velocity.

**Step 1: what pitch do the data require?** Each point was solved for its pitch:

```
s = E / Γ
η = ( 1 − √(1 − 4·s²) ) / (2·s)         the small-pitch solution (η and 1/η give the same torsion)
```

The required pitch angles are small (median 3.5°) and follow the square root of the visible mass enclosed, M_enc = v_b²·r/G.

**Step 2: a pitch law.** Three laws were tested. The one that works:

```
η / (1 + η²) = W · (M_enc / M_x)^β  ,   W = 1 / (1 + (g_N / g_c)²)
fitted:  Γ = 1.724 × 10⁶ (km/s)² ,  β = 0.512 ,  M_x = 2.142 × 10¹⁴ solar masses ,
         g_c = 6,896 (km/s)²/kpc = 2.23 × 10⁻¹⁰ m/s²
implied acceleration scale:  Γ² / (G · M_x) = 1.05 × 10⁻¹⁰ m/s²
in words:  tan ψ ≈ √(G · M_enc · a₀) / Γ
```

**Found.** A constant pitch angle fails (score 496), and a pitch set by local gravity fails (335). A pitch set by enclosed mass, with the switch-off, scores 64 against MOND's 60, passes the inner-boost test and predicts the Milky Way better than MOND. The exponent 0.51 and an acceleration scale near the standard a₀ both emerged without being imposed.

**Means.** Supported as a description. It gives the theory a definite statement to derive. Without handedness, rotation curves cannot tell it from MOND.

---

## Part 9. Looking for what would set HFT apart

### 9.1 Handedness

Handedness is the one feature that could separate the theory from MOND. There are two possible meanings.

- **Local.** Each galaxy's field follows that galaxy's own spin. In an ordinary galaxy all the matter then rotates with the field, and the effect hides inside a₀. It can only be seen where some matter rotates the other way.
- **Cosmic.** One fixed direction in the universe sets the sense. Galaxies spinning with it and against it should then differ.

Seven tests bear on it.

**Test 1: disks against dwarfs.** Covered in section 8.2. ε_h = −0.43, moving to between −0.29 and +0.06 with realistic dwarf mass-to-light ratios. Not detected; roughly |ε_h| ≲ 0.4.

**Test 2: two known counter-rotating galaxies.** NGC 4550 and NGC 3593 give gaps of +33 ± 23 and −22 ± 23 km/s: opposite signs, each within about 1.5σ of zero. Inconclusive.

**Test 3: counter-rotating gas in 3,781 galaxies.** If ε_h > 0, gas rotating against a galaxy's stars should rotate slower than gas in similar normal galaxies. Each galaxy's gas speed V was compared with a baseline fitted on normal galaxies:

```
baseline:  log V = c₀ + c₁·log M★ + c₂·(g − r) + c₃·log n + c₄·log R_e
offset:    Δ = log V − baseline

predicted offset for gas at angle θ to the stars, measured at R = 1.15·R_e:
    Δ_pred = ½ · log₁₀ [ ( g_N + (1 + ε_h·cos θ)·W·√(g_N·a₀) ) / ( g_N + (1 + ε_h)·W·√(g_N·a₀) ) ]
    with  g_N = G · 0.55 · M★ / R² ,   a₀ = A_disk / (1 + ε_h)²
```

M★ is stellar mass, (g − r) is colour, n measures how concentrated the light is, and R_e is the radius containing half the light.

Counter-rotating gas is 16% slow, which by the letter of the rule counted as a detection. But the deficit is largest for perpendicular gas (48% slow at 60–120°), not at 180° where handedness predicts it, and it tracks gas turbulence. That is gas recently captured and not yet settled. Not supported.

**Test 4: two star disks in the same galaxy.** This is the direct measurement, free of any dwarf assumption. In 17 galaxies the light of two counter-rotating star disks was separated, and each disk's speed was corrected for its own random-motion lag (called asymmetric drift: stars with large random motions orbit more slowly than the true circular speed):

```
inclination from the axis ratio q:   cos² i = (q² − q₀²) / (1 − q₀²) ,   q₀ = 0.2
rotation of each disk:               v_φ = |V − V_sys| / ( sin i · ⟨cos φ⟩ )
radial random speed σ_R from the measured line-of-sight σ_los:
    σ_los² = σ_φ²·sin² i + σ_z²·cos² i ,   σ_φ²/σ_R² = 0.5 ,   σ_z²/σ_R² = 1 − β
drift correction:
    v_c² = v_φ² + σ_R² · [ −∂ln ν/∂ln R − ∂ln σ_R²/∂ln R + 1 − σ_φ²/σ_R² ]

predicted speeds of the two disks:
    v_co²      = R · [ g_N + (1 + ε_h)·W·√(g_N·a₀) ]
    v_counter² = R · [ g_N + (1 − ε_h)·W·√(g_N·a₀) ]
    a₀ = A_disk / (1 + ε_h)²
    g_N = G · M★ · f(<R) / R² ,   f = P( 2n , b_n·(R/R_e)^(1/n) ) ,   b_n = 2n − 1/3 + 0.009876/n
predicted gap = v_co − v_counter
```

ν is each disk's density of stars, β an assumed shape of the random motions (0, varied to ±0.3), P the regularised incomplete gamma function, and n the Sérsic index. "Co" was defined in advance as the brighter disk.

The result is ε_h = −0.18 ± 0.15, with a 95% range of −0.38 to +0.17. Not detected. The measured gaps (median 43 km/s, both signs) are much larger than the theory can produce at ε_h = 0.4 (median 9.5 km/s). They come mostly from the two disks being different populations of stars. If "co" is defined instead by the disk the gas follows, the answer flips to +0.45 ± 0.28.

**Test 5: one cosmic direction, at outer radii.** Outer radii are where the switch-off is fully open and any handed effect is largest. For 1,959 galaxies with a known three-dimensional spin direction, the outer gas speed was compared between galaxies spinning with and against each of 2,000 trial directions n̂:

```
spin vector of a galaxy:   s = a·ℓ + sin i · ( r̂ × ℓ )
    ℓ = direction from us to the galaxy
    r̂ = receding direction of the velocity field on the sky
    a = ±cos i, the part along the line of sight, from the winding of the spiral arms
handed sense:              h = sign( s · n̂ )

sensitivity of each galaxy's outer speed to ε_h:
    k = W·√(g_N·a₀) / [ 2 · ln 10 · ( g_N + W·√(g_N·a₀) ) ]
model for each galaxy's offset from the mass–speed trend:   Δ = ε_h · k · h
limit valid for any direction:   U = max over directions of ( |ε_h| + 1.96·σ )
```

No direction stands out: the best one reaches 3.5σ, and shuffled data reach 3.9σ typically. For any direction, |ε_h| < 0.073. Not detected, and about five times tighter than Test 4.

**Test 6: settled cold gas.** The clean version of Test 3 needs gas that is demonstrably settled, mapped in radio or millimetre light. A search of every reachable survey found none of the settled misaligned galaxies with such maps. Blocked.

**Test 7: is the angle effect sin-shaped or cos-shaped?** From John's separate work on motor control came an analogy: an effect whose size depends on geometry, largest when two directions are at right angles. Two shapes were fitted to the gas offsets of Test 3, alone and together:

```
handed (cos) shape:      Δ = c − k_h · (1 − cos θ) / 2        grows steadily to 180°
orthogonal (sin) shape:  Δ = c − k_s · sin θ                  peaks at 90°
mixed:                   Δ = c − k_h · (1 − cos θ)/2 − k_s · sin θ

turbulence correction (pressure support):
    V_c² = V² + k · σ_int² ,   σ_int² = max( σ_gas² − 70² , 0 ) ,   k = 2 fixed in advance
geometry check:          Δ = c − k_s·sin θ − k_g·sin θ·( sin i − mean sin i )
```

σ_gas is the measured turbulence; 70 km/s is the instrument's own blurring. Random gas motions hold gas up like pressure, so turbulent gas rotates slower than gravity alone would make it; the correction adds that support back.

| Shape | Angle only | With a straight-line turbulence term | With the pressure correction (k = 2) | Outcome |
|---|---|---|---|---|
| Sin | 0.279 ± 0.023 | 0.323 ± 0.023 | 0.039 ± 0.014 (2.7σ) | Not supported |
| Cos | 0.204 ± 0.021 | 0.216 ± 0.021 | 0.051 ± 0.010 (5.0σ) | Watch item |

A follow-up mapped the sin coefficient against the strength k of the correction. It is a smooth function of k alone:

```
k_s(k) ≈ 0.294 · exp( −k / 1.18 ) − 0.023         crossing zero near k = 3.05
```

Nothing in the data fixes k independently, so the sin term has no value of its own. A sin coefficient fitted in one half of the sample predicts the other half near 90°, but it under-predicts the deficit at large angles in 8 of 10 fits. The data lean toward large angles, which a sine does not. No stable constant was found.

The cos term is a different matter. It passes every rule written in advance, and it barely moves as k changes. Counter-rotating gas remains about 7% slow after correction, which would correspond to ε_h ≈ +0.3. The cautions are real: the gas is almost all unsettled, the size depends on k, the corrected offsets do not rise steadily to 180°, and +0.3 is above the +0.17 limit from Test 4. It is a watch item, not a detection.

**Where handedness stands.**

| Version | Limit or value | Source |
|---|---|---|
| Cosmic | Below 0.07 | Test 5 |
| Local | −0.38 to +0.17 | Test 4 |
| Local, from disks against dwarfs | About −0.4 to +0.1, depending on an assumed ratio | Test 1 |
| Local, from unsettled gas after correction | About +0.3, watch item only | Test 7 |

### 9.2 Does the field remember the past?

**Predicted.** If the field relaxes toward its present value only slowly, galaxies with a disturbed past should carry extra field and rotate faster:

```
∂φ/∂t = −(φ − φ_eq) / τ                τ is the memory time
```

**Done.** 848 galaxies with settled gas, compared against three measures of history: recent mergers, the pull of the nearest neighbour, and the mass of the surrounding group.

**Found.** No measure shows faster rotation. Any extra speed is below 1 to 2%.

**Means.** No detectable memory. A memory long enough to matter for colliding galaxy clusters (about 150 million years) should have shown up.

**Related: the Bullet Cluster** (preliminary). In this pair of colliding clusters, the mass seen through the bending of light sits with the galaxies, not with the gas that holds most of the visible mass. The switched bridge puts the mass with the gas and comes up about 2.5 times short. Not supported.

### 9.3 Does the wake of the Large Magellanic Cloud twist?

The Large Magellanic Cloud, the Milky Way's largest companion, is moving through our galaxy's outskirts and leaves a wake of displaced stars. A handed or corkscrew field might twist that wake or make it lopsided.

```
density excess of the wake:   δ = n / n̄ − 1
rotation curve from star motions (Jeans equation):
    v_c² = ⟨v_φ²⟩ − ⟨v_R²⟩ · ( 1 + ∂ln ν/∂ln R + ∂ln⟨v_R²⟩/∂ln R )
star distances:
    RR Lyrae stars:   M_G = 0.32·[Fe/H] + 1.11
    Cepheid stars:    W = G − 1.90·(BP − RP)
                      fundamental mode:  W = −2.744 − 3.391·log P
                      first overtone:    W = −3.224 − 3.588·log P
pull of the strongest neighbour (tidal index):   Θ = max of log₁₀( L_K / d³ )
```

| Test | Result | Outcome |
|---|---|---|
| Rebuild the Milky Way's rotation curve facing toward and away from the Cloud | Too few stars beyond 19 kpc away from the Sun's side; a check against the published curve failed (63% of points matched; 90% required) | Blocked |
| Wake in two independent samples of distant stars | Wake confirmed in one sample (δ = +1.04 ± 0.18). No winding with distance and no helical flow in either | Not supported |
| Lopsidedness of the wake | −0.12 ± 0.06 and −0.15 ± 0.06 in the two samples, same direction | Watch item, about 2σ each |
| Disk rotation toward and away from the Cloud | The facing side is 31 ± 4 km/s faster at 12–20 kpc, but already 26 ± 3 at 6–10 kpc where the Cloud cannot matter | Not tied to the Cloud |

**Means.** The wake is real, but shows no corkscrew. The lopsidedness is a watch item that ordinary gravity could also produce.

### 9.4 Do signals arrive early?

One idea is that signals cross space faster by a factor f:

```
travel time = f · D / c
arrival-time shift:  Δt = (1 − f) · D / c
```

No test is possible without a value for f and a statement of where it applies. For scale: a neutron-star collision seen in both gravitational waves and gamma rays shows the two travel at the same speed to within about 10⁻¹⁵, so any f that affects one and not the other is already excluded. Blocked.

### 9.5 Steps, classes and switches

Clinton's eightfold structure suggests the field might come in discrete steps or classes.

- **Staircase switch-off (preliminary).** Replacing the smooth switch-off with staircases of 4 to 16 steps improves the fit slightly for every staircase, but 8 steps is not preferred: 4 scores best.
- **Clusters in any variable.** In the variable-isolation work (Part 10), no variable in any of the four equations shows a second cluster of values.
- **Eight external tests** run by John outside this work looked for steps, pitch clusters and harmonics, and reported finding none. These are saved but not verified here.

**Means.** No evidence for discrete classes.

---

## Part 10. Checking the equations from the inside

### 10.1 Isolating each variable

Fitting a whole curve can hide which variable is doing the work. So each variable in each of the four equations was solved for on its own at every one of 3,168 data points, holding the others at their published values. If the theory is right, a quantity meant to be constant should come out constant.

The inversions, with E = v² − v_b² and g = v²/r:

```
Constant pitch (Γ = 25,220 (km/s)², η₀ = 0.1692):
    Γ   = E · (1 + η₀²) / η₀
    η   = ( 1 − √(1 − 4s²) ) / (2s) ,   s = E / Γ
    a   = η · r
    v_b² (implied) = v² − Γ·η₀ / (1 + η₀²)

Worldline (a₀ = 532.3 (km/s)²/kpc = 1.725 × 10⁻¹¹ m/s²):
    v₀  = E / v
    a₀  = v₀⁴ / (G · M_b)
    M_b (implied) = v₀⁴ / (G · a₀)
    v_b² (implied) = v² − v₀·v

Switched bridge:
    a₀  = ( (g − g_N) / W )² / g_N
    W   = (g − g_N) / √(g_N · a₀)
    g_c = g_N / √(1/W − 1)
    ε_h = (g − g_N) / ( W · √(g_N · a₀) ) − 1
    n   = ln(1/W − 1) / ln(g_N / g_c)          for a switch of the form W = 1/(1 + (g_N/g_c)ⁿ)
    g_N (implied): solved numerically from  g = g_N + W(g_N)·√(g_N·a₀)

Pitch field:
    Γ   = E / s_model ,   s_model = W · (M_enc / M_x)^β
    M_x = M_enc · (Γ·W / E)^(1/β)
    β   = ln( E / (Γ·W) ) / ln( M_enc / M_x )
    η   = small-pitch solution of  s = E / Γ
    g_c = g_N / √(1/W − 1) ,  with  W = E / ( Γ · (M_enc / M_x)^β )
```

**Found.**

- **The pitch-field exponent β is constant:** 0.509, varying by only 0.04 dex from galaxy to galaxy, with no drift, no outlier galaxy and no clustering. The inversion compresses its scatter, so it looks steadier than the raw data.
- **The switched bridge shows no drift that survives the checks.** Its strength varies from galaxy to galaxy by an amount differences in mass-to-light ratio could produce.
- **The original laws fail through steady drift, not noise.** Under constant pitch, the required pitch rises with enclosed mass, which is exactly the pitch-field law. Under the worldline law, the required v₀ rises outward.
- **Three exact degeneracies** (the data being unable to tell). Only a combination of constants enters each equation:

```
Constant pitch:   only  Γ·η₀ / (1 + η₀²)  is measured
Pitch field:      only  Γ · M_x^(−β)  is measured
Switched bridge:  only  a₀·(1 + ε_h)²  is measured in ordinary galaxies
```

- **The switch-off threshold cannot be read from the data.** For g_c and the steepness n, 46 to 60% of points have no solution. Across most of the range the switch is fully on or fully off, so the threshold barely affects the speeds.
- **The one unexpected item:** the slow dwarfs described in Part 1.

### 10.2 Is the switch-off tied to the right quantity?

The switch-off was refitted keyed to other quantities, in the form W = 1/(1 + (x/x_c)²):

| x, the quantity the switch responds to | Score on unseen galaxies | Inner-zone error |
|---|---|---|
| Pull of visible matter, g_N (as published) | 60.1 | +1.4 km/s |
| Orbital frequency of visible matter, v_b/r | 56.5 | +1.3 |
| Surface density, v_b²/r² | 58.3 | +1.7 |
| Radius (inverse) | 63.2 | −9.5 |
| Speed of visible matter, v_b | 69.3 | −15.6 |
| Enclosed mass | 63.6 | −19.0 |
| No switch-off | 63.6 | −19.0 |

Orbital frequency looks better, and it is the quantity that sets the helix pitch in the worldline picture. But the whole gain comes from two galaxies (UGC 2953 and NGC 5055). Without them the scores are 40.3 and 40.7. The pull of visible matter is as good a key as any that can be tested.

### 10.3 Leftover errors against untested properties

Each galaxy's leftover error under the switched bridge was compared with gas fraction, surface brightness, tilt, distance, disk size and bulge fraction. Nothing shows up except SPARC's own data-quality flag (ρ = −0.30): lower-quality galaxies rotate slower than predicted. That points to the data, and it fits the slow-dwarf outliers.

---

## Part 11. Results not verified here

Eight further tests were run by John outside this work and handed over on 6 November 2026. They were saved as provided and are **not verified and not counted** in any verdict above. Their stated conclusions: no steep switch, no pitch clusters or harmonics, no stepped variable, no "lipping" that carries over to new galaxies, no shared external pitch, no eight-step classifier, nothing rescued by removing two outlier galaxies, and no turbulence explanation for the poorly fitting tail.

---

## Part 12. Where things stand

**Established.**

- An extra pull that is sourced by every mass, scales with the visible mass, and switches off in strong gravity fits galaxies, dwarfs, the Milky Way and the Solar System:

```
g = g_N + W · √(g_N · a₀) ,   W = 1 / (1 + (g_N / g_c)²)
```

- The same law can be read as a helix pitch that grows as the square root of the mass enclosed:

```
tan ψ ≈ √(G · M_enc · a₀) / Γ
```

**Not established.** Anything that makes HFT different from MOND. Handedness, memory, corkscrew wakes, discrete classes, a 90° angle effect and timing effects have each come back not detected, not supported or blocked.

**Still open, and what would unblock it.**

| Open item | What it needs |
|---|---|
| Which way the field points in a galaxy with two opposite disks | A statement from the theory. It decides the sign of local handedness |
| The leftover deficit in counter-rotating gas | Settled gas at large angles: about 20 galaxies per angle range with radio or millimetre maps. No existing survey supplies them |
| Predictions for wakes and for the Rubin Observatory | A written field equation in closed form, and a law for how wakes form and fade |
| Timing tests | A value for f and where it applies |
| The Milky Way's 15 kpc feature | A prediction of that radius from the field itself |
| The toward-and-away rotation split | Star distances from Ou et al. 2024, which John is obtaining |
| The slow-dwarf outliers | Published gas turbulence and independent tilt measurements for those galaxies |
| Whether galaxy-to-galaxy spreads are real | A run of the working model with each galaxy's mass-to-light ratio free |
| Anything beyond rotation curves | Galaxy clusters, light bending and cosmology all need the written field equation |

**The honest one-line position.** The data support a specific law for the extra pull, and that law is one HFT can be made to produce; what the data do not yet show is any effect that only HFT predicts.

---

## Part 13. Timeline

| Date (2026) | Work |
|---|---|
| 5 Nov | Main tests of the two original laws on 153 galaxies and the Milky Way. Relativistic check of the derivation. Three attempted repairs. Milky Way drop checks. MOG benchmark. Non-rotating dwarfs. Review and test of the bridge proposal. The switched bridge. Gas test on MaNGA. Field-memory test. Bullet Cluster look. Pitch as a field property. Staircase check |
| 6 Nov | John's eight external tests handed over |
| 7 Nov | Wake of the Large Magellanic Cloud in four star samples. Surroundings test. Timing framework. Plan for the direct handedness measurement |
| 8 Nov | Two-disk handedness measurement in 17 galaxies. Cosmic-direction test at outer radii. Search for settled cold-gas data. The "Where We Are" document. Variable isolation |
| 9 Nov | Once-over checks: speeds through the switch-off zone, the switch-off key, untested properties. The sin-against-cos angle test |
| 10 Nov | Map of the sin term against the turbulence correction. This document |

---

## Part 14. Complete formula reference

### 14.1 Symbols

| Symbol | Meaning | Units |
|---|---|---|
| r, R | Distance from the galaxy's centre | kpc |
| v | Orbital (circular) speed | km/s |
| v_b | Speed the visible matter alone would give | km/s |
| g = v²/r | Actual inward pull | (km/s)²/kpc or m/s² |
| g_N = v_b²/r | Pull of visible matter alone | same |
| E = v² − v_b² | Excess squared speed | (km/s)² |
| M_b | Total visible mass of a galaxy | solar masses |
| M_enc = v_b²·r/G | Visible mass enclosed within r | solar masses |
| M★ | Stellar mass | solar masses |
| G | Gravitational constant, 4.30091 × 10⁻⁶ | kpc·(km/s)²/solar mass |
| c | Speed of light | km/s |
| a₀ | Acceleration constant; standard value 1.2 × 10⁻¹⁰ m/s² = 3,703 (km/s)²/kpc | m/s² |
| a | Helix pitch | kpc |
| Γ | Torsion coupling strength | (km/s)² |
| κ, τ | Curvature and torsion of a helix | 1/kpc |
| η = tan ψ | Tangent of the local pitch angle ψ | none |
| v₀ | Field flow speed (worldline law) | km/s |
| W | Switch-off factor, between 0 and 1 | none |
| g_c | Switch-off threshold | m/s² |
| n | Switch-off steepness (2 as published) | none |
| h | +1 with the field, −1 against it | none |
| ε_h | Strength of handedness | none |
| Υ_d, Υ_b | Mass-to-light ratios of disk and bulge | solar units |
| θ | Angle between gas and star rotation | degrees |
| i | Tilt (inclination) of a galaxy to our line of sight | degrees |
| σ | Spread of random speeds (also: standard deviation, in "3σ") | km/s |
| R_e | Radius containing half a galaxy's light | kpc |

Unit conversion: 1 (km/s)²/kpc = 3.2408 × 10⁻¹⁴ m/s².

### 14.2 The theory

```
Helix:              κ = r / (r² + a²)            τ = a / (r² + a²)

Constant pitch:     g_H = Γ·τ
                    v² = v_b² + Γ·a·r / (r² + a²)
                    peak of E at r = a, height Γ/2;   r₋·r₊ = a²;   E ≈ Γ·a/r far out;   E(r) = E(a²/r)

Worldline:          X(t) = (c·t, r·cos ωt, r·sin ωt) ,   a = c/ω ,   v₀ = Γ/c
                    v² = v_b² + h·v₀·v
                    v  = h·v₀/2 + √( v₀²/4 + v_b² )
                    gap between opposite disks = v₀
                    L = (m/2)(ṙ² + r²φ̇²) − m·Φ_b − h·m·v₀·r·φ̇

Mass scaling:       v₀ = (G·M_b·a₀)^(1/4)

Relativistic check: κ = γ²·v²/(r·c²) ,   τ = γ²·ω/c ,   correction factor γ²(1 + β²) ≈ 1 + 2β²
```

### 14.3 Visible matter and benchmarks

```
v_b² = Υ_d·v_disk|v_disk| + Υ_b·v_bul|v_bul| + v_gas|v_gas|          Υ_d = 0.5 ,  Υ_b = 0.7
M_b  = Υ_d·L_disk + Υ_b·L_bul + 1.33·M_HI

NFW halo:  v² = v_b² + V₂₀₀²·m(c·x) / (x·m(c)) ,  m(y) = ln(1+y) − y/(1+y) ,
           x = r/r₂₀₀ ,  r₂₀₀ = V₂₀₀/(10·H₀) ,  H₀ = 73 km/s/Mpc

MOND:      g = g_N / (1 − exp(−√(g_N/a₀)))          fitted a₀ = 1.21 × 10⁻¹⁰ m/s²

MOG:       a(r) = (G·M/r²)·[1 + α − α·exp(−μr)·(1 + μr)]
           published α = 8.89, μ = 0.042/kpc;   refitted α = 2.41, μ = 0.155/kpc

Milky Way visible matter (model B2):
           disks: double-exponential, each with mass M, scale length R_d, scale height z_d
           bulge: v² = G·M·R / (R + a_b)² ,  M = 1.55 × 10¹⁰ solar masses ,  a_b = 0.70 kpc
           stellar disk 3.65 × 10¹⁰ solar masses (R_d = 2.35 kpc);  total 6.16 × 10¹⁰
```

### 14.4 The Milky Way drop

```
r* = 2·√(G·M_b/a₀)
extra drop = (d ln v/d ln r)_observed − (d ln v/d ln r)_MOND baseline
```

### 14.5 Attempted repairs and the bridge

```
Local source:       v₀(r) = (G·M_enc(r)·a₀)^(1/4)
Switch-off:         v₀ → v₀ / (1 + g_N/g†)                    fitted g† = 1.87 × 10⁻¹⁰ m/s²
Outer cutoff:       v₀ → v₀ / (1 + (r/R_c)²) ,  R_c = k·√(G·M_b/a₀)

Bridge as written:  ∇²φ = −σ·W·g² ,   g = g_N / (1 − K·W·φ) ,   handed part h·ε_h·W·v₀·v
```

### 14.6 The switched bridge (the working model)

```
g = g_N + (1 + h·ε_h)·W·√(g_N·a₀)
W = 1 / (1 + (g_N/g_c)²)
v = √(g·r)

A_disk = a₀·(1 + ε_h)² = 2,578 (km/s)²/kpc = 8.35 × 10⁻¹¹ m/s²
g_c    = 7,082 (km/s)²/kpc = 2.30 × 10⁻¹⁰ m/s²
dwarfs alone: a₀ = 2.54 × 10⁻¹⁰ m/s² (assuming a dwarf mass-to-light ratio of 1)

two opposite disks:  v_co² = R·[g_N + (1 + ε_h)·W·√(g_N·a₀)]
                     v_counter² = R·[g_N + (1 − ε_h)·W·√(g_N·a₀)]
                     a₀ = A_disk / (1 + ε_h)²
```

### 14.7 Pitch as a field property

```
a = η·r ,   v² = v_b² + Γ·η / (1 + η²)
inversion:   s = E/Γ ,   η = (1 − √(1 − 4s²)) / (2s)
pitch law:   η/(1 + η²) = W·(M_enc/M_x)^β ,   W = 1/(1 + (g_N/g_c)²)
fitted:      Γ = 1.724 × 10⁶ (km/s)² ,  β = 0.512 ,  M_x = 2.142 × 10¹⁴ solar masses ,
             g_c = 6,896 (km/s)²/kpc = 2.23 × 10⁻¹⁰ m/s²
implied:     Γ²/(G·M_x) = 1.05 × 10⁻¹⁰ m/s² ,   tan ψ ≈ √(G·M_enc·a₀)/Γ
laws that failed:  constant η₀ (Γ = 25,220 (km/s)², η₀ = 0.169);   η = (g_x/g_N)^k
```

### 14.8 Dwarfs, memory, timing

```
M_dyn = 580·r_h·σ²                      σ⁴ = (4/81)·G·M★·a₀
∂φ/∂t = −(φ − φ_eq)/τ
travel time = f·D/c ,   Δt = (1 − f)·D/c
```

### 14.9 Gas tests

```
baseline:   log V = c₀ + c₁·log M★ + c₂·(g − r) + c₃·log n + c₄·log R_e
offset:     Δ = log V − baseline
handed prediction at R = 1.15·R_e, with g_N = G·0.55·M★/R²:
    Δ_pred = ½·log₁₀[ (g_N + (1 + ε_h·cos θ)·W·√(g_N·a₀)) / (g_N + (1 + ε_h)·W·√(g_N·a₀)) ]
settled gas:  σ_gas < 80.8 km/s  and  V/σ_gas > 1.5

angle shapes:   Δ = c − k_h·(1 − cos θ)/2 − k_s·sin θ
pressure correction:  V_c² = V² + k·σ_int² ,   σ_int² = max(σ_gas² − 70², 0)
geometry check:       Δ = c − k_s·sin θ − k_g·sin θ·(sin i − mean sin i)
sin map:              k_s(k) ≈ 0.294·exp(−k/1.18) − 0.023
```

### 14.10 Two-disk measurement

```
cos² i = (q² − q₀²)/(1 − q₀²) ,  q₀ = 0.2
v_φ = |V − V_sys| / (sin i·⟨cos φ⟩)
σ_los² = σ_φ²·sin² i + σ_z²·cos² i ,   σ_φ²/σ_R² = 0.5 ,   σ_z²/σ_R² = 1 − β
v_c² = v_φ² + σ_R²·[−∂ln ν/∂ln R − ∂ln σ_R²/∂ln R + 1 − σ_φ²/σ_R²]
g_N = G·M★·f(<R)/R² ,   f = P(2n, b_n·(R/R_e)^(1/n)) ,   b_n = 2n − 1/3 + 0.009876/n
gap = v_c,co − v_c,counter
```

### 14.11 Cosmic-direction test

```
s = a·ℓ + sin i·(r̂ × ℓ) ,   a = ±cos i
h = sign(s·n̂)
k = W·√(g_N·a₀) / [2·ln 10·(g_N + W·√(g_N·a₀))]
Δ = ε_h·k·h
U = max over directions of (|ε_h| + 1.96·σ)
```

### 14.12 Milky Way stars and surroundings

```
v_c² = ⟨v_φ²⟩ − ⟨v_R²⟩·(1 + ∂ln ν/∂ln R + ∂ln⟨v_R²⟩/∂ln R)
δ = n/n̄ − 1
RR Lyrae:  M_G = 0.32·[Fe/H] + 1.11
Cepheids:  W = G − 1.90·(BP − RP);   W = −2.744 − 3.391·log P (fundamental);   W = −3.224 − 3.588·log P (first overtone)
tidal index:  Θ = max of log₁₀(L_K/d³)
```

### 14.13 Variable isolation

```
Constant pitch:   Γ = E·(1 + η₀²)/η₀ ;   η from s = E/Γ ;   a = η·r ;   v_b² = v² − Γ·η₀/(1 + η₀²)
Worldline:        v₀ = E/v ;   a₀ = v₀⁴/(G·M_b) ;   M_b = v₀⁴/(G·a₀) ;   v_b² = v² − v₀·v
Switched bridge:  a₀ = ((g − g_N)/W)²/g_N ;   W = (g − g_N)/√(g_N·a₀) ;   g_c = g_N/√(1/W − 1) ;
                  ε_h = (g − g_N)/(W·√(g_N·a₀)) − 1 ;   n = ln(1/W − 1)/ln(g_N/g_c)
Pitch field:      Γ = E/(W·(M_enc/M_x)^β) ;   M_x = M_enc·(Γ·W/E)^(1/β) ;
                  β = ln(E/(Γ·W))/ln(M_enc/M_x) ;   g_c = g_N/√(1/W − 1) with W = E/(Γ·(M_enc/M_x)^β)
Switch-off keyed to another quantity x:   W = 1/(1 + (x/x_c)²)
```

### 14.14 Statistics

```
χ² = Σ((v_model − v_obs)/error)² ;   χ²/point ;   χ²ν = χ²/(points − free constants) ;   BIC = χ² + k·ln N
```

---

## Part 15. Glossary

| Term | Plain meaning |
|---|---|
| a₀ | The acceleration below which the extra pull becomes important |
| Asymmetric drift | Stars with large random motions orbit a little slower than the true circular speed |
| Baryons | Ordinary visible matter: stars and gas |
| Counter-rotating | Two components of one galaxy orbiting in opposite directions |
| Dark matter | Unseen mass proposed to supply the extra pull |
| Dwarf spheroidal | A small, faint galaxy held up by random star motions, not rotation |
| Handedness (ε_h) | A difference in the extra pull between matter rotating with the field and against it |
| Held-out galaxies | Galaxies a model never saw while its constants were being set |
| Large Magellanic Cloud | The Milky Way's largest companion galaxy, about 50 kpc away |
| MaNGA | A survey that mapped speeds across about 10,000 galaxies |
| Mass-to-light ratio | How much mass each unit of starlight stands for |
| MOG | Moffat's modified-gravity theory, used here as a benchmark |
| MOND | The leading alternative to dark matter: a changed rule for gravity at weak pulls |
| Pitch | How tightly a helix is wound |
| Pre-registration | Writing the prediction and the pass/fail rule down before looking at the data |
| Pressure support | Random gas motions holding gas up, so it rotates slower than gravity alone would make it |
| Rotation curve | Orbital speed plotted against distance from a galaxy's centre |
| Settled gas | Gas in calm, regular rotation, whose speed traces gravity directly |
| SPARC | The catalogue of 175 galaxies with accurate rotation curves used for the main tests |
| Switch-off | The fading of the extra pull where the pull from visible matter is strong |
| Torsion | The mathematical measure of twist |
| Tully–Fisher relation | The observed link between a galaxy's visible mass and its rotation speed |
| Watch item | A result worth following up that does not meet the bar for a detection |
| Worldline | An object's path through space and time together |
