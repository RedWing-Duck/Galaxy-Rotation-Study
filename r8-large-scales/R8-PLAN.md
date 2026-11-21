# R8, large scales: plan for approval

Written 2026-11-21 at John's request ("plan for r8"). **Planning only. Nothing below has been run.** Each step gets its own pre-registration before it runs.

## What R8 covers, and what the study has already found

| Item | Finding so far | Source |
|---|---|---|
| **Local Group turnaround radius** | the law predicts 2.05–2.31 Mpc against 0.96 ± 0.03 measured (2.1× too large). Matching it would need about 20× less visible mass (7.9×10⁹ M_⊙ instead of 1.6–2.2×10¹¹) | Chapter 18, `phase2-fT/lg_turnaround.py` |
| **Lensing around isolated galaxies** | the extra pull persists to at least about 2 Mpc. A sharp switch-off at the turnaround radius is excluded (about 10σ); a gradual taper to 2–3 Mpc is only marginally disfavoured | Chapter 18, `turnaround_lensing.py`, `edge_lensing.py` |
| **Galaxy clusters (Bullet Cluster)** | with an instant field, the clusters come out short of mass by about 2.5× | Chapter 3 |
| **Constants fixed in time** | p = 0.07 ± 0.08 (RC100) | Chapter 18, step 4 |
| **Cosmological background** (expansion history, cosmic microwave background, structure growth) | **not addressed.** There is no cosmological version of the candidate yet | — |

**What is new since R8 was set aside:** the whole-field rule W (Chapter 20). In W, a system feels its surroundings' pull only as a strength E.
- **When E is much larger than a system's own pull,** W's boost becomes a constant factor ν(E): the system behaves like Newton with a larger G.
- **The Local Group's own pull at 1 Mpc is about 10⁻¹⁴ m/s²,** far below any plausible outside field. So W changes the Local Group's turnaround, possibly a lot.
- **A pre-plan estimate, disclosed** (one formula, not a test): with E = 0.03·a₀, ν(E) ≈ 5–6. That would give a Newtonian-like effective mass of about 10¹² M_⊙, the order of mass that gives a turnaround near 1 Mpc in standard estimates. **This is the reason for the step order below.**
- **For clusters, the same effect goes the wrong way:** clusters need *more* pull, and a strong environment gives them less.

## The steps

| Step | Question | Method and data | Effort | Pre-stated risk |
|---|---|---|---|---|
| **R8-1. Local Group turnaround under W** | Does the Local Group, tuned by the strength of its surroundings' field, have the right turnaround radius? | Reuse `lg_turnaround.py`'s infall machinery with the boost ν_W(g; E_LG). **E_LG must be sourced, not chosen:** (a) the Newtonian pull of the nearby baryonic mass (Virgo and the galaxies within about 20 Mpc), from catalogues on disk (Cosmicflows-4 distances; masses from the published stellar-mass and gas relations); (b) published estimates of the outside field on the Local Group, each marked with its source or [UNVERIFIED] | low–moderate | E_LG is uncertain by a factor of a few. The result is reported as the E_LG range that gives 0.96 Mpc, compared with the sourced estimates |
| **R8-2. Lensing out to 3 Mpc under W** | Does W's outside-field effect reduce the lensing signal around isolated galaxies at 0.3–3 Mpc by more than the data allow? | Brouwer et al. 2021 KiDS-1000 lensing (on disk, `data/lensing/brouwer2021`), with W and typical environment strengths (from Chae et al. 2020's e_env distribution). Same fitting method as the edge-lensing step | low | The isolation criterion in the data partly removes strong environments, so the effect may be small |
| **R8-3. The cosmic background (theory)** | What does the candidate f(T), with its switch at a₀, do to the expansion of the universe? | For a smooth expanding universe the torsion scalar is fixed by the expansion rate (T ∝ H²). Map the weak-field normalisation of T onto the cosmological one. Compute whether the modification is active today (a₀ is close to c·H₀/2π, so it may be). Compare the modified expansion with published constraints: supernova distances, cosmic chronometers, and the BAO scale (sources to be fetched and cited) | moderate (theory, sympy) | If the modification is active cosmologically, the candidate either needs a cosmological switch (like the turnaround one in Chapter 18) or conflicts with the measured expansion |
| **R8-4. Galaxy clusters** | How much mass does the law (and W) miss in relaxed clusters? | A published sample of X-ray clusters with gas and star masses and hydrostatic total masses. Which published table, and whether it can be downloaded, is to be checked; nothing is substituted if it cannot. Compare the law's predicted total mass with the hydrostatic one, as a function of radius | moderate (new data) | MOND-type laws are known to miss about 2× in clusters [UNVERIFIED — check source before relying on it]; W makes it worse. Expected to fail; it measures by how much |
| **R8-5. The cosmic microwave background and structure growth** | Can the candidate reproduce the acoustic peaks and the growth of structure without dark matter? | Needs a relativistic, cosmological version of the theory (and of W). **Not possible yet.** Listed so it is not forgotten | high (theory first) | — |

## Recommended order

1. **R8-1 first:** quick, data mostly on disk, and the one place where W might fix a known failure.
2. **Then R8-2:** quick, and it checks that W's fix doesn't break the lensing that works.
3. **R8-3 next:** it decides whether the candidate can exist cosmologically at all.
4. **R8-4 when data are confirmed available.**
5. **R8-5 waits for a relativistic theory.**

## Decision points

- **After R8-1:**
  - If W brings the Local Group's turnaround to 0.96 Mpc with a sourced E_LG, that is the first large-scale success for W, and R8-2 checks it does no harm.
  - If it cannot, even at the top of the sourced range, the Local Group problem stands for every version.
- **After R8-3:**
  - If the candidate's modification is active in today's universe and conflicts with the measured expansion, that is a decisive problem for the present f(T) form and is reported as such.

**Waiting for John's approval.** No step will start until approved.
