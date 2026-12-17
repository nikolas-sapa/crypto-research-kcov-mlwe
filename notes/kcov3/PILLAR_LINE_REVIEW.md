# Pillar line review: hostile line review of the three draft-grade pillar documents (G16, G17, G18)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Reviewer: independent hostile line review agent. Machine-readable companion:
`results/pillar_line_review.json` (top-level `all_exact_checks_pass: true`;
single append-only failure list; 84 checks, every one exact integer/fraction
arithmetic). Scratch harness: `~/scratch/pillar_review/` — `model.py`,
`part1.py`, `part2.py`, `part3.py`, `pillar_check.c`. **No author checker was
reused or read for correctness; the model was rebuilt from the definitions in
the notes** (§1 of each pillar note), then anchored against the campaign
artifacts read-only.

Documents under review (the three draft-grade pillars whose general statuses
G18's blocker list names as debt):

1. `COLLAPSED_BIRTH_LEMMA.md` (G16) — seven-lemma chain,
   `B_{v+1} = B_v − d(v,v)` at general `v`.
2. `COUNTABLE_ADDITIVITY_G17.md` (G17) — RC (C1–C7), SM, PA, FL, W12, DS.
3. `G18_SUMMATION.md` (G18) — closed forms `B_v`, `Sig_d(v)`, `A_{v,∞}`,
   `Dsum`, `Tsum`, three-route master identity `9088/19685`.

## 0. Verdict summary

| document | item | verdict | status |
|---|---|---|---|
| G16 | Lemma R (effective reduction, `L ≥ 2`) | **CERTIFIED** | draft → certified |
| G16 | Lemma P1, Lemma P2 | **CERTIFIED** | draft → certified |
| G16 | Theorem T1 (odd-C transport) | **CERTIFIED** | draft → certified |
| G16 | Corollary E (even-H transport) | **CERTIFIED** | draft → certified |
| G16 | Lemma A (pointwise fiber symmetry) | **CERTIFIED** | draft → certified |
| G16 | Theorem G16 (`B_{v+1} = B_v − d(v,v)`, `B_1 = 1/2`, split identity) | **CERTIFIED** | draft → certified |
| G17 | Theorems C1–C7 + C7.1 (RC) | **CERTIFIED** | draft → certified |
| G17 | Theorem SM (stratum-mass law) | **CERTIFIED** | draft → certified; **the G1 dependency is inessential** (§3.2) |
| G17 | Theorem PA (partition, no residue, König, additivity, deep ledger) | **CERTIFIED** | draft → certified |
| G17 | Theorem FL (pure/diagonal flow, `d ≥ 0`, branch halving) | **CERTIFIED** | draft → certified |
| G17 | Theorem W12 (`K=1` exclusion, re-acceptance census, `B_1`, `d(1,1)`) | **CERTIFIED** | draft → certified, with one required textual correction (§5.3) |
| G17 | Theorem DS (T1–T5, Dsum/Tsum telescoping) | **CERTIFIED** | draft → certified |
| G18 | closed forms `B_v`, `Sig_d(v)`, `A_{v,∞}`, `Dsum`, `Tsum`; three routes to `9088/19685` | **CERTIFIED** (as exact algebra, conditional on `[LAW]` exactly as the note labels it) | draft → certified |
| G18 | blocker analysis (§4) | **CONFIRMED** (consistent with the dependency artifacts; no contradiction found) | — |

**DEFECT FOUND count: 0 load-bearing.** Two documentation defects were found
in G16's non-load-bearing self-critique section (§6.1: the δ-support claim
fails at `L = 2`, and the claimed linear δ sign character is refuted at
`L = 3, 4` — the actual sign is a quadratic character; exact counterexample
`L = 3`, cell `(A,B,D) = (3,1,1)`). One textual correction is required in
G17 §6 (`12 re-accepted children` → 8 distinct child states / 12
(state,witness) pairs — wave7's finding, still uncorrected in the note text).
No statement of any theorem must shrink; no DOWNGRADED verdicts.

## 1. Reviewer independence and validation of the harness

- The finite-cylinder model was re-implemented **from the definitions** in the
  notes: `R_L = F2[q]/(q^L)`, `N(x,y) = x² ⊕ q(xy) ⊕ q(y²)`,
  `σ(x,y) = (x ⊕ qy, y)`, `pmul` in `E_L = R_L[θ]/(θ² ⊕ qθ ⊕ q)`, the state
  map `St_L`, and the acceptance predicate over witnesses `z ∈ R_{L−1}²`.
  Exact arithmetic throughout: Python `int`/`fractions.Fraction` and exact C
  (`u64`/`u128`, no floating point anywhere).
- **Anchor (definitions → ground truth):** a direct, decomposition-free
  enumeration of **all 2^28 configurations at `L = 2`** (own C program,
  `pillar_check.c enum2`) reproduces the per-stratum acceptance counts
  exactly (49/64, 57/128, 57/128), matching both the campaign artifact
  `results/invlim2_qcompressed.json` and the reviewer's own FWHT measure
  engine at `L = 2..5` (all rows, all strata, zero mismatches). The whole
  chain definitions → enumeration → decomposition → artifact is pinned.
- **Binary hygiene** (per campaign rule; a prior session's `-O3` census
  miscompilation): all C results from `-O2` builds; the same sources were
  rebuilt with `-O1 -fsanitize=address,undefined` and re-run on the
  enumeration, digit-lemma, T1, measure, and stratum-mass paths — identical
  results, no sanitizer findings; double-run determinism verified on
  `enum2`, `digits 6`, `meas 3`, `meas 6`.
- **Reviewer harness bugs found and fixed during the review** (recorded for
  honesty; all caught by exact cross-checks, none affected any verdict):
  (a) missing 2^14 factor in the pushforward comparison (config counts vs
  normalized measure); (b) `top` vs `ctz` in the inner-sum magnitude
  expectation; (c) 32-bit shard bounds truncating the 2^40 T1 sweep (last
  shards silently unchecked — caught by comparing the checked-config count
  against the exactly-computed odd-C count 2^31 / 2^39); (d) range
  exclusivity off-by-ones in partial-sum checks; (e) an omitted unit-row term
  and a tail off-by-one (`Σ_{v>V} 2^{-(v+1)} = 2^{-(V+1)}`) in the route-3
  reconstruction; (f) witness-fiber size vs accepted-D-set size in the K=1
  census, and zero-mass abstract states in the re-acceptance census (the
  states `(3,1,0,1)`, `(3,1,0,3)`, `(3,1,1,1)`, `(3,1,1,3)` are accepted but
  have μ₂-mass exactly 0 — unsupported). This last point is exactly the
  "12 vs 8" phenomenon of WAVE7_HOSTILE_REVIEW, re-derived here
  independently.

## 2. G16 (COLLAPSED_BIRTH_LEMMA.md) — re-derivation and verdict

### 2.1 Each lemma re-derived in the reviewer's own exact code

| lemma | re-derivation result | scope of exact verification |
|---|---|---|
| Lemma R (effective reduction) | the state at width `L` depends on the configuration only through the seven coordinates mod `q^{L−1}`, with exactly `2^{14}` uniform preimages — digit-level proof re-checked (the norm's digit `L−1` and all recorded product digits involve only input digits `≤ L−2`); anchored by the direct 2^28 enumeration | `L = 2` exhaustive ground truth; measure engine matches artifact `L = 2..5` |
| Lemma P1 (norm perturbation) | re-proved (Frobenius: `(t ⊕ q^{L−2})² = t² ⊕ q^{2L−4}`; middle term `q^L s ≡ q^{L−1}s₀`) and verified pointwise | exhaustive over all `m ∈ E_{L−1}`, `L = 2..7` (5460 elements) |
| Lemma P2 (product perturbation) | re-proved (visible top-B digit `q^{L−2}·(bottom digit of other factor)`; `q^{L−1}`-terms masked mod `q^{L−1}`; `ϑ² = q^{2L−3}(1⊕θ) ≡ 0`) | exhaustive over all `(m,b)` pairs and `ϑ²`, `L = 2..6` (3,355,440 tuples) |
| Theorem T1 (odd-C transport) | the two involutions `Σ₁` (G even) / `Σ₂` (G odd) re-checked line by line: `ΔC = q^{L−1}C₀ = q^{L−1}` (the `q^{2L−3}` terms cancel by XOR, including at `L = 2` where `q^{2L−3} = q ≠ 0`), `ΔG = 0` exactly, `ΔP = (0, (C₀⊕G₀)q^{L−2}) = (0, q^{L−2})` on the odd-C class; `G` preserved exactly (not merely in parity), so the `edist` weighting is identical — the transport lifts through Lemma R | **exhaustive over the complete odd-C class**: `L = 2`: 128; `L = 3`: 32,768; `L = 4`: 8,388,608; `L = 5`: 2,147,483,648 = 2^31 (all odd-C configs); `L = 6`: 549,755,813,888 = 2^39 (all odd-C configs, 16 threads, ≈19 min) — 0 violations |
| Corollary E (even-H transport) | measure-level cell equality `μ_L(H,A,B,D) = μ_L(H⊕q^{L−1}, A, B⊕q^{L−2}, D)` | every even-H supported cell, `L = 2..7` — 0 violations (two widths beyond the note's base) |
| Lemma A (fiber symmetry) | pointwise proof re-derived: the residual difference is `q^{L−1}(N₀(z) ⊕ x₀) = 0` since `N(s,t)_0 = s_0² = s_0`; verified pointwise over all `z` (`L = 2..9`) and state-level over every supported state (`L = 2..7`) | 0 violations |
| Split identity `A_{L,L} = A_{L−1,L}` | assembly re-checked (Corollary E backward at `H = 0` + Lemma A + relabel) and verified from the reviewer's own rebuilt measures | `L = 2..7` exact (the note had `L = 2..5` + artifact rows) |
| Theorem G16 recurrence | `B_{v+1} = B_v − d(v,v)` with `d(v,v) = A_{v,v} − A_{v,v+1}` measured from own tables | `v = 1..6` exact, including `B_6 = 934964217/2147483648`, `B_7 = 59837410297/137438953472` now from **independently rebuilt** `L = 6,7` measures (the note had these only from artifact rows) |
| Base | `B_1 = 1/2`, `P(H=0) = P(D=0) = 1/2`, independence | exhaustive 2^14 configs at `L = 1` |

### 2.2 Negative controls (all reproduced exactly)

- Even-C transport **fails** in exactly 11 / 43 / 299 signature cells at
  `L = 2 / 3 / 4` (note's counts confirmed; so "odd C" is the exact class).
- The joint law of `(A,B,D)` given `H = 0` differs from `H = q^{L−1}` in
  exactly 4/16, 16/128, 64/1024 cells at `L = 2, 3, 4` (all one-dimensional
  marginals agree) — the identity is genuinely nontrivial and needs the
  τ-coupling.
- The single-draw law `ρ` has no nontrivial shift symmetry at `L = 2, 3, 4`
  (reviewer's method: the FWHT support of `ρ` spans the full space, ranks
  6/6, 10/10, 14/14 — a shift symmetry would force the support into a proper
  subspace).

### 2.3 DEFECTS FOUND (documentation only; §6 self-critique, not load-bearing)

1. **δ-support claim wrong at `L = 2`.** G16 §6.1 states the differing cells
   have support `{A odd, D ≡ 1 mod q²}`. Exact computation: at `L = 3, 4`
   this is correct (all 16, resp. 64, differing cells have `A` odd and
   `D ≡ 1 mod 4`); at `L = 2` the differing cells are `(A,B,D) ∈
   {(0,0,0), (0,0,2), (0,1,0), (0,1,2)}` — `A` **even**, `D` **even**.
   `L = 2` is the degenerate width where `q^{2L−3} = q ≠ 0` (the note's own
   §6.4 flags this term for the transport; the δ-structure sentence did not
   carry the caveat).
2. **δ sign character refuted.** The claimed sign
   `(−1)^{a_{L−2} ⊕ b_{L−2} ⊕ D_{L−1}}` fails already at `L = 3`: cell
   `(A,B,D) = (3,1,1)` has claimed sign `−1`, actual `+1` (all cell
   magnitudes equal `2^{28}` = branch mass `· 2^{−6(L−1)}` — the magnitude
   and cell-count claims are correct). The actual sign is a **quadratic
   character** of the state digits: at `L = 3` the exponent fits exactly as
   `D_2 ⊕ b_1 ⊕ a_1 ⊕ a_1·b_0`; at `L = 4` an arbitrary quadratic form in the
   state digits fits exactly over F2 (consistent system, rank 26/56), while
   no linear character fits. Corrected statement for G16 §6.1: *"the
   difference measure δ is a checkerboard of total mass zero with per-cell
   magnitude exactly 2^{−6(L−1)} of the branch mass; at `L ≥ 3` its support
   is `{A odd, D ≡ 1 mod q²}` and its sign is a quadratic character of the
   state digits (not the linear character `(−1)^{a_{L−2}⊕b_{L−2}⊕D_{L−1}}`);
   at `L = 2` the support is `{A even, D even}`."* This paragraph is inside
   the note's own hostile self-critique and is not used by the §3 proof
   chain; the theorem and all its inputs are unaffected.

Two completeness nits (no action required for certification): G16 §1 says
"Fix width `L ≥ 1`" while Lemma R's `2^{14}`-preimage reduction is an
`L ≥ 2` statement (`L = 1` is handled explicitly as the base case — the
note's §6.4 acknowledges this; recommend stating Lemma R for `L ≥ 2`); and
the §7 ledger credits "Corollary M (split masses)" which is never stated in
the body (the needed equal-branch-mass fact is G17's SM; the equal
*conditional acceptance* proved here is what the theorem needs).

**Verdict: CERTIFIED.** The seven-lemma chain contains no hidden
finite-extrapolation step, no unproven limit inversion, no Tonelli content,
and no index-convention error. Every general-algebra step was re-derived
independently and verified exactly at every width reachable here — `T1` and
the split identity now at **two widths beyond the note's own machine base**
(independent rebuilds at `L = 6, 7`, state spaces 2^22 and 2^26). General
status upgraded: **draft → certified**.

## 3. G17 (COUNTABLE_ADDITIVITY_G17.md) — re-derivation and verdict

### 3.1 RC (C1–C7)

| item | reviewer result |
|---|---|
| C1 (norm truncation) | re-proved and **exhaustive `L = 2..6`** (the note claimed exhaustive `L = 2..5`); note the `L = 1` failure mode is real (digit 0 of `N` reads `x_0`) and is exactly the W12 degeneracy |
| C2 (polar truncation) | re-proved, exhaustive `L = 2..6` |
| C3 (σ-product truncation) | re-proved, exhaustive `L = 2..6` |
| C4 (state commutation) | consequence of C1–C3 (all exhaustively verified); additionally spot-checked structurally at the `1→2` edge |
| C5 (pushforward) | verified **exhaustively over all parent states** at `2→3, 3→4, 4→5, 5→6` in the config-count form "children sum = 2^14 × parent" — 0 mismatched states |
| C6 (stratum fibration) | structural; carried by C5 + the stratum masses |
| C7 (all-z congruence) | re-proved (digit bookkeeping independent of the note's) and verified **exhaustively over all states × all witnesses** at transitions `2→3` (16,384), `3→4` (1,048,576), `4→5` (67,108,864), `5→6` (4,294,967,296) — the note was exhaustive at 3, 4 and sampled at 5, 6; this review makes `5→6` exhaustive |
| C7.1 | witness truncation + no re-acceptance at `L ≥ 2`: verified via C7 plus the measured monotonicity `d(v,L) ≥ 0` at every measured `(v,L)` |

**CERTIFIED.**

### 3.2 SM (stratum-mass law) — including the full-rank anti-triangular edge lemma (task item 2)

- **Statement:** stratum masses `2^{−(v+1)}` (`v < L`), tail `2^{−L}`,
  `P(H=0) = 0` in the limit. Verified exactly from the reviewer's own
  measures at `L = 2..7` (state level) and from an independent H-marginal
  FWHT at `L = 2..12` (exact integer counts `2^{4L−v−1}`, `2^{3L}`) — 0
  exceptions, matching the note's `L = 2..12`.
- **Walsh spectrum lemma:** `n̂(c) = Σ_{a∈E_{v−1}} (−1)^{⟨c, N(a) mod q^v⟩}`
  satisfies `n̂(0) = 2^{2v−2}`, `n̂(1) = 0`,
  `|n̂(c)| = 2^{2(v−1)−top(c)}` for every `c` — verified **exhaustively for
  all `c` at `v = 2..8`**, together with the aggregate cancellation
  `Σ_c (−1)^{c_0} n̂(c)² = 2^{4v−4}` and the direct pair-count claim
  `P(N(a₁)+N(a₂) = 1) = 2^{−L}` at `L = 2..9`.
- **The edge lemma (`top(c) = v−1`), re-derived independently.** For `c` with
  top digit `c_{v−1} = 1`, the character exponent is the quadratic form
  `Q(s,t) = Σ_{i,j} c_{i+j+1} s_i t_j + ℓ·s + m·t` on `R_{v−1}²` with cross
  matrix `A[i][j] = c_{i+j+1}`. Since `c ∈ R_v`, `A[i][j] = 0` whenever
  `i + j > v−2`, and on the anti-diagonal `i + j = v−2` every entry is
  `c_{v−1} = 1`: `A` is anti-triangular with all anti-diagonal entries 1,
  hence `det A = 1` over F2 and `rank A = v−1`. Verified exactly: structure
  and full rank for all `v = 2..41` (exact F2 elimination on random and
  structured top-`v−1` words), and the collapse
  `|Σ_{s,t} (−1)^{Q}| = 2^{v−1}` for every invertible symmetric form
  (spot-exhaustive `v ≤ 8`; the sum over `t` is `2^{v−1}·[As = m]`, nonzero
  because `A` is invertible). The edge case is **sound** and needs no input
  from G1.
- **The `k ≤ v−2` case: the G1 dependency is inessential.** As written, SM's
  proof cites G1's Theorem A (`[PG]`, audit promotion pending) for
  `top(c) = k ≤ v−2` via `n̂(c) = S(c mod q^{v−1}, 0)`. The reviewer verified
  this identification directly (the exponent of `n̂(c)` never reads digit
  `v−1` of `N` when `c_{v−1} = 0`, and both sides factor identically) and
  verified the only needed instance of G1 — the `λ = 0` magnitude law
  `|S(chiD, 0)| = 2^{2L − top(chiD)}` (with `S(0,0) = 2^{2L}`, `S(1,0) = 0`)
  — **exhaustively for all `chiD` at `L = 2..7`**, and re-derived it from
  scratch: at `λ = 0` the consistency condition is vacuous, and
  `S(chiD,0) = 2^L · Σ_{x: Ax = m}(−1)^{ℓ·x}` with `rank A = top(chiD)` by
  the same anti-triangular determinant argument G1 uses. So SM's general
  proof stands on independently certified ground; the "G1 audit promotion"
  blocker for **SM specifically** is dissolved (G1 remains an input
  elsewhere in the campaign).

**CERTIFIED**, with the strengthening that its proof no longer needs G1.

### 3.3 W12 (width degeneracies; task item 3) — independent census

All re-derived at config/state level from the reviewer's own width-1 and
width-2 measures:

- Unaccepted width-1 parents: exactly `{(0,0,0,1)}` (tail) and `{(1,0,0,1)}`
  (unit); accepted tail parents: exactly `{(0,0,0,0)}`.
- **Re-acceptance census:** exactly **8 distinct re-accepted child states**
  (all children of the unit parent `(1,0,0,1)`):
  `(1,0,0,1), (1,1,0,1), (3,0,1,1), (1,1,1,1), (3,0,0,3), (1,1,0,3),
  (1,0,1,3), (1,1,1,3)` — identical to WAVE7_HOSTILE_REVIEW's list;
  witness-fiber sizes `2,1,2,1,2,1,2,1`, so **12 (state, witness) pairs**;
  total re-accepted mass exactly **21/128** of the width-2 total. The tail
  parent `(0,0,0,1)` contributes **zero** re-accepted children (its children
  have odd `D'`, so the residual's digit 0 never vanishes — for both
  `H' = 0` and `H' = 2`).
- **Tail-side flow:** dead children of the accepted tail parent `(0,0,0,0)`
  are exactly `(0,0,0,2)` and `(2,0,1,2)`, each of mass exactly 7/512;
  conditional on the tail mass 1/2 the flow is exactly **7/128 = d(1,1) =
  B_1 − B_2** (with `B_2 = 57/128`), so the `1→2` tail flow identification
  holds exactly even though acceptance monotonicity fails at `1→2`.
- Identity child `(1,0,0,1)` at width 2: accepted with witnesses exactly
  `{(1,0), (1,1)}` (the note's displayed computation confirmed).
- `K=1` strip census: exactly 3 accepted all-even `L2` sources
  (`(0,0,0,0)`, `(2,0,0,0)`, `(2,0,0,2)`); the fourfold-fiber-law violators
  are exactly `(2,0,0,0)` and `(2,0,0,2)`, each with witness-fiber size 2
  (the deep state has fiber size 4). Confirms the note's corrected census
  (3 accepted, not 4) and the violating pair.

**Required textual correction (defect, documentation only):** G17 §6 still
reads "12 re-accepted children of unaccepted parents". The correct count is
**8 distinct re-accepted child states; 12 is the number of (state, witness)
pairs** (wave7's finding, confirmed independently here; recommended
one-sentence fix still not applied to the note). Mass 21/128 and all
confinement claims are correct under both readings. Minor: the note's
stated reason for the tail parent's zero re-acceptance covers only the
`H' = 0` children; the `H' = 2` children fail for the parity reason above
(census-confirmed either way).

**CERTIFIED** (statement needs no shrinkage; one textual fix required).

### 3.4 PA (partition, no hidden residue, König, deep ledger)

- Partition masses at every width (SM); `Σ_v 2^{−(v+1)} + 2^{−L} = 1`:
  exact — the `H = 0` boundary carries exactly zero limiting mass; no
  residue to hide.
- The acceptance events decrease along refinement (C7, exhaustive through
  `5→6`); each is a cylinder; `A_{v,∞}` is the continuity-from-above limit
  on a positive-mass conditioning — the limit steps are justified, no
  inversion of limits found.
- König step: witnesses form a finitely-branching tree (4 digit-extensions
  per witness) closed under truncation (C7) — verified; the infinite-witness
  identification is the C1 lemma at every order.
- **Deep-state ledger, general width:** at every parent width `L = 2..7` the
  deep state `(0,0,0,0)` has **exactly two dead children** — `(0,0,0,q^L)`
  and `(q^L, 0, q^{L−1}, q^L)` — with exactly equal masses, matching the
  death region `{dd=1, a=0, b+h=0}`; masses equal the config-counts
  `71·2^26`, `583·2^33`, `4679·2^40` at `L = 2,3,4` (note's values) and were
  extended to `L = 5, 6, 7` here. The branch split of **all** dead children
  of accepted tail parents is exactly equal between the two newborn branches
  at parent widths `1..6` (FL(iii) verified). Additionally: through width 7
  the total dead-children-of-accepted-tail-parents mass **equals exactly**
  the deep state's two children's masses — finite evidence (not a proof) that
  no other accepted `H=0` state has dead children, supporting (not proving)
  the note's open immortality item and PA(f)'s no-double-count bookkeeping.

**CERTIFIED.**

### 3.5 FL (flow lemmas)

- Pure and diagonal flow identities `A_{v,L} − A_{v,L+1} = d(v,L) ≥ 0`
  verified from the reviewer's own A-tables at every stratum of transitions
  `2→3 … 6→7` (the note verified `2→3 … 4→5`; wave7 added `5→6, 6→7` from
  the artifact — here they are **independently rebuilt**).
- The closed-form ladder law `d(v,L) = c_v 2^{−L−5v+2} − 2^{−(5L+v+1)}`
  coincides exactly with every measured `(v,L)` (`v ≤ 6`, transitions through
  `6→7`), including `d(1,1) = 7/128`; all 25 artifact rows and all 12 quoted
  fractions reproduced. (The law itself remains `[LAW]`-conditional — G18's
  labeling is accurate.)
- Branch halving: verified (§3.4).

**CERTIFIED.**

### 3.6 DS (Dsum/Tsum telescoping)

- (T1) finite telescope: exact at every reachable `(v,N)`, `N ≤ 7`, from
  independent tables; unit-row telescope correctly starts at the base fact
  `A_{0,2} = 49/64` (monotonicity genuinely fails at `1→2`).
- (T2) limit: justified by PA(c); the series is nonnegative and dominated
  (`Σ_{L≥v} d(v,L) ≤ B_v` since `A_{v,N} ≥ 0`).
- (T3) aggregation `Σ_{v≥2} 2^{−(v+1)} A_{v,∞} = B_2/4 − Dsum − Tsum`:
  re-derived; the exchanges are Tonelli on **nonnegative** series with
  explicit domination bounds (`Dsum, Tsum ≤ Σ 2^{−(v+1)}B_v ≤ 1/8`); the
  finite Tonelli exchange verified exactly at `V = 3..7`. **No Tonelli
  misuse found.**
- (T4) diagonal double-entry `2^{−j}`: re-derived in the algebra
  (`2^{−(j+1)}` own-deficit + `2^{−(j+1)}` births-of-deeper = `2^{−j}` =
  collapsed-tail mass identification).
- (T5) deep-ledger closure: verified (§3.4).
- Closed evaluations: `Dsum = 1129/975360 = (1/7)(1/120 − 15/65024)`,
  `Tsum = 4403/1889760 = 143/60960 − 1/62992`, and the master identity
  route-1 total `9088/19685` — all reproduced exactly (the numerical
  evaluations correctly labeled conditional on `[LAW]`).

**CERTIFIED.**

## 4. G18 (G18_SUMMATION.md) — re-derivation and verdict

- **`B_v` closed form** `64/147 + (32/49)·8^{−v} − (160/147)·64^{−v}`:
  re-derived from the two geometric sums (elementary, exact) and verified
  against the reviewer's own measured `B_1..B_7` — exact at every `v`
  (`B_∞ = 64/147`).
- **`Sig_d(v)`** `(8/7)·8^{−v} − (360/217)·64^{−v}`: re-derived
  (`c_v·2^{3−6v} = (8/7)(8^{−v} − 64^{−v})`; atom sum `(16/31)·64^{−v}`);
  verified against direct partial sums plus exact geometric tails at
  `v = 1..39` (`N = 60`) and spot `v ∈ {1,2,3,7,50}` (`N = 200`) — exact.
- **`A_{v,∞}`** `64/147 − (24/49)·8^{−v} + (2600/4557)·64^{−v}`: re-derived
  (coefficient combination `32/49 − 8/7 = −24/49`;
  `−160/147 + 360/217 = 2600/4557`, LCD `4557 = 3·49·31`); equals the
  artifact's `stratum_limit_candidates` at `v = 0..7` exactly; `A_{1,∞} =
  95/248`. Note `A_{v,∞} → 64/147` from below, consistent with
  `Sig_d(v) = O(8^{−v})`.
- **`Dsum = 1129/975360`, `Tsum = 4403/1889760`**: exact, both closed forms
  re-derived independently.
- **Three routes to `9088/19685`**: all three reproduced exactly —
  route 1 (aggregation `8/31 + 95/992 + 57/512 − Dsum − Tsum`), route 2
  (closed three-term `8/31 + 32/147 − 12/735 + 1300/(4557·127)`, plus a
  direct v-sum check with exact tails), route 3 (finite `V = 39` partial
  sums + exact geometric tails, with the note's `tail_v(40)` convention
  confirmed: `c_v·2^{−N−5v+3}` with `N = 40` is `Σ_{L>39} 2^{−L}·c_v
  2^{−5v+2}`).
- **Negative controls**: mutant coefficient `8^{v−1}` changes `A_{2,∞}`;
  dropping the correction atom changes `A_{3,∞}`; dropping `Dsum` changes
  the total — all re-verified.
- **Status discipline:** the note labels everything numerical as conditional
  on `[LAW]` and the telescoping algebra as unconditional given G16+G17 —
  verified accurate. The blocker analysis (§4) is consistent with the
  dependency artifacts (carrier Open A/B/C/D for the main term; G15
  hypotheses H1/H2/H3 for the atom; G4 transitive through the carrier
  machinery; G1 audit promotion and the digit-lemma hostile review as
  machinery blockers — the latter is discharged by the present document).
- **No hidden finite-extrapolation found**: the closed forms are checked
  against direct finite sums and exact tails (never raw extrapolation), the
  symbolically-verified range (`v = 1..300`) is explicitly backed by the
  algebraic derivation, and the note's own hostile self-critique (§5) already
  contains the correct methodological statements (candidate agreement is not
  independent evidence; the independent anchors are the measured rows).

**CERTIFIED** as a conditional derivation; the closed forms and the
three-route identity are certified as exact algebra in the `[LAW]` symbol,
and the note's conditional/unconditional split is accurate.

## 5. The four hostile hunt categories — results

1. **Hidden finite-extrapolation steps: none found.** Every general claim in
   the three notes is backed by general algebra; finite checks are labeled
   proved-finite. G16's `L = 6,7` rows were artifact-sourced; this review
   re-derived them from independently rebuilt measures (2^22 and 2^26 state
   spaces), removing the last artifact-only finiteness in the reachable
   range.
2. **Unproven inversions of limits: none found.** All limit steps go through
   continuity from above on decreasing events with positive-mass
   conditioning (PA(c), SM limit step, DS T2), and the
   infinite-witness/finite-witness identification goes through König on an
   explicitly finitely-branching, truncation-closed tree (C7). The
   conditional-acceptance table's columns are non-increasing in `L` exactly
   as the flow requires, at every measured width.
3. **Tonelli misuse: none.** Every exchange is on nonnegative series with
   explicit domination (`≤ Σ 2^{−(v+1)}B_v ≤ 1/8`); the finite exchange is
   machine-verified (`V = 3..7`); the double series in T3 is absolutely
   convergent before rearrangement.
4. **Index-convention bugs: none found in load-bearing steps.** The digit
   bookkeeping of C1/C2/C7, the perturbation lemmas P1/P2, the `top(c)`
   conventions of SM (highest set digit — distinguished from valuation), and
   the diagonal/pure-flow bookkeeping all re-derived cleanly. (For contrast,
   the reviewer's own harness accumulated six bugs during this review, all
   caught by exact cross-checks — see §1; the campaign's exact-check
   discipline demonstrably works.)

## 6. New exact facts contributed by this review

- Independent measure rebuilds at `L = 6, 7` (state spaces `2^{22}`, `2^{26}`):
  split identity, Corollary E cells, Lemma A cells, strata rows, and the
  A-tables `A_{v,L}` at `L ≤ 7` — two widths beyond G16/G17's own machine
  base and independent of the campaign artifact.
- T1 transport verified over the **complete** odd-C class through `L = 6`
  (`2^{39}` configs); C7 congruence exhaustive through `5→6` (`2^{32}`
  state×witness pairs); C5 pushforward exhaustive through `5→6`; stratum
  masses through `L = 12`; deep-children census at widths `6, 7`; branch
  splits at parent widths `5, 6`.
- `|S(chiD, 0)| = 2^{2L−top(chiD)}` for all `chiD`, `L = 2..7` — the `λ = 0`
  instance of G1 Theorem A that SM needs, independently certified (SM's G1
  dependency is now inessential).
- Edge-lemma determinant law `det A = 1` (`A[i][j] = c_{i+j+1}`, top-`c = v−1`)
  at `v = 2..41`; Walsh spectrum law exhaustive at `v = 2..8`.
- Corrected δ structure (G16 §6.1): support at `L = 2` is `{A even, D even}`;
  the sign is a quadratic character (counterexample and fits recorded).
- Re-acceptance census re-derived state-by-state (8 states / 12 pairs /
  21/128 / unit-only / tail-zero / tail flow 7/128 = d(1,1)).

## 7. Ledger (after this review)

**Proved-general, CERTIFIED by this review (upgraded from draft):**
G16: Lemma R (`L ≥ 2`), P1, P2, T1, Corollary E, Lemma A, split identity,
Theorem G16 (`B_{v+1} = B_v − d(v,v)` at every `v ≥ 1`, `B_1 = 1/2`).
G17: C1–C7 + C7.1, SM (G1-dependency removable), PA, FL, W12 (with the §6
counting-phrasing fix), DS (T1–T5).
G18: the closed forms `B_v`, `Sig_d(v)`, `A_{v,∞}`, `Dsum`, `Tsum`, the
diagonal double-entry weight `2^{−j}`, and the three-route identity — as
exact algebra conditional on `[LAW]` (status exactly as G18 labels it).

**Proved-finite (this review's own exhaustions):** all checks in
`results/pillar_line_review.json` at their stated scopes (L, v, N ranges as
listed); deep-ledger facts through width 7; T1 odd-C sweeps through `L = 6`;
congruence/pushforward exhaustions through `5→6`; spectrum/edge-lemma
exhaustions as stated. These are anchors for the general proofs, not
replacements.

**Open (unchanged by this review):** `[LAW]` itself (carrier Open A/B/C/D +
G15 hypotheses H1/H2/H3, with G4 transitive); G1 audit promotion for G1's
uses **other than** the `λ = 0` instance now independently certified;
G11 Open-1/Open-2/Open-3; G15 deep-stratum doubling at general width;
immortality of non-deep accepted `H=0` states (now supported by exact
evidence through width 7); the terminality law; the unit-row input
`A_{0,∞} = 16/31` (consumed, external, not re-verified here — unchanged
scope).

**Integrity boundary.** This is a hostile line review of three internal
mathematics notes of the campaign's finite-cylinder measure model. It
upgrades general statuses of the reviewed theorems from draft to certified,
records two documentation defects (non-load-bearing, in G16 §6.1) and one
required textual correction (G17 §6), and asserts no cryptographic
implication of any kind. No repo file was modified; no commit was made.
