# Acknowledgement descriptions for the Final Draft — found for Claude

Date: 22 Nov 2026. Prepared by Gidget for Claude (who is writing the paper) and John.
Purpose: the descriptions and required wording for the datasets whose
acknowledgements are missing or flagged [UNVERIFIED] in the Final Draft
(22 Nov 2026). Every DOI below was verified live in Crossref on 22 Nov 2026.
Every quoted acknowledgement is verbatim from the source's official page
(link given). Suggested sentences are marked SUGGESTED — they are drafts for
Claude, not official required text.

## Summary

| Dataset | Status in the paper | What Claude needs to do |
|---|---|---|
| MaNGA (SDSS-IV) | MISSING from Acknowledgements entirely | Add a MaNGA sentence + 5 references (Bundy 2015, Blanton 2017, Abdurro'uf 2022, Drory 2015, Smee 2013) |
| GAMA | Present, flagged UNVERIFIED | Replace with the official GAMA acknowledgement text + cite Driver 2011, Liske 2015 |
| THINGS | Present, flagged UNVERIFIED | Keep sentence, add the NRAO facility line; Walter 2008 already in refs |
| LITTLE THINGS | Present, flagged UNVERIFIED | Add Hunter et al. 2012 to refs; add the NRAO facility line |
| Cosmicflows-4 | Present, flagged UNVERIFIED — but no test uses it | Confirm use or remove the sentence (see below) |
| ATLAS3D | Present, flagged UNVERIFIED | Keep sentence, add Cappellari 2011 (Paper I) and den Heijer 2015 to refs |
| El-Badry catalogue | Present, flagged UNVERIFIED | Keep sentence; verify the 1,817,594 count; no new refs needed |
| Baumgardt database | Present, flagged UNVERIFIED | Add database URL + cite Baumgardt 2019 and Baumgardt & Vasiliev 2021 |

References to ADD to the paper (12 total, all DOIs verified 22 Nov 2026):
Bundy et al. 2015, 10.1088/0004-637X/798/1/7; Blanton et al. 2017,
10.3847/1538-3881/aa7567; Abdurro'uf et al. 2022, 10.3847/1538-4365/ac4414;
Drory et al. 2015, 10.1088/0004-6256/149/2/77; Smee et al. 2013,
10.1088/0004-6256/146/2/32; Driver et al. 2011, 10.1111/j.1365-2966.2010.18188.x;
Liske et al. 2015, 10.1093/mnras/stv1436; Hunter et al. 2012,
10.1088/0004-6256/144/5/134; Cappellari et al. 2011, 10.1111/j.1365-2966.2010.18174.x;
den Heijer et al. 2015, 10.1051/0004-6361/201526879; Baumgardt et al. 2019,
10.1093/mnras/sty2997; Baumgardt & Vasiliev 2021, 10.1093/mnras/stab1474.

---

## 1. MaNGA — MISSING, add it

What the study used (verified): MaNGA DR17 maps and value-added catalogues.
Files on disk here: `hft/data/manga/drpall-v3_1_1.fits` (72 MB, the DR17
summary file) and `hft/data/manga/kinematics.csv` (the study's own measured
stellar/gas position angles and velocity gradients per plate-IFU). Used in
Phase 11 (4,262 galaxies), Phase 13 (3,781 galaxies), Phase 14 and the
decisive tests. Listed in the paper's Section 3 and Table 4, but never named
in the Acknowledgements.

Official source: SDSS "How to Cite SDSS", https://www.sdss4.org/collaboration/citing-sdss/
- Cite the survey descriptions: Blanton et al. 2017 (SDSS-IV overview,
  AJ 154, 28) and Bundy et al. 2015 (MaNGA technical description, ApJ 798, 7).
- Cite the data release used: Abdurro'uf et al. 2022 (DR17, ApJS 259, 35).
- Cite the instrumentation: Drory et al. 2015 (MaNGA IFU feed, AJ 149, 77)
  and Smee et al. 2013 (BOSS spectrograph, AJ 146, 32; MaNGA uses the BOSS
  spectrograph, so papers using MaNGA should also cite Smee et al.).
- The SDSS-IV acknowledgement text already in the paper is correct — it
  matches the official TeX version on that page word for word. Nothing to
  change there.

SUGGESTED sentence to add (Claude to fit to the paper's style):
"This work uses data from the SDSS-IV MaNGA survey (Bundy et al. 2015),
Data Release 17 (Abdurro'uf et al. 2022)."

Check before adding: the MaNGA-Pipe3D value-added catalogue has its own
acknowledgement line ("This project makes use of the MaNGA-Pipe3D
dataproducts...", cite Lacerda et al. 2022 and Sanchez et al. 2022). The
files on disk show direct DR17 maps plus the study's own kinematics, not
Pipe3D products. Add the Pipe3D line ONLY if Claude's runs used Pipe3D.

## 2. GAMA — replace with the official text

Official source: https://www.gama-survey.org/pubs/ack.php
- "If you are using public GAMA data, you should include a brief description
  of the GAMA survey with citations to the relevant survey papers." That is
  exactly what the paper's [UNVERIFIED] flag asks for.
- Official acknowledgement text (verbatim):
  "GAMA is a joint European-Australasian project based around a spectroscopic
  campaign using the Anglo-Australian Telescope. The GAMA input catalogue is
  based on data taken from the Sloan Digital Sky Survey and the UKIRT Infrared
  Deep Sky Survey. Complementary imaging of the GAMA regions was obtained by
  a number of independent survey programmes including GALEX MIS, VST KiDS,
  VISTA VIKING, WISE, Herschel-ATLAS, GMRT and ASKAP providing UV to radio
  coverage. GAMA is funded by the STFC (UK), the ARC (Australia), the AAO,
  and the participating institutions. The GAMA website is
  https://www.gama-survey.org/."
- Survey papers to cite (from the same page): Driver et al. 2009 (science
  motivation), Baldry et al. 2010 (input catalogue), Robotham et al. 2010
  (tiling), Hopkins et al. 2013 (spectroscopic analysis), Driver et al. 2011
  (survey diagnostics and DR1, MNRAS 413, 971), Baldry et al. 2014 (AUTOZ
  redshifts), Liske et al. 2015 (end of survey report and DR2, MNRAS 452,
  2087), Driver et al. 2016 (panchromatic data release), Driver et al. 2022
  (DR4).
- For this paper's use (the Brouwer et al. 2021 KiDS weak-lensing
  measurements over GAMA fields), the minimum fix is the official paragraph
  above plus citations to Driver et al. 2011 and Liske et al. 2015. Neither
  is currently in the paper's reference list — add both.

Check before adding: the GAMA page adds a further line for papers using
GAMA data products based on VISTA VIKING data ("Based on observations made
with ESO Telescopes at the La Silla Paranal Observatory..."). The paper's
lensing use is KiDS, not VIKING, so this line is probably not needed — but
Claude should confirm what the Brouwer et al. measurements rest on.

## 3. THINGS — keep the sentence, add the NRAO facility line

No separate required acknowledgement text was found for THINGS. What exists:
- Survey description (Walter et al. 2008, AJ 136, 2563; already in the
  paper's refs, DOI 10.1088/0004-6256/136/6/2563): The H I Nearby Galaxy
  Survey, 34 nearby galaxies, NRAO Very Large Array, spectral resolution
  <= 5.2 km/s, spatial resolution ~6 arcsec, distances 2–15 Mpc.
- Facility line, from the THINGS paper itself: "The National Radio
  Astronomy Observatory is a facility of the National Science Foundation
  operated under cooperative agreement by Associated Universities, Inc."
- The paper's sentence ("observed with the Very Large Array of the National
  Radio Astronomy Observatory") plus the Walter et al. citation is adequate.
  Fix: append the NRAO facility sentence and drop the UNVERIFIED flag.
- Data products: public via the MPIA THINGS page (https://www.mpia.de/THINGS/).

## 4. LITTLE THINGS — add the survey paper to the references

- Survey paper: Hunter et al. 2012, AJ 144, 134, DOI 10.1088/0004-6256/144/5/134
  (verified). NOT currently in the paper's refs — add it. Description:
  Local Irregulars That Trace Luminosity Extremes, The H I Nearby Galaxy
  Survey; 37 dwarf irregular and 4 blue compact dwarf galaxies; VLA H I
  data within 10.3 Mpc; ~6 arcsec, <= 2.6 km/s; ~376 hours VLA time.
- Mass models paper: Oh et al. 2015, AJ 149, 180 (already in refs).
- Same NRAO facility line as THINGS applies (VLA data).
- Fix: cite Hunter et al. 2012 alongside Oh et al. 2015, add the NRAO
  facility sentence, drop the flag.

## 5. Cosmicflows-4 — confirm use or remove the sentence

- No specific acknowledgement text is published for Cosmicflows-4. Cite
  Tully et al. 2023, ApJ 944, 94, DOI 10.3847/1538-4357/ac94d8 (already in
  refs). The catalogue lives in the Extragalactic Distance Database,
  https://edd.ifa.hawaii.edu/ ; the EDD description paper is Tully et al.
  2009, AJ 138, 323.
- Description: distances for 55,877 galaxies in 38,065 groups, z < 0.1;
  catalogues "All CF4 Individual Distances" and "CF4 All Groups".
- EDD warning (on the EDD front page): the initial Cosmicflows-4 tables
  released August 2022 were flawed and are NOT TO BE USED; the corrected
  tables came with the publication. If any CF4 numbers were taken before
  the correction, Claude must check they came from the corrected tables.
- OPEN QUESTION (do not guess): Cosmicflows-4 appears nowhere in the
  paper's Section 3, Table 4, or any test description — no test is described
  as using it. The groups catalogue the paper DOES use is Kourkchi & Tully
  2017 (Table 4, already cited), which is a different catalogue. Claude (and
  John) to confirm: was CF4 actually used anywhere? If yes, say where and
  keep the sentence. If no, delete the sentence.

## 6. ATLAS3D — keep the sentence, add two references

No formal acknowledgement text was found for ATLAS3D. What exists:
- Survey: a complete, volume-limited sample of 260 local early-type
  galaxies, M_K < -21.5, distances to 42 Mpc, SAURON integral-field
  spectroscopy on the William Herschel Telescope (Cappellari et al. 2011,
  Paper I, MNRAS 413, 813, DOI 10.1111/j.1365-2966.2010.18174.x — verified,
  NOT in the paper's refs, add it).
- H I: Serra et al. 2012, Paper XIII, MNRAS 422, 1835 (already in refs).
- Molecular/ionised gas origin: Davis et al. 2011, Paper X, MNRAS 417, 1730
  (already in refs).
- The H I speeds used in Decisive Test 2 come from den Heijer et al. 2015,
  A&A 581, A98, DOI 10.1051/0004-6361/201526879 (verified, NOT in refs, add
  it): "The H I Tully-Fisher relation of early-type galaxies", 16
  early-type galaxies with regular H I disks extending beyond ~5 effective
  radii. The study's table file is named denHeijer2015_Table1.tsv.
- Fix: keep the ATLAS3D sentence, add Cappellari et al. 2011 and den Heijer
  et al. 2015 to the references, drop the flag.
- Open item for Claude: the decisive-tests report also cites "Serra et al.
  2014" for the H I–star alignment classes (file
  Serra2014_HI_star_alignment.tsv). Which Serra et al. 2014 paper that is
  was not verified here — Claude to identify it and add it if it is a
  distinct source from Serra et al. 2012.

## 7. El-Badry wide-binary catalogue — keep the sentence, check one number

- No separate acknowledgement text; cite the catalogue paper (already in
  refs): El-Badry, Rix & Heintz 2021, MNRAS 506, 2269, DOI
  10.1093/mnras/stab323. Catalogue at https://zenodo.org/record/4435257.
  The Gaia eDR3 acknowledgement already in the paper covers the underlying
  Gaia data.
- Description: spatially resolved binary stars within ~1 kpc of the Sun,
  projected separations from a few au to 1 pc; 1.3 million binaries with
  >90% probability of being bound (1.1 million at >99%), including 16,000
  white dwarf + main-sequence and 1,400 white dwarf + white dwarf pairs.
- Check before finalising: the paper's Table 4 says "1,817,594 Gaia eDR3
  pairs". That number does not match the 1.3 million bound pairs in the
  abstract — it is presumably the full catalogue size before the bound
  probability cut. Claude to confirm 1,817,594 against the catalogue version
  used, and say which cut it corresponds to.

## 8. Baumgardt globular-cluster database — add the URL and two citations

- Database: https://people.smp.uq.edu.au/HolgerBaumgardt/globular/
  ("Galactic Globular Cluster Database Version 2", 4th version March 2023):
  fundamental parameters of 170 Galactic globular clusters, derived by
  fitting N-body models to ground-based radial velocities, Gaia DR3 proper
  motions and HST-based stellar mass functions. Distances from Baumgardt &
  Vasiliev 2021; V-band luminosities from Baumgardt et al. 2020.
- Cite (both verified, neither in the paper's refs — add both):
  Baumgardt et al. 2019, MNRAS 482, 5138, DOI 10.1093/mnras/sty2997
  (mean proper motions, space orbits and velocity dispersion profiles from
  Gaia DR2 data, 154 clusters); Baumgardt & Vasiliev 2021, MNRAS 505, 5957,
  DOI 10.1093/mnras/stab1474 (accurate distances through a combination of
  Gaia EDR3, HST and literature data).
- The Pal 14 / Pal 4 dispersions themselves are Jordi et al. 2009 and Frank
  et al. 2012 (both already in refs) — the database is the compilation the
  values were taken from.
- SUGGESTED sentence: "This work uses the globular-cluster database of
  H. Baumgardt (https://people.smp.uq.edu.au/HolgerBaumgardt/globular/),
  described in Baumgardt et al. (2019) and Baumgardt & Vasiliev (2021)."

---

## What was checked and how

- Official pages read 22 Nov 2026: SDSS "How to Cite SDSS"
  (sdss4.org/collaboration/citing-sdss/), GAMA acknowledgement page
  (gama-survey.org/pubs/ack.php), Extragalactic Distance Database front page
  (edd.ifa.hawaii.edu), Baumgardt database front page
  (people.smp.uq.edu.au/HolgerBaumgardt/globular/newdata/).
- All 12 DOIs above verified against api.crossref.org on 22 Nov 2026.
- The paper's own reference list (119 entries, checked 22 Nov 2026) was
  searched for each citation: the 12 listed as "add" are absent from it;
  Walter 2008, Oh 2015, Serra 2012, Davis 2011, Tully 2023, El-Badry 2021,
  Jordi 2009, Frank 2012 are present.
- Files on disk verified: `hft/data/manga/drpall-v3_1_1.fits` (72 MB) and
  `hft/data/manga/kinematics.csv` in the study folder; no THINGS, LITTLE
  THINGS, ATLAS3D, El-Badry, Baumgardt or Cosmicflows-4 data files on disk
  here (those were used as published tables/catalogues through the study's
  runs, not downloaded here).
