# Gas against stars, and the angle shape with settled gas: results

Run 2026-11-11, following `PREREGISTRATION.md` (committed before any fit, commit 5442f72). No rule was changed after results were seen. Scripts: `test1_gas_vs_stars.py`, `test2_angle_settled.py`. Numbers: `test1_results.json`, `test2_results.json`.

## In plain words

**Test 1. Does gas create the extra pull, or only stars?**
- **Data:** 20 small, gas-rich galaxies whose star masses were measured from their colours, independently of how fast they spin.
- **Stars only:** a field sourced by stars alone predicts speeds about one-third too low (median 0.68 of observed). That fails by the pre-set rule.
- **Gas included:** counting the gas gets the typical galaxy right (median 0.98).
- **Gas weight:** fitted freely, it comes out at 1.1, with a 95% range of 0.49 to 2.5.
  - So gas pulls at least about half as much as stars do, and probably just as much.
  - "Stars only" (weight 0) is ruled out.
  - The earlier SPARC estimate (0.68) is consistent with this; so is full weight (1).

**Test 2. Does gas orbiting at a large angle to the stars rotate more slowly?**
- **Polar rings (15 galaxies):**
  - Gas orbiting at about 90° to the stars rotates at the speed the normal mass–speed relation predicts. The median offset is −0.012 dex (about 3% slow), with a 95% range of −0.072 to +0.060 dex.
  - The test is built so that tilt can only make the rings look slower than they are. So any slowdown is at most about 0.07 dex (about 15%).
  - That robustly rules out the large slowdown seen in the raw MaNGA angle data (0.28 dex, nearly a factor of 2).
  - It cannot rule out the small slowdown left after the turbulence correction (about 0.03 dex).
- **Early-type galaxies with settled HI (16 galaxies):**
  - Galaxy by galaxy, the two polar systems rotate slightly faster than the seven aligned ones, not slower: +0.075 ± 0.035 dex.
  - The three counter-rotating ones are the same as aligned: −0.026 ± 0.029 dex.
  - All groups are below 20 galaxies, so by the pre-set rule these are counts only.

**What this means for HFT.** The extra pull follows all visible mass, gas included, not light alone. And in the cleanest settled cases, the angle between gas and stars does not slow the gas by anything like the raw MaNGA amount. The large raw MaNGA deficit at 60–120° was therefore most likely unsettled gas and pressure, as Phase 13 suspected. It is not a property of the field.

---

## Test 1. Gas against stars (LITTLE THINGS)

**Setup:**
- 20 dwarfs with SED stellar masses. The median gas fraction is 0.82.
- Speed at the outermost radius Rmax, with all mass treated as enclosed point mass.
- The Track B constants are fixed; nothing is refitted.
- Error per galaxy: √(0.05² + inclination term² + 0.10²), where the 0.10 is assumed.

### Results by sample

Each cell is χ²/galaxy / median V_pred/V_obs / median absolute % error.

| Sample | N | Mass | Light | Light, W(g_N) | Both (α = 0.68) | Verdict |
|---|---|---|---|---|---|---|
| **Primary, all with SED mass** | 20 | 11.39 / 0.984 / 21 | 18.16 / 0.683 / 37 | 18.05 / 0.685 / 37 | 11.61 / 0.936 / 24 | **light fails** |
| Flat outer curve (Rmax/R0.3 ≥ 1.5) | 13 | 13.83 / 0.939 / 23 | 19.59 / 0.672 / 41 | 19.49 / 0.675 / 41 | 13.84 / 0.889 / 27 | light fails |
| Without SPARC overlaps | 16 | 13.58 / 1.056 / 21 | 16.92 / 0.732 / 34 | 16.85 / 0.735 / 34 | 13.61 / 1.010 / 24 | light fails |
| Kinematic stellar mass | 19 | 14.04 / 0.942 / 21 | 21.80 / 0.634 / 39 | 21.65 / 0.636 / 39 | 14.51 / 0.894 / 24 | light fails |
| Gas at 1.33 × M_HI | 20 | 11.46 / 0.971 / 22 | 18.39 / 0.679 / 38 | 18.27 / 0.681 / 37 | 11.73 / 0.924 / 25 | light fails |
| Gas-rich (> 0.5) | 16 | 8.34 / 0.984 / 17 | 16.96 / 0.683 / 34 | 16.78 / 0.685 / 34 | 8.66 / 0.936 / 19 | light fails |
| Gas-poor (≤ 0.5) | 4 | 23.58 / 0.857 / 49 | 22.96 / 0.891 / 48 | 23.13 / 0.895 / 48 | 23.41 / 0.864 / 49 | counts only |

The gas-poor galaxies are DDO 101, DDO 216, NGC 1569 and NGC 3738. Every sample with 10 or more galaxies gives "light fails".

### Gas weight α

| Constants fixed at | α | 68% | 95% | Stars only (0) | Full gas (1) | SPARC 0.68 |
|---|---|---|---|---|---|---|
| "Both" (a₀ = 2387, g_c = 5024) | **1.10** | 0.74–1.64 | 0.49–2.52 | excluded | allowed | consistent |
| Mass (a₀ = 2093, g_c = 5749) | 1.30 | 0.87–1.93 | 0.59–2.94 | excluded | allowed | consistent |

- **Driver check:** without the two most influential galaxies (IC 1613, UGC 8508), α = 1.105 (both constants) and 1.30 (mass constants). Unchanged.
- **Variants** (both constants):

  | Variant | α | 95% |
  |---|---|---|
  | Flat curves | 1.055 | 0.26–3.0 (reaches the upper edge of the grid) |
  | Without SPARC overlaps | 0.925 | 0.25–2.75 |
  | Kinematic mass | 1.42 | 0.54–3.0 |
  | Gas at 1.33 | 1.175 | 0.53–2.68 |

  α = 0 is excluded in every variant.

### Points to keep in view

- **Per-galaxy misses:** the mass model's χ²/galaxy of about 11 means individual galaxies miss by more than their error bars, even though the median is right. The largest misses:
  - NGC 3738: predicted 61, observed 126 km/s;
  - UGC 8508: 22 against 46;
  - DDO 101: 34 against 65;
  - NGC 1569: 55 against 29;
  - IC 1613: 32 against 17;
  - DDO 50: 65 against 36.
  - These come from the point-mass approximation, distances, and very low inclinations. They affect mass and light alike. The test is the comparison between them, which is decided on the gas-rich galaxies, where they differ.
- **This is the result Track B could not get.** On SPARC, α was degenerate with the mass-to-light ratio. Here the stellar masses are independent and the galaxies are gas-dominated. So α is pinned away from 0, though it is still broad at the top.

---

## Test 2. Angle shape with settled gas

### Reference relation

- **SPARC fit:** log V_flat = −0.5662 + 0.2642·log M_b, from 123 galaxies, with a scatter of 0.0615 dex.
- **Offset:** Δ = log V − relation, so Δ < 0 means slower.

### 2A. ATLAS3D early-type galaxies

- **Speeds:** den Heijer et al. 2015.
- **Masses:** star-formation-history M/L plus 1.33·M_HI.
- **Angle groups:** Serra et al. 2014.

| Group (θ) | N | Galaxies | Median Δ | Mean Δ ± err |
|---|---|---|---|---|
| Corotating (≈ 0°) | 7 | NGC 2824, 2859, 3838, 3945, 4203, 5582, UGC 6176 | +0.001 | +0.021 ± 0.021 |
| Counter-rotating (≈ 180°) | 3 | NGC 3626, 3941, 6798 | +0.008 | −0.005 ± 0.019 |
| Polar (≈ 90°) | 2 | NGC 3998, 4262 | +0.096 | +0.096 ± 0.028 |
| Warped or other | 3 | NGC 2685, 3522, 4278 | −0.054 | −0.024 ± 0.025 |
| Not classified | 1 | NGC 2974 | +0.167 | |

Differences from the corotating group:

| | SFH masses | Dynamical (JAM) masses |
|---|---|---|
| Polar − corotating | **+0.075 ± 0.035** | +0.055 ± 0.035 |
| Counter − corotating | −0.026 ± 0.029 | −0.017 ± 0.029 |

- **Count rule:** all groups are under 20 galaxies, so these are **counts and per-galaxy values only**, with no shape verdict.
- **Per galaxy:**
  - each of the two polar systems sits above the corotating median: NGC 3998 at +0.107 and NGC 4262 at +0.084;
  - neither shows a slowdown.
- **Settled gas only:** the gas fraction of all 16 is at most 0.10, so this sample tests the angle with stars dominating the mass.

### 2B. Polar ring galaxies (arXiv:2601.22222)

| Quantity | Value |
|---|---|
| N | 15 |
| Median Δ₉₀ (ring assumed edge-on) | **−0.012 dex** |
| Bootstrap 95% interval of the median | −0.072 to +0.060 |
| Slowdown D = −median | 0.012 dex |
| One-sided 95% upper bound D₉₅ | **0.072 dex** |
| Pre-registered reading | **large deficit excluded robustly** (D₉₅ < 0.20) |
| Small deficit (0.03 dex) | not excluded |

- **Direction of the tilt bias:** a ring that is not edge-on rotates faster than V_rot(i = 90°) shows. So the true slowdown is at most D₉₅.
- **Gas in the host's plane instead (variant):** if the gas sat in the host's plane at the optical tilt, the median offset would be **+0.157** (95%: +0.033 to +0.303). That means rotating far faster than the relation, which is implausible. This agrees with the source paper's conclusion that most of the gas is in the ring.
- **Outlier:** one ring, PRC B-09, is very slow (Δ₉₀ = −0.42). It is the only ring below −0.2.
- **Without a stellar mass** (listed only): PRC A-02, A-05, B-01, B-16, C-28, C-45, SPRC 040.
- **Cross-check, NGC 2685:**
  - den Heijer's full-cube HI fit: 144 km/s at i = 65°;
  - the polar-ring table: 128 km/s at i = 90° and 147 km/s at the optical i = 60°;
  - the two sources agree.

### Model column (information only)

Offset from the switched bridge's far-out speed V⁴ = G·M·a₀, with a₀ = 2093:

| Sample | Median offset (dex) |
|---|---|
| Corotating | +0.097 |
| Counter-rotating | +0.106 |
| Polar | +0.192 |
| Polar rings (Δ₉₀) | +0.082 |

All groups are faster than the bare asymptote by similar amounts, so the ordering is the same as with the empirical relation.

---

## What changed, and what did not

| Question | Before | Now |
|---|---|---|
| Does gas source the extra pull? | Track B: light fails on SPARC's gas-rich galaxies; gas weight 0.68, degenerate with M/L | **Confirmed on independent masses.** Stars-only excluded; gas weight 1.1 (0.49–2.5) |
| Is there a large angle-dependent slowdown? | Raw MaNGA: −0.28 dex at 60–120° | **Not in settled polar gas.** Any slowdown is under 0.07 dex in 15 polar rings |
| Is there a small one (about 0.03 dex)? | Phase 13B after turbulence correction | **Still cannot tell.** Too few settled galaxies, and the mass scales differ by up to about 0.08 dex |
| Handed (cos) shape: counter-rotating slower? | Watch item weakened in Phase 14 | Counter-rotators equal to aligned (−0.026 ± 0.029; counts only) |

## Limits

- **Small samples:** every angle group is under 20 galaxies. No shape verdict is claimed; only the bound in 2B is a pre-registered reading.
- **Line widths:** polar-ring speeds come from single-dish line widths, not rotation curves. The mass scales are NSA (polar rings), SFH with Salpeter IMF (ATLAS3D) and 3.6 μm (SPARC).
- **Test 1 approximations:** point mass at Rmax. The 0.10 error allowance is an assumption. The IMF of the SED masses is [UNVERIFIED — check source].
- **Sky angles:** the ATLAS3D angles are projected on the sky, and the stellar angle is measured inside about one effective radius.

## Files

| File | Contents |
|---|---|
| `decisive-tests/PREREGISTRATION.md` | Rules, committed before the fits |
| `decisive-tests/test1_gas_vs_stars.py`, `test1_results.json` | Test 1 |
| `decisive-tests/test2_angle_settled.py`, `test2_results.json` | Test 2 |
| `data/atlas3d/denHeijer2015_Table1.tsv` | HI speeds of the 16 early-type galaxies |
| `data/atlas3d/Serra2014_HI_star_alignment.tsv` | Alignment classes, with the source sentences |
| `data/polar_rings/PRG_Table1_arXiv2601.22222.tsv`, `PRG_Table2_arXiv2601.22222.tsv` | Polar-ring tables |
| `data/atlas3d/` (other tables), `md5.txt` | ATLAS3D source tables and checksums |

The ATLAS3D HI moment maps (zip, 227 MB unpacked) are kept locally and not in git. They were not used, for the reason given in the pre-registration.
