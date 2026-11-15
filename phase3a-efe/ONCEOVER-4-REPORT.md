# Once-over item 4: pressure support for the slow dwarfs. Results

Done 2026-11-15, following `ONCEOVER-4-PREREGISTRATION.md`. Code: `onceover_4_dwarfs.py`; numbers: `onceover_4_results.json`; source excerpts in `data/dwarf_sources/`.

## Verdict: NOT EXPLAINED (2 of 7)

- **Three of the seven SPARC curves were already corrected** for pressure support by their source papers: CamB, KK98-251 and UGC 4483. So this route cannot help them.
- **For the other four, correcting with σ = 8 km/s** (bracket 6–10) helps only D564-8 enough.

| Dwarf | SPARC curve corrected? | Inferred a₀ offset before (dex) | After (σ = 8 km/s) | σ = 6 / 10 | Largest correction (km/s) | With Chae et al. external field too (exploratory) | Within 0.5 dex? |
|---|---|---|---|---|---|---|---|
| UGC 7577 | no | −2.07 | −2.37 | −2.20 / −2.46 | +1.2 (−1.8 at the last point) | −1.68 | no |
| CamB | yes | −3.37 | — | — | — | −3.26 | no |
| KK98-251 | yes | −0.82 | — | — | — | −0.55 | no |
| D564-8 | no | −0.54 | **−0.29** | −0.40 / −0.17 | +4.0 | −0.00 | **yes** |
| UGC 8837 | no | −0.96 | −0.91 | −0.93 / −0.89 | +2.4 | −0.60 | no |
| UGC 4483 | yes | −0.49 | — | — | — | −0.30 | yes (already) |
| UGC 7559 | no | −0.77 | −0.66 | −0.71 / −0.61 | +2.2 | −0.41 | no (yes with the external field) |

The offset is the inferred a₀ against the global value, with g_c and the pipeline mass-to-light ratios fixed.

## Reading

- **Pressure support is small for these galaxies.** At most +4 km/s, consistent with Swaters et al.'s own estimate of < 3 km/s for most of their dwarfs.
- **It does not explain the two extreme cases.** UGC 7577 is 2.1 dex low and CamB 3.4 dex low, which is far beyond any plausible correction.
- **A caveat for UGC 7577:**
  - our reconstructed gas profile rises at the outer edge, which gives a *negative* correction there;
  - Swaters et al. estimated a positive correction above 3 km/s.
  - Even +3 km/s would not move it near the threshold.
- **Exploratory: pressure support and the measured external field (Phase 3a) together** bring 3 of 7 within 0.5 dex (D564-8, UGC 4483, UGC 7559). Two more come close (KK98-251 −0.55, UGC 8837 −0.60).
- **What remains:** the slow-dwarf problem is concentrated in UGC 7577 and CamB.
  - **CamB:** SPARC's distance (3.36 Mpc) differs from that adopted by the source paper (2.2 Mpc) [observation only; not tested].
  - **UGC 7577:** has an independent TRGB distance.
  - **For both,** inclination and non-circular motions would be the next things to check, galaxy by galaxy.
