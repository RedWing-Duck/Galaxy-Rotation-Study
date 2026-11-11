# Search for data that would separate the feature-height explanations

**Date:** 2026-11-11.

**What was needed** (from `FEATURE-HEIGHTS-2-REPORT.md`):
- disk-only (bulgeless) galaxies with finely sampled rotation curves and mass models, so no bulge-to-disk split can create artificial bumps;
- rotation curves whose telescope resolution is known.

**Minimum to run the test:** at least 30 predicted features of 5 km/s or more, as the earlier rules required.

| Source | Bulgeless? | Resolution known? | Mass models? | Usable here? | Predicted features |
|---|---|---|---|---|---|
| LITTLE THINGS (Oh et al. 2015, VizieR J/AJ/149/180) | Yes, all 26 dwarfs | Yes: beam per galaxy, points about one beam apart | Yes: visible-matter curve recoverable from the published tables | Downloaded | 9 galaxies have ≥ 25 points; their switched-bridge curves have 2 features ≥ 5 km/s (6 at ≥ 2 km/s). **Too few.** Dwarf curves are smooth |
| SPARC, bulgeless subset | 122 of 153 galaxies | No, per-curve resolution not listed | Yes | In hand | 28 have ≥ 25 points; 11 of the 32 features in the earlier pass are in bulgeless galaxies. **Too few** |
| THINGS (de Blok et al. 2008), e.g. NGC 2403, 3198, 925, 7793 | Several are bulgeless or nearly so | Yes, about 6″ | Published in the paper, not as public tables | The project site serves 264 FITS data cubes and maps; no rotation-curve tables were found | Would need rotation curves re-derived from velocity fields, with mass models taken from SPARC or rebuilt |
| PHANGS-ALMA (Lang et al. 2020, VizieR J/ApJ/897/122) | No: massive, mostly barred or bulged spirals | Yes, about 1″ | No | Catalogue reachable | Unsuitable: inner regions of bulge galaxies, no mass models |

**Conclusion:**
- **No reachable dataset gives enough features** to run the feature-height test without a bulge-to-disk split.
- **The workable route is a building job:** re-derive rotation curves from the THINGS velocity fields for a handful of large bulgeless spirals (beam known), combine them with visible-matter models, and count the predicted features before deciding whether to run the test.
