# A3 and A2: which cosmic rate, and is the a₀ coincidence surprising? Pre-registration

Written 2026-11-21, before the A2 code below was written or run. John: "Yes, start with A3 and A2." Plan: `A0-AND-SWITCH-PLAN.md`.

## A3. Today's H₀ or the constant H_Λ? (a re-reading of an existing pre-registered test)

**Disclosed:** while preparing this, I found that Chapter 18's step 4 (`phase2-fT/STEP4-REPORT.md`, pre-registered at the time) already fitted the RC100 high-redshift rotation curves with a₀, g_c ∝ E(z)^p, where E(z) = H(z)/H₀ = 1.4–3.8 across the sample. I have read its numbers. **So A3 needs no new computation; it maps the two versions of the coincidence onto that test:**

| Version | Prediction for p |
|---|---|
| a₀ = c·H(t)/2π (today's rate, changing with time) | **p = 1** |
| a₀ = c·H_Λ/2π (the cosmological constant's fixed rate) | **p = 0** |

**Reading rule (fixed now):** a version is "excluded" if step 4 excludes its p at more than 3σ in *both* the primary test and the trend-only test (the one immune to any constant calibration error); "consistent" if within 2σ in both.

## A2. Is a 3% match surprising? (the look-elsewhere count)

**The fixed list of "natural" cosmic accelerations: base × factor.**
- **Bases:**
  - c·H₀;
  - c·H_Λ (H_Λ = H₀√Ω_Λ);
  - c²·√Λ = √3·c·H_Λ;
  - c·H₀·√Ω_m.
- **Factors**, each used as a multiplier:
  - 1, 2, 3, 4, 6, 8;
  - 1/2, 1/3, 1/4, 1/6, 1/8;
  - π, 2π, 4π, 1/π, 1/(2π), 1/(4π);
  - √2, √3, 1/√2, 1/√3.
- **That gives 4 × 21 = 84 candidates.**
- **Values:** H₀ = 67.4 km/s/Mpc, Ω_Λ = 0.685, Ω_m = 0.315 (Planck 2018).

**What is counted:**
- **(a)** how many candidates fall within ±3% of the published a₀ (8.354×10⁻¹¹), and within ±10% (about the study's rotation-curve spread, 8.1–10.0 ×10⁻¹¹);
- **(b) the chance probability:** draw 100,000 random "a₀" values log-uniformly over one decade (3×10⁻¹¹ to 3×10⁻¹⁰, the range of galaxy-scale accelerations considered in the study), and count how often at least one candidate falls within ±3% (and ±10%).

**Reading rule:**
- "**not surprising**" if the chance probability of a ±3% match is above 0.10;
- "**mildly surprising**" for 0.01–0.10;
- "**surprising**" below 0.01.
- **Stated now:** even "surprising" would not show a physical link, only that the closeness is unlikely to be pure luck among these candidates.
- **The candidate list is itself a choice,** and a longer list makes matches more likely.

**Also reported:**
- the result with H₀ = 73 (the local distance-ladder value; H₀ "tension") [UNVERIFIED — source needed if relied on];
- which candidates match.

## Outputs

- **Code:** `next-phase/a2_lookelsewhere.py`.
- **Results:** `a3_a2_results.json`.
- **Report:** `A3-A2-REPORT.md`.
