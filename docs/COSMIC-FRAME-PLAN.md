# The cosmic rest frame as the reason teleparallel gravity matters: exploration and test plan

Written 2026-11-17 at John's request: "What if we consider the rest frame not to be relativity break but what causes teleparallel to become relevant. Similar to the way we on earth's surface don't feel centrifugal force, planetary rotation scale wouldn't feel it either because the universe is so large the 3 dimensional curve of space-time flattens out."

**Planning only. Nothing has been run. Waiting for approval.**

## 1. The idea, restated

**Where we were (Phase 2).** The f(T) candidate needed a rest-frame vector u^μ. The expanding universe has its own torsion, about 9–26 times the switch-off threshold. Without a way to remove it, every galaxy would sit in the switched-off regime. We treated u^μ as an **extra ingredient that breaks relativity's equal treatment of all frames.**

**John's reading turns this around:**
- the rest frame is not an add-on; it is the **expanding universe's own frame** (the frame in which the cosmic background is at rest, the CMB frame), which already exists;
- teleparallel effects become relevant **relative to that cosmic background**;
- small, strongly bound systems (Earth, planets) do not feel it, just as we do not feel Earth's rotation much: on their scale, spacetime is effectively flat and their own gravity dominates;
- the extra pull appears only where a system's own pull falls to the scale set by the universe itself.

**What this changes, technically:**
- the threshold (g_c, or T_c) and the extra-pull scale a₀ are **no longer free constants;**
- they are **set by the cosmic background:** by the expansion rate H, through the background torsion (T_μ = (−3H, 0, 0, 0) in the cosmic frame).

## 2. A first check: are the constants of the size the universe sets?

The natural acceleration scale of the universe is c·H₀.

| H₀ (km/s/Mpc) | c·H₀ (m/s²) | a₀/(c·H₀), using 8.35×10⁻¹¹ / 1.0×10⁻¹⁰ | g_c/(c·H₀), using 2.3×10⁻¹⁰ / 4.0×10⁻¹⁰ |
|---|---|---|---|
| 67.4 | 6.55×10⁻¹⁰ | 0.128 / 0.153 | 0.35 / 0.61 |
| 70 | 6.80×10⁻¹⁰ | 0.123 / 0.147 | 0.34 / 0.59 |
| 73 | 7.09×10⁻¹⁰ | 0.118 / 0.141 | 0.32 / 0.56 |

**What the table shows:**
- **a₀ ≈ c·H₀/(2π) to within about 10–25%** (1/2π = 0.159). This is a long-known coincidence in MOND [from memory, to be sourced].
- **g_c is also of the order of c·H₀** (about a third to a half of it).
- **Both of our fitted constants sit at the scale the universe sets.** That is what John's idea predicts. But it is a coincidence until something predicts it **in advance**, and that is what the tests below are for.

## 3. The decisive new prediction: the constants change with cosmic time

If a₀ and g_c are set by the expansion rate, they were **larger in the past**, when the universe expanded faster: a₀(z) = a₀(0)·H(z)/H₀.

**A galaxy of the same visible mass would rotate faster at high redshift** (in the deep regime, v⁴ = G·M·a₀). Using Planck cosmology (Ω_m = 0.315):

| Redshift z | H(z)/H₀ | Speed at fixed visible mass | log v shift |
|---|---|---|---|
| 0.5 | 1.32 | ×1.07 | +0.030 dex |
| 1.0 | 1.79 | ×1.16 | +0.063 dex |
| 2.0 | 3.03 | ×1.32 | +0.120 dex |
| 2.5 | 3.77 | ×1.39 | +0.144 dex |

**Comparing the readings:**
- **constants fixed:** no change with redshift;
- **John's reading:** a 16% speed increase by z = 1 and 32% by z = 2.

This is a clean, falsifiable difference.

**Data that could test it** [from memory, to be found and sourced before use]:
- published high-redshift rotation curves and baryonic Tully–Fisher measurements;
- KMOS3D/SINS surveys (Übler et al. 2017; Genzel et al. 2017, 2020);
- the RC100 sample (Nestor Shachar et al. 2023);
- lensing-based work at intermediate redshift.

**The main difficulty:** baryonic masses at high redshift (especially gas masses) are uncertain by about 0.1–0.2 dex. That is comparable to the predicted shift at z ≈ 1–2. Pre-registration must fix how this is handled.

## 4. Test plan (each step pre-registered)

### C0. Symbolic gate (theory)

1. **Write the switch-off and the extra-pull scale relative to the cosmic background torsion.** For example:
   - T_c = κ·|T_cosmic| (so g_c = 3κ·c·H);
   - a₀ = λ·c·H;
   - the local torsion projected in the cosmic frame (the frame is the background's own, not a new field).
2. **Check that it acts:** that it reproduces the working law today, and that the Solar System is unaffected (local pull ≫ c·H).
3. **Check that it is new:** it is not just a renaming of a₀. The redshift dependence is the new content.
4. **Fix κ and λ from today's fit,** so that the redshift prediction has **no free parameter.**
5. **State plainly what the cosmic frame costs:**
   - **what it is not:** a new field;
   - **what it is:** a dependence on the cosmic background. That is a form of "spontaneous" frame choice, as cosmology itself already has (the CMB frame).
   - **What must be checked:** whether this is consistent with laboratory and Solar System tests of frame independence. The Sun moves at about 370 km/s relative to the CMB [from memory].

### C1. The coincidence, made quantitative

- **λ = a₀/(c·H₀) and κ, with errors,** carrying the H₀ tension (67–73 km/s/Mpc) and our a₀ range as systematics.
- **Comparison with 1/(2π)** and any value the theory suggests.
- **Status:** a reported number, not a test (the constants were fitted at z ≈ 0).

### C2. The redshift test (the decisive one)

1. **Literature search:** published rotation curves or baryonic Tully–Fisher measurements at z ≈ 0.5–2.5, with stellar and gas masses. Sources cited by arXiv number. Anything not found is marked [UNVERIFIED].
2. **Pre-registered comparison** of the measured zero-point evolution against two predictions:
   - fixed constants: zero;
   - John's reading: +0.03 to +0.14 dex in log v, depending on z.
   - Both in the same mass and radius regime, with the baryonic-mass systematic carried explicitly.
3. **Readings:**
   - **"constants evolve"** if the data favour H(z) scaling over fixed constants by more than 3σ;
   - **"constants fixed"** if the reverse;
   - **"cannot tell"** otherwise.

### C3. Motion relative to the cosmic frame (secondary, likely weak)

- **The idea:** if the cosmic frame matters, a galaxy's motion through it might matter too.
- **The data:** our earlier sky test of per-galaxy a₀ found a 0.35 dex dipole at p = 0.083, not significant.
- **The test:** repeat it with the dipole direction compared with the CMB dipole, and with per-galaxy peculiar velocities (Cosmicflows), if available.
- **Expected:** effects of order v/c ≈ 10⁻³, too small to see unless the coupling amplifies them. This step will probably only set a bound.

## 5. How this fits the earlier questions

- **The Lagrangian's rest-frame requirement (Phase 2)** becomes a physical statement: the extra pull is a response to the cosmic background, not an extra field.
- **Wide binaries (Chapter 17):** a binary inside the Milky Way sits in a local pull (2×10⁻¹⁰ m/s²) above the cosmic scale. Whether it "sees" the cosmic background, or the Galaxy's field, is the same small-system question as before. This idea suggests a natural answer: **compare each system's pull with the cosmic scale, not with zero.** C0 will state the prediction.
- **Light bending:** if the effect is part of the geometry (teleparallel gravity), light feels it, consistent with the lensing efficiency of 0.96 ± 0.10 for disks.

## Recommended order

1. **C0** (short; it fixes the no-free-parameter prediction);
2. **C1** (quick);
3. **C2** (the real test: a literature search, then a pre-registered comparison);
4. **C3** last.

**Waiting for John's approval.**
