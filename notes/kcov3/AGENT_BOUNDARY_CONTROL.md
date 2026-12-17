# Agent boundary control: exact mass accounting of recursion boundary-exception classes (Lemma L4)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Machine-readable artifact: `results/agent_boundary_control.json` (top-level boolean
`all_exact_checks_pass: true`; every number below is an exact integer or exact
fraction from that artifact).

## 0. What this note does and does not prove

Lemma L4 of `INVLIM2_CONDITIONAL_PROOF.md` asserts that the boundary-exception
classes of the critical-state recursion — the precision-3 exceptional
death-positive class, the deep `H=0` degenerate class, the width-1 doubled
births, the strip-boundary failures at target precision `K=1` and `K=2`, and any
state whose refinement deviates from the inverse-companion law — contribute
exactly zero or exactly accounted mass to the chain recursion. This note
enumerates every such class exactly at precisions 2, 3, 4 (with a count-only
extension to the 4→5 transition), accounts each class's exact mass contribution
at strata `v=1,2,3`, and proves a digit-level dichotomy (Theorem B1) that
explains the zero-mass classes algebraically.

**Proved here:** a finite boundary-control theorem (Theorem B2), exact at
precisions 2–4, plus one draft-grade general-width lemma (Theorem B1) with
exhaustive machine verification at L=2,3,4.
**Not proved here:** any general-width boundary theorem, the general-width
census classification of the artifact classes, or countable additivity of the
inverse limit. The K=1 strip boundary remains genuinely uncontrolled
(negative knowledge, Section 6).

Conventions are those of `AGENT_FIBER_REDUCTION.md` §0: carryless arithmetic in
`R_L = F2[t]/(t^L)` with `q=t=2`; state `S=(H,A,B,D)` with `H,D in R_L`,
`A,B in R_{L-1}`; witness `z=(x,y) in R_{L-1}^2`; residual
`F_L(S;z) = D + H·N_L(z) + q(Ay+Bx)`; accepted = nonempty witness fiber;
`deathinfo(S,L)` = the e=0-only linear-system death predictor of the existing
code; `v = v_q(H)` with `v_q(0) = L`.

## 1. Controls (all reproduced exactly in this run)

| control | result |
|---|---|
| measure cache `work/dist4_measure.pkl` | sha256 `cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256`; total exactly `2^56` |
| totals | L2 = `2^28`, L3 = `2^42`, L4 = `2^56`, exact |
| measure rebuilds (L2, L3) | bit-identical to the prior session pickles `~/scratch/agent_boundary/measure{2,3}.pkl` |
| cylinder projection 3→2 | 64/64 positions exact at scale `2^14`, 0 mismatches |
| cylinder projection 4→3 | 1024/1024 positions exact at scale `2^14`, 0 mismatches |
| stratum masses `P(v_q(H)=v)` | exactly `2^-(v+1)` for `v<L` and exactly `2^-L` for `v=L` (the `H=0` finite boundary), at L2, L3, L4 — all pass |
| L3 unit artifact census | 128 death-positive unit states = 64 inverse-graph top companions (death prob exactly 1/2) + 64 exceptional boundary states (death prob exactly 1/4, fiber size exactly 4, two bottom digit pairs each) — reproduced |

The projection controls tie the freshly rebuilt L2/L3 measures to the cached L4
measure before any new computation is trusted, as required.

## 2. The five boundary-exception classes, exactly

Classes are defined on accepted states (a state's class is fixed at its own
precision; `top = q^(L-1)`, `invbase = H^{-1}N(A,B)`):

- `birth_doubled`: `H = q^(L-1), A=B=0, D in {0, q^(L-1)}` (the collapsed birth pair at `v=L-1`);
- `deep_h0_even`: `H=0, A,B even`, fiber-active (the deep `H=0` boundary; only `(0,0,0,0)` is death-positive);
- `unit_companion`: `v=0`, death-positive, `D in {invbase, invbase ^ top}`;
- `unit_exceptional`: `v=0`, death-positive, otherwise;
- `oddab_artifact`: `v>=1`, death-positive, `A` or `B` odd;
- `canonical`: every other accepted state.

### 2.1 Exact censuses and masses

Accepted states swept: 38 at L2, 534 at L3, 7958 at L4 (the L4 count
independently corroborates the fourfold fiber law: it equals the accepted
all-even count at L5, 7958, recorded in `AGENT_FIBER_REDUCTION.md` §5).

| L | class | states | class mass (integer) | mass fraction of total |
|---|---|---|---|---|
| 2 | birth_doubled | 2 | 8388608 | 1/32 |
| 2 | deep_h0_even | 1 | 4718592 | 9/512 |
| 2 | unit_companion | 16 | 67108864 | 1/4 |
| 2 | unit_exceptional | 8 | 35651584 | 17/128 |
| 2 | oddab_artifact | 10 (v1: 4, v2: 6) | 41943040 | 5/32 |
| 3 | birth_doubled | 2 | 9663676416 | 9/4096 |
| 3 | deep_h0_even | 7 | 33889976320 | 505/65536 |
| 3 | unit_companion | 64 | 274877906944 | 1/16 |
| 3 | unit_exceptional | 64 | 292057776128 | 17/256 |
| 3 | oddab_artifact | 48 (v2: 24, v3: 24) | 206158430208 | 3/64 |
| 4 | birth_doubled | 2 | 10033043603456 | 73/524288 |
| 4 | deep_h0_even | 55 | 272618754146304 | 31737/8388608 |
| 4 | unit_companion | 512 | — (clean population) | — |
| 4 | unit_exceptional | 0 | 0 | class empty |
| 4 | oddab_artifact | 384 (v2: 192, v3: 96, v4: 96) | 1688849860263936 | 3/128 |

All `oddab_artifact` classes carry **exactly uniform** state mass (integer mass
= count × total/2^(4L-2), the uniform per-state mass), verified exactly at L2,
L3, L4. The unit exceptional class is nonempty at L≤3 and **empty at L4** (all
512 death-positive unit states at L4 are top companions, 0 exceptions) — the
known width cutoff, here confirmed by exhaustion on the full L4 state space.

### 2.2 Refinement behavior: the exhaustive deviation sweep

For every accepted state at L ∈ {2,3,4} this audit computed, with exact integer
arithmetic: the fiber, the e=0-only model death prediction (deathinfo), the
literal 4-extension rescue status of every fiber witness (Section 3), and the
actual dead children among the 16 lifts (mass-exact at L=2,3; count-only at L=4).

| L | accepted | model mispredictions | hidden deaths (model 0, actual >0) | partial mismatches (0 < actual < model) | actual ⊄ model violations |
|---|---|---|---|---|---|
| 2 | 38 | 26 | 0 | 0 | 0 |
| 3 | 534 | 112 | 0 | 0 | 0 |
| 4 | 7958 | 384 | 0 | 0 | 0 |

The mispredicted sets decompose exactly as:
- L2: 26 = 16 unit (8 `unit_exceptional` + 8 `exact_inverse_base`-predicted-positive) + 10 `oddab_artifact`;
- L3: 112 = 64 `unit_exceptional` + 48 `oddab_artifact`;
- L4: 384 = 384 `oddab_artifact`.

Every misprediction has predicted > 0 and **actual = 0**: no boundary class ever
actually dies within the measured range, and no non-boundary state ever
mispredicts. This is the exhaustive form of "no uncounted mass leaks": the
actual death mass of every boundary class below is exactly zero.

## 3. Theorem B1 (rescue dichotomy) — the digit-level mechanism

**Theorem B1.** Let `S` be accepted at precision `L ≥ 2` with witness fiber
`W_L(S)`, and let the 16 children of `S` be the states with new digits
`(dd, a, b, h)` at positions `(L, L-1, L-1, L)`. For a witness `w = (x,y) ∈
W_L(S)` and `e = (e_x, e_y) ∈ F2^2` write `w^e` for the width-`L` extension
(digits at position `L-1`). Then:

1. **(Low-bit lemma)** For every child `S'` and every `w ∈ W_L(S)`, the bits
   `0..L-1` of `F_{L+1}(S'; w^e)` are independent of `e` and of `(dd,a,b,h)`,
   and equal `F_L(S; w) = 0`. Digit reason: the extension digits
   `v_{2L-2}=x_{L-1}, v_{2L-1}=y_{L-1}` first enter norm bits `≥ L` (pair index
   bound `i+j = 2n-1` forces `n ≥ L` for either new index); the child digits
   `a,b` at position `L-1` reach bit `n` only through the shifted polar term
   `q·(A'y+B'x)`, i.e. at bit `≥ L`; `dd` sits at bit `L` and `h` at bit `L`.
2. **(Bit-L linearity)** The bit-`L` residual is affine in the child digits
   with coefficient vector `(1, y_0, x_0, N_0(w)) = (1, y_0, x_0, x_0)` for
   `(dd, a, b, h)` — note the `b` and `h` columns coincide, since
   `N_0(w) = x_0` — and affine in `e` with
   `C(w) = (C_x, C_y) = (H_0·y_0 ⊕ B_0, H_0·x_0 ⊕ A_0)` for `L ≥ 3`, and
   `C_x = H_0·(1 ⊕ y_0) ⊕ B_0` at `L = 2` (the `K=2` correction of Lemma D:
   the new digit `x_{L-1}` enters `N_L` also through its own linear term).
3. **(Dichotomy)** Call `w` *aligned* if `C(w) = (0,0)`. Then:
   - if **every** `w ∈ W_L(S)` is aligned, the dead children of `S` are exactly
     the solution set of the e=0-only linear system (the deathinfo prediction);
   - if **some** `w ∈ W_L(S)` is not aligned, then `e ↦ C(w)·e` is surjective
     on `F2`, so for **every** child pattern there is an `e` with bit-`L`
     residual `0`; hence **every** child is accepted and the actual dead set is
     **empty**.

*Proof.* (1) and (2) are the digit-index computations displayed; (3) is the
surjectivity argument: acceptance of a child means some width-`L` witness kills
the residual, width-`L` witnesses are exactly extensions `w^e` of parent-fiber
witnesses by (1), and a non-aligned witness rescues every child. ∎

**Machine verification (exact, zero mismatches).** Defining alignment
operationally (witness aligned iff its bit-`L` residual is identical for all
four `e`), the dichotomy's predictor — `0` if any witness is non-aligned, else
the e=0 system count — matched the actual dead-children count for **all 38 +
534 + 7958 = 8530 accepted states** at L=2,3,4, with zero mismatches, zero
hidden deaths, zero partial mismatches.

**Corollary B1.1 (general width, draft grade).** At every `L ≥ 3`, an accepted
state with `v ≥ 1` and `(A_0, B_0) ≠ (0,0)` has `C(w) = (B_0, A_0) ≠ (0,0)` for
every fiber witness (since `H_0 = 0`), hence **actual death mass exactly 0 at
every width**: the entire `oddab_artifact` family is inert by algebra, not only
by exhaustion. (At `L = 2` the same holds with the corrected `C_x = B_0`.)
Equally, a unit state whose fiber contains a witness with
`(x_0, y_0) ≠ (A_0, B_0)` is rescued. Whether every death-positive unit state at
general width has a bottom-aligned fiber — i.e. whether the exceptional unit
class stays empty for `L ≥ 4` — is exactly the open width-cutoff question of
Lemma L1 and is **not** resolved here.

## 4. Theorem B2 (finite boundary control) — statement and exact accounting

**Theorem B2 (exact, finite).** At the transitions 2→3 and 3→4 (mass-exact)
and 4→5 (count-only), for every stratum `v ≤ L` the measured conditional loss
`d(v, L→L+1) = A_v(L) − A_v(L+1)` equals the closed form
`d(0,L) = (2^{4L}-1)/2^{5L+1}`, `d(v,L) = ((8^v-1)/7)·2^{-L-5v+2} − 2^{-(5L+v+1)}`
exactly (7/7 checks), the measure-flow identity
`stratum-v mass at L+1 = accepted-v + dead children of accepted parents (child-v=v) + children of unaccepted parents (child-v=v)`
holds exactly at every `v ≤ L+1` (9/9 checks — which also proves no child of an
unaccepted parent is ever accepted), and each boundary class contributes as
follows. Hence no unaccounted mass leaks through any boundary exception at the
measured precisions.

### 4.1 Per-class exact contributions (conditional loss within stratum v)

**2→3 transition** (upper total `2^42`; conditional = dead-mass fraction × `2^{v+1}`):

| stratum v | carrier | class | dead mass (integer) | conditional | law `d(v,2)` | status |
|---|---|---|---|---|---|---|
| 1 | the doubled birth pair | birth_doubled | 34091302912 | 127/4096 | 127/4096 | **absorbed exactly** (carries the entire stratum loss) |
| 1 | oddab artifacts (4 states) | oddab_artifact | 0 | 0 | — | **exactly zero** |
| 2 | deep state (0,0,0,0) | deep_h0_even | 4764729344 | 71/8192 | 71/8192 | **absorbed exactly** (entire stratum loss) |
| 2 | H=0 oddAB artifacts (6 states) | oddab_artifact | 0 | 0 | — | **exactly zero** |
| 0 | 16 unit companions | unit_companion | 273804165120 | 255/2048 | 255/2048 | law-exact (general mechanism) |
| 0 | 8 unit exceptional | unit_exceptional | 0 | 0 | — | **exactly zero** |

**3→4 transition** (upper total `2^56`):

| stratum v | carrier | class | dead mass (integer) | conditional | law `d(v,3)` | status |
|---|---|---|---|---|---|---|
| 1 | 8 canonical v1 states (children of the L2 births) | canonical | 281337537757184 | 2047/131072 | 2047/131072 | law-exact |
| 2 | the doubled birth pair | birth_doubled | 39548058861568 | 1151/262144 | 1151/262144 | **absorbed exactly** (entire stratum loss) |
| 2 | oddab artifacts (24 states) | oddab_artifact | 0 | 0 | — | **exactly zero** |
| 3 | deep state (0,0,0,0) | deep_h0_even | 5007931867136 | 583/524288 | 583/524288 | **absorbed exactly** (entire stratum loss) |
| 3 | H=0 oddAB artifacts (24 states) | oddab_artifact | 0 | 0 | — | **exactly zero** |
| 0 | 64 unit companions | unit_companion | 2251250057871360 | 4095/65536 | 4095/65536 | law-exact |
| 0 | 64 unit exceptional | unit_exceptional | 0 | 0 | — | **exactly zero** |

**4→5 transition (count-only; no L5 measure exists at 2^70 states).** The two
L4 births have exactly 4 dead patterns each (8 total) and 4 death-positive
children each (death prob 1/2); the 384 oddab artifacts have 0 actual dead
patterns against 1536 predicted; the deep state has dead bits `{1,13}` against
prediction 2, exact. Consistent with the mass-exact picture; the mass law at
4→5 rests on the exact rows of `results/invlim2_critical_ladder.json`.

### 4.2 Verdicts

| class | verdict |
|---|---|
| (a) exceptional death-positive states at L3 (64 unit states) | **(i) exactly zero**: predicted 1/4, actual dead mass 0 (integer 0), all 64 with fiber size 4 and two bottom pairs |
| (b) H=0 degenerate states | deep state (0,0,0,0): **(ii) exactly absorbed** — mass exactly `c_v/8^{v-1}` × uniform (`9/8`, `73/64`, `585/512`) and child-`v=L` death conditional exactly `d(L,L)` at 2→3 and 3→4; the other 6 (L3) / 54 (L4) fiber-active even H=0 states: **(i) zero** (death prob 0, 0 mixed digit-marginal violations at L3); H=0 oddAB artifacts: **(i) zero** |
| (c) width-1 birth doubling | **(ii) exactly absorbed**: the pair carries doubling excess count exactly 1; combined actual dead conditional = `127/4096` and `1151/262144` = the full accounted `d(L-1,L)` at 2→3 and 3→4 |
| (d) strip failures at K1/K2 | K=2: **(ii) absorbed by the exact corrected coefficient** `C_x = H_0(1⊕y_0)⊕B_0` (equivalently the stripped `U_0·e_x` term): 256/1024 naive cell failures at 3→2, **0** corrected failures, and the two critical-status discrepancies vanish; K=1: **NOT controlled** (negative knowledge), but recursion impact exactly zero (no nonunit critical states at L2; 2→3 losses law-exact) |
| (e) refinement deviations from the inverse-companion law | the mispredicted sets of §2.2 (26/112/384 states), all **(i) exactly zero** actual death; explained digit-level by Theorem B1 |
| deep `H=0` mass bookkeeping | **(ii) absorbed**: stratum `v=L` mass exactly `2^-L` at L2, L3, L4; the `H=0` boundary splits at the next `h` digit into two branches of exactly equal mass and exactly equal accepted mass at 2→3 and 3→4 — no bias injection toward the infinite-valuation residue |
| genuine unaccounted leak | **none found** at precisions 2–4 (mass) / 5 (counts) |

### 4.3 Newborn deep-stratum deaths (recorded exactly)

At every measured transition exactly one dead child lands in the newborn
`H'=0` stratum (`v = L+1`): the bit-1 child `(0,0,0,q^L)` of the deep state,
with mass `4764729344` = 71/65536 (2→3), `5007931867136` = 583/8388608 (3→4),
and count-only at 4→5 (child `(0,0,0,16)`). This is the deep-boundary face of
the collapsed-birth ledger; its general telescoping belongs to the `Dsum`
bookkeeping and is not re-derived here.

## 5. Why each zero-mass class is bounded (digit-level summary)

- **oddAB artifacts (`v ≥ 1`):** `H_0 = 0`, so `C(w) = (B_0, A_0) ≠ (0,0)` for
  every fiber witness; every child is rescued by Theorem B1(3). Bounded at
  **every width L ≥ 3** by algebra (draft grade, machine-verified L2–L4).
- **Unit exceptional (L2: 8, L3: 64):** mixed-bottom fibers (two bottom digit
  pairs at both widths) guarantee a witness with
  `(x_0,y_0) ≠ (A_0,B_0)`, i.e. `C(w) = (y_0 ⊕ B_0, x_0 ⊕ A_0) ≠ (0,0)` — rescue.
  Bounded by exhaustion at L2, L3; the class is empty at L4 (exhaustive); the
  general-width emptiness is open.
- **L2 inverse-base states predicted positive:** same rescue mechanism with the
  corrected `L=2` coefficient; exhaustion at L2.
- **Width-1 doubling and deep state:** aligned fibers (`C ≡ 0`), so the model is
  exact and their deaths are precisely the accounted `d(L-1,L)` / `d(L,L)` terms.
- **K=2 strip failures:** the omitted term is exactly `U_0·e_x` (new digit
  `x_1` enters `N_2` through its own linear slot); adding it repairs all 256
  failing cells out of 1024.
- **K=1:** no repair exists — `N_1 = y_0 ⊕ x_0y_0` is genuinely nonlinear in the
  two removed digits and fibers are non-products. Recorded as uncontrolled, with
  zero recursion impact.

## 6. Negative knowledge (exact counterexample counts)

1. **K=1 strip boundary is structurally uncontrolled.** Exactly 2 of the 4
   accepted all-even L2 sources violate the fourfold fiber law:
   `(2,0,0,0) → (1,0,0,0)` (source fiber `{(0,0),(0,1)}`, target `{(0,0)}`) and
   `(2,0,0,2) → (1,0,0,1)` (target fiber empty, source `{(1,0),(1,1)}`).
   Confirms `AGENT_FIBER_REDUCTION.md` §6. Recursion impact: exactly zero at the
   measured range (literal critical census at L2 is `{v0: 1}` only; 2→3 losses
   law-exact).
2. **The e=0-only fiber death model is not the death law.** It mispredicts
   exactly 26 accepted states at L2, 112 at L3, 384 at L4 (predicted > 0,
   actual = 0 in every case). Any general Lemma-L1 proof must use the literal
   4-extension test or the Theorem-B1 refined predictor.
3. **No closed census classification at general width.** The exact state lists
   (in the JSON artifact) show structured but unexplained shapes (e.g. the L3
   `v2` oddab artifacts live on `(A,B) ∈ {0,1,3}^2 \ small set` with `H=4`);
   whether the unit exceptional class reappears at some `L ≥ 5` is open.
4. **4→5 is count-only here**; the mass law beyond precision 4 rests on
   `results/invlim2_critical_ladder.json`, not on this audit.
5. **Artifact forward closure.** Prior-session data (`l4_refine.log`) shows the
   L4 artifact classes have 512/768/768 death-positive children at L5; by
   Corollary B1.1 those children (oddAB) again have zero actual death, but their
   census persistence at general width is unmeasured beyond L5.

## 7. Hostile self-critique: proved-general vs proved-finite vs open

**Proved-general (draft grade — digit-level proof written here, machine-verified
exhaustively at L=2,3,4, NOT independently hostile-reviewed):**
- Theorem B1 (low-bit lemma, bit-`L` linearity, rescue dichotomy) for all `L ≥ 2`,
  including the `L=2` corrected coefficient;
- Corollary B1.1: zero actual death mass of every accepted `v ≥ 1` oddAB state
  at every width `L ≥ 3`;
- absorption of the K=2 strip failures by the corrected coefficient (the cell
  computation is exhaustive at 3→2 and 4→3; the all-width statement is the
  `K=2` instance of the same digit computation).
  *Hostile-review exposure:* the digit-index arguments in B1(1)–(2) are the same
  style as Lemma D/F in `AGENT_FIBER_REDUCTION.md` but have not had an
  independent line review; the operational alignment definition used in the
  machine check is deliberately redundant with the closed-form `C(w)` so that a
  formula error cannot fake a pass.

**Proved-finite (exact integer exhaustion; no general-width claim):**
- all censuses and masses in §2.1, §4.1 (state spaces of size `2^6`, `2^10`,
  `2^14` fully enumerated; upper measures `2^42`, `2^56` exact);
- the 7/7 stratum-law checks and 9/9 measure-flow identities at 2→3, 3→4;
- the 64-state L3 artifact census and its zero actual dead mass;
- the width cutoff (unit exceptional class empty at L4, 512/512 companions);
- the H=0 exact halving at 2→3 and 3→4;
- the newborn deep-death census at 2→3, 3→4, 4→5;
- the 8530-state refined-predictor sweep with zero mismatches.

**Open (not addressed here):**
- general-width census classification of `unit_exceptional` and `oddab_artifact`
  classes, and the width-cutoff mechanism (L1's remaining gap);
- countable additivity and the general `Dsum`/`Tsum` telescoping, including the
  newborn deep-stratum ledger at all widths;
- the mass law at 4→5 and beyond as an object of this audit (delegated to the
  ladder artifact);
- independent hostile review of Theorem B1.

**Integrity boundary.** This note supports Lemma L4 only at the audited
precisions and under the stated acceptance/death semantics. No inverse-limit
theorem, no claim about `9088/19685` beyond what
`INVLIM2_CONDITIONAL_PROOF.md` already states, and no cryptographic implication
of any kind follows from it.
