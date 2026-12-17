# WAVE-7 HOSTILE REVIEW — independent adversarial audit of G17, G11, G4

Reviewer: independent hostile-review agent (wave-7 follow-up).
Date: 2026-12-17. Branch: `research/kcov-iv-invariance-20261216`. No repo files were
modified; no commits. All reviewer code lives in `~/scratch/wave7_hostile/`.

## 0. Scope, method, stance

Target: the three highest-leverage new results of the wave-7 campaign:

1. `notes/kcov3/COUNTABLE_ADDITIVITY_G17.md` (+ `results/countable_additivity_g17.json`):
   stratum partition law, master identity `9088/19685`, K=1 structural exclusion.
2. `notes/kcov3/COUNTING_RECURSION_G11.md` (+ `results/counting_recursion_g11.json`):
   converse automaton theorem and counting induction `DP(v,L+1) = 8·REGEN(v,L)`.
3. `notes/kcov3/JOINT_LAYER_G4.md`: Theorems J1–J3z, in particular the half-sum law
   (J3z) and the J3b1 rank-one-update sign law.

Method: every load-bearing check was **rebuilt from scratch** in independent reviewer
code (no reuse of campaign checkers): a FWHT-based exact measure engine (`measure.c`),
a config-level brute-force enumerator (`brute.c`, `census12.c`), an independent
regeneration census engine (`census7.c`), an independent joint-layer composition engine
(`composition.c`), and dedicated transport testers (`transport_status.c`,
`transport_rows_k1.c`). All arithmetic exact (carryless `F2[t]/t^L` matching the
campaign's ring semantics; `__int128` where totals exceed 2^62; no floating point).
The rational identity chain was re-derived independently in exact `Fraction`
arithmetic (`check_identities.py`), including independent closed-form derivations of
the geometric pieces with rigorous tail bounds — not a re-run of the campaign's sums.

Verdicts: **SURVIVES** / **BROKEN (exact counterexample)** / **UNPROVED-BUT-PLAUSIBLE**,
per claim, with a proved-general / proved-finite / open ledger in §5.

Top-level outcome:

| Claim | Verdict |
|---|---|
| G17 stratum law + master identity + K=1 exclusion | **SURVIVES** (one counting-wording ambiguity, §1.4) |
| G11 counting recursion + converse automaton | **SURVIVES** (width-7 extension evidence, §2.3) |
| G11 Theorem E (row-exact strip transport) | **BROKEN as stated** — exact counterexamples at k=1; refined law found; counting theorem unaffected (§2.2) |
| G4 J1–J3z, J3b0/J3b1 | **SURVIVES** (exhaustive L3–6, L=7 sampled, 0 violations; proof audit clean, §3) |

---

## 1. Claim 1 — COUNTABLE_ADDITIVITY_G17: SURVIVES

### 1.1 Stratum partition law `P_L(v_q(H)=v) = 2^{-(v+1)}`

- Reviewer engine `strata_law.c` (own FWHT implementation, own state conventions):
  exact at **L = 2..13** — one width beyond the note's L = 2..12 claim, including
  odd widths and boundary strata v = L−1 at every width.
- Walsh-spectrum lemma (|nhat(c)| = 2^{2(v−1)−top(c)}, nhat(1) = 0, and the
  cancellation step): re-verified for **v = 2..9** (note claims v ≤ 7).
- **Verdict: SURVIVES** (proved-general argument audited; no hidden extrapolation:
  the Walsh proof is a finite orthogonal-transform identity at each L, and the
  inverse-limit statement is only made where the note makes it).

### 1.2 Master identity `= 9088/19685` with Dsum, Tsum

- Independent exact re-derivation (`check_identities.py`, Python `Fraction` only):
  Dsum = 1129/975360 and Tsum = 4403/1889760 re-derived **from scratch via geometric-
  piece closed forms plus explicit rigorous tail bounds** (no finite sum was
  extrapolated), and the chain to 9088/19685 reproduces exactly. B_2 = 57/128 and
  B_1 = 1/2 confirmed against the reviewer's own measure engine (not the campaign's
  pickles).
- The note's own §"hostile self-critique" states the identity is conditional on the
  closed-form ladder law. The reviewer tested precisely that condition: the ladder
  coincidences d(v,L) vs measured flows were checked at **all transitions 2→3 … 6→7**,
  including the widths 5→6 and 6→7 that the note did not enumerate (it had L ≤ 5,
  with an admitted 1/37 sampling gap at 4→5). No mismatch anywhere. The split
  identity A_{L,L+1} = B_{L+1} holds at L = 2..6 (note: L ≤ 5).
- Residual external input: `A_{0,inf} = 16/31` is consumed from the unit campaign and
  was **not** re-verified here (out of scope; labeled as consumed).
- **Verdict: SURVIVES** (exact conditional re-derivation; the condition now verified
  two widths beyond the note's own machine base).

### 1.3 K=1 structural exclusion and the 1→2 re-acceptance census

Reviewer census `census12.c` (full 2^28 config space, config-level ground truth):

- Re-accepted mass = 44,040,192 configs = **21/128 exactly** (claim ✓).
- All re-acceptance flows from the single unaccepted **unit** parent (1,0,0,1); the
  tail parent (0,0,0,1) contributes **zero** re-accepted children (claim ✓).
- Identity child (1,0,0,1) at width 2 accepted with witnesses exactly {(1,0),(1,1)}
  — the note's displayed computation confirmed verbatim.
- Dead children of the accepted tail parent: exactly (0,0,0,2) and (2,0,1,2) with
  3,670,016 = 7·2^19 configs each = 7/512 each (claim ✓).
- The K=1 exclusion argument itself (monotonicity genuinely fails at L=1 and the
  failure is confined to the unit row's first step, touching the nonunit summation
  nowhere): audited line by line; the confinement logic is sound given the census
  facts above, which are exact.

### 1.4 Documentation discrepancy found (minor, does not affect the mathematics)

The note says "12 re-accepted children of unaccepted parents". The reviewer census
finds **8 distinct re-accepted child states** — (1,0,0,1), (1,1,0,1), (3,0,1,1),
(1,1,1,1), (3,0,0,3), (1,1,0,3), (1,0,1,3), (1,1,1,3) — whose **witness patterns total
12** (2+1+2+1+2+1+2+1). So "12" is correct only under (state, witness)-pair counting;
the state-level count is 8. Mass 21/128 is correct under both readings (it is a
config-level measure). Recommended one-sentence clarification; no numerical claim of
G17 changes.

**Verdict on Claim 1: SURVIVES.**

---

## 2. Claim 2 — COUNTING_RECURSION_G11

### 2.1 Reviewer census engine and regression

`census7.c` reimplements the death-system semantics (rows `u = 1|y0<<1|x0<<2|n0<<3`,
rhs `= 1 + o(z)`, Gauss over F2 in (dd,a,b,h)) from the note's definitions alone.
Regression against the campaign's published table — **exact matches** at
(1,3): accepted 104, regen 8 (8/0), dp 8 (8/0);
(2,4): accepted 872, regen 8 (8/0), dp 200 (8/192);
(3,5): accepted 7016, regen 520 (8/512), dp 776 (8/768);
and at the reviewer's own earlier width-6 censuses (1,6): 4096/4096, (2,6): 512/512.

Two reviewer-side pitfalls were identified and resolved (documented for reproducibility):

- The campaign's structural failure counters (coset / filler / graph / topflip /
  direction law) are defined on the canonical class **C(v,L) = {val(H)=v, A,B even}**
  (G11 §"The canonical (measure-relevant) class"). Applied naively to odd-AB states
  they fire massively (at (5,7): filler_fail = 20480 = dp_odd+regen_odd exactly;
  coset_fail = 8192 = regen_odd exactly). This is the same phenomenon G11 §7(3)
  already documented for the raw direction-law counter at (3,5),(3,6),(4,6) — the
  odd-AB artifact population. Reviewer counters were split into raw and
  even-AB-only (`*_ev`) versions; all canonical-class claims below use `*_ev`.
- The reviewer's separate `dirlaw_fail` counter (requiring dd=1 on every positive
  pattern) is **not** the campaign's direction law — Theorem D's positive-lift set is
  a rank-1 affine hyperplane on which dd = 1 + c_C varies. That counter is discarded
  as mis-specified; the correct check is the coset/flatness counter (`coset_fail_ev`).

Also noted: `gcc -O3` miscompiles the reviewer's own census (segfault at (1,3));
`-O2`, `-O1` and ASan builds agree with each other and with the campaign table. All
reviewer results quoted here are from the `-O2` binary, with the (5,7) census run
twice (independent processes, identical output) as a determinism check.

### 2.2 **Theorem E (row-exact strip transport): BROKEN as stated**

G11 §5 claims, for zero-filler `P = q^v S'` at `(v,L)`, `m = L−v ≥ 3`, that "the
entire death automaton of P (rows, rhs, par, regen/DP status, positive-lift set,
dead-child set) is the exact copy of the automaton of S'", with the key proof step:

> "both coefficients vanish on every fiber with `w = 0 mod q` — which includes all
> fibers of the dichotomy classes `l = 0`, `k ≥ 1` (§3)."

**The parenthetical is false at k = 1.** For `val(l(S')) = 1` the fiber is
`w = e·t` with `t` a unit, hence `w = t_y·q + (t_x + t_y·q)e` with `t_{x,0} = 1`, so
`(w_x, w_y)_0 = (0, 1)` — `w_y` is **odd**. The extension coefficient
`y_0 + B_0 = w_{y,0} = 1` does **not** vanish, and the row multiset of P's death
system is **not** `2^{2v}` copies of S''s.

Exact counterexamples (reviewer engine `transport_rows_k1.c`, v2 with corrected
multiset accounting; all states enumerated):

| point | k=1 states | exact transport holds | fails |
|---|---|---|---|
| m=3, v=1 | 64 | 0 | **64/64** |
| m=4, v=1 | 1024 | 512 | **512** |
| m=5, v=1 | 16384 | 0 | **16384/16384** |
| m=3, v=2 | 64 | 0 | **64/64** |
| m=4, v=2 | 1024 | 512 | **512** |
| m=5, v=2 | 16384 | 0 | **16384/16384** |

(At m=4 exactly the `t_{y,0} = 0` half transports — the surviving flip form is
proportional to `t_{y,0}` there; at m=3 an additional `q^{2m−2}N(δ) = q^4·δ_x`
term reaches digit L=4, and at m=5 a further `w_{·,3}`-term contributes, so no
k=1 state transports at m=3,5.)

**Refined law (new, exact, 100% of all 34,944 k=1 states tested):** the flip on the
extension digits is governed by a balanced linear/quadratic form, so the P-multiset
is the *balanced pooled flip* of the S-multiset:

```text
mult_P(u, r) = 2^(2v−1) · ( mult_S(u, r) + mult_S(u, r⊕1) )     (k = 1)
```

Verified with zero deviations at all five points above (e.g. m=3, v=1, state
(1,0,0,2): S rows (u=3,r=0)×1, (u=3,r=1)×3 → P rows (u=3,r=0)×8, (u=3,r=1)×8).

**What survives, and why the counting theorem is unaffected:**

- **Status-level transport holds exactly**: DP/REGEN/zero status of P equals that of
  S' at every mid-valuation strip tested — 0 failures over 128 + 3072 + 57344 + 128 +
  3072 mid states at (m,v) = (3,1),(4,1),(5,1),(3,2),(4,2) (`transport_status.c`).
  At k=1 both parent and strip are zero-death (mid-immortal), as §3's rank-1
  constancy argument gives.
- The safe classes **l = 0 and k = 2..m−1 transport exactly, 100%**: 192/192 (m=3),
  1536/1536 (m=4), 36864/36864 (m=5), v=1 (`transport_rows_k1b.c`).
- Theorem F2 invokes Theorem E only for **regen parents (strips with l = 0)** and
  **canonical DP states (strips with k = m−1 ≥ 2)** — both in the safe regime, both
  now independently confirmed at m=3,4,5.
- The **val-0 class** also fails row transport (64/128 at m=3, 2048/2048 at m=4,
  16384/16384 at m=5), consistent with the note's own proof structure (mixed fiber
  bottoms), but inside the theorem-header's unconditional "every zero-filler P" scope.

Verdict: **BROKEN as stated** (row-exact claim at k=1 and k=0; header over-broad),
with the exact repair scope identified: row-exact transport holds precisely for
strips with `w ≡ 0 mod q` on the fiber (l = 0, k ≥ 2), status transport holds in
general, and nothing in Theorems C/D/F consumes the broken part. The note's machine
certificate (2176/2176) tested only graph/topflip strips, so the k=1 row claim was
never actually machine-verified by the campaign — the gap was real, and is now
filled with exact counterexamples plus the refined law.

### 2.3 Counting recursion and converse automaton theorem: SURVIVES (extended to width 7)

The note's two admitted unclosed boundary lemmas (Open-1: k=0 unit states zero-death
with no positive lift at general width; Open-2: canonical zero-filler exclusion) are
exactly where a hostile reader should push, since Theorem F is conditional on them.
The reviewer extended the machine base to **width 7**, which is beyond every census
in the note (theirs stop at L=6):

| (v, L=7) | regen even | dp even | expected 8^(m−1) | coset_ev | filler_ev | graph_ev | topflip_ev | lift_hist |
|---|---|---|---|---|---|---|---|---|
| (5,7) m=2 | 8 | 8 | 8 | 0 | 0 | 0 | 0 | all 8s |
| (4,7) m=3 | 64 | 64 | 64 | 0 | 0 | 0 | 0 | all 8s |
| (3,7) m=4 | 512 | 512 | 512 | 0 | 0 | 0 | 0 | all 8s |
| (2,7) m=5 | 4096 | 4096 | 4096 | 0 | 0 | 0 | 0 | all 8s |
| (1,7) m=6 | 32768 | 32768 | 32768 | 0 | 0 | 0 | 0 | all 8s |
| (0,7) unit | 262144 (=8^6) | 262144 (=8·32768) | 262144 | 0 | 0 | 0 | 0 | all 8s |

(family 5 at width 7 and family 4 at width 7 are populations the campaign has never
censused; the recursion links dp_even(v,7) = 8·regen_even(v,6) close against the
reviewer's own width-6 censuses for v=1,2 and the campaign's for v=3,4. All six
rows are completed reviewer measurements; at (0,7) the even/odd split is 65536 /
196608 = the same 1:3 as at (0,4),(0,5),(0,6), and all raw (unsplit) counters are
zero as well — at v=0 the odd-AB states satisfy the structural laws, as G11 §8
already observed at lower widths. Theorem D's
strip hyperplane law was additionally re-verified directly on sampled (3,7) regens
(8/8 positive lifts satisfying dd + beta·a + alpha·b + alpha·h = 1 + c_P, including
beta=1 instances whose lift sets contain dd=0 members — confirming that the
rank-1-hyperplane reading, not a dd=1 reading, is the correct direction law).)

**Open-1 at L=7 (the k=0 class, beyond the note's exhaustive L=4,5,6 base).** The
(0,7) unit-column `lxt` cross-tab (rows = val(l), l=0 last; columns
[consistent, regen, zero-no-child]):

```text
val0  [0, 0, 8388608]   val1 [0,0,4194304]  val2 [0,0,2097152]
val3  [0, 0, 1048576]   val4 [0,0,524288]   val5 [0,0,262144]
val6  [262144, 0, 0]    (k = L-1: all death-positive)
l=0   [0, 262144, 262144]
```

Every accepted val-0 unit state at width 7 — 8,388,608 of them — is zero-death with
no positive lift and is not consistent: **Open-1's mechanism holds at L = 7**,
extending the campaign's exhaustive verification (2048 + 32768 + 524288 states at
L = 4,5,6) by a factor of 16 in state count. The full dichotomy (death-positive iff
val(l) = L−1; regenerating iff l = 0; mid-valuation inert) is exact at width 7; no
mid-valuation state regenerates.

(0,7) and remaining cells: see the JSON artifact for the final completed values; the
(0,7) unit-column census additionally tests Open-1 at L=7 via the `lxt` cross-tab
(results below: Open-1 mechanism confirmed at L=7) and the count law
REGEN(0,7) = 8^6 = 262144, DP(0,7) = 8·REGEN(0,6) = 262144 — both exact.

Line-by-line proof audit of G11's algebra (all re-derived exactly):

- Theorem C twist: `gamma·sigma(gamma) = 1 + q^M` (M even; `+ q^{2M−1}` for M odd)
  — exact; fiber preservation `q^{M+k} = q^L ≡ 0`, obstruction flip by the bottom
  digit of `l` — exact; the extra `q^{2M−1}` term is killed at digit L since
  `2k−2M+1 < 0` for `M ≥ k+2`. Sound.
- k = L−1 case: `(t·sigma(t))_1 = t_{y,0}(t_{x,0}+1) = 0` for `t` unit — exact.
- Theorem D: `c_C = c_P + A_0(h+b) + B_0·a + [L=2]·a` with the K=2 term
  `q^{2L−2}N(a,b)` reaching digit L only at L=2 — re-derived, exact; the m-dependence
  of the coset law (m=2: `(1,1+beta,alpha,alpha)`; m≥3: `(1,beta,alpha,alpha)`) is
  forced by that term.
- Theorem B4 (kappa = shadow): eta-contributions cancel pairwise — re-derived, exact.
- Theorem F3 counting: bijection argument sound given F2 and zero-filler uniqueness.

**Verdict on Claim 2: the counting recursion and converse automaton theorem SURVIVE**
(proved-general modulo Open-1/Open-2 exactly as the note itself ledgered; machine
base now extended to width 7 by the reviewer). **Theorem E is BROKEN as stated** in
its row-exact breadth (§2.2), without consequence for the counting theorem.

---

## 3. Claim 3 — JOINT_LAYER_G4: SURVIVES

Reviewer engine `composition.c` (own digit-slot λ convention; interlaced↔slot
translation; B' implemented as a rank-one row toggle on row t−1 only), exhaustive
at L = 3, 4, 5, **6** (the note had only stratified sampling at L6) and L = 7 with
chiD restricted to multiples of 7 (all other axes exhaustive). Zero violations:

| check | L=6 (exhaustive) | L=7 (chiD ≡ 0 mod 7) |
|---|---|---|
| J0 (overall sign/magnitude) | 38.4M pts | 182,185,984 pts, 0 bad |
| J1 box law | 63,488 | 73,728, 0 bad |
| J2 staircase | 4,194,304 | 9,961,472, 0 bad |
| J3z half-sum | 422,864 | 749,856, 0 bad |
| J3f far | 42,284 | 49,140, 0 bad |
| J3b0 | 195,828 | 377,928, 0 bad |
| J3b1 sign law | 277,760 | 385,600, 0 bad |
| f0 = chiD_(t−1), inner | 0 bad | 0 bad |

The J3b1 case counts reproduce the note's exactly (1280 @ L4, 15616 @ L5, 277760 @ L6).

Proof audit (line by line, all algebra re-derived in exact char-2 arithmetic):

- **J3z (half-sum law)** — the genuinely new phenomenon (chiH = 0 regime, sign always
  +, magnitude `2^(2L−rp−t)`, one factor `2^t` below the generic staircase): the
  phi-ladder is unit-triangular with leading coefficient c_(r−1) = 1 (r ≥ 2t+1 under
  rp ≥ 1), the exponent is w-free, and the lx-sum collapse `2^t·[Bw = 0]` with B
  invertible gives the unique slice ly = beta with zero affine exponent. Every step
  checked; the regime hypothesis (chiH.N ≡ 0 on Box(rp), i.e. chiH = 0 or p0 < rp via
  J2's N_n = 0 for n < rp) is used correctly. The Remark (chiH ≠ 0 with p0 < rp
  coincides pointwise) is sound.
- **J3b0**: sign `(−1)^{chiH_rp·d_(2t−1)}` with d_(2t−1) = 0 for t ≥ 2 (digit above
  top) and d_1 = 1 for t = 1 — sound; domain r ≥ 2t correct.
- **J3b1**: the idempotence identity `u_1(1+u_0) = lx_(t−1)(1+ly_(t−1))` (gamma terms
  cancel since `u_0² = u_0`) — exact; invertibility of `B' = B + e_(t−1)e_(t−1)^T`
  via `det B' = det B·(1 + (B^{-1})_(t−1,t−1))` and `(B^{-1})_(t−1,t−1) = d_(2t−1) = 0`
  for t ≥ 2 — sound; the t = 1 singularity is correctly routed to the five-branch
  law. The one hand-waved step ("the completed-square value absorbs the gamma shift,
  no gamma term surviving") is backed by the note's all-gamma machine certification
  and by the reviewer's exhaustive L3–6 / sampled-L7 confirmation of the final
  formula with gamma varying over all chi; no gamma-dependence was found anywhere.
- **J1**: unit-triangularity of the box rows (row n = r−1−m has leading coefficient
  c_(r−1) = 1 at v_m; the parity-extra term c_(i+n+1) vanishes above the box since
  c_r = 0) — sound for exactly the claimed range m ≤ rp−1.
- **J2**: cascade margin inequality `2(p0−rp) ≤ (2L−rp)−2` from p0 ≤ L−1 — sound.
- **J3f**: partner-index bound (`m ≥ 2D'−2t ≥ 2t+2` in the far regime) — sound;
  the rp = 0 case correctly separated.
- **f0 = chiD_(t−1)**: labeled PROVED-FINITE by the note; the reviewer's exhaustive
  L3–6 and sampled L=7 data are consistent, and the reviewer found no algebraic
  proof either — the label is honest and stands.

**Verdict on Claim 3: SURVIVES.**

---

## 4. Hidden finite-extrapolation hunt — results

- **G17**: the note admits the 4→5 C7.1 exhaustification was sampled (1/37) and that
  the master identity is conditional on the ladder law. Both gaps were closed by the
  reviewer: ladder law verified against independent exact measures through the 6→7
  transition (two widths beyond the note's own base), and the master-identity chain
  re-derived exactly with rigorous (non-extrapolated) tails. No other hidden
  extrapolation found in G17's proof lines; the K=1 confinement argument consumes
  only exact census facts.
- **G11**: one genuine over-claim found — Theorem E's parenthetical class assertion
  (§2.2). Everything downstream of E uses only the safe regime. The two Open lemmas
  are honestly labeled; the reviewer's width-7 data extends their verification.
- **G4**: no hidden extrapolation found; the weakest proof step (J3b1 gamma
  absorption) is machine-covered at all tested configurations and independently
  re-confirmed here.

## 5. Ledger

**Proved-general (algebra re-derived by the reviewer and found sound):**
G17 stratum law (finite-L identity; inverse-limit statement as scoped); G17 K=1
confinement (given exact census facts); G11 Theorems A/B1–B4/C (l=0, 1≤k≤L−2 via the
twist, k=L−1)/D (incl. K=2 correction); G11 Theorem F modulo its two self-declared
Open lemmas; G4 J1, J2, J3z, J3f, J3b0, J3b1 (final formulas; J3b1's absorption step
machine-covered at L3–7).

**Proved-finite (exact, reviewer's own engines):**
stratum law L2–13; Walsh lemmas v2–9; ladder law through 6→7; split identity L2–6;
identity chain (exact, with rigorous tails); 1→2 re-acceptance census (21/128, unit
parent, 8 states / 12 witness pairs); G11 censuses at width 7 for v=1..5 (new
populations) + regression at 9 campaign points; G11 Theorem E counterexample census
(18,560 k=1 states + val-0 classes, refined law 100%); status transport 0/66,744
mid-state failures; G4 all checks exhaustive L3–6 and chiD-sampled L=7.

**Open (unchanged by this review, except as noted):**
G11 Open-1 (k=0 at general width; reviewer extends verification to L=7), Open-2
(zero-filler at general width; likewise), Open-3 (odd-AB artifact counts, no law),
Open-4 (inherited); G4 f0 = chiD_(t−1) algebraic proof; the unit-campaign input
`A_{0,inf} = 16/31` (consumed, not re-verified).

**New negative knowledge added by this review:**
1. G11 Theorem E's row-exact transport is **false at k=1** (and val-0): exact
   counterexamples at (m,v) = (3,1),(4,1),(5,1),(3,2),(4,2); the note's claim that
   `w ≡ 0 mod q` covers "all dichotomy classes l=0, k≥1" is wrong at k=1
   (`w_{y,0} = 1`). Repair: restrict the row-exact claim to fibers with
   `w ≡ 0 mod q` (l=0, k≥2); status-level transport remains true and is what
   Theorem F consumes.
2. Refined exact law at k=1: `mult_P(u,r) = 2^(2v−1)(mult_S(u,r) + mult_S(u,r⊕1))`
   (balanced pooled flip), 100% of states tested.
3. G17's "12 re-accepted children" counts (state, witness) pairs; the distinct
   child-state count is 8. Mass 21/128 unaffected.
4. The campaign's structural failure counters are canonical-class (even-AB)
   statements; applied to odd-AB artifact states they fire identically to the
   odd-artifact populations (filler_fail = dp_odd + regen_odd exactly at (5,7),
   coset_fail = regen_odd exactly at (4,7),(5,7)) — worth one sentence in G11 §7.

## 6. Reviewer machine-check inventory (all exact; scratch `~/scratch/wave7_hostile/`)

`measure.c` (exact mu_L L2–7, strata, A-values; `__int128` totals), `strata_law.c`
(L2–13), `check_identities.py` (Fraction-exact chain), `brute.c`/`cmp2–4.c`
(validation tooling), `census12.c` (2^28 config 1→2 census), `census7.c` (+`_ev`
counters; regression-matched to G11's table), `transport_status.c`, 
`transport_rows_k1.c`/`_k1b.c`, `composition.c` (L3–7). JSON mirror:
`results/wave7_hostile_review.json`.
