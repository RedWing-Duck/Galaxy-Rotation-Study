# Gaia DR4: what it is and how the study can use it

Researched 1 December 2026 from ESA's DR4 pages (cosmos.esa.int/web/gaia/data-release-4, /dr4, /dr4-papers) and recent news. Counts are ESA's pre-release figures.

## The release

**When:** **2 December 2026, about 12:00 CET** (11:00 UTC), per ESA's banner. Not 4 December.

**Scope:** 66 months of observations (25 July 2014 – 20 January 2020), against 34 months for DR3. About 2.8 billion sources and about 400 TB, against 10 TB for DR3; most of the volume is epoch data.

**Access:**
- **The Gaia Archive** (gea.esac.esa.int), through ADQL/TAP queries; epoch products through DataLink.
- **Partner data centres** (reported as CDS, ASDC, ARI, AIP and Flatiron).
- **Python** via astroquery.
- ESA's pages state no quotas. The study's own DR3 scripts record that the archive aborts anonymous jobs after about 60 s, so a registered archive account (longer jobs, user tables) is advisable.

**Source IDs are not stable between releases.** A DR4 `source_id` must not be assumed to equal a DR3 source. Use the `dr3_neighbourhood` table, which maps each DR3 source to none, one or several DR4 sources.

## Tables that matter for this study

| Study use | DR4 product | Size |
|---|---|---|
| Milky Way kinematics, GAIA-HEIGHT | `gaia_source`: high-quality subset (astrometry + photometry; best-fit model per source) | 2.0 billion |
| | `all_source_rvs`: radial velocities, line broadening, G_RVS | 312 million |
| Wide binaries (L3B-ISO, S2-B2) | `nss_resolved_pair`: physically bound resolved pairs | 22.8 million |
| | `optical_pair`: chance alignments; a ready-made contamination control | 10.5 million |
| Hidden triples, the main wide-binary systematic | `nss_two_body_orbit`, `nss_multiplicity`, `nss_acceleration_astro` | 5.9 million / 229 million / 3.4 million |
| Stellar masses for binaries | `ap_rvs` (FLAME masses, ages), `nss_masses` | 36 million / 4.3 million |
| LMC wake (LMC-RRL) | `vari_rrlyrae`; LMC/SMC member tables (performance verification) | 246,000 |
| Not needed | Epoch astrometry, photometry and spectra (tens of TB each) | — |

ESA lists no DR4 rotation-curve or Galactic-kinematics paper. Published DR4-based Milky Way curves will come from other groups, probably weeks to months after release.

## Preparation checklist

1. **Before the release: pre-register.** Draft: `gaia-dr4/PREREGISTRATION-DR4.md`. Its frozen predictions are in `gaia-dr4/mw_predictions.csv`. Commit and push before 11:00 UTC on 2 December; the push records when the rules existed.
   - This is the study's first chance at a test whose data did not exist when the rule was fixed.
2. **John approves, amends or drops D1–D3**, ideally before the release, and in any case before any DR4 data are opened for that test.
3. **Archive account.** Register at the ESA Gaia Archive and use authenticated asynchronous jobs.
   - Release-day load is likely to be heavy; nothing in the plan needs data on day one.
4. **Wait for the documentation** before any query:
   - the final data model, to map the column names (D2, D3);
   - the known-issues page;
   - the "Content and properties" and validation papers (radial velocities, catalogue validation, resolved pairs).
5. **Map DR3 to DR4 columns and commit the mapping** before computing any statistic.
6. **D3 order of work:**
   1. select the sample;
   2. run the mocks on positions, parallaxes and magnitudes only;
   3. commit;
   4. only then compute the velocities.
7. **D1:** watch arXiv for the first DR4-based Milky Way circular-speed curve, record it, and apply the frozen rule.

## Sources

- https://www.cosmos.esa.int/web/gaia/data-release-4
- https://www.cosmos.esa.int/web/gaia/dr4
- https://www.cosmos.esa.int/web/gaia/dr4-papers
- https://www.gaia.ac.uk/news/gaiadr4-coming-up-soon/
- https://www.technology.org/2026/12/01/gaia-dr4-2-8-billion-sources-milky-way-motion/
- Wide-binary context: arXiv:2602.24035 (Cookson et al.), arXiv:2601.21728 (Chae et al.), arXiv:2603.11015 (Saad & Ting)
