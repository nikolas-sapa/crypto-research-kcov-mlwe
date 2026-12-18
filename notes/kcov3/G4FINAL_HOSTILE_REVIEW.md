# G4FINAL_HOSTILE_REVIEW — the final hostile review of `G4_CRITICAL_FINAL.md`

**Verdict: CLAIM-SHRUNK.** The G4 critical-line closure **survives** — every one of
its four sub-items is confirmed proved-general, and no counterexample exists —
but the section-10 unconditionality statement ("the G18 blocker list is empty —
`invlim(2) = 9088/19685` is unconditional within the campaign model") is
**overstated by two strictly-graded residues** and must be replaced by the
narrow statement of §6 below.

Role: adversary (falsification, not agreement). Target: `G4_CRITICAL_FINAL.md`
+ `results/g4_critical_final.json`, committed at `f31e2df`. All arithmetic in
this review is exact (Python ints, numpy `int64` bitwise, `fractions.Fraction`;
no floats, no C; the Lemma-I1 truncation keeps every total far below any
fixed-width limit). **All code is written from scratch from the primitive
definitions** (`JOINT_LAYER_G4.md` §0, `INNER_PROMOTION_G1G2.md` Lemmas 0–7,
Lemma J0) — the author's engines (`engine.py`, `lib.py`, `g4core.py`) and
battery were **not** used. Scratch: `~/scratch/g4final_review/`
(`core.py`, `smoke.py`, `battery.py`, `run1.json`, `run2.json`,
`extra_sweep.json`). Machine-readable mirror:
`results/g4final_hostile_review.json`.

---

## 0. My own machinery, and its validation

I rebuilt the entire interior pipeline from the primitive definitions:

- `S_L = R_L[w]/(w^2+qw+q)` with direct carryless multiplication;
  `N(a) = x^2 + qxy + qy^2` via Frobenius spread; `sigma(a) = (x+qy, y)`;
  `lambda(a)_n = <chi, sigma(a).e_n>` computed **directly from the functional**
  (product in `S_L`, interleave, digit pairing with the chi window), not from
  Lemma J0 — and Lemma J0's closed form then **validated against the primitive
  at 120 random `(a, c, L)` triples** (0 mismatches).
- `B = A_t^{-1}` computed both ways (my own F2 elimination of `A_t`; Lemma 7's
  `r`-series): `A_t·B = I` certified at **every** battery point.
- Ground truth `SJ = sum_v (-1)^{E(v)}` over `F2^{2L}` by direct enumeration
  (`E = par(chiH·N) ⊕ f(lambda)`), exact at `2L <= 16`.
- An **independent** exact evaluator: Möbius ANF extraction of `E` over the
  cube → bipartite polar `K`, linear part, constant → my own two-sided
  elimination Gauss evaluation (zero criterion, magnitude `2^(2L-s)`, sign).
- The closed-form path (G3/G5/G6 digit formulas, my own implementation of the
  statements) compared per point against both.

Smoke layer: J0-vs-primitive, Lemma-7, profile-vs-ANF, values-vs-GT all OK
before any theorem was tested. The battery then ran **twice** (determinism:
JSONs identical modulo `wall_secs`), **128,160 interior points, 0 failures in
either run**, plus targeted sweeps below.

## 1. Attack 1 — the corner argument at general `(t, r, p0)`: SURVIVES

I re-derived G1 symbolically by hand and tested its hypotheses to destruction.

**The ordering argument is airtight as a lemma.** With rows ascending `i` and
columns descending `j`, the head entry at `(a, b)` is `g_(T+a-b)`; `a > b`
forces index `> T` (vanishing, by the top hypothesis); `a = b` is `g_T = 1`;
`a < b` is the junk band, strictly above the diagonal. Upper-triangular with
unit diagonal: `det = 1` regardless of the junk. I found **no** ordering,
profile-top variant, or boundary case that lets junk contaminate the diagonal,
because the corner's immunity reduces to two facts, and I verified both as
theorems, not assumptions:

1. **The top identification** (`T = p0-1` on `r <= t` and the staircase side;
   `T = w-1` on the f side; `T = tau <= p0-2` on the line) — re-derived here
   from C1.1 + C2 + G3 (each re-proved at the primitive level: the Frobenius
   self-convolution identity, the bijective reindexing in C1's grouping, the
   C1.1 support bound) and verified **per point** at all 131k+ battery points
   (`top_actual == claimed`).
2. **The linear algebra itself** — G1 standalone: 4,000 random profiles with
   prescribed tops (`T <= 12`): head determinant 1 in every case.

**Boundary cases all pass:** `p0 = 1` (profile vanishes identically on the
line; continuity at `t = 5..8` swept fresh), `p0 = 2` (one-bit formula),
`r = t+p0` with **maximal tau** (`tau = p0-2`, 361 fresh instances), and
`r` even/odd parity splits at every fresh `t` (C2's two-parity computations
exercised at both parities). The failure mode the author calls impossible —
junk-band entries on the corner's diagonal under a different triangular
ordering or a different profile top — would require the top identification
to fail; it never does.

**The recorded obstruction is real** (this matters: the resolution is a
genuine *third* corner, not a re-derivation). At dirty stair cells the
I4-corner submatrix of the **full** `K` is actually singular — found, e.g.,
at `(L, t, r, p0) = (4, 3, 5, 3)`, `chiD = 8`, `c = 16`, `chiH = 8..11`
(and others) — so the predecessor's corner analysis was right about its own
corners, and the profile-top corner cannot be replaced by either of them.

## 2. Attack 2 — the consumption list: no bad input inside the conclusions; two wording/grade hazards named

Every input of the `(s, sig)` closed form was traced to its source and
re-validated by my own code:

| input | source status | my independent check |
|---|---|---|
| C1 Hankel profile law + span bound | proved-general (committed) | proof re-checked line by line; per point vs my ANF extraction |
| C1.1 band, C2 top laws | proved-general (committed) | re-derived via G3; per point, both parities |
| I1 tail truncation | proved-general (committed) | **per point at every `2L <= 16` battery point**: full GT == truncated GT |
| I2(a,b,d) | proved-general (committed) | per point vs my from-scratch ANF extraction and ground truth |
| INNER Lemma 7 | proved-general (committed) | `A_t·B = I` certified per point (per `chiD`) |
| height truncation | convention (`c_k = 0` for `k >= r`) | consistent everywhere |
| G1–G7, G8(a) | proved-general in the note | hand re-derivations (§1, §3 below) + per-point machine |
| G8(b) | exact-symbolic + machine (flagged) | **not consumed** by the closed form; per-point re-verified here too (0 violations) |
| `f0 = chiD_(t-1)` machine law | machine | correctly **not** consumed (display convenience only) |

**Hunt result: no proved-finite or draft-grade input inside the conclusions
(i)–(iv) themselves.** But two hazards were found adjacent to the conclusion:

- **(a) Wording hazard (this note).** The blocker item this note closes is
  literally worded, in all four places it lives (`G4_CRITICAL_LINE.md` §7
  items 12/14, `UNIFIED_PROOF_DRAFT.md` §5 G18, `HANDOFF.md`,
  `O4_R_LAWS.md` §11), as "…, the sign-displacement proofs, and a
  non-algorithmic `(s, sig)` closed form". The sign-displacement content is
  proved-general here **only in explicit-solve form** (G8(a) + the G1 head
  machinery, computing `dp = le·(M^{-1} lo)`); the rigid one-line display
  (`dp = h_(p0-1) ⊕ [precritical]` / `dp = f0 ⊕ [postcritical]`) rests on
  G8(b), which is **not** proved-general. The note flags this honestly and
  the closed form does not consume G8(b) — but then the item is closed only
  under the reading "sign displacements = available at general parameters in
  explicit-solve form", not "the rigid display is proved". Grep over every
  carrier/pairing/G15/G9 note found **no consumer of the rigid display**
  (no `stair_sig`/`f_sig`/displacement consumption anywhere on the [LAW]
  route), so the reading is safe — but it is a reading, and it must be
  recorded.
- **(b) One block away: Theorem BS (see §4).**

## 3. Attack 3 — counterexample hunt: NONE found

- **Fresh widths `t = 10, 11, 12`** (28 cells at `L = t+1`: critical
  `p0 = 1..4`, stair/precritical, postcritical, f-deep) plus fresh odd-`p0`
  strata `p0 = 5, 6, 7` and the `p0 = L-1` boundary (stair side; note
  `p0 = L-1` cannot occur on the critical line inside the interior —
  `r = t+p0 >= 2t` there — the boundary cells are stair/f side only):
  every theorem of §§1–7 asserted per point, GT exact via the (validated)
  I1 truncation: **0 failures**.
- **Full free-digit cubes** at fresh cells — every theorem verified at
  **all** free-digit assignments: `(5,4,7,3)` (8,192 pts), `(6,5,8,3)`
  (32,768 pts), `(6,5,7,2)` (8,192 pts), `(5,4,5,1)`, `(5,4,6,2)`,
  `(4,3,4,2)`, `(4,3,5,1)`, `(4,3,5,2)`, `(3,2,3,1)`, and all `(L=5,t=4)`
  regime cells. This extends the note's own full-cube symbolic scope
  (`t <= 5`) to `t = 5` cells of all regimes with full ground truth.
- **Value-set completeness, independently**: at **all 10** exhaustively
  censused critical cells of my battery, the value set is exactly
  `{0} ∪ {±2^(2L-s) : 0 <= s <= p0-1}` — confirming the S4 claim (which
  includes the maximal-`tau` points, since `s = p0-1` occurs).
- **Tau-multiplicity law**: the committed `(4,3,7)` law reproduced exactly
  (`{-1: 2048, 0: 2048, 1: 4096}`), and **generalized**: per `(chiD, c)`
  the law is `#{tau = k} = 2^(k+1)`, `#{tau = -1} = 2` (`h_0` free), i.e.
  `tau = max{m : h_(m+1) != d_m}` with `d_m` the `(chiD, c)`-data bits —
  the committed "`tau = 1 iff h_2 != rD_1`" is the `p0 = 3` instance of the
  general on-line identity `g_(p0-2) = h_(p0-1) ⊕ rD_1` (equivalently
  `S_(r-2) = 0` on the line, which I derived by hand and verified at 720
  fresh points across `t = 4..12`, odd `p0` included; 361 maximal-tau hits).
- **The `(2,1,3)` zero locus**: exhaustive 32-point census — zero iff
  `h_0 != chiD_(t-1)`, independent of the window `c`; 16/16 split; values
  `{0, ±2^6}`: exactly G7.
- **degprobe answered independently**: my full-cube ANFs give zero-indicator
  degree 3 (16 monomials) / `dp` degree 3 (12 monomials) at `(3,2,5)` and
  degree 5 (92) / degree 5 (94) at `(4,3,7)` — **the exact monomial counts
  of the note's §8/S5 claim**, from my own ANF path.

## 4. Attack 4 — the G18 end-to-end chain: routes exact; bookkeeping accurate; one graded residue ON the route

- **The three routes reproduce `9088/19685` exactly** (`fractions.Fraction`):
  Route 1 (G17 DS aggregation: `8/31 + 95/992 + 57/512 − Dsum − Tsum`),
  Route 2 **as written in G18 §2.6** (`8/31 + 32/147 − 12/735 +
  1300/(4557·127)`), Route 3 (finite to `v, N = 39` + exact geometric tails).
  `Dsum = 1129/975360` and `Tsum = 4403/1889760` confirmed against partial
  sums + exact tails (`N = 10, 30, 60, 200`; `V = 10, 30, 60`), and the
  closed forms `B_v`, `Sig_d(v)`, `A_{v,∞}` verified to `v = 300..320`
  against direct sums with exact tails. Base facts `d(1,1) = 7/128`,
  `B_2 = 57/128`, `A_{1,∞} = 95/248` re-confirmed. (My first two
  "discrepancies" were my own transcription/truncation errors — Route 2's
  written form contains the `8/31` unit term, and unbounded sums need exact
  tails — both resolved; nothing in G18's algebra moved.)
- **Blocker bookkeeping is accurate**: UNIFIED draft §5 G18 named exactly
  three items (`[R]/O4`; the G4 critical-line residue; the boundary sign at
  `k = L-1`). `O1_COLLAPSE_LEMMA.md` (O1/O2/O3 proved-general) +
  `O4_R_LAWS.md` (Theorem R at general `L`; Theorem BS) closed items 1 and
  3; `G4_CRITICAL_FINAL.md` closes item 2. The off-route classification
  debt (odd-Ĥ [R] scope exclusion, G11 Open-3, G15 deep doubling, carrier
  Open A/B) is recorded as non-blocking and I did not re-audit those
  off-route claims.
- **No route step inside the summation algebra leans on a non-proved-general
  fact** — §2.2–2.6 of G18 is exact rational algebra, re-verified here.
- **The residual lean (the one that shrinks the claim): Theorem BS.**
  Blocker 3 (boundary sign at `k = L-1`) was closed by `O4_R_LAWS.md` §8
  with a **compressed general-k prose derivation** ("reduces, by the same
  double elimination as Theorem V … one digit wider") and machine-exhaustive
  verification **at `L = 4, 5` only** — the note itself states "`L >= 6`
  strata follow the same formula; they are not exhaustively
  machine-checked". That grade is **not** proved-general by the campaign's
  own standard (a law validated only near the regime where it was
  formulated must be re-derived before being quoted outside it — this
  campaign's own §8.3 lesson, e.g. the monomial-law phantom cascade), and
  `O4_R_LAWS.md` **has not had its independent hostile review** (the
  in-flight review named in HANDOFF targets `G4_CRITICAL_FINAL.md`, i.e.
  this note). So at `f31e2df` the blocker list is empty only under the
  reading that blocker 3 is closed at BS's stated grade.

## 5. What was tested and could have falsified, and did not

Profile-top misidentification (per point); junk-band contamination of the
corner diagonal under any ordering (per point + 4,000 standalone prescribed-top
profiles); head determinant `!= 1`; off-line zeros; the rank-composition law;
closed-form vs GT disagreement (value, zero flag, `s`, `sig`); the
displacement laws incl. G8(a)/(b) pieces and the `dp` decomposition; the G7
zero locus; value-set completeness; the tau laws (committed and generalized);
ANF degrees/monomial counts; G18 route mismatches. **0 failures, two
identical runs.**

## 6. Verdict and the exact correct statement

**CLAIM-SHRUNK.** The closure holds; the unconditionality claim needs the
narrower statement:

> `invlim(2) = 9088/19685` is **unconditional within the campaign model,
> GIVEN**: (α) the boundary-stratum sign law **Theorem BS** (`O4_R_LAWS.md`
> §8) is upgraded to a line-by-line general-k written proof (or
> machine-verified beyond `L = 5`) — currently a compressed derivation with
> exhaustive checks at `L = 4, 5` only, and no independent hostile review of
> `O4_R_LAWS.md` has landed; and (β) all off-line sign displacements are
> consumed in the **explicit-solve form** (G8(a) + the G1 head machinery) —
> which is proved-general — and **not** in Law I3's rigid one-line display,
> whose residual piece-identities (G8(b)) remain exact-symbolic + machine
> grade. Every other input on the G18 route is proved-general; the G4
> critical-line residue sub-items (i) rank composition, (ii) head
> invertibility, (iii) G8(a) (+ G8(b) carried, unconsumed), (iv) the
> engine-free `(s, sig)` closed form, and the `p0 = 1` closure G7 are
> **confirmed closed by this review**.

Equivalently: with BS written out (or re-verified beyond `L = 5`) the
section-10 statement holds verbatim and no narrow reading is needed;
without it, "the G18 blocker list is empty" must be read with blocker 3
closed at BS's stated grade. Nothing in this review found any
counterexample, any failing consumption inside the G4 note's own
conclusions, or any defect in the three-route summation.

Scope boundary: this review covers the G4 critical-line closure and its
consumption chain; it does not re-audit the off-route classification debt
named above, each of which carries its own ledger entry in its own note.
No repo file other than the two deliverables was modified.
