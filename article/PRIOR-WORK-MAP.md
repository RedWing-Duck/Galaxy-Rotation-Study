# Prior-work map (Phase A, article agent)

Written 2026-11-22. These are candidate citations by topic. **Inclusion here is not a claim about what each paper shows** beyond its title. The relevance notes are mine and will be re-checked against each paper's abstract in Phase D before anything enters `refs.bib`.

## How each entry was checked

- **arXiv IDs.**
  - Every arXiv ID was looked up on 2026-11-22 through the arXiv API, at `https://export.arxiv.org/api/query?id_list=<ID>`.
  - The returned first author, title and date matched the entry, so the checked URL is `https://arxiv.org/abs/<ID>`.
  - The journal reference and DOI shown are those in arXiv's own metadata. "—" means arXiv lists none, and the journal details must be filled in Phase D.
- **DOI-only entries.** These were looked up at `https://api.crossref.org/works/<DOI>`, or found with the Crossref bibliographic search, and the title matched.
- **[UNVERIFIED].** The entry was not confirmed by either route.

Three IDs I first recalled were **wrong** and have been corrected below:
- Blanchet & Novak is 1010.1349, not 1010.1090.
- Hees+2014 is 1402.6950, not 1402.6990.
- Mistele+2024 (JCAP) is 2310.15248, not 2310.00038.

Two further recalled DOIs were also wrong and are corrected:
- Rubin+1992 is 10.1086/186460.
- Whitmore+1990 is 10.1086/115614.

This is why nothing goes into the bibliography without a check.

---

## 0. Helix Field Theory: prior literature

| Item | Where | Checked |
|---|---|---|
| C. Desveaux, "Desveaux's Theory of Helix Fields", opinion piece, Unpublished.ca, dated 14 January 2026. Verbal description only: no equations, and no rotation-curve treatment found on the page. It mentions a Lagrangian of electromagnetism + scalar + matter + torsion and cites a JWST spin-asymmetry analysis | https://unpublished.ca/node/937713 | Fetched 2026-11-22 |
| arXiv: no entry with "Helix Field" in the title or abstract. The only author "Desveaux" in arXiv is Vivien Desveaux, applied mathematics (unrelated) | arXiv API searches `ti:"Helix Field"`, `abs:"helix field theory"`, `au:Desveaux` | 2026-11-22 |
| Web search: no preprint, Zenodo, ResearchGate or viXra item by C. Desveaux found. "Helix-Light-Vortex Theory" (Zenodo 10.5281/zenodo.15788870, M. Krüger) is a different theory | Web searches `"Helix Field Theory" Desveaux`; `Clinton Desveaux helix field preprint` | 2026-11-22 |
| ADS: not searched (the API needs a token) | — | [UNVERIFIED — check ADS] |

**Conclusion for the novelty audit (class H):** as far as searched, this study is the first quantitative test of HFT, and HFT has no peer-reviewed or preprint literature. `PREREGISTRATION.md` cites "Desveaux's Theory of Helix Fields (C. Desveaux, Oct 2026)", but the public page is dated January 2026. See Question 4.

## 1. Rotation curves, the RAR and the BTFR

| Work | arXiv / DOI | Journal (arXiv metadata) |
|---|---|---|
| Lelli, McGaugh & Schombert 2016, SPARC | 1606.09251 | AJ, 10.3847/0004-6256/152/6/157 |
| McGaugh, Lelli & Schombert 2016, the RAR | 1609.05917 | PRL 117, 201101 |
| Lelli+2017, "One law to rule them all" | 1610.08981 | ApJ 836, 152 (10.3847/1538-4357/836/2/152) |
| Lelli+2016, small scatter of the BTFR | 1512.04543 | ApJL (10.3847/2041-8205/816/1/L14) |
| McGaugh+2000, the baryonic Tully–Fisher relation | astro-ph/0003001 | ApJ 533, L99 |
| Li+2018, fitting the RAR to individual SPARC galaxies | 1803.00022 | A&A 615, A3 |
| Li+2020, catalogue of DM halo models for SPARC | 2001.10538 | ApJS (10.3847/1538-4365/ab700e) |
| Rodrigues+2018, "Absence of a fundamental acceleration scale" | 1806.06803 | Nat. Astron. 2, 668 |
| McGaugh+2018 reply, "Presence of a fundamental acceleration scale" | DOI 10.1038/s41550-018-0615-9 (Crossref) | Nat. Astron. |
| Kroupa+2018, "A common Milgromian acceleration scale" | 1811.11754 | Nat. Astron. |
| Marra+2020, "A fundamental test for MOND" | 2002.03946 | MNRAS 494, 2875 |
| Desmond 2017, statistics of the MDAR | 1607.01800 | MNRAS 464, 4160 |
| Desmond, Bartlett & Ferreira 2023, functional form of the RAR | 2301.04368 | MNRAS 521, 1817 |
| Stiskalek & Desmond 2023, fundamentality of the RAR | 2305.19978 | MNRAS 525, 6130 |
| Keller & Wadsley 2017, ΛCDM consistent with the SPARC RAR | 1610.06183 | ApJL 835, L17 |
| Ludlow+2017, the MDAR in CDM halos | 1610.07663 | PRL 118, 161103 |
| Navarro+2017, origin of the MDAR in ΛCDM | 1612.06329 | MNRAS (10.1093/mnras/stx1705) |
| Begeman, Broeils & Sanders 1991, extended rotation curves: haloes and MOND | DOI 10.1093/mnras/249.3.523 (Crossref) | MNRAS 249, 523 |
| Gentile, Famaey & de Blok 2011, THINGS about MOND | 1011.4148 | A&A 527, A76 |
| McGaugh 2020, predictions and outcomes for rotating galaxies | 2004.14402 | Galaxies 8, 35 |
| Vărăşteanu+2025, MIGHTEE-HI RAR with resolved stellar masses | 2504.20857 (search result only) | MNRAS 2025 [journal details UNVERIFIED] |
| Ciocan+2026, MUSE-DARK III: RAR evolution at intermediate z | 2604.22613 (search result only) | A&A 709, L16 |

**Milky Way**

| Work | arXiv / DOI | Journal (arXiv metadata) |
|---|---|---|
| Ou+2024, MW dark-matter profile from the circular-velocity curve (data used) | 2303.12838 | — |
| Jiao+2023, Keplerian decline of the MW curve (data used) | 2309.00048 | A&A 678, A208 |
| Eilers+2019, MW circular velocity 5–25 kpc | 1810.09466 | ApJ (10.3847/1538-4357/aaf648) |
| McGaugh 2008, MW mass models and MOND | 0804.1314 | ApJ 683, 137 |
| McGaugh 2018, precise MW rotation-curve model | 1808.09435 | — |
| Famaey & Binney 2005, MOND in the MW ("simple" μ) | astro-ph/0506723 | MNRAS 363, 603 |
| Beordo+2024, MW curves with Gaia DR3: ΛCDM, MOND, GR approaches | 2407.12482 | JCAP 2024(12), 024 |
| Gaia Collaboration (Vallenari+) 2023, DR3 summary | 2208.00211 | A&A (10.1051/0004-6361/202243940) |

**Dwarfs**

| Work | arXiv / DOI | Journal (arXiv metadata) |
|---|---|---|
| Oh+2015, LITTLE THINGS mass models | 1502.01281 | AJ 149, 180 |
| McConnachie 2012, Local Group dwarfs | 1204.1562 | — |
| McGaugh & Wolf 2010, dSph deviations from the BTFR | 1003.3448 | ApJ 722, 248 |
| McGaugh & Milgrom 2013a, Andromeda dwarfs | 1301.0822 | ApJ 766, 22 |
| McGaugh & Milgrom 2013b, Andromeda dwarfs II: **testing prior predictions** | 1308.5894 | ApJ 775, 139 |

The 2013b paper is a precedent for predictions made before the data.

**High redshift**

| Work | arXiv / DOI | Journal (arXiv metadata) |
|---|---|---|
| Genzel+2017, baryon-dominated disks at z ≈ 2 | 1703.04310 | Nature 543 (10.1038/nature21685) |
| Nestor Shachar+2023, RC100 | 2209.12199 | ApJ (10.3847/1538-4357/aca9cf) |
| Milgrom 2017, high-z rotation curves and MOND | 1703.06110 | — |

## 2. MOND, interpolation functions, the EFE, AQUAL/QUMOND

| Work | arXiv / DOI | Journal |
|---|---|---|
| Milgrom 1983a, b, c | DOIs 10.1086/161130, 10.1086/161131, 10.1086/161132 (Crossref) | ApJ 270 |
| Bekenstein & Milgrom 1984, AQUAL | DOI 10.1086/162570 (Crossref) | ApJ 286 |
| Milgrom 2010, QUMOND | 0911.5464 | MNRAS 403, 886 |
| Milgrom 2014, MOND laws of galactic dynamics | 1212.2568 | MNRAS 437, 2531 |
| Famaey & McGaugh 2012, review | 1112.3960 | Living Rev. Rel. 15, 10 |
| Sanders & McGaugh 2002, review | astro-ph/0204521 | ARA&A 40, 263 |
| Banik & Zhao 2022, review | 2110.06936 | Symmetry 14, 1331 |
| Zhao & Famaey 2006, refining the interpolating function | astro-ph/0512425 | ApJ 638, L9 |
| Chae+2020, EFE detected in rotation curves | 2009.11525 | ApJ (10.3847/1538-4357/abbb96) |
| Chae+2021, SEP II: EFE and large-scale structure | 2109.04745 | ApJ (10.3847/1538-4357/ac1bba) |
| Bekenstein 2004, TeVeS | astro-ph/0403694 | PRD 70, 083509 |
| Skordis & Złośnik 2021, AeST | 2007.00082 | PRL 127, 161302 |

## 3. Teleparallel f(T), f(T,𝒯) and GW-speed constraints

| Work | arXiv / DOI | Journal |
|---|---|---|
| Aldrovandi & Pereira 2013, *Teleparallel Gravity* (book) | DOI 10.1007/978-94-007-5143-9 (Crossref) | Springer |
| Bengochea & Ferraro 2009 | 0812.1205 | PRD 79, 124019 |
| Linder 2010 | 1005.3039 | PRD 81, 127301 |
| Ferraro & Fiorini 2007, Born–Infeld-type f(T) | gr-qc/0610067 | PRD 75, 084031 |
| Li, Sotiriou & Barrow 2011, local Lorentz invariance | 1010.1041 | PRD 83, 064035 |
| Krššák & Saridakis 2016, covariant f(T) | 1510.08432 | CQG 33, 115009 |
| Cai+2016, f(T) review | 1511.07586 | Rep. Prog. Phys. 79, 106901 |
| Bahamonde+2023, teleparallel review | 2106.13793 | Rep. Prog. Phys. 86, 026901 |
| Iorio & Saridakis 2012, Solar System constraints on f(T) | 1203.5781 | MNRAS 427, 1555 |
| Jamil+2012, dark-matter problem in f(T) | 1209.1298 | EPJC 72, 2122 |
| Finch & Said 2018, galactic rotation in f(T) | 1806.09677 | EPJC (10.1140/epjc/s10052-018-6028-1) |
| Wang+2024, galaxy–galaxy lensing and f(T) | 2312.17053 | ApJ 969, 119 |
| Harko+2014, **f(T,𝒯)** | 1405.0519 | JCAP 12 (2014) 021 |
| Harko+2011, f(R,T) | 1104.2669 | PRD 84, 024020 |
| Cai+2018, f(T) after GW170817 | 1801.05827 | PRD 97, 103513 |
| LIGO/Virgo/Fermi/INTEGRAL 2017, GW170817/GRB 170817A | 1710.05834 | ApJL 848, L13 |
| Ezquiaga & Zumalacárregui 2017 | 1710.05901 | PRL 119, 251304 |
| Creminelli & Vernizzi 2017 | 1710.05877 | PRL 119, 251302 |
| Boran+2018, "GW170817 falsifies dark matter emulators" | 1710.06168 | PRD 97, 041501 |

**Gap:** I found no paper building an AQUAL-type MOND action on the torsion scalar T (web and arXiv searches). This is relevant to the novelty audit; ADS was not searched. [UNVERIFIED — absence]

## 4. MOG (scalar–tensor–vector gravity)

| Work | arXiv / DOI | Journal |
|---|---|---|
| Moffat 2006, STVG | gr-qc/0506021 | JCAP 03 (2006) 004 |
| Brownstein & Moffat 2006, rotation curves | astro-ph/0506370 | ApJ 636, 721 |
| Moffat & Rahvar 2013, MOG weak field and rotation curves | 1306.6383 | MNRAS 436, 1439 |
| Brownstein & Moffat 2007, Bullet Cluster in MOG | astro-ph/0702146 | MNRAS 382, 29 |

## 5. Counter-rotating stellar disks and gas–star misalignment

| Work | arXiv / DOI | Journal |
|---|---|---|
| Rubin, Graham & Kenney 1992, NGC 4550 | DOI 10.1086/186460 (Crossref) | ApJL |
| Corsini 2014, review of counter-rotation | 1403.1263 | — (conference proceedings) |
| Coccato+2013, NGC 3593 and NGC 4550 (data used) | 1210.7807 | A&A (10.1051/0004-6361/201220460) |
| Pizzella+2014, NGC 4138 disk ages | 1409.3086 | A&A 570, A79 |
| Bevacqua+2022, MaNGA counter-rotators | 2107.09528 | MNRAS 511, 139 |
| Bao+2026, MaNGA counter-rotating disks | 2603.04044 | — |
| Piper & Crocker 2026, new MaNGA DR17 sample | 2603.01925 | — |
| Li+2021, merging and misaligned/counter-rotating MaNGA galaxies | 1912.04522 | MNRAS (10.1093/mnras/staa3618) |
| Davis+2011, ATLAS3D X: origin of gas | 1107.0002 | MNRAS 417, 882 |
| Serra+2012, ATLAS3D XIII: HI | 1111.4241 | MNRAS 422, 1835 |
| Bryant+2019, SAMI misalignments | 1811.09298 | — |
| Zinchenko 2023, MaNGA counter-rotating gas | 2305.13387 | A&A 674, L7 |

## 6. Polar rings

| Work | arXiv / DOI | Journal |
|---|---|---|
| Whitmore+1990, polar-ring atlas | DOI 10.1086/115614 (Crossref) | AJ |
| Moiseev+2011, SDSS polar-ring catalogue | 1107.1966 | MNRAS (10.1111/j.1365-2966.2011.19479.x) |
| Lüghausen, Famaey & Kroupa 2013, polar rings as tests of gravity | 1304.4931 | MNRAS (10.1093/mnras/stt639) |
| Yu+2026, polar rings from HI (data used) | 2601.22222 | — |

## 7. Galaxy handedness, spin parity, LMC wake

| Work | arXiv / DOI | Journal |
|---|---|---|
| Land+2008, Galaxy Zoo spin statistics | 0803.3247 | MNRAS (10.1111/j.1365-2966.2008.13490.x) |
| Hayes+2017, Galaxy Zoo S-wise winding bias | 1610.07060 | — |
| Longo 2011, handedness dipole | 1104.2815 | PLB (10.1016/j.physletb.2011.04.008) |
| Shamir 2020, multipole alignment of spin directions | 2004.02963 | — |
| Shamir 2024, JWST deep fields | 2403.17271 | PASA 41, e038 |
| Shamir 2025, JADES spin distribution (the analysis cited in Desveaux's essay) | 2502.18781 | MNRAS (10.1093/mnras/staf292) |
| Iye+2021, Spin Parity III | 2011.00662 | ApJ (10.3847/1538-4357/abb3bb) |
| Patel & Desmond 2024, no anisotropy in spin directions | 2404.06617 | MNRAS 534, 1553 |
| Philcox 2022, parity violation in the BOSS 4PCF | 2206.04227 | PRD 106, 063501 |
| Hou+2023, parity-odd 4PCF | 2206.03625 | MNRAS (10.1093/mnras/stad1062) |
| Garavito-Camargo+2019, LMC wake | 1902.05089 | ApJ (10.3847/1538-4357/ab32eb) |
| Conroy+2021, halo response to the LMC (data used) | 2104.09515 | Nature 592 (10.1038/s41586-021-03385-7) |

## 8. Weak-lensing RAR and light bending

| Work | arXiv / DOI | Journal |
|---|---|---|
| Brouwer+2021, KiDS-1000 lensing RAR | 2106.11677 | A&A 650, A113 |
| Brouwer+2017, lensing test of emergent gravity | 1612.03034 | MNRAS 466, 2547 |
| Milgrom 2013, galaxy–galaxy lensing and MOND | 1305.3516 | PRL 111, 041105 |
| Mistele+2024a, RAR from joint kinematics and lensing | 2310.15248 | JCAP 04 (2024) 020 |
| Mistele+2024b, indefinitely flat velocities from lensing | 2406.09685 | ApJL 969, L3 |
| Giblin+2021, KiDS-1000 shear catalogue | 2007.01845 | A&A 645, A105 |
| Bilicki+2021, KiDS bright galaxy sample | 2101.06010 | A&A 653, A82 |
| Collett+2018, extragalactic test of GR (light bending vs dynamics) | 1806.08300 | Science (10.1126/science.aao2469) |

## 9. Wide binaries

| Work | arXiv / DOI | Journal |
|---|---|---|
| El-Badry, Rix & Heintz 2021, a million binaries from Gaia eDR3 | 2101.05282 | MNRAS (10.1093/mnras/stab323) |
| Pittordis & Sutherland 2018 | 1711.10867 | — |
| Banik & Zhao 2018, α Cen-like wide binaries | 1805.12273 | MNRAS 480, 2660 |
| Pittordis & Sutherland 2019 | 1905.09619 | MNRAS 488, 4740 |
| Banik+2021, detailed implementation of the wide-binary test (**the pre-planned analysis**) | 2109.03827 | — |
| Manchanda+2023, triple-system contamination | 2210.07781 | — |
| Pittordis & Sutherland 2023 | 2205.02846 | OJAp (10.21105/astro.2205.02846) |
| Chae 2023 | 2305.04613 | ApJ (10.3847/1538-4357/ace101) |
| Hernandez 2023 | 2304.07322 | MNRAS (10.1093/mnras/stad2306) |
| Chae 2024, "statistically pure binaries" | 2309.10404 | — [journal UNVERIFIED] |
| Banik+2024, Gaia DR3 strong constraints | 2311.03436 | MNRAS 527, 4573 |
| Hernandez & Kroupa 2024, recent confirmation of the anomaly | 2410.17178 | — |
| Pittordis & Sutherland 2025, realistic triple modelling | 2504.07569 | — |
| Saglia+2025, 3D velocities with HARPS | 2506.05049 | A&A 699, A151 |
| Yoon+2025, extreme separations with perspective effects | 2507.13177 (search result only) | ApJ 992, 102 |
| Chae+2026, 36 binaries with 3D velocities | 2601.21728 | — |
| Cookson+2026, quality framework: no evidence for MOND | 2602.24035 | MNRAS 547, stag342 |
| Boufourou 2026, estimator forensics and **pre-registered protocol** for Gaia DR4 | 2608.24556 | — |
| Chae+2026, 3D orbit modelling | 2610.40388 (search result only) | — |

## 10. Distant globular clusters (Pal 4, Pal 14)

| Work | arXiv / DOI | Journal |
|---|---|---|
| Baumgardt, Grebel & Kroupa 2005, distant GCs as a test of gravity | astro-ph/0501272 | MNRAS (10.1111/j.1745-3933.2005.00021.x) |
| Haghi+2009, theoretical models for distant clusters | 0902.1846 | MNRAS 395, 1549 |
| Jordi+2009, Pal 14 data (used) | 0903.4448 | AJ (10.1088/0004-6256/137/6/4586) |
| Gentile+2010, Pal 14 not inconsistent with MOND | 0911.4485 | A&A (10.1051/0004-6361/200913296) |
| Küpper & Kroupa 2010, Pal 14 "deep freeze" | 1005.0384 | ApJ (10.1088/0004-637X/716/1/776) |
| Sollima & Nipoti 2010, GCs in MOND | DOI 10.1111/j.1365-2966.2009.15682.x (Crossref) | MNRAS |
| Haghi+2011, distant star clusters in MOND | 1101.1952 | A&A (10.1051/0004-6361/201015573) |
| Frank+2012, Pal 4 dispersion (data used) | 1205.2693 | MNRAS 423, 2917 |
| Hasani Zonoozi+2014, N-body Pal 4 | 1404.5969 | MNRAS 440, 3172 |
| Sollima 2023, QUMOND with Galactic GCs | DOI 10.1093/mnras/stad2186 (Crossref) | MNRAS |

## 11. Solar System / Cassini bounds on MOND

| Work | arXiv / DOI | Journal |
|---|---|---|
| Bertotti, Iess & Tortora 2003, Cassini | DOI 10.1038/nature01997 (Crossref) | Nature 425 |
| Milgrom 2009, MOND in the inner Solar System | 0906.4817 | MNRAS 399, 474 |
| Blanchet & Novak 2011, EFE in the Solar System | 1010.1349 | MNRAS 412, 2530 |
| Hees+2014, Cassini constraints on MOND | 1402.6950 | PRD 89, 102002 |
| Hees+2016, combined Solar System and rotation-curve constraints | 1510.01369 | MNRAS 455, 449 |
| Desmond+2024, RAR vs Solar System quadrupole tension | 2401.04796 | MNRAS 530, 1781 |
| Vokrouhlický, Nesvorný & Tremaine 2024, MOND and remote small bodies | 2403.09555 | — |

Desmond+2024 is the closest prior work for "the Cassini bound on the switched law".

## 12. Clusters, Local Group

| Work | arXiv / DOI | Journal |
|---|---|---|
| Sanders 2003, clusters in MOND | astro-ph/0212293 | MNRAS (10.1046/j.1365-8711.2003.06596.x) |
| Pointecouteau & Silk 2005 | astro-ph/0505017 | MNRAS 364, 654 |
| Angus, Famaey & Buote 2008, X-ray groups and clusters | 0709.0108 | MNRAS (10.1111/j.1365-2966.2008.13353.x) |
| Clowe+2006, Bullet Cluster | astro-ph/0608407 | ApJ 648, L109 |
| Tian+2020, RAR in CLASH clusters | 2001.08340 | ApJ 896, 70 |
| Ettori+2019, X-COP hydrostatic masses | 1805.00035 | A&A 621, A39 |
| Kelleher & Lelli 2024, clusters in MOND (X-COP) | 2405.08557 | — |
| Angus+2013, MOND cluster mass function with sterile neutrinos | 1309.6094 | MNRAS (10.1093/mnras/stt1564) |
| Zhao+2013, Local Group timing in MOND | 1306.6628 | A&A (10.1051/0004-6361/201321879) |
| Banik & Zhao 2018, plane of high-velocity LG galaxies | 1701.06559 | MNRAS 473, 4033 |
| Peñarrubia+2014, local cosmic expansion | 1405.0306 | MNRAS (10.1093/mnras/stu879) |
| Kourkchi & Tully 2017, groups (data used) | 1705.08068 | ApJ 843, 16 |
| Tully+2023, Cosmicflows-4 (data used) | 2209.11238 | ApJ (10.3847/1538-4357/ac94d8) |

## 13. Cosmology without dark matter; CMB, BAO

| Work | arXiv / DOI | Journal |
|---|---|---|
| Planck 2018 VI | 1807.06209 | A&A 641, A6 |
| Planck 2018 V, likelihoods | 1907.12875 | A&A 641, A5 |
| DESI DR2 BAO (data used) | 2503.14738 | PRD 112, 083515 |
| McGaugh 2004, MOND vs WMAP | astro-ph/0312570 | ApJ 611, 26 |
| Skordis+2006, structure in TeVeS | astro-ph/0505519 | PRL 96, 011301 |
| Dodelson & Liguori 2006, structure without DM | astro-ph/0608602 | PRL 97, 231301 |
| Dodelson 2011, "The real problem with MOND" | 1112.1320 | IJMPD (10.1142/S0218271811020561) |
| Zucca+2019, MGCAMB | 1901.05956 | JCAP 05 (2019) 001 |
| Wang+2023, MGCAMB tests | 2305.05667 | JCAP 08 (2023) 038 |
| Khoury & Weltman 2004, chameleons | astro-ph/0309300 | PRL 93, 171104 |

## 14. The a₀–cH₀ coincidence

| Work | arXiv / DOI | Journal |
|---|---|---|
| Milgrom 1999, MOND as a vacuum effect | astro-ph/9805346 | PLA 253, 273 |
| Milgrom 2020, the a₀–cosmology connection | 2001.09729 | — |
| Alcock 2026, "Is the acceleration scale of the RAR tracking the cosmic expansion rate?" | 2609.38796 | MNRAS 551 (10.1093/mnras/stag1485) |

Alcock 2026 is directly relevant to our H(z) test and must be read in Phase D.

## 15. Pre-registration, blinding, multiple testing (for Methods)

| Work | arXiv / DOI | Journal |
|---|---|---|
| Nosek+2018, the preregistration revolution | DOI 10.1073/pnas.1708274114 (Crossref) | PNAS |
| Klein & Roodman 2005, blind analysis | DOI 10.1146/annurev.nucl.55.090704.151521 (Crossref) | ARNPS 55 |
| Muir+2020, blinding multi-probe cosmology (DES) | 1911.05929 | MNRAS (10.1093/mnras/staa965) |
| Asgari+2021, KiDS-1000 cosmic shear | 2007.15633 | A&A 645, A104 |
| Wong+2020, H0LiCOW XIII | 1907.04869 | MNRAS (10.1093/mnras/stz3094) |
| Benjamini & Hochberg 1995, FDR | DOI 10.1111/j.2517-6161.1995.tb02031.x (Crossref) | JRSS B 57 |

I have not confirmed that Muir+2020, Asgari+2021 and Wong+2020 were blinded; that is recalled, not checked. [UNVERIFIED — check the text in Phase D before citing them as examples of blinding.]

## 16. Recent 2025–2026 papers found during the search

These need a look in Phase D, since the study may not have seen them:

- **Alcock 2026** (2609.38796): a₀ and H(z).
- **Cookson+2026** (2602.24035) and **Chae+2026** (2601.21728, 2610.40388): wide binaries.
- **Pittordis & Sutherland 2025** (2504.07569): realistic triples. This relates to our "hidden triples not modelled" caveat.
- **Boufourou 2026** (2608.24556): a pre-registered wide-binary protocol.
- **Bao+2026** and **Piper & Crocker 2026**: MaNGA counter-rotators. These relate to the two-disk replication sample.
- **Nash 2026** (2608.19245, "On the physical origin of the RAR") and **Yasin+2026** (2605.06659, "The Pulsar RAR"): seen in search results only, not yet checked.
