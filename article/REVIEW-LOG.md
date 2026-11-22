# Phase E review log

**Draft reviewed:** 49-page snapshot at commit dd982ea, frozen in the coordinator's scratch area while the article agent continues to edit.

**Sources of findings:**
1. **C:** coordinator visual inspection (all 49 pages rendered and inspected as contact sheets);
2. **R:** the fresh review agent (`article/REVIEW-FINDINGS.md`, pending);
3. **K:** `article/tools/check_draft.py`.

**Status values:** open, fixed (with commit), answered (with reason).

## C: coordinator visual inspection

| # | Page / element | Finding | Severity | Status |
|---|---|---|---|---|
| C1 | pp. 46–49: Tables 4–9 | **Main-text tables float to the end of the document, after the appendices.** Examples: Table 6 (the Phase 9 benchmark, cited in §5.1 on p. 11) is on p. 47; Table 9 (the theory routes, cited in §8.2 on p. 22) is alone on p. 49. Fix: placement near first reference ([htbp], `placeins` with `\FloatBarrier` at section ends, or a smaller float) | high | open |
| C2 | p. 49, Table 9 | STEP4C-TETRAD's Outcome column reads "derivation", which is a hypothesis type, not an outcome word. The registry outcome is NOT SUPPORTED | high | open |
| C3 | p. 48, Table 8 | The last row reads "a₀ ∝ H(z)". The tested parametrisation is a₀, g_c ∝ E(z)^p with E = H/H₀ (STEP4 pre-registration) | medium | open |
| C4 | pp. 44–45, Table 12 (errata) | Raw markdown maths appears as text: "ε_h −0.18 ± 0.15 → …", "L_top", "½T_μT^μ", "M_* ≥ 10^5 M_⊙", "e = 10⁻³⁰". These need maths typesetting. The "When" column is too narrow (forced hyphenation such as "(dis-closed)") | medium | open |
| C5 | p. 46, Table 4 (data) | The "Content and use" column is too narrow, so lines wrap word by word ("1,817,594 Gaia eDR3 pairs"). Widen it with tabularx, or drop the third column into a second line | medium | open |
| C6 | p. 4, Eq. (4) text | "Γ from 0.00100 to 1.00×10⁶", "c from 1.00 to 100", "ℓ from 0.0100 to 1,000 kpc" | low | fixed by the ledger `\valrange` fix; verify after rebuild |
| C7 | p. 6, §3 | "6.16×10¹⁰ Msun" prints the literal "Msun" | low | fixed by the ledger (`\Msun`); needs `\DeclareSIUnit\Msun` in the preamble |
| C8 | p. 43, Appendix B | One-line findings are still pending | low | open (agent, Phase D) |
| C9 | p. 45, Appendices D and E | Placeholders: the novelty classification (Phase D) and the supporting material | — | open (Phase D) |
| C10 | p. 6, §3 | "Bevacqua et al. (2022) (64) and (147)": parenthesised numbers read like citations. Rephrase as "lists of 64 and 147 galaxies" | low | open |
| C11 | pp. 1–3 | Abstract, plain-language summary, key findings and the what-is-new box render well; no overflow | — | OK |
| C12 | Figs. 1–5 | Legible; axis labels present; Fig. 4 labelled "visualization only"; Fig. 5 is the bounded refit | — | OK |
| C13 | Equations (1)–(11) | Typeset cleanly; numbered; symbols defined (Table 1) | — | OK |

## K: check_draft.py (dd982ea)

- **Passing:** ledger current; 403 keys, 0 missing; 0 `\prerule` quotes not verbatim.
- **Literal numbers:** 5 remain (the mock true spreads and the Pal Υ range). Keys now exist (`method.sweep.true1`/`.true2`, `gc.ups.lo`/`.hi`), so these are open for the agent to apply.

## R: review agent

(pending)
