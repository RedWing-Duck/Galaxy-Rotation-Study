# Phase 10 — Track B: Timed-signal framework

**Verdict:** No timed-signal test was run, because none is possible without a value for the flattening factor f and a statement of where it applies. This report contains the calculator, the arrival-time grid, what a real test needs, and the one timing precision I could cite from a source I read.

## The calculator

`timed_signal_framework.py` takes a distance D, a flattening factor f (travel time = f·D/c; f = 1 means no effect, f < 1 means earlier arrival) and a timing precision. It returns the arrival-time shift Δt = (1 − f)·D/c, and whether that precision could resolve it. Grid output: `timed_signal_grid.json`. Only the four specified f values are used; f is not fitted to anything.

| Distance | f = 0.999 | f = 0.99 | f = 0.9 | f = 0.5 |
|---|---|---|---|---|
| 10 kpc | 32.6 yr | 326 yr | 3.26 kyr | 16.3 kyr |
| 15 kpc | 48.9 yr | 489 yr | 4.89 kyr | 24.5 kyr |
| 50 kpc (LMC) | 163 yr | 1.63 kyr | 16.3 kyr | 81.5 kyr |
| 1 Mpc | 3.26 kyr | 32.6 kyr | 326 kyr | 1.63 Myr |
| 46.5 Gly | 46.5 Myr | 465 Myr | 4.65 Gyr | 23.3 Gyr |

## What a real test needs

- **A signal with a known emission time and a known distance:** the same event seen through two channels, or a source whose emission time is known independently.
- **Timing precision better than Δt:** after subtracting any intrinsic delay at the source.
- **A difference between messengers or paths:** an effect that sped up every signal equally along every path would produce no measurable difference between two messengers. It could only show up as a mismatch between distance and travel time, which needs an independent distance.

## Precision existing data can reach (cited only from a source read)

**GW170817 / GRB 170817A** (Abbott et al. 2017, ApJL 848, L13, arXiv:1710.05834; abstract read 2026-11-07):
- the gamma rays arrived **+1.74 ± 0.05 s** after the gravitational wave;
- the difference between the speed of gravity and the speed of light is **between −3×10⁻¹⁵ and +7×10⁻¹⁶ of c**.

For comparison, f = 0.999 means a 10⁻³ fractional difference: 12 orders of magnitude larger than that bound. Any version where f < 1 applies to one messenger and not the other, along that line of sight (about 40 Mpc to NGC 4993), is therefore already excluded. The bound says nothing about an f that applies to both messengers equally, or only within a region that line of sight did not cross.

Timing precision for other potential datasets (pulsars, fast radio bursts, lunar laser ranging, solar-system ephemerides): **not established here**. None was read, and none has been shown to contain a known emission time and a known distance for the same signal.

## Missing inputs

1. **A number for f**, or a law that gives it.
2. **Where it applies:** everywhere, only in an "undertow" region, only inside a wake, or only above or below some threshold.
3. **What sets it:** which field quantity and which threshold.
4. **Which messengers it affects:** gravitational waves, light, neutrinos, or all of them.

BLOCKED — awaiting a number for f and where it applies. No timed-signal test was run.
