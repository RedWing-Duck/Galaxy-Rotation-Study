# Verification of the eight external HFT simulations

Reproduction of Tests 1–8 from `HFT-SIMULATIONS-HANDOFF.pdf` (§4–§11, §13),
run inside this repository on 2026-12-09. Scripts and machine-readable
results: `reproduction/` (`test1.py` … `test8.py`, `common.py`,
`results_test*.json`).

**Overall: 3 of 8 REPRODUCED, 5 PARTIAL, 0 BLOCKED.** Every test's
headline verdict holds except one sub-result in Test 7 (see the flag
there). No reproduction was tuned to force a match; where the hand-off
leaves a method detail open, the choice made is stated.

Two protocol facts apply to every test:

- **Fold draw.** The hand-off's seed-0 fold assignments are not recorded
  and cannot be recovered. These runs use their own seed-0 draw. Held-out
  levels move ±5–6 chi2/pt between draws (the hand-off documents the same
  noise); the hand-off's own §14 summary quotes held-out ≈ 60 / 64 / 60
  for App F / L3 / MOND, close to this run's 60.2 / 64.7 / 58.6, while its
  §4 seed-0 column reads 49.0 / 50.5 / 52.4. Paired differences on shared
  folds, fitted parameters, and full-sample statistics are the quantities
  compared below.
- **Sample.** SPARC conventions follow the repo's `hft9/core.py`:
  153 galaxies, 3,168 points; inner-boost sample 91 points in 15 galaxies
  — both exactly the hand-off's counts.

---

## Test 1 — Switch shape (SPARC + MaNGA). PARTIAL

Method as reconstructed: fit App F (switched bridge) and App I L3 with
four switch shapes (smooth2, free-n, exp, exp2) plus MOND; 5-fold CV by
galaxy; free-n exponent profile and galaxy-bootstrap; inner-boost sample
(gN > gc, vb/vobs > 0.9). MaNGA: settled-gas sample from DRPall joined to
the repo's kinematics table, held-out MSE in log v, TF baseline.

Data: repo `data/sparc/`; repo `data/manga/kinematics.csv`. The DRPall
file itself is **not in the repo**; the file in the hand-off's own source
folder (`hft/data/manga/drpall-v3_1_1.fits`, MD5
464f79fc009f4ea6754a2b3766dffad2) matches the hand-off's printed MD5 and
was used — that substitution is why this test is PARTIAL, not a silent
swap.

SPARC numbers (mine vs hand-off): full-fit App F S = 8.35e-11 (theirs
8.35e-11), gc = 2.30e-10 (2.30e-10); MOND a0 = 1.21e-10 (1.21e-10); L3
Mx = 2.07e12 (2.06e12), β = 0.512, gc = 2.23e-10, A_eff = 0.93e-10
(theirs 0.94e-10 in Test 1; Phase 9's 1.05e-10 discrepancy is noted in
the hand-off itself). Free n: 1.72 App F (1.72), 1.64 L3 (1.64).
Per-shape Mx: 2.07/1.99/1.85/2.17 e12 (theirs 2.06/1.99/1.84/2.16).
n-profile App F: 48.9…52.8 (theirs 48.8…53.3). Bootstrap n: App F median
2.04, 16–84% 1.52–2.93 (exact match); L3 median 1.71 [1.34, 2.02] (theirs
1.82 [1.38, 2.94]). Inner boost: App F +1.44 ± 5.54 (theirs +1.4 ± 5.5),
MOND −1.10 ± 5.75 (−0.9 ± 5.7). All paired shape differences include
zero. L1 held-out 449.9 (theirs 471). Held-out levels differ by fold draw
(mine 60.2/58.6/64.7 vs their seed-0 49.0/52.4/50.5); 5-seed means agree
within ~2.5.

MaNGA numbers: sample exact (5,621 measured, σ median 79.81, 848
settled). Held-out MSEs within ~4% of the hand-off's for every model;
SPARC-constants penalty reproduces (~5–6%: App F 0.003253 vs free
0.00310; L3 0.003275 vs 0.003075); n-profile flat with minimum at low n;
clipped full-fit SSEs 2.22–2.31 (theirs 2.19–2.23). The exact paired
differences do **not** reproduce (my freen − smooth2 = −1.4e-4 with CI
excluding zero, vs their −1e-6): the MaNGA fit is degenerate in S/gc —
the hand-off itself warns of this and its own exp2 ran to a corner; my
freen full fit also runs to a corner (gc at its bound, n = 0.37). The
verdict (shapes indistinguishable at the few-percent level, no steep
switch) agrees.

**Verdict check: "no steep switch" — holds on both halves.**

## Test 2 — Pitch clusters / harmonics. REPRODUCED

Method as reconstructed: invert reliable points (excess E = vobs² − vb²
exceeding twice its propagated error, Menc > 0 — this gives n = 2,640,
the Appendix I count exactly) at Γ = 159,087 (the Appendix I value; 14
points with E > Γ/2 cannot be inverted and drop out, inverted n = 2,626);
remove the log-log Menc trend; dip tests overall, per mass quintile, and
on per-galaxy medians; KDE modes; 1-D GMM/BIC with a Student-t unimodal
null; injection of a 1:2:3 ladder of width 0.08 dex.

Numbers (mine vs hand-off): pitch percentiles 0.28/1.43/3.48/8.24/20.52°
(theirs 0.28/1.43/3.52/8.30/21.13°); trend slope 0.486 (0.491), scatter
0.234 dex (0.236); dip p overall 0.994 (0.996), per-galaxy medians 0.989,
all mass bins p > 0.33; GMM prefers 2 components by BIC, and the
Student-t null reproduces that preference in 100% of simulations
(theirs: 100% — the GMM "clusters" are the heavy tail, as the hand-off
says); injection detected 40/40 (theirs 40/40).

**Verdict check: "no discrete pitch clusters" — holds, near-exactly.**

## Test 3 — Free variables. PARTIAL

Method as reconstructed: (A) geometric pitch ladder (spacing and Γ free)
on the L3 law; (B) η = A·Menc^β·v^γ with v self-consistent (switch W
kept — without it the model could not tie the baseline, as the
hand-off's own numbers imply); (C) per-galaxy Γ with global Mx, β, gc;
random-half and radius splits; Γ laws by split-by-galaxy CV.

Part A: held-out 63.5 vs smooth 64.7, paired −1.3 [−10.0, +6.8] —
no ladder gain, as in the hand-off (+0.65 ± 2.89). But fold spacings
differ: mine settle at 0.27–0.33 dex, theirs at the 0.1 grid floor in
4/5 folds; my fundamental pitch is stable (3.3–4.6°), theirs jumped
2.7–20.6°. Spacing profiles agree at coarse spacings (in-sample chi2/pt
at 0.5 dex: 64.3 vs 65.0; at 0.8: 92.2 vs 87.7) but mine is still flat
at 0.2 dex (47.8) where theirs has risen (50.8).

Part B: fold β 0.25–0.54 (median ≈ 0.38; theirs median 0.436), fold γ
0.0–0.99, sign-stable here but unstable in theirs (−0.13…+0.48);
held-out 60.7, paired −4.0 [−12.5, +1.4] — not significant, but the
point estimate improves on the baseline where theirs tied (50.44 vs
50.48). The exact parameterisation of B is not printed in the hand-off;
this is the most literal reading.

Part C reproduces well: per-galaxy Γ median 151,123, IQR
[107,109, 188,825] (theirs 151,274 [110,478, 198,551]); random-half
split 14.30 vs global-Γ 47.71 (theirs 16.83 vs 49.17); radius split
outer→inner 21.17 (21.12), global-on-inner 40.61 (41.86), inner→outer
390 (279), global-on-outer 54.65 (66.43); UGC02953 inner Γ 546,947 vs
outer 211,849 (theirs 546k vs 211k — exact). Γ law: global 51.43
(52.93), mass alone 54.79 (55.15, R² 0.03 vs 0.040), mass+velocity
26.71 (33.24, R² 0.607 vs 0.547); correlation of log Γ with TF residual
0.758 (theirs 0.738). One row is ambiguous in the hand-off: "velocity
alone, 48.41, R² 0.062" matches neither of my two readings exactly —
TF-residual predictor gives held-out 23.29, R² 0.577; log-Vflat
predictor gives 51.40, R² 0.003. The hand-off's own §6.4 correlation
(0.738) sits oddly with its §6.5 velocity-alone R² of 0.062 under
either reading. 30 galaxies lack a measured Vflat and are excluded
from the law fits (scored at the training median Γ).

**Verdict check (§6.6: no natural harmonics line; per-galaxy Γ real,
not explained by mass alone; best law mass+velocity, partly circular)
— holds.**

## Test 4 — Stepped variables + vortex lipping. PARTIAL

Method as reconstructed: L3 parameter (Γ, β, gc, n) stepped by
within-galaxy radius tertile; sawtooth lip (factor 1 + A·saw((log x −
x0)/P)) on pitch/Γ, in mass/gravity/radius. The hand-off does not print
the sawtooth's functional form; the form above is the literal reading
of "smooth buildup until a lip, then jump" and is a free choice.

Numbers: pooled per-tertile Γ = 152,415 / 155,500 / 164,430 (theirs
150,482 / 155,213 / 164,300 — near-exact, gentle rise reproduced).
Per-galaxy tertile Γ log-medians 5.197/5.172/5.155 (theirs
5.17/5.19/5.18); outer−inner median −0.029 dex (theirs −0.01); dip
p = 0.725 (theirs 0.996 — both unimodal). Stepped held-out vs my smooth
64.7: Γ-step 67.6 (theirs 57.8 vs 50.5 — worse in both), β-step 63.5
(theirs 52.5, worse; mine marginally better, within fold noise),
gc-step 64.6 (theirs 48.4, their one marginal win; mine no win),
n-step 63.9 (theirs 52.0). All-stepped: mine 57.7 — better than my
baseline, where theirs was worse (54.25 vs 50.48); this row does not
reproduce. Within-galaxy stepped Γ (in-sample per galaxy): mine
12.03 → 5.71 (−53%) vs theirs ≈10.1 → ≈9.65 (−5%); the hand-off does
not specify this protocol beyond the table (its seed variation implies
a fold structure mine does not have), so the magnitude is not
comparable, only the direction. Lips: in-sample gain small in mine
(46.81 vs smooth 47.81; theirs 44.59 vs 47.82); held-out mine
64.0/62.4/63.2/65.9 for pitch/Γ/gravity/radius — all ≈ tied with my
baseline, where theirs were all worse than theirs (55.30/58.98/52.65/
52.79 vs 50.48).

**Verdict check: "lipping fits training better, predicts new galaxies
worse; no stepped variable transfers" — holds in substance (no lip or
single step generalises in either run), with the all-stepped row and
the within-galaxy magnitude not reproducing.**

## Test 5 — Shared external pitch + confounds. PARTIAL

Method as reconstructed: free-pitch model — K shared pitch centres,
each point's pitch a Gaussian-kernel blend in log Menc with one global
width (the hand-off does not print the model's exact form; flagged).
Dip/recurrence/within-galaxy slopes from the Test 2 inversion.
Confounds: Spearman of inner Γ and inner/outer ratio against the SPARC
table properties available in the repo.

Numbers: free-pitch held-out by K = 2…8: 450/196/172/71/172/358/616
vs smooth 64.7 (theirs 260/158/123/89/91/87/80 vs 50.5) — every K far
worse than smooth in both runs; magnitudes differ (my parameterisation
is noisier across K). Dip: raw residuals p = 0.994 (theirs 0.584 —
both far from significance), per-galaxy medians 0.989 (0.991).
Recurrence: data 0.152 vs Gaussian null 0.141 (theirs 0.0291 vs
0.0298; the absolute value depends on histogram binning, which the
hand-off does not print — the data ≈ null comparison reproduces).
Within-galaxy slopes: median 0.479 over 95 galaxies, 3% below 0.1
(theirs 0.502 over 78, 4%). Confounds (13 properties × 2 targets):
inner Γ — all |ρ| ≤ 0.17, matching their bound (|ρ| ≤ 0.18 over their
18 tests; their property list did not include the TF residual, which
in mine correlates with inner Γ at 0.515 — expected, it is the Test 3
Γ-law signal, not an environment proxy). Two ratio rows exceed their
printed bound: inclination ρ = −0.224 (p = 0.006) and R_eff ρ = 0.214
(p = 0.009); with 26 tests neither survives a Bonferroni correction,
so the conclusion is unchanged but the rows are recorded here.
Σ0 and Sersic n from their list are not in the repo's SPARC table.
Group/neighbour/sky-position confounds: not testable from repo data —
the hand-off reports the same gap for its own run.

**Verdict check: "no shared external pitches; no environment/history
proxy explains inner Γ or the ratio" — holds.**

## Test 6 — Eight-step sweep + band test. REPRODUCED

Method as reconstructed: per-bin Γ in 8 quantile bins of gN, vobs,
Menc, radius (full-sample profiles), and held-out step models with
per-bin Γ; speed row also run leak-free (bins by baryonic vb); band
test — inner/outer Γ ratio vs band mass at 1–4 kpc.

Numbers: gravity-bin log10 Γ profile mine [5.16, 5.21, 5.19, 5.23,
5.24, 5.19, 5.17, 5.41] vs theirs [5.16, 5.21, 5.18, 5.24, 5.24, 5.19,
5.18, 5.41] — near-identical, no step (largest adjacent step 0.23 dex
at the last bin in both). Mass and radius profiles flat. Held-out:
gravity 64.0, paired −0.7 ns (theirs 50.71, ns); speed binned by vobs
37.9 — "better" only through the leakage the hand-off itself flags,
and the leak-free vb version is worse, 67.0 (theirs 54.95,
significantly worse; mine ns-worse); mass 73.9, significantly worse
(theirs 63.39, significantly worse); radius 67.5 (theirs 51.70, ns).
Band test: Spearman ρ = 0.04/−0.00/0.00/0.04 at 1/2/3/4 kpc, all
p ≥ 0.64 (theirs: band mass never explains the ratio).

**Verdict check: "no 8-step classifier in gravity/speed/mass/radius;
band mass never explains the Γ ratio" — holds.**

## Test 7 — Remove UGC02953 + NGC5055. PARTIAL — one sub-verdict flagged

Method as reconstructed: drop the two galaxies (151 galaxies, 3,025
points — exact), recompute seed-0 folds, rerun smooth baseline, 8-step
rows, lips, C1/C2 Γ splits (split by galaxy median S/N; the hand-off
does not define C1/C2 beyond "data class"), within-galaxy stepped Γ.

Numbers: reduced smooth held-out 42.14 (theirs 39.12). The four 8-step
rows all soften to tied, exactly as §10.6 claims: gravity 41.23
(paired −0.9 ns; theirs 45.93, significantly worse on the full set),
radius 43.79 (+1.7 ns), mass 41.72 (−0.4 ns), baryonic-speed 48.07
(+5.9 ns). Within-galaxy stepped Γ: mine 8.99 → 4.44 in-sample (same
protocol caveat as Test 4; theirs ≈10.1 → ≈9.65).

**Flag — the lip rows do not reproduce.** On the reduced set my lips
improve held-out significantly (pitch 38.76, paired −3.38 [−6.66,
−0.55]; Γ 38.56, paired −3.58), where the hand-off reports the lipped
versions softening only to *tied* (§10.3: 44.15 significantly worse
against its printed comparison; §10.6: soften to tied). Under my
sawtooth reconstruction, removing the two galaxies turns the lips from
tied (full set) into a modest significant win — i.e. "removing them
does not rescue lipping" is **not** supported by this reproduction.
The discrepancy may live in my lip parameterisation (the hand-off
does not print the sawtooth form) rather than in the original run;
either way it is unresolved and recorded here, not smoothed over.
The C1/C2 rows also differ: mine transfer with no degradation (42.23 /
41.30 vs smooth 42.14), where §10.3 reports 60.44 / 51.75,
significantly worse (against a comparison baseline that mixes the
full-sample smooth value — §10.3's table is internally ambiguous on
this point).

**Verdict check: "rescues none, softens three verdicts to tied" —
holds for the 8-step rows; does not hold for the lip rows under this
reconstruction (see flag).**

## Test 8 — Turbulence / residual jitter. REPRODUCED

Method as reconstructed: held-out L3 residuals per galaxy (from
Test 1's cached predictions), jitter = RMS of successive residual
differences /√2, jitter_norm = jitter / median errV, lag-1
autocorrelation; tail = 11 worst galaxies by held-out chi2/pt.

Numbers (medians, mine vs hand-off): all galaxies — chi2/pt 10.44
(10.5), RMS 11.99 (11.3), jitter 2.86 (2.9), jitter_norm 0.69 (0.65),
lag-1 0.838 (0.83). Tail — RMS 27.86 (26.9), jitter 3.93 (2.7),
jitter_norm 1.22 (1.15), lag-1 0.927 (0.94); tail chi2/pt level differs
(187.7 vs 91.4) with the fold draw, and tail membership overlaps
(NGC5055 and UGC02953 in both). Jitter variance fraction in the tail:
0.021 median / 0.035 mean (theirs 0.029).

**Verdict check: "turbulence does not explain the ill-fitting tail —
the tail misfit is smooth (lag-1 ≈ 0.94), not jittery" — holds.**

---

## Summary

| Test | Classification | Headline verdict |
|---|---|---|
| 1 Switch shape | PARTIAL | holds (both halves) |
| 2 Pitch clusters | REPRODUCED | holds |
| 3 Free variables | PARTIAL | holds (§6.6) |
| 4 Stepped + lipping | PARTIAL | holds in substance |
| 5 Shared pitch + confounds | PARTIAL | holds |
| 6 Eight-step + band | REPRODUCED | holds |
| 7 Remove outliers | PARTIAL | holds for steps; **lip sub-verdict flagged** |
| 8 Turbulence | REPRODUCED | holds |

**3 REPRODUCED / 5 PARTIAL / 0 BLOCKED.** The PARTIALs are fold-draw
level differences, three method details the hand-off leaves open (Test
3B parameterisation, Test 4/5 model forms, Test 7's C1/C2 definition),
one file absent from the repo (MaNGA DRPall, substituted with the
hand-off's own MD5-identical copy), and the Test 7 lip flag above.
Nothing was tuned to force a match.
