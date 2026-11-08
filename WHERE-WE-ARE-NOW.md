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
