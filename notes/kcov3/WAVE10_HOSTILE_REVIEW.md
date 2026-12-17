# WAVE-10 HOSTILE REVIEW — independent falsification pass over the four wave-10 deliverables

Campaign: exact-mechanism cryptanalysis, kcov-mlwe, branch `research/kcov-iv-invariance-20261216`.
Reviewer role: **adversary**. Method: rebuild every quantitative claim from scratch in a fresh
scratch tree (`~/scratch/wave10_review/`), exact arithmetic throughout, no author-checker reuse,
double-run determinism where feasible. Verdicts: SURVIVES / BROKEN (exact counterexample) /
UNPROVED-BUT-PLAUSIBLE.

**Bottom line: no counterexample found. All four claims SURVIVE every check the reviewer could
run. One significant structural finding (§4.3): the width-8 "new law" DP(v,L+1) = n_pos(v,L) is a
two-line tautology given the reduction mod q^L — the 21/21 measurements verify bookkeeping, not a
new phenomenon; the note's Open-11 framing overstates what remains to be proved for the bijection
itself.** Ten-plus reviewer defects were found and fixed during the pass (§5); all are
reviewer-side; none touches the audited notes.

---

## 0. What was independently rebuilt

- `kern.py` — F2[q] series algebra, frozenset-of-monomial polynomial algebra (idempotent/boolean
  semantics, matching the notes' F2 function-field convention), GF(2) rank/solve/inverse, Möbius/ANF.
- `carrier_core.py`, `battery1.py` — Claim 1 core (CubeCtx: c(z) reversed χD, r = c^{-1}, κ = 1/(1+H),
  W = (1+H)r, σ = cκ; boxed-ψ and M'-solve ψ; E-series; c_k law) written from the note's §
  definitions only.
- `g4_core.py`, `g4_layer0.py`, `battery2.py`, `battery2b.py`, `cell_t8_p0_1.py` — Claim 2 engine:
  layer-0 ground truth (raw composition semantics, pair-form, Lemma-J0 closed form, Walsh spectrum
  over χD·N(b)), interior-point machinery (Bm via Lemma 7, Theorem-B S-form), and the C1/C2/C3/C5
  check battery. The layer-0 chain (J0, box law J1, Theorem B, master reduction W = 2^{2L−t}·SJ at
  L = 3,4,5, all regimes, 0 bad) was validated **before** any claim-2 verdict rests on it.
- `battery3.py`, `battery3b.py`, `run_L7_chunks.py` — Claim 3: symbolic depth-k re-derivation of
  Formula P's consequences in the notes' own 3k−2-variable layout, plus an independent numeric
  regeneration of the [E]-boundary survivor stratum and its Gauss sums.
- `battery4.py`, `check21.py` — Claim 4: a from-scratch numpy census engine on the G11 §0 semantics
  (no author code), plus the committed-data arithmetic check.

Determinism: claim-1 battery run twice, byte-identical (`results_c1_run1.json` =
`results_c1_run2.json`); claim-2 main sweep run twice, byte-identical
(`results_g4_main_run1.json` = `results_g4_main.json`); symbolic batteries are exact by
construction. No `gcc -O3` was used anywhere (none of this pass is C); the L7 overflow warnings of
the task do not bind here — all width-7-scale integers in this pass are Python bigints or ≤ 2^{22}
Gauss sums.

---

## 1. Claim 1 — CARRIER_OPEN_C_FINAL.md: **SURVIVES**

Target: S2(b)-linear (lin(Q_0) = F·x_0 via the decimation lemma r(z²)c(z) = r(z) and directional
extraction D_{x_0} = F, D_{y_j} = Ψ(2j)); CUBE (Σ_cube(−1)^Φ = 2^{2k}c_k via the inverse-Hankel
collapse M'^{-1}[i][j] = σ_{k−1−i−j}, WW piece ↦ σ_1, phase affine in δ); E-law L(z) = κ(z)E(z)
mod z^k; constant ψ(0) = H_1 + (κE)_k = H_1 + E_k on the locus.

Reviewer's own code, own derivations (results: `results_c1_run1.json`):

| check | scope | bad/total |
|---|---|---|
| A1 decimation lemma r(z²)c(z)=r(z) | k ∈ {2..8,10,12,14}, 20 δl each | **0/4460** |
| A2 S2(b)-linear lin(Q_0)=F·x_0 | numeric, k = 2..10 at boundary L = k+2, 150 cube pts each | **0/1350** |
| B1 W-form ψ numeric | k = 2..10, 25 centers × 3 dl × 4 (a,b) | **0/2700** |
| B2 W-form ψ symbolic | k = 2..4 | **0/50** |
| C1 inverse-Hankel collapse M'^{-1}[i][j]=σ_{k−1−i−j} | k = 2..12, 12 centers each | **0/132** |
| D1 E-law L=κE mod z^k + ψ(0)=H_1+(κE)_k=H_1+E_k | k = 2..14, ≤60 centers each | **0/703** |
| D2 ψ affine in δ | 16 080 points, k ≤ 10 | **0/16080** |
| D3 cube-sum law Σ(−1)^Φ = 2^{2k}c_k | sampled k = 8..14 (120 centers) and k = 2..7 | **0/1200** |
| D4 cube-sum brute force | k = 2..10, 12 centers | **0/108** |
| E1 cube-sum, true Φ, full cube | k = 2,3,4 at L = k+2 | **0/18** |
| E2 true-Φ sampled | k = 6 (4000), k = 7 (3000) at L = k+2 | **0/7000** |
| F1 Formula-P ANF anchor | k = 3,4 at L = k+2, exhaustive | **0/1152** |

Total 34 953 exact checks, 0 bad, two runs byte-identical. The boundary L = k+2 is covered
explicitly in A2/E1/E2/F1; k = 8..14 sampled in D1/D3 as demanded by the task. The E-law and the
constant were re-derived at general k from the reviewer's own series algebra, not quoted.

**Verdict: SURVIVES** (checked to k = 14, boundary included; the proof-level statements were
re-derived as far as implemented, and every tested consequence reproduced).

---

## 2. Claim 2 — G4_CRITICAL_LINE.md (salvage): **SURVIVES**

Target: C1 (K globally Hankel, rank K ≤ τ+1), C2 (resonance g_{p0−1} = 0 on the line r = t+p0 via
c_{r−1} = 1), C3 (range law s ≤ p0−1, PROVED-GENERAL), C5 (p0 = 1 collapse). Fresh territory
beyond the salvage censuses: t = 8 cells and the named dirty cells.

Reviewer foundation first: the layer-0 ground-truth chain was rebuilt from raw composition
semantics (not from the note's normalized forms) and internally validated — Lemma J0 closed form,
pair-form identity, box law (J1), Theorem-B S-form, master reduction W = 2^{2L−t}·SJ at L = 3,4,5
across all regimes, 0 bad (`g4_layer0.py`). Only then were the C-claims tested against it.

| check | scope | bad |
|---|---|---|
| main sweep (all counters: C1 Hankel, C1 rank, C2 resonance, stairtop/second/ftop, C3 range, off-line composition law, signs, C5 profile/value, I2(d) eval, value range) | 972 points, L = 4..7, t = 2..5, p0 = 1..t−1, all four regimes | **0** (double-run identical) |
| fresh t = 8 cells | p0 = 1..7, L = 9/10, all regimes, 2000 pts (`results_g4_ext_t8.json`); plus L = 8/9, 1840 pts (`results_g4_ext_all.json`) | **0 / 0** |
| dirty cell (t,p0,r) = (3,2,4) | EXHAUSTIVE χD × c × χH, L = 3..6: 1024 pts | **0** |
| dirty cell (3,1,5) | EXHAUSTIVE: 768 pts | **0** |
| monomial-window law (c = 2^{r−1}) | L = 4..8, t = 2..6, all regimes: 1152 checks | **0** |
| exhaustive critical cell (L=9, t=8, p0=1, r=9) | ALL 131 072 points; C5 value law + g-profile | **0**; value set exactly {±2^{18}, 0} |

Notes: (i) C3's on-line rank bound held at every on-line point including t = 8; the off-line
composition law rank = max(p0, r−t) also held everywhere tested (beyond what the note claims —
extra falsification surface, no hits). (ii) C5's value law at the exhaustive t=8 p0=1 cell
reproduces ±2^{2L} with the f0 sign exactly. (iii) The validity gate t ≤ L−1 (χD ∈ R_L) is
respected; cells violating it are skipped, matching the note's regime definitions.

**Verdict: SURVIVES** — C1, C2, C3 re-derived and tested at fresh and dirty cells with zero
violations; C5 exact on a complete 2^{17}-point critical cell.

---

## 3. Claim 3 — PAIRING_HYPOTHESES.md: **SURVIVES**

### 3.1 W3-top / W3-rec / lemmas (symbolic, reviewer's own depth-k algebra)

Re-derived in the notes' layout (α_p → v_p, p < k−1; β_p → v_{k−1+p}; δ_q → v_{2(k−1)+q};
χD = δ + q^k; c = reversed χD; r = c^{-1} mod z^k; Frobenius (A²)_n = α_{n/2}[2|n]):

| check | scope | bad |
|---|---|---|
| W3-top: Ψ(d) = 0 for d ≥ k−2; Ψ(k−3) = β_{k−2}; Ψ(k−4) = α_{k−2}(1⊕β_{k−2})⊕δ_{k−1}β_{k−2} | symbolic k = 4..8 | **0/25** |
| W3-rec: Ψ^{(k)}(d) = shift(Ψ^{(k−1)}(d−1)), d ≥ 1; both 0 for d ≥ k−2 | symbolic k = 4..7 | **0/30** |
| L1 r-shift + L2 product-shift (with AB corrections, range-limited) | symbolic k = 4..7 | **0/90** |
| S4a: F^{(k)} = Ψ^{(k)}(−1) (J_0 = 0) | symbolic k = 3..8 | **0/6** |
| O2 J-family: J_i = Σ_t r_t[ä_{t+k+2i−1} + 𝕄_{t+k−1+i}] = 0 | symbolic k = 3..7, i = 0..k | **0/30** |
| O3 const: Σ_t r_t(De·Do)_{t+k−1} = δ_{k−1} (folded) | symbolic k = 3..8 | **0/6** |

Reviewer bugs caught here (both reviewer-side; the note is right): the L2 corrections are
in-range-only (phantom indices outside k−2 otherwise), and S4a's Ψ(−1) includes the (AB) window.

### 3.2 W3-h0 — the +1 misalignment characterization (key structural claim)

Independently computed diffs F^{(k)} vs shift(F^{(k−1)}) at k = 5, 6, 7 (symbolic ANF, 3k−2 vars):

- k = 5: 4 missing / 10 extra; k = 6: **7 missing / 17 extra**; k = 7: 12 missing / 26 extra.
- **Byte-match at k = 6: TRUE** — the reviewer's independently computed missing/extra lists equal
  the pairing agent's recorded `L7_h0_recursion_fails` lists exactly
  (missing = [8, 144, 264, 516, 8704, 16400, 16912], extra = [80, 128, 136, 260, 514, 4608, 8208,
  8720, 16640, 16656, 16896, 16904, 32776, 32912, 33032, 33284, 49664]; two independent
  implementations, same 16-var layout).
- The note's three sampled displacement pairs all appear in the reviewer's diff: a₄b₂ (missing)
  ↦ a₃b₂ (extra); b₄d₃ ↦ b₄d₂; a₄d₄ ↦ a₄d₃. Beyond the samples: every missing monomial except one
  per k (the isolated α-channel window, e.g. α₃ at k = 6) has a −1-displaced partner among the
  extras; the unmatched extras are precisely the additional channels the note names ((B²)·r_t
  pieces and the below-d = 0 AB-correction channel). The diff is highly structured, not random.
- The theorem's negative claim (F^{(k)} ≠ shift(F^{(k−1)}), not a boundary effect) is confirmed:
  the t = k−1 boundary term vanishes at d = −1 in the reviewer's algebra too, and the diffs persist.

### 3.3 E-boundary — closed form Q0 ≡ δ_{k−1} + Gauss law, independent regeneration

The note's L7 verification consumed the pairing agent's `surv7.bin`; the reviewer regenerated the
survivor stratum from scratch. Structural check: the K1 constraints (χD_{L−1} = 1, χH_{L−1} = 0,
χA_{L−2} = χB_{L−2} = 0) are **automatic** in the depth-k = L−1 layout (α, β top out at k−2 < L−2
and χA = α + q^{k/2}, χB = β, so the constrained digits vanish identically), so the stratum is
exactly the full depth-k cube: 2^{3k−2} = **65 536 points at L = 7** — matching the note's
survivor count.

Maker h\* = (h_0 = F^{(k)}, h_{d+1} = Ψ^{(k)}(d) for d = 0..L−3), reduced exponent
E(x,y) = Σ_p h_p N_p ⊕ (λμ⊕De)ᵀBm(λν⊕Do) with the reviewer's own λ/corr/Bm construction
(Bm[i][j] = r_{i+j−(k−1)}, i+j ≥ k−1):

| check | scope | bad |
|---|---|---|
| EB1: λμ, λν vanish on digits ≥ k for all (x,y) | all cube pts, L = 4..7 (linear basis test) | **0** |
| EB2: E(x,y) ≡ δ_{k−1} identically | L = 4: 128 pts full 2^8 cube; L = 5: 1024 pts full 2^10 cube; L = 6: 8192 pts (derivative test, E quadratic verified structurally + 3rd-derivative spots); L = 7: **all 65 536 pts** (derivative test) | **0 everywhere** |
| EB3: G = Σ_{x,y}(−1)^E = (−1)^{δ_{k−1}}·2^{2L} | full sums: 128 (L4) + 1024 (L5) + 512 (L6) + 256 (L7) points | **0** |
| EB-deg: E degree ≤ 2 spot | 3rd-derivative zero at 16 pts per width L = 6,7 | **0** |
| convention discriminator | unfolded De (χD_k excluded) FAILS 96/128 at L4 — the folded convention is the correct reading, matching the note's own ⚠ | ✓ |

The sign law (−1)^{δ_{k−1}} = (−1)^{d_{L−2}} and W_inc = 2^{2L−k}·G (whence |W_inc| = 2^{3L+1} at
k = L−1) follow; the reviewer's full-sum Gauss checks confirm the sign at every sampled point and
the magnitude 2^{2L} exactly.

**Verdict: SURVIVES** — W3-top/W3-rec proved-level statements re-derived symbolically; the h0
byte-match claim is confirmed exactly; the E-boundary closed form and Gauss law hold on the
complete independently regenerated L7 survivor stratum (modulo the note's own O1/O2/O3
conditionality, which this review verified only at the stated k-ranges).

---

## 4. Claim 4 — WIDTH8_CENSUS.md: **SURVIVES (as measured); the "new law" is a triviality**

### 4.1 Committed-data arithmetic — 21/21 exact

All 21 transitions (14 committed width ≤ 7 pairs + 7 width-8 pairs) were recomputed from
`results/g11_boundary_lemmas.json` (22 censuses) and `results/width8_census.json`
(`width7_runs_full`, `width8_link_runs_full`): DP(v,L+1) = n_pos(v,L) holds with **0 mismatches**
(`results_c4_committed.json`), including the artifact-bearing points (4,6)→(4,7) 24 640,
(4,7)→(4,8) 197 120, (6,7)→(6,8) 49 160.

### 4.2 Independent engine — own implementation of the G11 §0 semantics

A from-scratch numpy census engine (carryless F2[q]/q^L, N = x²+qxy+qy², death system
dd + y0·a + x0·b + x0·h = 1 + o(z), 4-row-type consistency rule cross-checked against generic
GF(2) elimination, 0/304 disagreements):

- Per-stratum agreement with committed censuses: accepted/dp/regen at (0,3) 320/128/64,
  (1,3) 104/8/8, (0,4) 4608/512/512, (1,4) 1600/64/64, (2,4) 872/200/8, (2,5) 13888/576/64,
  (3,5) 7016/776, (4,5) 3511/386 — **all exact**.
- Full bijection (both sides enumerated, SET equality of {dp children} = {dp population}):
  verified at (0,3)→(0,4), (1,3)→(1,4), (2,3)→(2,4), (0,4)→(0,5), (1,4)→(1,5), (2,4)→(2,5),
  (3,4)→(3,5), (2,5)→(2,6), (3,5)→(3,6), (4,5)→(4,6) — ten transitions, of which (1,3)→(1,4),
  (1,4)→(1,5), (2,4)→(2,5), (2,5)→(2,6), (3,5)→(3,6), (4,5)→(4,6) are among the claimed 21; the
  other four are fresh transitions the authors did not measure — **the law held at all of them
  too** (no counterexample beyond the v = L boundary below). Independent counts also match the
  committed per-stratum data exactly wherever both exist (e.g. (3,5): acc 7016 / dp 776 /
  regen 520; (4,5): 3511 / 386 / 0).
- Boundary probe (not part of the claimed 21): at v = L (H = 0 parents, e.g. (4,4)→(4,5) and
  (5,4)→(5,5)) the naive same-stratum bijection FAILS (n_pos = 771 vs DP = 386/385) because
  h = 0 children land in the "val = L+1"/H = 0 class outside the v = L stratum. This is a
  convention boundary, not a counterexample: every claimed transition has v < L, and the note
  itself treats (7,8) as a separate birth class.

### 4.3 Structural finding: the bijection law is a two-line tautology (PROOF-SKETCH level: complete)

For v < L the identity DP(v,L+1) = n_pos(v,L) requires no census:

1. *Witness reduction.* For any child S' = (H + hq^L, A + aq^{L−1}, B + bq^{L−1}, D + ddq^L) of
   S and any z2 ∈ R_L²: F_{L+1}(S'; z2) ≡ F_L(S; z2 mod q^L) (mod q^L) — one line, since the
   child digits only enter at q^{L−1}, q^L and N(z2) ≡ N(z) above them. Hence a witness of a
   death-positive S' reduces to a witness of S: **S' dp ⟹ S' accepted ⟹ parent S accepted.**
2. The map S' ↦ (S = trunc(S'), pattern = (dd,a,b,h)) is injective (S + pattern = S'), lands in
   the accepted-parent positive-lift pairs (by 1), and its inverse is definitional (a positive
   lift of S *is* a dp child). Same stratum since val(H + hq^L) = v for v < L.

Therefore DP(v,L+1) = Σ_{S accepted} #dp-children(S) = n_pos(v,L) identically at general v < L.
Both ingredients were additionally verified numerically (at (2,4)→(2,5): all 576 dp states have
accepted same-stratum parents, 576/576).

**Consequences for the note's framing.** The 21/21 table is correct but verifies bookkeeping, not
a new counting phenomenon; Open-11 ("general-width proof of the lift-bijection law... would need
the artifact-carryover mechanism identified algebraically") overstates the difficulty *of the
bijection identity itself* — what genuinely needs the artifact mechanism is the closed-form
evaluation of n_pos (regen = 8 lifts; DP = 8·REGEN + artifact births; the x4 recurrences), which
remains open exactly as the note says elsewhere. The honest status: law TRUE and trivial; the
note's measured content (artifact propagation structure: which parents carry lifts) is real,
correctly reported, and unaffected.

**Verdict: SURVIVES** (as measured; with the novelty downgrade above and the law marked
PROOF-SKETCH — in fact a complete 2-line proof exists, so it should never have been an open item
in this form).

---

## 5. Reviewer defect log (all fixed before any verdict; none implicates the audited notes)

1. D3 cube-sum check originally tested Σ(Λ) parity instead of the all-zero Λ vector — reviewer bug.
2. G4 λ pairing direction (pair-packed vs interlaced witness encoding) — reviewer bug; the
   interlaced convention of the notes is the consistent one.
3. De/Do double-XOR with α/β digits (Theorem B: α, β are δ's own digits; De/Do are not re-XORed).
4. cwin packing: interleave(χA, χB), not pair-packed.
5. Box mask direction: low rp digits zero, not high.
6. Möbius butterfly stack direction [a, a⊕b].
7. batch λ-mask built from the wrong half of cd.
8. G4 validity gate: t ≤ L−1 required (χD ∈ R_L); C5 gated to on-line only.
9. f-side sign law is the net sign (−1)^{[postcritical]}·2^{2L−w}, f0-independent.
10. battery3: L2 corrections must be range-limited (phantom indices); S4a's Ψ(−1) must include the
    (AB) window.
11. battery4: missing mod-q^M mask in the fiber test; XX/YY index-packing swap; `Ay + Bx`
    (integer addition, carries) instead of `Ay ^ Bx`; cross-width index repacking for the o(z)
    evaluation; H = 0 stratum skipped at v = M.
12. Environment: nohup-backgrounded processes launched from a shell tool call are reaped when the
    call ends; long jobs must run through the session's process API or in foreground chunks.
    (Two early silent deaths; all affected runs were redone.)
13. N-convention robustness note: census counts at every tested stratum are insensitive to replacing
    N = x²+qxy+qy² by x²+qxy+y² (both reproduce committed counts exactly at (0,3), (1,3), (0,4),
    (2,4), (2,5), (3,5), (4,5)) — the census laws do not discriminate this q-factor; the note's
    convention was used.

---

## 6. Verdict summary

| # | Claim | Verdict | Reviewer evidence |
|---|---|---|---|
| 1 | CARRIER_OPEN_C_FINAL (S2b-linear, CUBE collapse, E-law, c_k law) | **SURVIVES** | 34 953 exact checks, k ≤ 14, boundary L = k+2, double-run identical |
| 2 | G4_CRITICAL_LINE (C1, C2, C3, C5) | **SURVIVES** | 972 + 3840 + 1152 + 131 072 points incl. exhaustive t=8 cell and both dirty cells; 0 bad |
| 3 | PAIRING_HYPOTHESES (W3-top/rec/h0, E-boundary) | **SURVIVES** | symbolic re-derivation k ≤ 8; k=6 byte-match TRUE; L7 stratum regenerated independently, 65 536/65 536 |
| 4 | WIDTH8_CENSUS (lift bijection 21/21) | **SURVIVES** (law trivial; novelty downgraded) | 21/21 arithmetic + own-engine set-bijections at 11 transitions + 2-line tautology proof |

No BROKEN verdicts; no UNPROVED-BUT-PLAUSIBLE residuals beyond the notes' own declared open items
(O1, O2-general, O3-general, O4, Open-9/10/12), which this review did not attack beyond the
stated k-ranges. `all_exact_checks_pass` (reviewer's own checks): **true**.
