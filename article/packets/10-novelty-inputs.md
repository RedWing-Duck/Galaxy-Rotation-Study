packet: 10-novelty-inputs
sources: packets 04–08 (cards and their novelty hints); the reports named per candidate
commit: see the commit that adds this packet
chapters: all
ledger keys introduced: 0 (all numbers are already keyed in packets 04–08)

# Packet 10: inputs for the novelty audit (Phase D)

**For each candidate:** what exactly was measured, on which data, the cards and keys, any literature the study itself already compared against, and my provisional class.

**Classes:** R = replication; C = new constraint; O = new observation; M = method; H = first test of HFT.

**Provisional class means a claim to be tested by your literature search.** Write down each search: query, database, date and hits looked at.

| # | Candidate | What was measured | Data | Cards (keys) | Literature the study already used | Provisional class | What to search for |
|---|---|---|---|---|---|---|---|
| N1 | **Two-disk speed–light-split effect** | In galaxies with two counter-rotating stellar disks, the brighter disk rotates more slowly, in proportion to the light imbalance. Final state: "partly" replicated (new 78: ρ = −0.20; original 17: −0.75; pooled −0.26, p = 0.010). A plausible factor-2 drift-correction error could explain it | MaNGA cubes (pPXF two-component), Bevacqua et al. 2022 lists and arXiv:2603.04044 | TD-REPL, TD-OO1, TD-BOUNDED, TD-DRIFT, CAND3-DRIVERS (`td.*`) | Bevacqua et al. 2022 (sample); Coccato et al. 2013 (NGC 4550, 3593); `bitorsion-tests/LITERATURE-CHECK-REPORT.md` (a literature check was done; read it first) | O (weak), with an ordinary explanation not excluded | Any reported correlation between counter-rotating disk luminosity ratio and rotation amplitude or asymmetric drift; papers by Coccato, Pizzella, Bevacqua, Katkov |
| N2 | **Lensing/rotation extra-pull trend** | Lensing ÷ rotation-law extra pull = 1.35 ± 0.05, falling −0.54 ± 0.10 per dex of g_bar (5.3σ); 3.6σ after the hot-gas correction | Brouwer et al. 2021 KiDS/GAMA RAR files | S2-B3 (`lensrot.*`); LENS-DISK; LIGHT-TYPE | Brouwer et al. 2021 (data and their own RAR comparison) | O or R | Mistele, McGaugh, Lelli et al. on the lensing RAR at large radii; whether a scale-dependent offset relative to rotation-curve laws is reported |
| N3 | **Wide-binary isotropy ratio** | Along/across the Galactic field: 1.00 ± 0.03 (2,321 weak-pull binaries), against AQUAL's 1.06–1.08 | El-Badry et al. 2021 catalogue | L3B-ISO (`l3b.*`), L3-ISO | Chae (2023, 2024a, b); Banik et al. 2024; Pittordis & Sutherland 2025 (triples) | O/C | Any test of the direction dependence of the wide-binary boost relative to the Galactic field |
| N4 | **Relative wide-binary boost bound against a whole-field rule** | γ_rel ≤ 1.135 ± 0.031 (low against control pull bins), against rule W's 1.56 (13.5σ) | as N3 | S2-B2 (`wb.boost.*`) | as N3 | C (against W, which is new); R for the general MOND tension | The Chae/Banik/Cookson 2026 and Chae 2026 papers you flagged; whether a "relative-bin" statistic is published |
| N5 | **Switch-off constants** | A strong-field cut-off W = 1/(1 + (g_N/g_c)ⁿ): n ≈ 1.5–3; g_c/a₀ ≈ 2.15 (n = 2) or 2.28 (n = 1.5), with a secondary minimum near 4.0; π excluded | SPARC, robust profile | SWEEP-B-*, GAP3-N, S2-B1, OO5-N, TA-TORSION (`switch.*`, `s2b1.*`) | MOND interpolation-function families (Milgrom; Famaey & McGaugh 2012) | C | Whether MOND-type laws with a cut-off of the extra term above a second acceleration scale have been fitted; any published g_c-like scale |
| N6 | **Cassini bound on the switched AQUAL law, and the steep-switch no-rescue** | Q₂ = 5.0×10⁻²⁶ against (3 ± 3)×10⁻²⁷ (about 16σ). No galaxy-acceptable switch passes (best Δχ²/s = 137) | Hees et al. 2014 bound | Q2-CASSINI, STEEP-CASSINI (`q2.*`, `steep.*`) | Hees et al. 2014 | R/C | Desmond et al. 2024 (the RAR against the Solar System quadrupole: the closest prior work); Vokrouhlický et al. 2024; Blanchet & Novak 2011 |
| N7 | **No expansion-blind switch with c_g = c in the quadratic teleparallel invariants** | S1 (no blind switch), B4 (rest-frame action gives c_g = √μ·c), A1 (none in the six-invariant basis) | symbolic | S1-BLIND, B4-ACTION, S2-A1 (`b4.cg.*`) | GW170817 (Abbott et al. 2017) | O/M | f(T) and new-general-relativity literature on tensor-mode speed; "MOND-like f(T)" papers; Lorentz-violating teleparallel models |
| N8 | **Linear f(T, 𝒯) only relabels G for dust** | The effective coupling is (κ − λ/2)/κ in both the FRW and the static reduced actions | symbolic + DESI DR2 | S2B-G1, S2B-G2, S2B-G3 (`cosmo.*`) | Harko et al. 2014 (f(T, 𝒯)) | R/C | f(T, 𝒯) cosmology papers: is the rescaling-of-G statement for dust known? |
| N9 | **a₀ does not track H(z)** | a₀, g_c ∝ E(z)^p: p = 0.07 (−0.00 to 0.15); p = 1 excluded at 11.6σ (3.8σ trend-only) | RC100 (hand-transcribed) | HZ-A0, A3-HT (`hz.*`) | Nestor Shachar et al. 2023 (data) | C | Alcock 2026 (arXiv:2609.38796); Milgrom's evolving-a₀ discussions; earlier high-z RAR tests |
| N10 | **The a₀–cH_Λ coincidence is not surprising** | A random galaxy-scale value matches one of 84 simple combinations within ±3% 62% of the time | none (numerical) | A2-COINC, LAMBDA-REF (`a2.*`, `lambda.chance`) | Milgrom's coincidence | M | Look-elsewhere treatments of the a₀ coincidence |
| N11 | **Gas counts fully in the extra pull (independent star masses)** | A stars-only field fails in 20 gas-dominated dwarfs; gas weight 1.1 (0.49–2.5) | SED masses for LITTLE THINGS-type dwarfs | DT1-LIGHT (`dt1.*`) | SPARC baryon conventions (Lelli et al. 2016) | R/C | Tests of gas versus stars in the RAR (e.g. McGaugh's gas-rich galaxies BTFR) |
| N12 | **Constraints on handedness (ε_h)** | Local −0.33 to +0.15; cosmic axis < 0.073; vertical < 0.023 a₀ | MaNGA; Galaxy Zoo 1; Gaia DR3 | HAND-CLEAN, P11-S3, GAIA-HEIGHT (`hand.*`, `p11s3.*`, `gaia.*`) | Land et al. 2008 (GZ1 spin) | H/C | Galaxy spin-parity and cosmic-axis studies (Shamir; Longo; Land et al.); parity-violating gravity bounds at galaxy scales |
| N13 | **The rule W (a whole-field strength per bound system)** | Passes the local requirements; fails the wide-binary amplitude, Pal 4/Pal 14 and the switch form | as above | W-RULE, S2-B2, S2-B5, R8-1-LG, R8-2-LENS | QUMOND/AQUAL EFE literature | H/O (as a rule) | Any MOND variant in which the external field enters as one strength per system |
| N14 | **The pre-registered, multi-test workflow itself** | 155 cards; 93 pre-registration documents, each committed before its results | the repository | registry | Banik et al. 2021/2024 (pre-planned wide-binary analysis); Boufourou 2026 | M | Pre-registration in astrophysics: blind analyses (cosmology), registered reports |
| N15 | **Point-by-point law preferred over the full field equation** | Held-out +2.2% (fixed), +48% (profiled, 2.6σ), +56% at n = 1.25; global, not structural | SPARC | PH3B-Q1, OO5-FE, GAP5-FE, OO3-STRUCT | QUMOND/AQUAL numerical solutions (e.g. Brada & Milgrom; Angus et al.) | C | Comparisons of full MOND field-equation solutions against the algebraic RAR on SPARC |
| N16 | **Feature heights weaker than point-by-point** | Positions mirrored (45% against 12%), heights cannot tell (S = 0.22, outside the point-by-point range) | SPARC, THINGS | FS-C-POS, FS-C-HEIGHT, FS-HEIGHTS2 | — | O (candidate) or R | Renzo's rule (Sancisi 2004); feature-by-feature RAR studies |

**Not new (state plainly in the box):**
- the cluster mass deficit (R8-4);
- the baryons-only CMB and growth failures (R8-3, R8-5, R8-5B);
- the dwarf-spheroidal EFE tension (DSPH-EFE);
- the Pal 14 tension (S2-B5);
- the lensing RAR consistency for disks (LENS-DISK);
- the Tully–Fisher slope (P9-T3);
- the MOND held-out benchmark (P9-HELDOUT).

**These are replications or confirmations, valuable because they were run under the same pre-registered pipeline.**

## Pre-registered results
none

## Exploratory results
none

## Disclosures, deviations and errata
- **The novelty classes here are provisional.** The final classes come from your written-down searches in Phase D.
