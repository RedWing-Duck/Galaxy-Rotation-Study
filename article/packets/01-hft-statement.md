packet: 01-hft-statement
sources: PREREGISTRATION.md; HFT-STUDY-COMPLETE-OVERVIEW.md Part 3 and §14.2; clinton-field/CLAIMS-TRANSLATION.md; hft9/core.py
commit: see the commit that adds this file
chapters: Background, "The theory in brief", Ch. 1, 3–4, 13, 20
ledger keys introduced: 0 (this packet has no measured numbers; the one fixed constant is listed in §3)

# Packet 01: HFT as stated, and as operationalized by the study

## 1. Sources, and what may be quoted

| Source | Status in the repository | How to cite and use it |
|---|---|---|
| **C. Desveaux, "Desveaux's Theory of Helix Fields"**, Unpublished.ca, 14 Jan 2026 (public essay; you found it) | **Not in the repository.** The study did not use it directly | **The citable source for HFT** (John's decision). Direct quotes are allowed **only** from this essay, and only after you have checked the wording against the page |
| **C. Desveaux, "Desveaux's Theory of Helix Fields" (October 2026 version)** | **Not in the repository.** Named as a source document in `PREREGISTRATION.md` (line 6). Its content reached the study through the operationalized models below | "C. Desveaux, private communication (2026)". **No quotes.** Describe it only through §2–3 |
| **J. Holder, "Research Framework H-01 (Revised)"**, 4 Nov 2026 | **Not in the repository.** Named in `PREREGISTRATION.md`; it defines Proposition H-01 and Procedures 3 and 4 | John's own unpublished framework. Cite as "J. Holder, unpublished research framework (2026)" or describe it in the methods. John is the author, so he decides |
| **Clinton's later statements** (the "field underneath", resonance, the guitar analogy) | Paraphrased in `clinton-field/CLAIMS-TRANSLATION.md` (claims C1–C8). The verbatim text there comes from a private message | **Paraphrase only**, cited as private communication (2026). **Do not quote the private message** |
| **Clinton's Lagrangian** (the term list) | Reproduced in `HFT-STUDY-COMPLETE-OVERVIEW.md` §3.5 and in `docs/hft_lagrangian*.png` (the study's annotated versions) | Private communication. Give the term list, not the image (the images are the study's annotations) |

**Required framing:**
- **The equations in §2 are the study's operationalization (the testers' translation) of HFT, not text Clinton wrote.**
- **Mark §2.3 of the article `[Pending review by C. Desveaux]`** until John confirms Clinton's agreement.

## 2. The operationalized HFT laws (as implemented)

**Units in the code:** kpc, km s⁻¹, M_⊙; G = 4.30091×10⁻⁶ kpc (km/s)² M_⊙⁻¹.

### 2.1 The helix (geometry)

$$\kappa = \frac{r}{r^2+a^2},\qquad \tau = \frac{a}{r^2+a^2}$$

| Symbol | Meaning | Unit |
|---|---|---|
| r | radius of the helix | kpc |
| a | pitch parameter | kpc |
| κ | curvature | kpc⁻¹ |
| τ | torsion (changes sign with handedness) | kpc⁻¹ |

### 2.2 Constant pitch, "H-01" (model M1)

$$g_H = \Gamma\,\tau,\qquad v^2 = v_b^2 + \frac{\Gamma\, a\, r}{r^2+a^2},\qquad E(r)\equiv v^2-v_b^2=\frac{\Gamma\,a\,r}{r^2+a^2}$$

**Proposition H-01 (from John's framework):**
1. E has a single maximum at r = a, of height Γ/2.
2. Every threshold below the peak is exceeded on exactly one interval (r₋, r₊).
3. r₋ r₊ = a².
4. E ≈ Γa/r at large r.

Also, E(r) = E(a²/r).

| Symbol | Meaning | Unit |
|---|---|---|
| Γ | coupling strength | (km/s)² |
| v_b | speed from visible matter alone | km s⁻¹ |

- **Free per galaxy:** a and Γ.
- **Bounds:** a ∈ [0.01, 1000] kpc; Γ ∈ [0, 10⁶] (km/s)².
- **Code:** `hft9/core.py::v_constpitch` (rotation law); `hft9/core.py::E_constpitch` (the excess E).

### 2.3 Worldline, "H-01W" (models M2 and M3)

**The orbit as a helix in space and time:**

$$X(t)=(ct,\ r\cos\omega t,\ r\sin\omega t),\quad \omega=v/r,\quad a=c/\omega,\quad v_0=\Gamma/c$$

**The rotation law that follows:**

$$v^2 = v_b^2 + h\,v_0\,v\ \Rightarrow\ v = \tfrac{h v_0}{2} + \sqrt{\tfrac{v_0^2}{4}+v_b^2}$$

- **Handedness:** h = +1 for material rotating with the field and −1 against it.
- **The gap between two opposite disks at the same radius** is v_co − v_counter = v₀.

**The corresponding Lagrangian:**

$$L=\tfrac{m}{2}(\dot r^2+r^2\dot\phi^2)-m\Phi_b-h\,m\,v_0\,r\,\dot\phi$$

| Model | v₀ |
|---|---|
| **M2** | one universal v₀ for all galaxies |
| **M3** | the mass scaling v₀ = (G M_b a₀)^{1/4}, where M_b = Υ_d L_disk + Υ_b L_bul + 1.33 M_HI |

- **Implementation detail:** if v₀²/4 + v_b² < 0 (possible where the gas term is negative), the root is set to 0.
- **Code:** `hft9/core.py::v_h01w`.

**Relativistic check** (study's own; β = v/c):
- curvature κ = γ²v²/(rc²);
- torsion τ = γ²ω/c.

The factor differs from the Euclidean form by γ²(1 + β²) ≈ 1 + 2β², which is 1.1×10⁻⁶ at 220 km/s. **Nothing in the tests depends on it.**

### 2.4 Clinton's Lagrangian terms (private communication) and what the study found each could do

| Term | What it could supply | What was missing |
|---|---|---|
| −¼ Z(φ) F_μν F^μν | the speed-dependent H-01W force (A_φ = h v₀) | a coupling to matter proportional to mass |
| (λ/M_Pl) φ R R̃ | handed gravity | a value for λ; with 1/M_Pl it is negligible unless λ is enormous |
| ½ T_μT^μ and (Θ₈/32π²) ε T T | torsion dynamics and a topological charge | these couple to intrinsic spin, which stars and gas do not carry in bulk |
| λ W(x) φ T_μT^μ | the switch-off the data require | a definition of W(x) in measurable terms |
| V₈(φ) | particle-sector structure | no role in rotation curves |

**Clinton's further points:**
- **Teleparallel gravity:** its standard form, TEGR, is equivalent to GR, so a modified f(T) is needed.
- **A nonsymmetric basic tensor:** early versions were unstable (Damour, Deser & McCarthy 1993; to be verified in Phase D).
- **Eightfold ("Bott") structure:** the stated periodicity was corrected to KO(X) ≅ KO(S⁸ ∧ X).

## 3. Fixed constants used in this packet

| Constant | Value | Source |
|---|---|---|
| a₀ in the original M3 "standard value" | 1.2×10⁻¹⁰ m s⁻² | `PREREGISTRATION.md` T2 rule (inner-boost threshold, 10 × 1.2×10⁻¹⁰). **In the fits, M3's a₀ is a free universal parameter; packet 04 gives the fitted value.** Allowed as a literal constant, not a ledger key |

## 4. HFT's distinctive claims, with the wording used in the study

**These are the "HFT signatures" in packet 06. Each was turned into a test by the study.**

| ID | Claim (study's wording) | Where it came from |
|---|---|---|
| **D1** | **Always-on inner boost:** in baryon-dominated regions v ≈ v_b + v₀/2 | H-01W (§2.3) |
| **D2** | **Constant-pitch peak:** one closed window in E(r) with r₋r₊ = a², and a falling outer slope | H-01 (§2.2) |
| **D3** | **Handedness:** material rotating against the field is slower. The opposite-disk gap equals v₀; a cosmic version means one preferred spin direction | H-01W h-term; Clinton's handed term |
| **D4** | **Field memory:** the field keeps the imprint of past mergers and neighbours | Clinton (private communication), as operationalized in `explore/MEMORY_PREREGISTRATION.md` |
| **D5** | **Corkscrew wake:** the LMC's wake in the Milky Way's halo twists | Clinton (private communication), as operationalized in Phase 10 |
| **D6** | **Eight discrete classes** (Bott / eightfold) in galaxy properties | Clinton's V₈ and eightfold structure |
| **D7** | **The gas–star angle changes the pull** (sin or cos shape) | John's motor model and Clinton's plane coupling (Ch. 11) |
| **D8** | **Pitch as a field property; 8D planes couple** | John's 8D extension (Ch. 11, 13) |
| **D9** | **Planck-scale reference or time step** *(exploratory)* | Ch. 19 |
| **D10** | **"Field underneath" claims C1–C8:** twist as gravity; source not mass; build-up; resonance; no propagation; a second channel; emergent spacetime; "retune the whole instrument" | Clinton (private communication), `CLAIMS-TRANSLATION.md` |

**Statuses for D10, as given in the study:**

| Claim | Status |
|---|---|
| C1 | consistent |
| C2 | open, narrow |
| C3 | constrained |
| C4 | open |
| C5 | constrained |
| C6 | open, as a two-field idea |
| C7 | not testable as stated |
| C8 | tested as "rule W" (packets 07 and 08) |

## Pre-registered results
none (this packet only states the theory)

## Exploratory results
none

## Disclosures, deviations and errata
- **The October 2026 HFT document and John's H-01 framework are not in the repository.** The article must rely on the operationalized forms above. **Phase F action for John:** decide whether to archive those two documents with the Zenodo snapshot.
- **`HFT-STUDY-COMPLETE-OVERVIEW.md` §3.5 also says Clinton's Lagrangian "arrived after the main rules were fixed".** So the Phase 9 pre-registration tested only H-01 and H-01W, not the Lagrangian.
