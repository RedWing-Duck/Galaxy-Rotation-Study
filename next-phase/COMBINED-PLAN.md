# Combined plan: theory (A) and data (B) together, then rule W, then the CERN decision, then the full summary

Written 2026-11-21 at John's request. **Planning only. Nothing below has been run.** Each step gets its own pre-registration. Item labels refer to `DIRECTIONS.md`.

**John's sequence:**
1. Pair each theory question with the data that tests it, verifying the data first.
2. Use the results to try to make rule W a full theory, if it is still viable.
3. Decide whether the CERN resonance study is still needed, and do it if so.
4. Stop and write a formal "where we are now".

## Stage 1. Verify the data for every pairing (low effort; nothing is analysed)

| Data | Needed by | Status | Check to do |
|---|---|---|---|
| SPARC rotation curves and mass models | A1, B1, A2 | on disk | — |
| Brouwer et al. 2021 weak-lensing relation | A1/B3 | on disk | — |
| Gaia wide binaries (L3b sample) | A2/B2 | on disk (catalogue gitignored, checksum recorded) | — |
| **A sourced hidden-triple (contamination) fraction for wide binaries** | A2/B2 | **unknown** | find a published fraction (arXiv abstracts); nothing substituted |
| Baumgardt globular-cluster database | A2/B5 | on disk | — |
| **Binary-corrected (multi-epoch) dispersions for Pal 4 and Pal 14** | A2/B5 | **unknown** | search arXiv abstracts for published multi-epoch studies |
| Vikhlinin et al. 2006 clusters; Shull et al. 2012 census; Chae et al. 2020 e_env | A2/B4 | on disk | — |
| **An environment (outside-field) estimate for groups and clusters** | A2/B4 | **unknown** | find a sourced value or method; otherwise B4 uses the SPARC range with the limit stated |
| Planck 2018 binned TT; DESI 2024 BAO (abstract values) | A3, A4, B6 | on disk / sourced | **check whether DESI's BAO distance table is downloadable,** for a real expansion fit |
| **A modified-gravity Boltzmann code** (for example MGCAMB) | A3, A4, B6 | **not installed** | check availability and size; **installing it needs John's approval** |

**Output:** a short data-status note (`STAGE1-DATA-STATUS.md`). Any pairing whose data are missing is reported and re-planned, not run with substitutes.

## Stage 2. Paired theory and data steps

| Pair | Theory (A) | Data (B) | Why paired |
|---|---|---|---|
| **2a. The switch's form** | **A1:** a switch that acts only on the potential part of gravity, leaving tensor waves alone. Gate it against GW speed (B4's test), light bending (S1), the static law and the expansion | **B1:** the g_c/a₀ ratio with a full error budget (is it π?). **B3:** the lensing–rotation a₀ tension (lensing tests the light sector, which A1 changes) | all three are about how the switch acts on matter, on light and on gravitational waves |
| **2b. Cosmology** | **A3:** a matter-like ingredient from HFT's twist. **A4:** John's density idea as a trace coupling f(T, 𝒯) (one candidate for A3) | the expansion history (DESI BAO, if the table is available); clusters (Vikhlinin); **B6**, the microwave background (only with an approved modified-gravity code) | the large-scale failures all need the same missing ingredient |
| **2c. Rule W's inputs** | (feeds stage 3) | **B2:** the size of the wide-binary boost, with hidden triples modelled from a sourced fraction. **B4:** the missing-matter budget with groups and clusters given their own boost. **B5:** Pal 4 and Pal 14 with binary-corrected dispersions (if they exist) | these are the measurements that most directly constrain W |

**Order within stage 2:**
1. **2a first.** Its outcome (is any viable switch form left?) decides how 2b is set up.
2. **2c alongside 2a.** These are data steps independent of 2a.
3. **2b last.** It is the heaviest, and the microwave-background part needs approval.

**Decision points:**
- **If 2a finds no viable switch form** (all fail the GW-speed or light-bending gates), the switch stays the original T-switch, and the large-scale problem must be solved by 2b's ingredient alone.
- **If 2b finds no matter-like ingredient within HFT,** that is reported as the main open problem.

## Stage 3. Rule W as a full theory (A2), if still viable

**Viability check before starting.** W is viable if, after stage 2:
- (a) the wide-binary boost (B2) is not excluded;
- (b) the missing-matter budget (B4) stays within a factor of about 1.5 of what is needed;
- (c) Pal 4 and Pal 14 (B5) do not exclude it after binary correction;
- (d) a switch form compatible with W survives 2a.

**If viable:**
- define "a system" (a bound hierarchy) operationally;
- make the outside-field strength update causally (no faster than light);
- look for an action or relativistic form;
- gate it like every new term (act, new, fixed; light bending; GW speed; Solar System).

**If not viable:** report why, and record W as a phenomenological rule only.

## Stage 4. Is the CERN resonance study still needed?

**Decision rule, fixed now:**
- **Needed** if stage 3 leaves a role for a *global* (non-local) response of the field, which a resonance would probe. That includes:
  - W made into a theory with a non-local "whole-instrument" mechanism;
  - any surviving claim that the field responds to excitations everywhere at once.
- **Not needed** if the surviving theory is fully local and causal. Then a lab-timed resonance has no mechanism to act on cosmic scales.

**If needed:**
- first a data-availability check (public LHC fill schedules; public gravimeter, clock or magnetometer archives near CERN);
- then a pre-registered test.
- **Nothing is downloaded beyond public data, and no one is contacted.**

## Stage 5. Stop and write the formal "Where we are now"

**A consolidated summary of the entire study:**
- what holds;
- what fails;
- what is open;
- the candidate's current form, with a new Lagrangian image (v20) if anything changed.

It is written as a new formal document alongside the existing WHERE-WE-ARE-NOW. **For John only; nothing is sent.**

## Effort (rough)

| Stage | Effort |
|---|---|
| 1 | low (data checks) |
| 2a | moderate (sympy and SPARC fits) |
| 2c | moderate |
| 2b | high (microwave background needs approval) |
| 3 | high (theory) |
| 4 | low (decision) to high (if the study is run) |
| 5 | moderate (writing) |

**Waiting for John's approval to start stage 1.**
