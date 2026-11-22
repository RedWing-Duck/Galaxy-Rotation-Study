# Novelty audit (Phase D, article agent)

Written 2026-11-22. The inputs are packet 10 (candidates N1–N16), the cards, and the literature searches below.

**Classes:**
- **R:** replication or confirmation of a published result;
- **C:** a new constraint on a known model with known data;
- **O:** a new observation or pattern not found in the literature searched;
- **M:** a methodological contribution;
- **H:** the first test of HFT.

**Rules for the article:**
- "New" or "first" is used only for O, M or H items, and always with "to our knowledge".
- A tension with published work is stated, never resolved by changing a result.

**Search method:**
- **arXiv API full-text fields** (`export.arxiv.org/api/query`, `search_query` on title, abstract and author), run 2026-11-22. The query strings are listed per item.
- **Web search,** where stated.
- **Abstracts read** for the hits marked "read".
- **Not searched:** ADS, which needs an API token. A search that finds nothing is evidence of absence only within these sources.

---

## Summary

| # | Candidate | Class | Closest prior work | What is different here | Article wording |
|---|---|---|---|---|---|
| N1 | Two-disk speed–light-split effect | **O (weak)**, with an ordinary explanation open | Individual decompositions: Coccato+2013 (1210.7807), Pizzella+2018 (1804.03569), 2401.11179. Samples: Bevacqua+2022 (2107.09528), Bao+2026 (2603.04044), Katkov/Gasymov MaNGA counter-rotator papers (2209.11240, 2610.20704) | No published sample-level correlation between the light split and the speed difference was found. Individual galaxies in other teams' decompositions show the brighter disk slower in all three unbalanced cases checked (`bitorsion-tests/LITERATURE-CHECK-REPORT.md`) | "a pattern not reported as a sample correlation, to our knowledge; partly replicated; a plausible drift-correction error can explain it" |
| N2 | Lensing/rotation extra-pull ratio and its trend | **O (candidate) / C** | Brouwer+2021 (2106.11677): early-type vs late-type RAR differ ≥6σ. Mistele+2024a (2310.15248): the lensing RAR continues the kinematic RAR smoothly, and early and late types agree under strict isolation. Mistele+2024b (2406.09685); Oman+2020 (2006.06700); Lelli+2024 review (2411.02499) | Ours is a ratio relative to the switched law's extra pull, with a trend in g_bar, using the Brouwer+2021 data. Mistele+2024a's re-analysis, with different masses and deprojection, finds smooth continuation; our trend may be specific to the law's shape or the data treatment | "a trend relative to this law; Mistele et al. (2024a) find the lensing and kinematic RAR consistent; whether our trend survives their treatment is open" |
| N3 | Wide-binary boost isotropy relative to the Galactic field | **O (candidate)** | Banik & Zhao 2018 (1805.12273) predicted the EFE anisotropy; Banik+2024 (2311.03436) model the EFE but do not test direction; Chae 2023/2024, Yoon+2025 (2507.13177) test separation dependence | No published along/across measurement was found (arXiv and web search) | "to our knowledge the first direct test of the direction dependence" |
| N4 | Relative low-pull boost against rule W | **C** (against W, a new rule); **R** for the general wide-binary debate | Chae 2023/2024/2026 (2305.04613, 2309.10404, 2601.21728: γ ≈ 1.6 from 36 binaries with 3D velocities); Banik+2024; Cookson+2026 (2602.24035: no evidence for MOND); Pittordis & Sutherland 2025 (2504.07569, triples) | A relative statistic (low against control pull) on El-Badry+2021 pairs, used only to test W. **The measured boost lies above Newton, 4.9σ against our mock; this neither confirms nor refutes the published camps** | "excludes rule W; does not adjudicate the published disagreement" |
| N5 | Switch constants (g_c/a₀ ≈ 2.15–2.28; n ≈ 1.5–3; π excluded) | **C** | Desmond+2024 (2401.04796) infer the location and sharpness of the MOND transition from the SPARC RAR; Hees+2016 (1510.01369); Zhao & Famaey 2006; Desmond+2023 (2301.04368) | A cut-off of the extra term at a second scale g_c, fitted on held-out SPARC | "a constraint on this law's switch" |
| N6 | Cassini against the switched AQUAL law; no steep-switch rescue | **R** (with a different law) | Desmond+2024 (2401.04796): RAR vs Solar System quadrupole, 8.7σ fiducial; Hees+2014, +2016; Blanchet & Novak 2011; Vokrouhlický+2024 | Same conclusion for the switched law: no galaxy-acceptable switch passes Cassini | "agrees with Desmond et al. (2024)" |
| N7 | No expansion-blind switch with c_g = c in HFT's quadratic teleparallel invariants | **M/O (narrow)**, within the stated basis | Cai+2018 (1801.05827): tensor speed in plain f(T) is c; Ezquiaga & Zumalacárregui 2017, Creminelli & Vernizzi 2017 (GW170817 constraints on scalar–tensor); Milgrom 2019 (1908.01691), non-covariance at low accelerations | A no-go for one construction (switch functions of projected or full quadratic invariants) | "within this basis; not a general no-go" |
| N8 | Linear f(T,𝒯) only relabels G for dust | **R** | Fisher & Carlson 2019 (1908.05306): in f(R,T), a separable f₂(T) belongs in the matter Lagrangian and "has no physical significance". Harko+2014 (1405.0519) introduced f(T,𝒯) | The same point in the teleparallel case | "as noted for f(R,T) by Fisher & Carlson (2019)" |
| N9 | a₀ not tracking H(z) in RC100 (p = 0.07; H-tracking excluded at 11.6σ) | **C, in tension with published work** | **Ciocan+2026 (2604.22613, MUSE-DARK III):** a₀ increases with z (0.33 < z < 1.44), a₀(z≈1) = 2.38×10⁻¹⁰. **Alcock 2026 (2609.38796):** the same data give a₀ ∝ (1+z)^0.78±0.15, consistent with H(z) tracking within 2.1σ. Milgrom 2017 (1703.06110); Milgrom 2020 | Different data (RC100, z = 0.6–2.5, hand-transcribed; dark-matter fractions from the paper) and a different estimator. **Our result is in tension with these two papers.** It must be stated, not changed | "in tension with Ciocan et al. (2026) and Alcock (2026); the difference in data and method is stated" |
| N10 | a₀–cH_Λ/2π closeness not surprising (look-elsewhere) | **M (weak)** | Milgrom 2020 (2001.09729) and the long-noted coincidence; no look-elsewhere calculation found | A chance probability over a stated candidate list | "a simple look-elsewhere estimate" |
| N11 | Gas counts fully (independent stellar masses) | **R/C** | McGaugh 2011 (1102.3913), 2012 (1107.2934): gas-rich BTFR tests of MOND; Lelli 2024 (2408.05269), gas-rich UDGs; SPARC conventions | Gas weight fitted directly with SED stellar masses | "confirms that gas counts fully" |
| N12 | Handedness bounds from rotation speeds | **H/C** | Spin-direction counts: Land+2008, Longo 2011, Shamir 2020/2024/2025, Iye+2021, Patel & Desmond 2024. Parity in BOSS 4PCF: Philcox 2022, Hou+2023 | Bounds on a handed term in the rotation speed itself, not on spin counts | "bounds on a handed term in the dynamics; distinct from spin-direction counts" |
| N13 | Rule W (one external-field strength per bound system) | **C** (on a variant) | One-dimensional EFE approximations used for SPARC (Chae+2020, via Famaey & McGaugh 2012); QUMOND (Milgrom 2010) | A conservative, tide-free variant, constrained and excluded | "a variant constructed here; excluded by wide binaries and Pal 4/14" |
| N14 | Pre-registered multi-test workflow | **M** | Banik+2021 (2109.03827, analysis planned in advance); Boufourou 2026 (2608.24556, pre-registered wide-binary protocol); blinding in cosmology (Muir+2020, Asgari+2021, Wong+2020); Nosek+2018 | Every test, across scales, with a committed rule and a public registry; arXiv searches for "preregistered"/"registered report" in astro-ph found no other example | "rare in astronomy; precedents cited" |
| N15 | Point-by-point law preferred over the full field equation on SPARC | **C** | Desmond+2024 (2401.04796) applied an AQUAL flattened-system correction to the SPARC RAR "obtaining similar results"; Chae+2020/2021 (EFE on SPARC) | Held-out comparison of a full AQUAL solver against the algebraic law, profiled | "a constraint on this law's field-equation form" |
| N16 | Feature positions mirrored, heights undecided | **R/C, with tension** | Sancisi 2004 (Renzo's rule; not yet verified, see below); **Ko+2025 (2508.03569):** on SPARC, an excess of rotation-curve features without baryonic counterparts; no clear evidence for Renzo's rule overall | Our test predicts features from the baryons and checks positions; Ko+2025 look for unmatched features in the curves. The statistics differ | "positions follow the baryons in our test; Ko et al. (2025) report many unmatched features; heights cannot be decided" |
| H | First test of HFT | **H** | No literature found (Phase A, `PRIOR-WORK-MAP.md` §0: arXiv and web; ADS not searched) | — | "to our knowledge" |

**Not new (box, "What is not new"):** the cluster mass deficit; the baryons-only expansion, growth and CMB failures; the dwarf-spheroidal EFE tension; the Pal 14 tension; the lensing RAR consistency for disks; the Tully–Fisher slope test; the MOND held-out benchmark; Cassini against AQUAL-type MOND (N6); the f(T,𝒯) relabelling (N8).

---

## Searches (arXiv API, 2026-11-22)

| Item | Query | Hits looked at (read = abstract read) |
|---|---|---|
| N1 | `abs:"counter-rotating" AND abs:"stellar disks" AND abs:rotation AND abs:luminosity` | 1302.6725, 1404.2272, astro-ph/9701218: not relevant |
| N1 | `au:Katkov AND abs:counter-rotating` | 2112.03289, 1606.04862, 2305.01719, 2209.11240, 2112.08386, 2610.20704, 1809.04333, 2106.07060: individual systems or samples; titles show no light-split–speed correlation [titles only] |
| N1 | `abs:"counter-rotating" AND abs:"asymmetric drift"` | astro-ph/0608625, 1106.0044: not relevant |
| N1 | `abs:"counter-rotating" AND abs:"stellar disk" AND abs:"rotation velocity" AND abs:"secondary"` | none |
| N1 | Earlier study check (2026-11-15) | 2401.11179 (read), 1804.03569, 1409.3086, 1210.7807 |
| N2 | `abs:"weak lensing" AND abs:"radial acceleration relation" AND abs:"rotation curves"` | 2006.06700 (read); also read: 2106.11677, 2310.15248, 2406.09685, 2411.02499 |
| N3 | `abs:"wide binaries" AND abs:"external field" AND abs:anisotropy` | none |
| N3 | `abs:"wide binaries" AND abs:"external field" AND abs:direction AND abs:MOND` | 1805.12273, 2210.07781 |
| N3 | `abs:"wide binaries" AND abs:"Galactic" AND abs:"anisotropic"` | 2202.01307 (orbital elements, not gravity) |
| N3 | Web search: "wide binaries Gaia velocity boost dependence on angle to Galactic external field direction…" | 2311.03436, 2403.12146, 2507.13177, 1805.12273, 1905.09619: none tests direction |
| N4 | Abstracts read: 2602.24035, 2601.21728 | — |
| N5/N6 | `abs:MOND AND abs:"interpolating function" AND abs:"Solar System" AND abs:"rotation curves"` | astro-ph/0512425, 0804.1314, astro-ph/0606197, 2608.12404, 2006.06000 |
| N5/N6 | `abs:"radial acceleration relation" AND abs:"Solar System"` | 2401.04796 (read), 2411.02499 (read), 2505.21638 (Desmond 2025 review) [title only], others not relevant |
| N7 | `abs:"f(T)" AND abs:"gravitational waves" AND abs:speed` | 1801.05827 |
| N7 | `abs:teleparallel AND abs:MOND` | 1908.01691 (read) |
| N8 | `ti:"f(T,T)" AND abs:"gravitational constant"`; `abs:"f(T,T)" AND abs:dust` | 1706.02376, 1907.03563, 2105.00646: not on the point |
| N8 | `au:Fisher AND au:Carlson AND ti:"f(R,T)"` | 1908.05306 (read), 2004.02934 |
| N9 | `abs:"radial acceleration relation" AND abs:redshift AND abs:evolution` | 2609.38796 (read), 2604.22613 (read), 1804.05914, 2504.20857, 2608.03576 |
| N9 | `abs:MOND AND abs:"acceleration scale" AND abs:"cosmic time"` | 2206.04333 (Magneticum a₀ evolution in ΛCDM) [title only], 2506.02045 |
| N10 | `abs:MOND AND abs:coincidence AND abs:"Hubble"` | 2001.09729 and others: no look-elsewhere estimate found [titles] |
| N11 | `abs:"gas-rich" AND abs:"baryonic Tully-Fisher" AND abs:MOND` | 1102.3913, 1107.2934, 2408.05269, 2604.09652 |
| N13 | `abs:"external field" AND abs:QUMOND AND abs:"wide binaries"`; `abs:"external field effect" AND abs:"one-dimensional" AND abs:"interpolating"` | 2401.04796, 2310.14334; none |
| N14 | `abs:"preregistered" AND cat:astro-ph.*`; `abs:"registered report" AND cat:astro-ph.*`; `all:"pre-registered" AND all:gravity` | none; none; 2608.24556 |
| N15 | `abs:QUMOND AND abs:SPARC AND abs:"radial acceleration relation"` | 2401.04796 |
| N16 | `all:"Renzo" AND abs:rule AND abs:rotation` | 2508.03569 (read), 1610.08981 |
| N16 | `abs:"features" AND abs:"rotation curves" AND abs:"baryonic" AND abs:"radial acceleration relation"` | 1808.06140, 2305.19978 |

**Still to verify:** Sancisi 2004 (Renzo's rule), whose arXiv ID was not found by the API search. It is not cited as fact until verified.

## Consequences for the draft (edits made)
- **§7 (cosmology):** the a₀–H(z) result is now stated as in tension with Ciocan et al. (2026) and Alcock (2026), with the difference in data and method given.
- **§7 (lensing):** Mistele et al. (2024a) is named as finding consistency; our trend is presented as relative to the law.
- **§5.2 (features):** Ko et al. (2025) is added.
- **§8.2:** Fisher & Carlson (2019) is cited for the trace-coupling point.
- **§1 box and Appendix D:** classes as above.
