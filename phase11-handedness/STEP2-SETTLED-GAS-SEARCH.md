# Phase 11 Step 2: Search for settled cold-gas data

**Date:** 2026-11-08. **Asked:** try to locate settled-gas information, so that Step 2 is either made possible or definitively ruled out. **Files:**
- `almaquest_plateifu.txt` — 46 galaxies, from Lin et al. 2020, arXiv:2010.01751.
- `mascot_dr1_plateifu.txt` — 186 galaxies, from MASCOT DR1, arXiv:2111.08719.
- `data/apertif/dr1_cubes.csv` and `dr2_cubes.csv` — footprints of all Apertif HI cubes, from the ASTRON VO TAP service.
- `apertif_coverage.json` — the matches.

## Verdict

**Step 2 is ruled out with the data that exist and can be reached.**
- **Inside MaNGA:** no survey with resolved cold-gas kinematics (HI or CO maps) covers any of the settled misaligned or counter-rotating galaxies. Every count in the "settled" rows below is **0**.
- **Outside MaNGA:** the only survey with resolved, settled cold gas in misaligned galaxies is ATLAS3D (WSRT HI maps of early-type galaxies). By its own paper it has about 36 settled HI discs or rings, of which only about 1/4 are counter-rotating or polar. That is far short of the ~20 per angle bin a cos(angle) test needs.
- **A possible small direct test:** ATLAS3D's handful of counter-rotating *settled HI* discs extend to tens of Rₑ, where the handed term would be largest. They could give a small direct test (a few systems), but not the pre-registered Step 2.

## Sample definitions used for matching

- **Kinematics:** all rows of `data/manga/kinematics.csv` with `ok = 1` (5,621 galaxies).
- **Settled:** σ_gas < 80.8 km/s and V/σ > 1.5.
- **Looser than Step 0:** this selection uses all galaxies with a kinematic measurement, not only those that passed the Appendix G cuts. The counts are therefore slightly larger than Step 0's (213 gas counter-rotators instead of 109; 7 settled instead of 4). This widens the search; it doesn't narrow it.

## Resolved cold-gas surveys checked

| Survey | What it is | Reachable? | Overlap with misaligned / counter-rotating MaNGA galaxies |
|---|---|---|---|
| **ALMaQUEST** (ALMA CO(1–0) maps of MaNGA galaxies; 46 galaxies plus 5 in a later paper) | Resolved molecular-gas kinematics | Target list: yes, from the papers. Data page `arc.phys.uvic.ca/~almaquest/`: **HTTP 503**, unreachable | **0** of 17 separable stellar counter-rotators, 0/170 stellar counter-rotators, 0/213 gas counter-rotators, 0/7 settled gas counter-rotators, 0/835 misaligned (30–150°), 0/13 settled misaligned. Only 10 overlap at all, all aligned settled galaxies. It targets star-forming and green-valley galaxies, so it avoids misaligned systems. |
| **MASCOT DR1** (ESO-ARO CO, 186 MaNGA galaxies) | **Single-dish** CO: line widths only, no maps | Target list: yes. Data on the MASCOT website (per the paper; not downloaded) | 0/17, 2/170, 1/213, **0/7 settled**, 5/835, **0/13 settled**. Single-dish data can't give the gas rotation direction anyway. |
| **Apertif DR1 + DR2** (WSRT HI cubes, ~1000 deg², northern sky) | Resolved HI at about 15″ resolution | Yes, via the ASTRON VO TAP service (13,457 DR1 cubes + 147 DR2 cubes) | Within 0.4° of a cube centre and with HI frequency coverage: **0/17**, 7/170, 7/213, **0/7 settled**, 37/835, **0/13 settled**. Typical MaNGA galaxies (z ≈ 0.03) span only about 2 Apertif beams, so even the covered ones would be barely resolved. |
| HI-MaNGA (GBT / ALFALFA) | Single-dish HI | Yes (Step 0) | No maps, no rotation direction. Step 0 counts stand. |
| ALFALFA α.100, xCOLD GASS | Single-dish HI / CO | Yes (Step 0) | No maps. Step 0 counts stand (0–3 matches). |
| WALLABY (ASKAP), MeerKAT | Resolved HI, **southern** sky | Not queried | MaNGA is almost entirely northern, so little overlap is expected. [UNVERIFIED — not checked.] |
| FAST surveys | Single-dish HI (2.9′ beam) | Not queried | Unresolved at MaNGA distances, so they can't give velocity fields. |

## Outside MaNGA: ATLAS3D

- **Source:** Serra et al. 2014 (ATLAS3D XXVI, arXiv:1401.3180).
- **What it reports:** WSRT HI of nearby early-type galaxies. The settled HI in discs and rings "can spread out to tens of Rₑ".
- **Counts (from the paper's text):**
  - "Considering all 36 galaxies together … in ~45 per cent of all ETGs with an H I disc or ring the gas … is corotating with the stars";
  - "counterrotating and polar H I distributions account for exactly 1/4 of all FRs analysed";
  - named cases include NGC 3032 (counter-rotating); NGC 5173 changes from counter- to co-rotating with radius.
- **Implied numbers:** roughly 3–5 settled counter-rotating HI systems and a similar number of polar ones. [Approximate, from the paper's percentages; the per-galaxy table was not extracted.]
- **Data access:** the ATLAS3D project website (`groups.physics.ox.ac.uk/atlas3d/`) answers, but its data-product pages could not be found from here. Whether the HI cubes are public is [UNVERIFIED — check source].
- **Usable for Step 2?** Not as pre-registered: the cos(angle) test needs ~20 settled systems per angle bin, and ATLAS3D has a few per bin.
- **What it could do instead:** a few counter-rotating settled HI discs reaching tens of Rₑ are the "outer counter-rotating matter" case Step 3 pointed to. Under local handedness, their HI rotation should sit below the speed the switched bridge predicts from the stellar mass, by an amount the model fixes. That would be a small, new, pre-registerable test (a few systems), if the cubes or published rotation curves can be obtained.

## Conclusion

| Route | Status |
|---|---|
| Step 2 as pre-registered (settled cold gas, cos(angle) test, MaNGA) | **Ruled out:** 0 settled misaligned or counter-rotating MaNGA galaxies have resolved HI or CO kinematics in any reachable survey |
| Small alternative (ATLAS3D counter-rotating settled HI, outer radii) | Possible in principle (about 3–5 systems); data access unconfirmed |
