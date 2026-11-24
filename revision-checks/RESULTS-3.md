# Revision check G3: results

Rules: `PREREGISTRATION-3.md` (commit 9fcb94e). This is a post-review check.

`g3_free_sense.py` → `g3_results.json`. Inputs: 95 systems and 323 points, the same systems as the pooled bounded refit (built as in G2).

- **Error inflation:** s = χ²_min/(N − 1) = 6.1.
- **Inflated likelihood:** ε̂ = −0.385.
  - The 95 % set is not contiguous: one piece near −0.4, a mirror piece at positive ε, and the upper end at the grid edge.
  - Its range runs from −0.445 to +0.95, and **zero is excluded**.
- **Without inflation:** ε̂ = −0.425, range −0.445 to −0.405.
- **Galaxy bootstrap:** the 95th percentile of |ε̂| is 0.50.

**Reading under the rule: "free-sense handedness indicated"**, which the pre-registration says is an indication only.

**Why it is not evidence of a handed force:**
- With the sign free in each galaxy, only the size of each gap matters. Any real scatter of the gaps beyond their errors therefore pulls |ε| away from zero.
- Candidate sources of such scatter:
  - drift-correction errors;
  - the light-split trend;
  - decomposition systematics.
- This check cannot separate those from a randomly oriented handed force.
- A comparison with "ε = 0 plus intrinsic scatter" was not pre-registered and has not been run.
