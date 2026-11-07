# Phase 10 — Step 4: LIGO + Fermi plan

**Verdict:** **There is no prediction to test yet.** Step 1 has not said which messenger a wake would affect, by how much, or over what path. The rate calculation shows that, even with a prediction, one clean event behind the wake is expected only every couple of decades to a century. This is a wait-for-an-event plan.

## The test, defined

- **Source:** an extragalactic binary neutron star merger whose line of sight passes through the LMC wake at 60–100 kpc in the southern sky.
- **Measurement:** the gamma-ray (Fermi GBM) minus gravitational-wave arrival time, after subtracting the intrinsic emission delay (seconds) and modelling Shapiro delay and dispersion.
- **Requirements:** the effect must be confined to the wake and must treat the two messengers differently. An effect on both messengers equally gives zero difference. A universal effect is already excluded.

## Bound already in hand

GW170817 / GRB 170817A (Abbott et al. 2017, ApJL 848 L13, arXiv:1710.05834; **read 2026-11-07**):
- **delay:** +1.74 ± 0.05 s;
- **speed bound:** (v_GW − v_EM)/c between −3×10⁻¹⁵ and +7×10⁻¹⁶, over about 40 Mpc.

A one-day difference over 40 Mpc would be about 2×10⁻¹¹ fractionally, four orders above the bound. Any surviving effect must be local to the wake. GW170817's line of sight (NGC 4993) did not cross it.

## Rate calculation

Sky fraction of the local wake region (−60° < b < −20°, 45° < l < 90°): **1,351 deg² = 3.3% of the sky** (computed here).

| Input | Value | Source |
|---|---|---|
| Joint GBM + LIGO/Virgo detections, design sensitivity | **0.3–1.7 per year** | Abbott et al. 2017 abstract (read) |
| BNS public alerts | ~2/yr in O4, 5–15/yr in O5 | Phase 10 prompt (not checked) |
| Median 90% sky area, BNS | ~1,150–1,420 deg² | Phase 10 prompt (not checked) |

- **Joint events behind the wake** (sources assumed spread evenly over the sky): 0.3–1.7/yr × 0.033 = **0.010–0.056 per year**, i.e. **about one every 18–100 years**.
- **GW-only alerts behind the wake:** 2–15/yr × 0.033 = 0.07–0.49 per year, one every 2–15 years. Most will have no gamma rays, because short GRBs are beamed.
- **Localisation:** a median 90% area (~1,150–1,420 deg²) is about the size of the whole wake region (≈1,350 deg²). So "behind the wake" will usually be a probability, not a yes/no, unless a host galaxy is identified (as for NGC 4993).

## Instrument roles and failure modes

- **Fermi GBM** (12 NaI + 2 BGO detectors, all unblocked sky, keV–MeV): the main instrument for this timing test.
- **Fermi LAT** (MeV–GeV): a bonus when the burst is in its field and it is operating. It was off for GW170817 because of the South Atlantic Anomaly passage.
- **Failure modes:** the South Atlantic Anomaly, Earth occultation, and off-axis jets (no GRB).

## Decision criteria (to be fixed once Step 1 supplies a prediction)

- **Support:** a gamma-ray minus GW delay that differs from the GRB-population expectation by more than the prediction's size for wake-crossing events, and not for control events. That requires a statistical sample.
- **Consistent with GR plus jet physics:** delays matching the intrinsic emission-delay distribution in both samples.
- **Does not decide:** a single event with an intrinsic-delay uncertainty larger than the predicted effect, or a localisation that doesn't confirm the line of sight.

**Cleaner variant:** compare the delay distributions for wake-crossing and control lines of sight across many BNS and NSBH events.
