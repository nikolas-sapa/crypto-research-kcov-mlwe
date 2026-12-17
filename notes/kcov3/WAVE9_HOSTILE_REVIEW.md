# WAVE9_HOSTILE_REVIEW — independent hostile review of the wave-9 results

**Reviewer:** independent hostile-review agent (wave 9), session `wave9_review`.
**Date:** 2026-12-17. **Repo:** `crypto-research-kcov-mlwe`, branch
`research/kcov-iv-invariance-20261216`, HEAD `c7a767c` (read-only; no repo file
edited, nothing committed; this file and `results/wave9_hostile_review.json`
are the only repo artifacts written).

**Mandate:** falsify, do not agree. All five wave-9 claims attacked with
independently rebuilt checkers (no author-checker reuse): every engine in
`~/scratch/wave9_review/` was written from the notes' definitions in this
session. All arithmetic exact (Python ints/fractions; C with `gcc -O2`,
ASan builds, double-run determinism). `p0`/`lin`/all statuses **derived**,
never assumed. Verdict scale: SURVIVES / BROKEN (exact counterexample) /
UNPROVED-BUT-PLAUSIBLE.

**Headline: all five claims SURVIVE.** Every apparent counterexample found
during the review (an anchor mismatch, a mass law-sweep violation, a
critical-line "incompleteness", an L7 collapse of PT-5 with 8193 violations)
was root-caused to a bug in the **reviewer's own harness**, not in the notes
(§6 lists all ten). Two documentation defects in the notes are confirmed and
remain unapplied (§7); both are textual. One scope remark on Lemma I5's
statement and one strengthening of the notes' own L7 evidence are recorded
(§3, §2).

---

## 0. Method

- **Claim 1 (EXCL):** fresh core (`core.py`: clmul/pnorm/psig over `R_L`,
  inc-exponent oracle, definition-level polar by second differences, exact F2
  rank/kernel/rowspace, literal Gauss brute force), self-validated
  (block==seconddiff on 3200 chars L3–L6; kernel criterion ↔ brute force on
  600 chars; h0-flip adds x0). Then: exhaustive strata, sampled large-k
  strata, the criterion-correction witness with **derived** linear part, a
  criterion-vs-bruteforce battery, and dedicated Lemma-E2 Step-2 certificates.
- **Claim 2 (PT):** fresh C probe (`l7probe.c`) from the note's §0
  conventions: raw ν-histogram over all (a,b) ∈ E_L², direct N̂, FWHT transforms,
  K1 construction, survivor graph, canonical-center assembly, cascade digits —
  every CHECK an exact assertion. ASan build run at L4 and L5 (clean); full
  double runs at L5, L6, L7.
- **Claim 3 (PILLAR):** fresh exact model (`w12.py`: own state map, own FWHT
  pushforward measure at widths 1–3, own witness sets) reproducing the W12
  census from definitions; fresh symbolic engine (`claim35.py`: own
  square-free F2 polynomial ring) re-deriving the SM/inner-layer identities.
- **Claim 4 (G4):** fresh J0-convention oracle (`g4core.py`: Lmd matrix,
  B = A_t^{-1} by exact elimination, interlaced a-coordinates), anchored
  against a raw definition-level double sum (`W_direct`), then Lemma I4/I5
  rank batteries, the five-regime law sweep at L7–L9, and the critical-line
  census (exhaustive over χ where feasible).
- **Claim 5 (G1 audit):** methodological audit of the symbolic free-variable
  methodology + independent symbolic re-derivation + check of the SM discharge.

---

## 1. Claim 1 — `EXCL_PROMOTION.md` (EXCL(k) at general k; Lemmas E1, E2)

**Verdict: SURVIVES.**

Attacks and results (all exact, both runs of every battery byte-identical
modulo timestamps):

1. **Exhaustive strata (Part A).** All characters of the group at
   (k, L) ∈ {(1,4), (1,5), (2,4), (2,5), (3,4), (3,5), (4,5)} — 260,096
   characters, including the boundary strata k = 3, L = 4 and k = 4, L = 5
   (i.e. L = k+1) and the maximal-window strata L = k+2: **0 violations** of
   the E1-certificate + cube-form conclusion. The true-onezero counts are
   exactly **2^(3k+1)**: 16, 16, 128, 128, 1024, 1024, 8192.
2. **Sampled large-k strata (Part B).** ~1.49M characters: k ∈
   {1,2,3,4} at L6 (120k each), k ∈ {6,8,10,14,18,20,24,28,30} at L = k+2
   (60k each) and L = k+3 (30k each), boundary k = L−1 at L ∈ {7,8,9,10}
   (50k each): **0 violations**. The onezero counts decay (97, 36, 6, 0, …)
   consistently with the vanishing of the top band; E1 certificates verified
   on ~450k of the sampled characters.
3. **Boundary L = k+2 explicitly attacked** in both Parts (k up to 30, i.e.
   L up to 32): 0 violations. This is the stratum where CARRIER_ALLK's
   hypothesis fails and EXCL must carry the weight.
4. **The G2-criterion correction (the agent's own correction) re-derived and
   re-verified.** Witness L=4, k=1, h=q², α=q, β=0, δ=q, with the linear
   part **derived** from the exponent (lin_i = f(e_i) ⊕ f(0)), never assumed:
   W_inc = 2^14 = 16384 exactly (brute force over all 2^16 points);
   lin|_K is nonconstant (values {0,1} — the flawed `lin|_K == 0` criterion
   would misclassify); (q2+lin)|_K ≡ 0 (f constant on K); q2|_K = lin|_K
   **pointwise** on K; kernel vectors with u_0 = 1 exist (and none with
   x_0 = 1). This is exactly the note's §5 resolution — the correction did
   **not** invalidate the census anchors; Part D re-verifies the corrected
   criterion against literal brute-force Gauss sums on 900 random characters
   (L3–L5): **0 mismatches**, plus the magnitude law
   |W| = 2^(4L − rank(P)/2) whenever alive.
5. **Lemma E2 Step-2 certificates (h-forcing), dedicated test** (k ∈
   1..10, 14, 20; L ∈ {k+2, k+3, 2k+2}; 212 settings with e = (γ(n−1)) ≢ 0):
   (i) e_n = 0 for n ≥ L (so T = top(e) ≤ L−1); (ii) the unit vector
   g = e_{T−1} satisfies **Cg = e_0 exactly** (C[i][j] = γ(i+j), γ from my own
   analytic Q-polar, itself cross-validated against the second-difference
   oracle on 720 characters); (iii) x_0 vanishes on ker(C^T) (hence on K_M,
   so the h0-pair is anti or bothzero). **0 violations.** The shift-by-top
   solution is real at k up to 20, L up to 42.
6. The inverse-Hankel matrix Bm: 720 exact certificates against F2
   elimination with back-substitution (an earlier no-back-substitution
   checker of mine produced a false counterexample — retracted; see §6).

No counterexample found at any k ≤ 30 or any boundary tested.

---

## 2. Claim 2 — `PAIRING_THEOREM_G9.md` (PT-1..PT-8)

**Verdict: SURVIVES** — and my L7 run **strengthens** the note's own
sampled L7 claims to exhaustive ones.

My C probe rebuilds the whole chain from the note's §0 definitions
(`l7probe.c`, gcc -O2, ASan-clean at L4/L5, double-run identical at
L5/L6/L7). Results:

| check | L4 | L5 | L6 | L7 |
|---|---|---|---|---|
| ν-histogram + What_nu vs direct double sums (40 χ) | pass | pass | pass | pass |
| N̂³ vs direct triple-norm convolution (all χD) | pass | pass | pass | pass |
| zero count on K1 = 2^(3L−5) | 128 ✓ | 1024 ✓ | 8192 ✓ | 65536 ✓ |
| level law |W_inc| = 2^(3L+1−j), counts 2^(3L−5+j) | j=0..2 ✓ | j=0..3 ✓ | j=0..4 ✓ | j=0..5 ✓ |
| K1 size = 2^(4L−6) | 1024 | 16384 | 262144 | 4194304 |
| both-alive pairs (PT-3 cancellation, all pairs) | 384 ✓ | 7168 ✓ | 122880 ✓ | 2031616 ✓ |
| survivors |S| = 2^(3L−5), [E] bijective | 128 ✓ | 1024 ✓ | 8192 ✓ | 65536 ✓ |
| supported centers | 16 = 2^4 ✓ | 128 = 2^7 ✓ | 1024 = 2^(3L−8) ✓ | **8192 = 2^(3L−8) ✓ (new)** |
| PT-5 assembly Md = 2^(5L+11)·ν̂ | all 512 ✓ | all 8192 ✓ | all 32768 ✓ | **all 524288 ✓ (new; note: sampled only)** |
| |Md| = 2^(7L+9), D ≡ 0 mod 4, d_{L−1} = 0 on support | ✓ | ✓ | ✓ | ✓ |
| PT-8 Ĥ-invariance (value-exact) | 8/8 ✓ | 64/64 ✓ | 512/512 ✓ | **4096/4096 ✓ (new; note: 48/48 sampled)** |
| PT-6 J closed form (200 sampled y) | ✓ | ✓ | ✓ | ✓ |
| cascade d2 = a1 | ✓ | ✓ | ✓ | ✓ |
| d3 = (h1a1)⊕b1⊕(a1b1) (L ≥ 5) | n/a | ✓ | ✓ | ✓ |
| d4 = σ5⊕h1 (L ≥ 6) | n/a | n/a | ✓ | ✓ |
| **d5 = σ6c⊕h1 (L ≥ 7), old-σ6 load-bearing** | n/a | n/a | n/a | **8192 ok, 0 bad; old σ6 fails 3072/8192 ✓** |

badcount = 0 at every L; both runs identical. The claimed corrections are
confirmed: the L6 support 1024 = 2^(3L−8) (restoring G8's count) and the σ6
correction σ6c = σ6 ⊕ a3·b1 ⊕ a1·b3 is **load-bearing at L7** (the old σ6
miscarries 3072 of the 8192 supported states; σ6c has 0 bad).

PT-3 (h0-pair cancellation on K1) was additionally probed at the definition
level (`dbg.c` direct W_inc spot checks at L4: the 8192/0/−8192/0 pattern) and
via the direct survivor-set sum `Σ_{χ∈S}(−1)^{⟨χ,c⟩}W(χ)`
(`l7direct.c`): pointwise sign(W(χ)) = (−1)^{h0⊕d_{L−2}} and
|W(χ)| = 2^(9L+5) on all sampled survivors at L7, and the direct S-sum
equals 2^(9L+5)·ν̂(c) — the full PT-2/PT-4/PT-5 chain checks out at L7 with
exact i128 arithmetic.

**Reviewer bug that initially masqueraded as an L7 counterexample (§6 item
9):** storing W(χ) = W_init·W_inc² in int64 overflows at L7
(|W| = 2^(9L+5) = 2^68 > 2^63), producing a false "PT-5 fails at all
centers, support 0" collapse. The note's own probe used __int128 with
explicit guards — my first probe did not. After the fix, PT-5 passes
exhaustively at L7.

---

## 3. Claim 3 — `PILLAR_LINE_REVIEW.md` (certifications of G16/G17/G18)

**Verdict: SURVIVES.**

1. **W12 census reproduced from definitions, 0 violations** (`w12.py`; own
   state map, own exact FWHT pushforward measure — totals 2^28 at L2 and
   2^42 at L3 verified; width-1 map cross-checked analytic vs definitional):
   - unaccepted width-1 parents exactly {(0,0,0,1), (1,0,0,1)}; accepted tail
     parents exactly {(0,0,0,0)}; **B_1 = 1/2** (P(H=0) = 1/2, P(D=0|H=0) = 1/2,
     independence joint 1/4);
   - re-acceptance census: exactly **8 distinct child states** (identical to
     the wave-7 list), **12 (state, witness) pairs** (fiber sizes 2,1,2,1,2,1,2,1),
     mass exactly **21/128**, all from the unit parent (1,0,0,1); tail parent
     contributes zero;
   - identity child (1,0,0,1) at width 2: witnesses exactly {(1,0), (1,1)};
     C7.1 counterexample F_2((1,0,0,1); (1,0)) = 0 in R_2 confirmed (with
     R_L addition = XOR — an integer-addition slip in my first check gave
     spurious 2);
   - dead children of (0,0,0,0) exactly {(0,0,0,2), (2,0,1,2)}, each 7/512;
     tail-side flow 7/128 = d(1,1);
   - K=1 strip census: 3 accepted all-even L2 sources; violators exactly
     {(2,0,0,0), (2,0,0,2)}, fiber size 2 vs 4;
   - split identity A_{1,2} = A_{2,2} = 57/128; d(0,2) = 255/2048,
     d(1,2) = 127/4096, d(2,2) = 71/8192 — all from my own A-tables
     (flow-exact by A_{v,2} − A_{v,3}).
2. **G17 §6 textual defect confirmed still present** (documentation-only):
   "12 re-accepted children of unaccepted parents" — 12 is the (state,
   witness)-pair count; the distinct-child-state count is 8. Both readings
   give mass 21/128 and the same confinement. The recommended one-sentence
   fix remains unapplied (§7).
3. **SM edge lemma re-derived** (`claim35.py`): the anti-triangular matrix
   A[i][j] = c_{i+j+1} (top c_{v−1} = 1) — anti-diagonal all 1, zero below,
   **det = 1 over F2** (exact elimination, v = 2..41), plus structure checks
   on random top-(v−1) words (v = 3..29); the collapse
   |double Gauss sum| = 2^(v−1) for full-rank symmetric bilinear forms
   verified by direct small sums (v = 2..9). All pass.
4. **G1-inessential for SM confirmed:** the only G1 output SM consumes is
   |S(chiD, 0)| = 2^(2L−top) — verified for **every** chiD (including 0 and 1)
   at L = 2..8, 0 bad, by my own FWHT against the literal definition
   (`lambda0_bad = {2:0,…,8:0}`).
5. **n̂(c) = S(c mod q^(v−1), 0) identification** verified at v = 2..7 (all c
   below the top), 0 bad.
6. The pillar review's own previously-documented defects (G16 §6.1
   δ-support/sign, G17 §6 "12 children") are confirmed as documentation-only;
   no new defect found in its certifications.

---

## 4. Claim 4 — `G4_SHORT_INTERIOR.md` (Lemmas I4/I5; five-regime law; L7–L9)

**Verdict: SURVIVES.**

All tests with p0 **derived** (top0 of chiH), ground truth = Gray-code Gauss
over the polar built from second differences of the literal exponent oracle,
the oracle itself anchored against a raw definition-level double sum
(`W_direct`: 24 random characters, 0 bad after fixing my own spurious-qyv
bug — §6 item 5), and the J0 λ-closed-form re-derived and verified
exhaustively against the composition semantics (53,107 (a, χ) pairs at
L2–L4, 0 mismatches — conventions: a interlaced, λ interlaced
(n = 2j ↔ u_j, n = 2j+1 ↔ v_j), c interlaced with window 2L−2).

1. **Lemma I4 (rank H_h = p0):** 122,674 settings (p0 ≤ 13 exhaustive over h;
   p0 ∈ {16, 20, 24, 30} sampled), **0 violations** in scope. Scope note:
   at r = 2p0−1 the hypothesis Y ≥ p0−1 fails and rank p0 is impossible
   (the window has only p0−1 columns) — my out-of-scope probes violate there
   exactly as the lemma's own proof requires; the note's statement is
   correct within its hypotheses.
2. **Lemma I5 (rank Bt = max(0, r−t)):** 73,200 in-scope settings, **0
   violations**, after cross-checking my ρ-construction (series inversion of
   c(z) = 1 + d_{t−1}z + … + d_1 z^(t−1)) against the exact-elimination
   inverse B on 600 (t, chiD) pairs: B[i][j] = ρ_{i+j} exactly. Scope
   remark (§7): the formula fails for r > 2t (e.g. t=2, r=5: rank ≠ 3,
   exact counterexample to the *unqualified* formula); the note's interior
   setting has r < 2t always, and its proof uses Y ≤ t−1, but the lemma
   line does not carry the hypothesis explicitly.
3. **Five-regime value law (Law I3 / I6 / S2') at L7–L9:** 2,447 fresh
   random interior points (t ∈ [2, L−1], r ∈ [1, 2t−1], p0 derived,
   χ of exact height r), **0 violations** — magnitudes AND signs (staircase
   sign (−1)^{f0 ⊕ h_{p0−1}}, precritical flip, postcritical −2^(2L−r+t),
   f-deep +2^(2L−r+t), I6 rows, S2' rigidity) — plus 219 spot points at
   L4–L6, 0 violations.
4. **Off/on-line rank law** (rank of the **full E↔O coupling** of the polar,
   the note's rank object): 0 violations at L7–L9 — off-line
   rank K = max(p0, max(0, r−t)) including the r < 2p0 regime (which the
   author's V12b adversarial grid did not cover — my full-coupling
   verification extends it; the *windowed* submatrix does saturate there,
   which is not the note's object), on-line rank K ≤ p0−1.
5. **Critical line:** containment 0 violations (no value outside
   {0} ∪ {±2^(2L−s) : s ≤ p0−1}); **completeness in all 29 censused cells**
   (L5–L7; 24 cells exhaustive over all χ of height r, incl. all L7 cells
   with r ≤ 7; 5 stratified) — every predicted value occurs. The chiH=0 and
   chiH=1 (p0=0) rows are excluded from the p0 ≥ 1 cells and obey I6/S2'
   instead (verified).
6. My initially massive false violations (18k) all root-caused to my own
   harness bugs (§6 items 5–8): sign-polarity inversion, windowed-vs-full
   rank object, chiH=0/1 contamination of the critical cells, and a value
   -encoding collision (±2^(2L) encoded as 0). After fixes: 0 violations,
   double-run identical.

---

## 5. Claim 5 — `G1_AUDIT_PROMOTION.md` (symbolic methodology; SM discharge)

**Verdict: SURVIVES** (with the audit's own H4 caveat correctly labeled).

1. **The methodology is sound.** The audited engine's polynomial ring is the
   square-free (multilinear) F2 ring: monomials = sets of distinct variables,
   multiplication = set union (v·v = v). This ring is exactly the ring of
   Boolean functions F2^n → F2: by the uniqueness of the multilinear
   (Zhegalkin) representative, **agreement as formal polynomials in this ring
   is equivalent to agreement under all 0/1 evaluations**. I checked the
   audited engine (`g1_audit_g1g2/symbolic.py`) for non-multilinear steps:
   none — the only multiplication is the idempotent set-union; no division,
   no Frobenius collapse that would not match pointwise evaluation; the
   truncation bounds are part of each identity (an L-parameterized family,
   each certified at its own L).
2. **Independent replication:** my own symbolic engine (different code,
   same definitions; `claim35.py`) re-derives the Lemma-0/Lemma-1 digit
   identities (chiD·N(b) + λ·b = x^T A y + u·x + v·y with u = d_even ⊕ lx,
   v = d_odd ⊕ ly) as formal-polynomial equalities at L1–8, and the
   A_t anti-triangular det = 1 at t1–12: **all pass**.
3. **The residual gap is honestly labeled.** The general-L promotion rests on
   the restated algebraic chain plus hypothesis **H4** (the derivation's
   uniformity in L). The symbolic certificates cover L ≤ 14 / t ≤ 12;
   nothing outside that range is machine-checked, and the note does not
   claim it is. As a PROVED-FINITE layer the symbolic work is airtight; as
   PROVED-GENERAL it is conditional on H4 — a meta-hypothesis about a
   human-readable proof, which is exactly how the ledger records it.
4. **The G17 SM discharge:** SM needs only |S(chiD, 0)| = 2^(2L−top) —
   independently verified for every chiD at L2–8 (§3 item 4). The discharge
   stands.

---

## 6. Reviewer's own bugs found during the review (integrity ledger)

Every false alarm below was a **checker** defect, fixed and re-run to green;
none corresponds to a defect in the reviewed notes.

1. `polar_from_blockentries` missing the symmetric fill (pre-compaction).
2. y-rows of the block polar missing the h_{i+j+1} digit (pre-compaction).
3. `Bm_inverse` without back-substitution — false counterexample at
   (k=2, L=4), retracted (pre-compaction).
4. Wmu0 double-sign (folding d_{L−2} into Wmu0 when N̂³ already carries it)
   (pre-compaction).
5. `W_direct` composition bug: kept one spurious q·y·v term in the second
   component (the two qyv terms of pmul(σ(a), b) cancel) — caused a false
   1/24 anchor failure; fixed → 24/24.
6. Interlaced-vs-concatenated coordinate conventions in the G4 oracles
   (25k spurious violations pre-fix; the note's interlacing is
   v_{2i} = x_i, v_{2i+1} = y_i, λ interlaced by functional slot).
7. `excl_battery.py` Part C: `NameError` (undefined f0) killed both runs
   after Parts A/B; and its witness expectation tested the x_0 bit with an
   assumed linear part — redone with the **derived** linear part
   (`excl_c2.py`), which verifies the note's claims exactly.
8. `g4_battery.py`: (a) staircase sign polarity inverted
   ((−1)^{h_{p0−1}} misread); (b) rank tested on the windowed Ix×Iy
   submatrix instead of the full E↔O coupling; (c) critical-cell census
   contaminated by chiH ∈ {0, 1} (p0 ≠ cell p0); (d) value encoding collided
   ±2^(2L) with 0; (e) I4/I5 r-ranges included out-of-hypothesis windows.
9. `l7probe.c` lost a closing brace in an edit (source no longer compiled);
   a stale pre-fix binary kept running and its L7 int64 **overflow**
   (|W(χ)| = 2^(9L+5) = 2^68 > 2^63 in Wk1 = W_init·W_inc²) produced a
   false "PT-5 collapses at L7" with 8193 deterministic violations — the
   single most dangerous false alarm of the review. Root-caused via an
   instrumented build + direct survivor-set recomputation; fixed to __int128
   (matching the note's own guard discipline); L7 then passes exhaustively.
10. `claim35.py` edge-lemma determinant by 2^40 subset DP (v = 41) — never
    terminating; replaced by exact F2 elimination (rank n ⟺ det = 1).

---

## 7. Defects found in the reviewed notes (all documentation-level)

1. **`COUNTABLE_ADDITIVITY_G17.md` §6 (W12):** "The full 1→2 census:
   12 re-accepted children of unaccepted parents" — 12 is the number of
   (state, witness) pairs; the number of distinct re-accepted child states
   is 8. Confirmed by my independent census; mass 21/128 and all confinement
   claims correct under both readings. (Already flagged by
   `PILLAR_LINE_REVIEW.md` §3.3; the one-sentence fix is still unapplied.)
   Minor companion: the note's stated reason for the tail parent's zero
   re-acceptance covers only the H' = 0 children; the H' = 2 children fail
   by the parity reason (census-confirmed either way).
2. **`DD_BIAS_LAW_G9.md` G9.1(b):** the d3 cascade law is described as
   "L-stable across L4/L5/L6", but at L4 the digit d3 does not exist (D is
   supported below 2^(L−1) = 8 at L4): the statement is vacuous-to-false at
   L4 (my L4 probe: 8 of 16 supported states lack digit 3 entirely). Needs
   scoping to L ≥ 5, which my probe's guards use. No mathematical content of
   G9.1 is affected.
3. **Scope remarks (no action strictly required):**
   `G4_SHORT_INTERIOR.md` Lemmas I4/I5 carry their window hypotheses
   (p0−1 ≤ X, Y resp. Y ≤ t−1) inside the proofs but not on the lemma
   lines; outside them the rank formulas fail (exact counterexamples above).
   Within the note's interior setting (r < 2t, p0 ≤ min(r−1, L−1)) the
   hypotheses are either automatic (I5) or subsumed by the full-coupling
   rank law (I4's sheet at r < 2p0 — where the *full* coupling still has
   rank max(p0, r−t), verified here at L7–L9, extending the author's V12b
   grid which only covered r ≥ 2p0).

## 8. Strengthenings of the notes' own evidence produced by this review

- PT-5 assembly at L7: **all 524,288 even canonical centers** (note: sampled).
- PT-8 Ĥ-invariance at L7: **all 4096 pair classes, value-exact** (note: 48 sampled).
- Support digit law 2^(3L−8) at **L7**: 8192 (note: L4–L6 only).
- σ6c load-bearing at L7: old σ6 fails exactly 3072/8192 supported states;
  σ6c 0 bad (note: claimed, here re-verified at full exhaustiveness).
- Full-coupling rank law at r < 2p0 (regime absent from the author's grid).
- N̂/SM magnitude law for **every** chiD at L7–L8 (the audit's numeric layer
  already claimed exhaustive L1–L8; independently reconfirmed).

## 9. Verdict summary

| # | Note | Claim | Verdict |
|---|---|---|---|
| 1 | EXCL_PROMOTION.md | EXCL(k) general k via E1+E2; criterion correction | **SURVIVES** |
| 2 | PAIRING_THEOREM_G9.md | PT-1..PT-8 (PT-3 cancellation, PT-5 assembly) | **SURVIVES** |
| 3 | PILLAR_LINE_REVIEW.md | G16/G17/G18 certifications (SM edge lemma, W12 census) | **SURVIVES** |
| 4 | G4_SHORT_INTERIOR.md | I4/I5 sheet ranks; five-regime law; critical line | **SURVIVES** |
| 5 | G1_AUDIT_PROMOTION.md | symbolic methodology; Theorems A/B promotion; SM discharge | **SURVIVES** (H4 = labeled residual hypothesis) |

`all_exact_checks_pass` (for this review's own checks): **true** — see
`results/wave9_hostile_review.json` for the per-check scopes, counts, seeds,
and determinism status. The append-only violation ledger in that JSON records
every violation ever emitted by my harnesses, each annotated with its
root cause (all reviewer-side).

*Everything in this file was produced by exact integer/fraction arithmetic
(Python) or exact C (gcc -O2, ASan-validated, double-run deterministic);
no floating point; no author-checker code reuse; no repo file other than the
two deliverables was created or modified; nothing was committed.*
