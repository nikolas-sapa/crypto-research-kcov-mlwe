# Hostile review of Theorem B1 and AGENT_BOUNDARY_CONTROL.md

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Target: `notes/kcov3/AGENT_BOUNDARY_CONTROL.md` + `results/agent_boundary_control.json`
(Theorem B1 rescue dichotomy, Corollary B1.1, Theorem B2 finite boundary control).
Machine-readable twin: `results/b1_hostile_review.json`.

**Method.** All checker code in this review was written from scratch in
`~/scratch/b1_hostile/` (`mylib.py`, `check_controls.py`, `sweep_l234.py`,
`sweep.c`, `verify_transitions.py`, `verify_partition.py`,
`final_checks.py`) from the documented conventions of
`AGENT_FIBER_REDUCTION.md` §0 (`N_L = x^2 + qxy + qy^2`,
`F_L = D + H·N_L + q(Ay+Bx)`, witness fiber, child digits `(dd,a,b,h)` at
`(L, L-1, L-1, L)`, extension digits `e` at position `L-1`) and the deathinfo
semantics as restated in the reviewed note. Nothing was imported from
`~/scratch/agent_boundary/`; the reviewed agent's checker was read only to
pin down the *semantics* of `deathinfo` (the e=0-only linear system), which
the reviewed note states in prose. The Python and C implementations were
cross-validated against each other at L=2,3,4 (identical aggregates) before
the C code was trusted at L=5,6. All arithmetic is exact (integers / GF(2)).

**Verdict summary.** I attempted to break Theorem B1 by independent
re-derivation, by exhaustive recomputation at the audited widths, and by
exhaustive search for counterexamples at widths the agent did not enumerate
(full L=5 and L=6 sweeps, 2.06M accepted states vs the agent's 8,530).
**No counterexample exists at any tested width.** The dichotomy, its two
supporting digit lemmas, and Corollary B1.1 all SURVIVE; the corollary is
genuinely algebraic at every width (it does not lean on exhaustion). Two
minor documentation hazards were found (Section 6); neither is an error.

---

## 1. Independent re-derivation of the dichotomy (general L)

I re-derived B1(1)–(2) by hand, independently of the reviewed note, before
running any machine check. Result: **the digit-index arguments are correct
at every L ≥ 2**, with exactly one width-sensitivity, which the reviewed
note has already isolated.

**B1(1), low-bit lemma.** For a child `S'` of `S` (new digits `dd` at bit `L`,
`a,b` at bit `L-1`, `h` at bit `L`) and a witness lift `w^e` (digits `e` at
position `L-1`):
- `D`: `dd` sits at bit `L` — no contribution below `L`.
- `H·N`: over F2, `x^2 = Σ x_i t^{2i}` (cross terms cancel in characteristic
  2), so the new digits enter `N` only through (i) `x_{L-1} t^{2L-2}`,
  (ii) `y_{L-1} t^{2L-2}` scaled by `q` → `t^{2L-1}`, (iii) `2x'y'` terms
  `x_{L-1}y_j`, `x_jy_{L-1}` at degrees `L+j+1 ≥ L`. All are at degree `≥ L`,
  hence `H·N(z') ≡ H·N(z) (mod t^L)` independent of `e` and `h`.
- `q(A'y+B'x)`: new digits enter `A'y+B'x` at degree `≥ L-1`; the `q` shift
  pushes them to `≥ L`.
So bits `0..L-1` of `F_{L+1}(S'; w^e)` equal `F_L(S; w) = 0`, independent of
`e, dd, a, b, h`. Applied to an *arbitrary* `z' ∈ R_L^2` (not only lifts),
the same identity shows a witness of `S'` must truncate into `W_L(S)` — the
converse direction used by B1(3) but not explicitly stated in the reviewed
proof. My machine check covers all `z'`, closing that gap (Section 3).

**B1(2), bit-L linearity.** Extracting bit `L`:
- `dd → 1`; `a → y_0`, `b → x_0` (the `t^{L-1}` coefficients of `A'y`, `B'x`);
  `h → N_0(w) = x_0` (bit 0 of the norm is `x_0`, verified against the ANF).
- New-digit norm terms at degree exactly `L`: from `2x'y'`, `e_x y_0 + e_y x_0`
  (general `L`); from `x'^2`, the diagonal `x_{L-1} t^{2L-2}` reaches bit `L`
  **iff `L = 2`**, giving the extra `e_x` — precisely the reviewed note's
  corrected `C_x = H_0(1 ⊕ y_0) ⊕ B_0` at `L = 2`. No correction to `C_y`
  (the `y'` diagonal is `q`-scaled, landing at `2L-1 ≥ L+1`).
- Combined with the polar `e`-terms `B_0 e_x + A_0 e_y`:
  `C(w) = (H_0 y_0 ⊕ B_0, H_0 x_0 ⊕ A_0)` for `L ≥ 3`. ✓
- I separately verified the norm ANF `N_n = v_n ⊕ ⊕_{i+j=2n-1, i<j} v_i v_j`
  (interlaced digits) on 3000 random witnesses at all bits up to width 6 —
  0 mismatches. This ANF is the foundation of Lemma D in
  `AGENT_FIBER_REDUCTION.md`; the `K=2` exception flagged there ("step 5
  fails for x") is exactly the `x'^2` diagonal above.

**B1(3), dichotomy.** With the affine form
`[F_{L+1}(S'; w^e)]_L = r00(w) ⊕ u(w)·(dd,a,b,h) ⊕ C(w)·e`, the argument is
airtight: if some witness has `C(w) ≠ 0`, `e ↦ C(w)·e` is surjective and
*every* child is accepted (dead set empty); if all witnesses are aligned,
the dead set — children whose full fiber at `L+1` is empty — equals the
solution set of the e=0-only linear system, as a *set* (not merely in
count). Note an inconsistent e=0 system forces the empty dead set
(`deathinfo = 0`), consistent with the reviewed semantics.

## 2. Exhaustive verification at the audited widths (L = 2, 3, 4)

My own sweep over **all** states (not only accepted ones) at L = 2, 3, 4:

| L | accepted | witnesses | B1(1) violations (all children × all z') | affine-form failures | closed-vs-operational C | predictor set mismatches (hidden/partial/excess) |
|---|---|---|---|---|---|---|
| 2 | 38 | 64 | 0 | 0 | 0 | 0/0/0 |
| 3 | 534 | 2 048 | 0 | 0 | 0 | 0/0/0 |
| 4 | 7 958 | 65 536 | 0 | 0 | 0 | 0/0/0 |

All claimed counts reproduce exactly: accepted 38/534/7958; e=0-model
mispredictions 26/112/384 decomposing as (L2) 8 `unit_companion`
(exact-inverse-base members) + 8 `unit_exceptional` + 10 `oddab_artifact`,
(L3) 64 `unit_exceptional` + 48 `oddab_artifact`, (L4) 384 `oddab_artifact`;
every misprediction has predicted > 0 and actual = 0; zero hidden deaths,
zero partial mismatches, zero actual ⊃ model violations. The predictor match
is at **set level** (16-bit dead-set identity), stronger than the count-level
claim in the reviewed note. The L3 exceptional census reproduces exactly:
64 states, all death-probability exactly 1/4, fiber size exactly 4, exactly
two bottom digit pairs each, actual dead set empty.

## 3. Counterexample hunt at the unaudited widths (L = 5, 6)

This is the review's main addition. The reviewed agent was mass-exact only
at precisions 2–4 and count-only at 4→5; nothing at L=5/L=6 states was
enumerated. My C sweeper (`sweep.c`) exhaustively processes **every** state
at precision L (parent fibers over all `2^{2L-2}` candidates from scratch;
child fibers over all `2^{2L}` candidates from scratch — no lift assumption),
checking B1(1) for all children × all `z' ∈ R_L^2`, the full affine form for
all witnesses × 16 children × 4 e, and the set-level dichotomy.

| L | states swept | accepted | witnesses | B1(1) violations | affine failures | C closed-vs-op | predictor set mismatches |
|---|---|---|---|---|---|---|---|
| 5 | 262 144 | 122 646 | 2 097 152 | 0 | 0 | 0 | 0/0/0 |
| 6 | 4 194 304 | 1 924 886 | 67 108 864 | 0 | 0 | 0 | 0/0/0 |

**No counterexample at L=5 or L=6.** Specifically:
- **Corollary B1.1 target class:** every accepted oddAB `v ≥ 1` state has
  zero actual dead children (exhaustive, full child fibers): counts by
  valuation — L5: v2 512, v3 768, v4 384, v5 384 (2 048 states);
  L6: v3 6 144, v4 3 072, v5 1 536, v6 1 536 (12 288 states); total dead
  children 0 at every valuation. (Observation, not claimed by the reviewed
  note: no v1 oddab artifacts exist at L ≥ 3; v1 appears only at L2.)
- **H=0 boundary:** `deep_h0_even` fiber-active states at L5: 439 (only
  `(0,0,0,0)` death-positive, model-exact 1/8, dead bits `{1,13}`); at L6:
  3 511 (same shape). H=0 oddAB states (L5: 3 072, L6: 24 576 accepted) are
  all rescued — zero dead children — as the corollary predicts
  (`C = (B_0, A_0) ≠ 0` since `H_0 = 0`).
- **Width-cutoff question (agent: open beyond L4):** the `unit_exceptional`
  class is again **empty at L5 and at L6**. Death-positive unit states:
  4 096 at L5 and 32 768 at L6, all inverse-graph companions with
  model-exact death 8/16. This narrows the open question of the reviewed
  note §3/§6.3 from "does it reappear at some L ≥ 5" to "some L ≥ 7".
- The e=0-only model never under-predicts at any tested width (zero hidden
  deaths at L=2..6): the misprediction mechanism is exclusively phantom
  death (predicted > 0, actual = 0), exactly as B1 asserts.

## 4. Is Corollary B1.1 algebraic or exhaustion-bred? (task item 3)

**Algebraic — genuinely, at every width.** The inference chain is:
`v ≥ 1 ⇒ H_0 = 0 ⇒ C(w) = (B_0, A_0)` *for every* fiber witness `w`,
independently of `w` (both components of `C(w)` drop their `H_0`-dependent
term; at L=2 the corrected `C_x = H_0(1 ⊕ y_0) ⊕ B_0 = B_0` likewise). So if
`(A_0, B_0) ≠ (0,0)` then *no* fiber witness is aligned, and B1(3) — a
general-L statement — kills every child. Zero dead children forces zero
dead mass, since dead mass is a sum of nonnegative child masses over an
empty set. The only general-width inputs are B1(1)–(2), which I re-derived
by hand above (finite algebraic identities in the digit indices, valid for
all L; the ANF checked computationally to width 6) — **not** any exhaustion.
The exhaustive L=2..6 sweeps corroborate but are not load-bearing.

Residual honesty caveats (inherited, not new):
1. "Death mass" means dead-children mass under the cylinder measure model
   (`work/dist4_measure.pkl` lineage). Zero dead children ⇒ zero death mass
   in any nonnegative mass assignment, so the corollary is robust to the
   measure's provenance; but the *accounting* claims of Theorem B2 (below)
   remain tied to that measure model.
2. The corollary is about accepted states only; unaccepted parents' dead
   children are handled by the (separately verified) no-orphan flow identity.
3. The corollary's phrase "at every width L ≥ 3" plus the L=2 remark is
   correct; nothing blocks L=2 (corrected `C_x = B_0`).

## 5. Reproduction of the reviewed JSON's controls and accounting (task item 4)

All reproduced under my own code, exactly:

| claim | reviewed value | my value |
|---|---|---|
| `dist4_measure.pkl` sha256 | `cb4988be…b9b4256` | identical |
| totals L2/L3/L4 | `2^28`, `2^42`, `2^56` | identical |
| measure rebuilds L2, L3 vs prior pickles | bit-identical | bit-identical (my own rebuild too) |
| cylinder projection 3→2 / 4→3 | 64/64, 1024/1024 exact | 0 mismatches |
| stratum masses `2^-(v+1)`, `2^-L` at v=L | pass at L2–4 | pass at L2–4, exact fractions |
| L3 unit census | 128 = 64 companions (1/2, single bottom pair) + 64 exceptional (1/4, fiber 4, two bottom pairs) | reproduced exactly |
| L4 unit exceptional | empty (512/512 companions) | reproduced; also empty at L5, L6 |
| class masses §2.1 (all rows, L2–L4) | e.g. oddab 5/32, 3/64, 3/128; exceptional 17/128, 17/256; deep 9/512, 505/65536, 31737/8388608; births 1/32, 9/4096, 73/524288; companions 1/4, 1/16 | all identical |
| oddab uniform-mass property | exactly uniform at L2–4 | reproduced (count × `total/2^{4L-2}`) |
| 2→3 / 3→4 dead masses §4.1 | companion 273804165120 (255/2048), birth 34091302912 (127/4096), deep-in-stratum 4764729344 (71/8192), canonical-v1 281337537757184 (2047/131072), birth-3→4 39548058861568 (1151/262144), deep-3→4 5007931867136 (583/524288) | all identical; conditionals equal law `d(v,L)` exactly on the carrying class, 0 elsewhere |
| law `d(0,L) = (2^{4L}-1)/2^{5L+1}`, `d(v,L) = ((8^v-1)/7)2^{-L-5v+2} − 2^{-(5L+v+1)}` | 7/7 checks | reproduced (all carrying rows match) |
| measure-flow identities | 9/9 | 9/9, and separately: accepted-children-of-unaccepted-parents mass = 0 at every stratum (the identity's actual content) |
| deep state | death 1/8; mass ratios 9/8, 73/64, 585/512; dead bits {1,13} | reproduced at L2–L4 |
| H=0 next-digit split | equal mass / equal accepted mass | exact at 2→3 and 3→4 (e.g. 38654705664 = 38654705664) |
| K=2 strip cells | 256/1024 naive failures, 0 corrected | 256/1024, 0 corrected, 0 direct-obstruction failures over all 1024 cells |
| 4→5 count-only | births 4 dead patterns + 4 death-positive children each; oddab 384 states 0 actual vs 1536 predicted; deep dead bits {1,13} | all identical |
| L4 artifact forward closure §6.5 | 512/768/768 death-positive children at L5 (parent v2/v3/v4) | reproduced exactly |

## 6. Issues found (none fatal)

1. **§4.1 deep rows under-count the deep state's dead children.** The rows
   "deep_h0_even … dead mass 4764729344 (2→3), 5007931867136 (3→4)" list
   only the dead child that stays in stratum `v = L`; the deep state
   `(0,0,0,0)` actually has **two** dead children (bits `{1,13}`, i.e.
   `(0,0,0,q^L)` in the newborn stratum `L+1` and `(0,0,q^{L-1},q^L)` in
   stratum `L`), of equal mass. The newborn twin is recorded separately in
   §4.3, and the per-stratum "entire stratum loss" attributions are correct
   as stated — but read as a state-total, the §4.1 figures are half the
   truth. Documentation hazard only; my stratum-partitioned recomputation
   confirms every number the note does claim.
2. **B1(3)'s proof needs the converse of B1(1).** "Width-L witnesses are
   exactly extensions `w^e` of parent-fiber witnesses" requires that a
   child witness truncates to a *parent-fiber* witness; the reviewed proof
   of (1) is phrased for lifts of fiber witnesses only. The gap is closed
   by the same low-bit identity applied to arbitrary `z' ∈ R_L^2`, which my
   machine check verifies exhaustively at L=2..6 (0 violations in
   2 056 062 accepted states × 16 children × all `z'`). One sentence would
   fix the written proof.
3. **Minor:** the reviewed note's §2.2 table header says "model
   mispredictions" 26/112/384 for the e=0-only model, while the abstract
   level text sometimes says "the mispredicted sets" without qualifying the
   predictor; harmless since §6.2 states the distinction explicitly.

## 7. Verdict ledger

**SURVIVES (proved-general, independently re-derived + machine-verified
exhaustively at L=2..6):**
- Theorem B1(1) low-bit lemma (all L ≥ 2), incl. the arbitrary-`z'` converse;
- Theorem B1(2) bit-L linearity, coefficient row `(1, y_0, x_0, x_0)`, and
  closed-form `C(w)` with the `L=2` correction `C_x = H_0(1⊕y_0) ⊕ B_0`;
- Theorem B1(3) rescue dichotomy, as a **set** identity;
- Corollary B1.1 (zero actual death mass of accepted oddAB `v ≥ 1` states at
  every width, including `L=2`) — algebraic, not exhaustion-dependent;
- the K=2 strip correction `U_0·e_x` (absorbing all 256 naive cell failures).

**SURVIVES as proved-finite (exactly reproduced under my own code):** all
censuses, masses, dead-mass attributions, law-`d(v,L)` matches, flow
identities, projection and stratum controls, K=2 strip-cell counts, deep/birth
absorption, H=0 split, 4→5 count-only claims, artifact forward closure.

**NEW FACTS established by this review (beyond the reviewed artifact):**
- exhaustive set-level dichotomy verification at L=5 (122 646 accepted
  states) and L=6 (1 924 886 accepted states) — zero mismatches, zero hidden
  deaths, zero partial/any-kind violations;
- `unit_exceptional` class empty at L5 and L6 (agent knew only L4; open
  question narrowed to L ≥ 7);
- complete L5/L6 oddab valuation censuses (2 048 and 12 288 states, all
  inert); L5/L6 deep `H=0` censuses (439 / 3 511 fiber-active, only
  `(0,0,0,0)` death-positive, dead bits `{1,13}`);
- norm ANF identity verified computationally (3000 witnesses, all bits ≤
  width 6) — 0 mismatches;
- accepted all-even count at L5 = 7 958 = accepted count at L4 (fourfold
  fiber law cross-check, direct computation).

**BROKEN:** nothing. No counterexample was found at any tested width
(L = 2..6, all ~4.5M states, ~69.3M witness analyses, ~4.4B affine-form
residual checks — all exact).

**Still open (unchanged or narrowed):** general-width census classification
of the boundary classes; unit-exceptional reappearance for L ≥ 7; the K=1
strip boundary (structurally uncontrolled, zero measured recursion impact —
not re-audited here beyond the cited fiber-reduction data); the mass law at
4→5 and beyond as a *mass* statement (delegated by the reviewed note to
`results/invlim2_critical_ladder.json` — outside this review's scope);
countable additivity of the inverse limit.

**Integrity boundary.** This review certifies Theorem B1, Corollary B1.1, and
the finite accounting of the reviewed artifact against the stated model
semantics. It does not independently re-derive the `dist4` measure
construction from the chain model (treated as campaign data, verified
internally: sha, totals, projections, stratum laws, rebuild-identity), and it
makes no inverse-limit or cryptographic claim.
