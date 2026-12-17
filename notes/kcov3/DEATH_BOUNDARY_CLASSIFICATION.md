# Death-boundary classification (G14): exact affine normals and right-hand sides in (h,a,b,d)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Machine-readable artifact: `results/death_boundary_classification.json` (top-level
`all_exact_checks_pass`; every normal, right-hand side, and count below is an
exact finite computation, all arithmetic in Python integers / `fractions`).
Scratch enumerators: `~/scratch/death_boundary/` (built on
`~/scratch/agent_boundary/boundary_audit.py`).

## 0. Semantics and what this note proves

Conventions are those of `AGENT_FIBER_REDUCTION.md` §0 and
`AGENT_BOUNDARY_CONTROL.md` §0: carryless arithmetic in `R_L = F2[t]/(t^L)`,
`q = t = 2`; state `S = (H,A,B,D)` with `H,D in R_L`, `A,B in R_{L-1}`;
witness `z = (x,y) in R_{L-1}^2`; residual
`F_L(S;z) = D + H·N_L(z) + q(Ay+Bx)` with `N_L(x,y) = x^2 + qxy + qy^2`;
accepted = nonempty witness fiber `W_L(S)`.

The **children** of `S` are its 16 lifts to precision `L+1`, digitized by the
new digits `(dd, a, b, h)` at positions `(L, L-1, L-1, L)`; the bit index of a
child pattern is `dd + 2a + 4b + 8h` (the `child_state` order). A child is
**dead** iff its own fiber at `L+1` is empty. The **death region** of `S` is

```text
Death(S) = { (dd,a,b,h) in F2^4 : the child with those digits is dead }.
```

The **death boundary** of `S` is the exact affine description of `Death(S)`.
Since `F2^4` has no between-point structure, "boundary" means the affine
equations cutting `Death(S)` out of the child cube. Three exact types occur:

- `hyperplane`: `Death(S)` is one coset `{n·z = r}` of a codim-1 hyperplane;
  the **normal** `n` is written in `(h,a,b,d)` coordinate order (so `chi_d`
  alignment means `n = (0,0,0,1)`, i.e. the region is a pure `d`-coset);
- `affine`: `Death(S)` is an affine subspace of codim >= 2, given by its exact
  equation system (normal system with right-hand sides);
- `empty`: every child is accepted — the state is **immortal** (no boundary).

`Death(S)` is always an affine subspace when nonempty (Theorem 1), so these
three types are exhaustive. A state is **death-positive** when its model
predictor `deathinfo` (the e=0-only system of the existing code) is positive;
actual death can still be empty (the rescue mechanism), and both counts are
reported.

**Proved here:** the general-width normal-form theorem (Theorem 1) with
exhaustive machine verification at L = 2,3,4; exact closed-form death
boundaries at every width for the deep state and both births (Theorems 2, 3);
the unit-fiber translation theorem and the unit companion normal law
(Theorem 4 + Corollaries); oddAB immortality (Theorem 5 = B1.1); and the
refinement-stability theorem for the aligned/mixed dichotomy (Theorem 6),
with the sharper *terminality law* verified exhaustively at 2->3, 3->4, 4->5.
**Not proved here:** the general-width census of the canonical death-positive
family (shared with Lemma L1's open converse), closed forms for the
right-hand-side bit `o(S)` beyond the exact per-state values and the exact
L3/L4 ANFs, unit-exceptional emptiness for `L >= 6`, and ib-companion
immortality as an all-width theorem. These are ledgered in Section 8 with
exact counts.

## 1. Controls (all reproduced exactly in this run)

| control | result |
|---|---|
| measure cache `work/dist4_measure.pkl` | sha256 `cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256`; total exactly `2^56` |
| totals | L2 = `2^28`, L3 = `2^42`, L4 = `2^56`, exact |
| stratum masses `P(v_q(H)=v)` | exactly `2^-(v+1)` for `v<L`, `2^-L` for `v=L`, at L2, L3, L4 |
| L3 unit artifact census | 128 death-positive unit states = 64 companions (model 1/2, actual 8 dead children each) + 64 exceptional (model 1/4, fiber 4, two bottom pairs, actual 0) |
| fiber-size facts | companion fibers single-bottom-pair, sizes 2 (L3), 4 (L4) = minimal bottom-aligned fiber `2^(L-2)`; exceptional fibers 4 with two bottom pairs at L3 |
| precision-4 algebraic proof, aligned B=2 | for `H in {q, q+q^2}`, `A=0`, `B=q`, `D=0` at L3: `F_4(child; w^e) = q^3·d` exactly on every lift of every parent witness (all 4x4x2x2 digit combinations checked); death region exactly `{d=1}`; children with `d=0` have the full 16-element fiber |
| precision-4 algebraic proof, biased B=0 | for `H in {q, q+q^2}`, `A=B=D=0` at L3: `F_4 = q^3(d xor alpha)` on every lift (`alpha = x_1`); death region exactly empty (immortal), as measured |
| class censuses L2/L3/L4 | 2/1/16/8/10/1 and 2/7/64/64/48/349 and 2/55/512/0/384/7005 accepted states per class — all matching `results/agent_boundary_control.json` |

## 2. Theorem 1 (normal form of every death boundary; general L)

**Theorem 1.** Let `S` be accepted at precision `L >= 2` with fiber `W_L(S)`,
and let `o(w,e) = [F_{L+1}(S; w^e)]_L` (bit `L` of the parent residual at the
extended witness). Then:

1. *(low-bit lemma, = B1(1))* for every child `S'` of `S` and every
   `w in W_L(S)`, `e in F2^2`: bits `0..L-1` of `F_{L+1}(S'; w^e)` are
   independent of the child digits and of `e`, and equal `F_L(S;w) = 0`; the
   width-`L` witnesses of `S'` are exactly the extensions `w^e` with zero
   bit-`L` residual;
2. *(bit-L linearity, = B1(2))* `o(w,e)` is affine in `e` with coefficients
   `C(w) = (C_x, C_y) = (H_0 y_0 + B_0, H_0 x_0 + A_0)` for `L >= 3` and
   `C_x = H_0(1 + y_0) + B_0` at `L = 2` (the K=2 correction), and the bit-`L`
   residual of the child is
   `dd + y_0(w)·a + x_0(w)·b + x_0(w)·h + o(w,e)`;
3. *(region form; sharpening of B1(3))* if some `w in W_L(S)` has
   `C(w) != (0,0)` then every child is accepted: `Death(S) = empty`.
   Otherwise every fiber witness is **aligned** (`C(w) = 0`) and
   `Death(S) = INTERSECT_w { dd + y_0 a + x_0 b + x_0 h = 1 + o(w) }` — an
   affine subspace of `F2^4` whose generating normals are
   `(x_0(w), y_0(w), x_0(w), 1)` in `(h,a,b,d)` order, possibly empty when the
   constants `o(w)` conflict.

So: **every nonempty death boundary is an affine subspace whose defining
equations have `d`-coefficient 1 and whose `(h,a,b)`-coefficients are
`(x_0, y_0, x_0)` for fiber-witness bottom digits; it is a single hyperplane
exactly when all aligned witnesses share one bottom pair `(x_0,y_0)` and one
constant `o(w)`; it is aligned with `chi_d` exactly when that pair is
`(0,0)`.**

*Proof.* (1), (2) are the digit computations of `AGENT_BOUNDARY_CONTROL.md`
Theorem B1 (re-derived and re-verified here). For (3): a non-aligned witness
has `e -> C(w)·e` surjective, so some extension kills the residual for every
child pattern — no child is ever blocked; an aligned witness blocks exactly
the child patterns with `phi_w = 1`; a child is dead iff blocked by *all*
aligned witnesses, which is the displayed intersection. ∎

**Machine verification (exact).** On all accepted states at L = 2,3,4 (38 +
534 + 7958 = 8530 states): (V1) the closed-form `C(w)` equals the operational
e-coefficients of `o(w,e)` for every witness — zero failures; (V2) the
predicted dead mask from the intersection form equals the actual dead mask
from the exhaustive 16-child fiber sweep — zero failures. This subsumes the
8530-state refined-predictor sweep of `AGENT_BOUNDARY_CONTROL.md`.

## 3. Theorem 2 (deep state) and Theorem 3 (births): exact boundaries at every width

**Theorem 2 (deep state, every `L >= 2`).** For `S = (0,0,0,0)`:
`F_L(S; z) = 0` identically, so `W_L(S)` is the full witness space; every
witness is aligned with `o(w,e) = 0`; intersecting the four bottom pairs,

```text
Death((0,0,0,0)) = { dd = 1,  a = 0,  b + h = 0 }
```

— codim 3, exactly 2 dead children (bit patterns `1` and `13`), **mixed**
(the normal system contains the d-free equations `a=0`, `b+h=0` in addition
to `d=1`). Independent of `L`. Verified exactly at L = 2,3,4,5.

**Theorem 3 (collapsed births, every `L >= 2`).** For
`S = (q^(L-1), 0, 0, D)`, `D in {0, q^(L-1)}`:
`F_L(S;z) = q^(L-1)·(D_{L-1} + x_0)` exactly, so `W_L(S) = {x_0 = D_{L-1}}`
(with `y_0` free); `o(w,e) = N_1(w^e) = y_0(1 + x_0)` (independent of `e`).
Hence, at every `L`:

```text
D = 0:        Death = { dd = 1,  a = 1 }                (o = y_0 varies; codim 2)
D = q^(L-1):  Death = { a = 0,  dd + b + h = 1 }        (o = 0 constant; codim 2)
```

Both **mixed**, exactly 4 dead children each. Verified exactly at L = 2,3,4,5.

## 4. Theorem 4 (unit translation theorem) and the companion normal law

**Theorem 4 (unit fibers are translated level sets of `N`; every `L >= 2`).**
For a unit state `S = (H,A,B,D)` (`H_0 = 1`) let
`z_c = (H^{-1}A, H^{-1}B) in R_L^2` and `l(S) = H^{-1}D + N(z_c) in R_L`.
Then

```text
W_L(S) = { z in R_{L-1}^2 :  N(z XOR z_c) = l(S)  (mod q^L) }.
```

*Proof.* `H^{-1}F_S(z) = D~ + N(z) + q(A~y + B~x)` with
`(A~,B~,D~) = H^{-1}(A,B,D)`. Polarize the quadratic form: for
`z = z_c + u` (XOR in `R_L`),
`N(z) = N(z_c) + N(u) + 2(A~u_y + B~u_x)`, and the polar term is
`q(A~(B~+u_y) + B~(A~+u_x)) = q(A~u_y + B~u_x)` (the `A~B~` terms cancel).
Since `q = 2`, the two polarization contributions `2(A~u_y + B~u_x)` and
`q(A~u_y + B~u_x)` are the **same** element of `R_L`, so they cancel in
`F2`-summation. Hence `H^{-1}F_S(z_c + u) = D~ + N(z_c) + N(u) = l(S) + N(u)`. ∎

Machine check: 320 random unit states at L = 2..5, zero violations. The
null level set `{N = 0}` has exactly `2^(L-2)` elements (this is the
"minimal bottom-aligned fiber `2^(L-2)`" of the draft), and the image of `N`
has exactly `2^(L-1) + 1` elements.

**Corollary 4.1 (unit bottom forcing; every `L`).** Every fiber witness of a
unit state has `x_0 = D_0`, and `y_0 = D_1 + (H_1 + B_0)D_0` unless
`D_0 = 1 + A_0` and `D_1 = (H_1 + B_0)D_0` (the bit-1-free case). Machine:
4952 accepted unit states at L2-L4, zero failures.

**Corollary 4.2 (companion normal law).** Let `S` be a unit state with
`l(S) in {0, q^(L-1)}` — the two companion halves `D in {invbase,
invbase + q^(L-1)}` of the census. At `L >= 3` both halves have all-aligned
fibers with the single bottom pair `(A_0, B_0)`; when the constant
`o(S) = [F_{L+1}(S; w^e)]_L` is constant on the fiber (it is at every
measured instance), the death boundary is the hyperplane

```text
dd + B_0·a + A_0·b + A_0·h = 1 + o(S),
```

normal `(A_0, B_0, A_0, 1)` in `(h,a,b,d)` order — **`chi_d`-aligned iff
`(A_0,B_0) = (0,0)`**. At `L = 2` the same law holds with alignment pair
`(A_0, 1 + B_0)` (the K=2-corrected alignment of Theorem 1(2)): normal
`(A_0, 1+B_0, A_0, 1)`, aligned iff `(A_0,B_0) = (0,1)`.

Machine: normal law verified on 64/64 companions at L3, 512/512 at L4,
1024/1024 even-bottom companions at L5; at L2 the corrected law on 8/8.

**Companion dichotomy (exact at every measured width).** The topflipped half
(`l = q^(L-1)`) is death-positive with 8 dead children; the exact-inverse-base
half (`l = 0`) is immortal — its fiber is `z_c + {N=0}` (size `2^(L-2)`), and
`o` is nonconstant on that null coset at every measured width (L2 via the
corrected alignment; L3, L4 exhaustively; L5 even-bottom). All-width proofs
of both halves' `o`-behavior are open (Section 8); the fiber descriptions are
proved at all widths by Theorem 4.

## 5. Theorem 5 (oddAB immortality; = Corollary B1.1) and the acceptance law at v >= 1

For every accepted state with `v_q(H) = v >= 1`: `D_0 = 0` (bit 0 of `F` is
`D_0`), and `C(w) = (B_0, A_0)` for **every** fiber witness (`H_0 = 0`). Hence
`(A_0,B_0) != (0,0)` implies every witness is non-aligned and the state is
immortal at every width (Theorem 1(3)) — the entire `oddab_artifact` family,
zero actual death mass at every `L >= 2`. Machine: 7 + 159 + 2911 accepted
`v >= 1` states at L2-L4, zero failures of the `D_0 = 0` / C-law.

For `v >= 1` with `A_0 = B_0 = 0` all witnesses are aligned regardless of
bottoms; the death region is then governed by the fiber's bottom structure
(single pair -> hyperplane with normal `(x_0,y_0,x_0,1)`; mixed `y_0` ->
codim-2 region or empty). At L <= 4 the mixed-bottom `v >= 1` states with
nonempty regions are exactly the two births (Theorem 3) and the deep state
(Theorem 2); all other even-bottom `v >= 1` states are immortal via
`o`-variation (mechanism M5; counts 21 at L3, 405 at L4).

## 6. Theorem 6 (stability of the aligned/mixed dichotomy; task 3)

**Theorem 6 (general `L >= 3`, algebraic).** Suppose `Death(S) = {d = r}` at
precision `L >= 3` (a `chi_d`-aligned boundary). Then:

1. `A_0 = B_0 = 0`, every fiber witness has bottom pair `(0,0)`, and
   `o(w) = 1 + r` constantly (forced by the intersection form of Theorem 1);
2. children with `dd = r` are unaccepted; children with `dd = 1 + r` are
   accepted with fiber `W_L(S) x F2^2`;
3. each alive child `S'` has `C_{S'}(w^e) = (H_0 y_0 + B_0, H_0 x_0 + A_0)
   = (0,0)` on all its witnesses (lifting does not change bottom digits, and
   the `L >= 3` C-formula applies at precision `L+1`), all with bottom pair
   `(0,0)`. Hence `Death(S')` is either **empty** or a pure-`d` coset
   `{d' = 1 + o'(S')}` — again `chi_d`-aligned.

So **an aligned boundary never produces a mixed boundary one width up: the
aligned/mixed dichotomy is stable under precision refinement** in the sharp
sense (aligned descendants are aligned or immortal; no mixed descendant ever
appears). The converse fails: mixed boundaries do produce aligned children
(the births produce the aligned B=2 states at L3; 18 aligned canonical states
at L4), and immortal states can produce anything.

At the single exceptional step `L = 2 -> 3` (where the C-formula changes
shape) the statement is verified exhaustively: the only aligned L2 states are
`(1,0,1,0)` and `(3,0,1,0)` (companions with `(A_0,B_0) = (0,1)`), and all 16
of their alive children are immortal.

**Terminality law (empirical sharpening, exact).** Every alive child of every
aligned state is immortal — not merely aligned: 16/16 at 2->3, 144/144 at
3->4, 1168/1168 at 4->5 (1328/1328 total). The all-width proof that the
grandchild-constant `o'` is never constant on `W x F2^2` is open; the
mechanism is that `o'(w^e)` carries the e-linear terms `(H_0 y_1, H_0 x_1)`
(for `L >= 4`, `H_0 = 1` case) and `w`-variation otherwise.

## 7. Per-class boundary classification (census ground truth)

Exact region-type and normal histograms per class (accepted states; region of
each state computed by exhaustive 16-child fiber sweep; normals in
`(h,a,b,d)` order):

| L | class | accepted | actual death-positive | region types | boundaries |
|---|---|---|---|---|---|
| 2 | birth_doubled | 2 | 2 | affine x2 | `{d=1,a=1}`; `{a=0,d+b+h=1}` |
| 2 | deep_h0_even | 1 | 1 | affine x1 | `{d=1,a=0,b+h=0}` |
| 2 | unit_companion | 16 | 8 | hyperplane x8, empty x8 | normals `d`(x2, rhs 1), `a+d`, `h+b+d`, `h+a+b+d` on the dying topflipped half; ib half immortal |
| 2 | unit_exceptional | 8 | 0 | empty x8 | immortal (rescued) |
| 2 | oddab_artifact | 10 | 0 | empty x10 | immortal (Theorem 5) |
| 2 | canonical | 1 | 0 | empty x1 | immortal |
| 3 | birth_doubled | 2 | 2 | affine x2 | same as L2 (Theorem 3) |
| 3 | deep_h0_even | 7 | 1 | affine x1, empty x6 | deep state only (Theorem 2) |
| 3 | unit_companion | 64 | 64 | hyperplane x64 | normals `d` (12 rhs 1, 4 rhs 0), `a+d` (8+8), `h+b+d` (12), `h+a+b+d` (12); law `(A_0,B_0,A_0,1)` 64/64 |
| 3 | unit_exceptional | 64 | 0 | empty x64 | the precision-3 artifact; immortal |
| 3 | oddab_artifact | 48 | 0 | empty x48 | immortal |
| 3 | canonical | 349 | 8 | hyperplane x8, empty x341 | the 8 chain states: `d`(2, aligned B=2), `a+d`(1+1), `h+b+d`(2), `h+a+b+d`(2) |
| 4 | birth_doubled | 2 | 2 | affine x2 | same (Theorem 3) |
| 4 | deep_h0_even | 55 | 1 | affine x1, empty x54 | deep state only |
| 4 | unit_companion | 512 | 512 | hyperplane x512 | law `(A_0,B_0,A_0,1)` 512/512; aligned (pure d) 128 |
| 4 | unit_exceptional | 0 | 0 | — | class empty (width cutoff) |
| 4 | oddab_artifact | 384 | 0 | empty x384 | immortal |
| 4 | canonical | 7005 | 72 | hyperplane x72, empty x6933 | 4 normal types only: `d`(14+4), `a+d`(9+9), `h+b+d`(14+4), `h+a+b+d`(14+4); aligned 18 |

### 7.1 L5 extension (count-only)

Sweeping the 16 children of all 587 actual-death-positive L4 states
(accepted children only, exact fiber test at L6): **exactly 11 death-positive
states at L5 descend from death-positive L4 parents** — no child of any of
the 584 hyperplane-region L4 states is death-positive at L5 (0 instances);
all 11 descend from the 3 affine-region parents:

```text
deep (0,0,0,0)@L4  ->  (0,0,0,0)@L5    region {d=1, a=0, b+h=0}   (Theorem 2 at L5)
                   ->  (16,0,0,0)@L5   region {d=1, a=1}          (Theorem 3 at L5: birth)
                   ->  (16,0,0,16)@L5  region {a=0, d+b+h=1}      (Theorem 3 at L5: birth)
birth (8,0,0,0)@L4 ->  (8,0,0,16), (8,0,8,0), (24,0,0,16), (24,0,8,0)
                       hyperplane normals a+d(rhs 1), d, a+d(rhs 0), d
birth (8,0,0,8)@L4 ->  (8,8,0,24), (8,8,8,24), (24,8,0,8), (24,8,8,8)
                       hyperplane normals h+a+b+d, h+b+d, h+a+b+d, h+b+d
```

The 8 canonical chain states at L5 carry exactly the same four normal types
`{d, a+d, h+b+d, h+a+b+d}` as at L3 and L4 (normal-type persistence), with
`H in {q^4, q^4 + q^5}` matching the L3 pattern `H in {q, q+q^2}`; and the
deep state regenerates the two L5 births as alive children. Note this sweep
covers only the death-positive-descended population: the L5 companions
(whose parents are the immortal ib half at L4, not death-positive) are
outside it and were verified directly instead (1024/1024 even-bottom, and
Theorem 4's fiber structure). A full L5 census (all `2^18` accepted states)
remains future work.

### 7.2 Where the `chi_d`-aligned boundaries live

- **unit_companion, even-bottom half** (`(A_0,B_0) = (0,0)`, topflipped):
  2 at L2 (the `(0,1)`-pair variant), 16 at L3, 128 at L4, 1024 at L5
  (even-bottom) — persistent at every width by Corollary 4.2 modulo
  `o`-constancy (measured 100%).
- **canonical chain states, `(x_0,y_0) = (0,0)` type** (the B=2 family):
  2 at L3, 18 at L4 — chain-generated (descendants of births and earlier
  chain states); general-width membership is the open census problem.
- No other class ever has an aligned boundary: births and the deep state are
  mixed at every width (Theorems 2, 3); `unit_exceptional` and `oddab` are
  immortal everywhere measured.

## 8. Ledger: proved-general / proved-finite / open, and negative knowledge

**Proved-general (algebraic; every claim machine-verified exhaustively at the
stated widths):**
- Theorem 1 (normal form; all `L >= 2`; verified L2-L4 on 8530 states) —
  includes B1 as the special case read off the region form;
- Theorem 2 (deep state; all `L >= 2`; verified L2-L5);
- Theorem 3 (births; all `L >= 2`; verified L2-L5);
- Theorem 4 (unit translation; all `L >= 2`; 320 random states L2-L5 plus the
  sweep corollaries);
- Corollary 4.1 (unit bottom forcing; 4952 states L2-L4);
- Theorem 5 (`v >= 1` acceptance law + oddAB immortality; 3077 states L2-L4);
- Theorem 6(1)-(3) (aligned refinement stability; all `L >= 3`; the
  `L = 2 -> 3` step verified exhaustively).

**Proved-finite (exact exhaustion; no general-width claim):**
- all per-class censuses, region types, normals, and right-hand sides at
  L2-L4 (state tables in the artifact);
- the companion dichotomy (topflipped dies / ib immortal) at L2-L5;
- `o`-constancy on the `{N = q^(L-1)}` level set at every measured companion
  (8 + 64 + 512 + 1024 even-bottom at L5);
- the terminality law (1328/1328 alive children of aligned states immortal at
  2->3, 3->4, 4->5);
- the mixed-bottom `v >= 1` census (only births + deep at L <= 4);
- unit-exceptional emptiness at L4 (prior artifact, exhaustive) and L5 (this
  run: all 32768 candidates model-inconsistent).

**Open (negative knowledge, with exact counts):**
1. **Right-hand-side closed form.** `rhs = 1 + o(S)` with
   `o(S) = [F_{L+1}(S; w^e)]_L` (constant on aligned fibers — that constancy
   itself is open at general width). Exact ANFs computed: at L3, even-bottom
   companions have `o = H_1 + B_1`; at L4 the ANF over
   `(H_1,H_2,H_3,A_1,A_2,B_1,B_2)` has 8 monomials of degree >= 3. Per-state
   exact values are in the artifact.
2. **ib-companion immortality at general width.** Mechanism known (o
   nonconstant on the null coset `z_c + {N=0}`, `|{N=0}| = 2^(L-2)`); proved
   finite at L2-L4 (+L5 even-bottom); open as an all-width theorem.
3. **Topflipped-companion mortality at general width.** open as an all-width
   theorem (fiber structure proved; `o`-constancy finite).
4. **`unit_exceptional` at `L >= 6`.** Empty at L4, L5; the class requires a
   mixed-bottom unit fiber with bottom-class-constant `o`; candidate class
   exactly `D_0 = 1 + A_0`, `D_1 = (H_1 + B_0)D_0` (Corollary 4.1); whether
   the `o`-variation within bottom classes persists at all widths is open.
5. **Canonical aligned family at general width** (the B=2 descendants): 2 at
   L3, 18 at L4; membership is chain-census-bound (Lemma L1's open converse).
6. **`v >= 1` mixed-bottom census at general width** (are births + deep the
   only codim >= 2 regions at every `L`?): true at L <= 4; open beyond.
7. **Failed identity (do not use).** The defect-transport identity
   `l(S') = l(S) + q^L(d + D_0 h + B_0 a + A_0 b)` for unit states is **false
   in general** (violations on ~half of random unit children at L2-L5;
   counterexample `S = (5,0,2,1)` at L3, child `(d,a,b,h) = (0,0,1,1)`): the
   obstruction is the width-`(L+1)` re-expansion of `H^{-2}` when `h = 1`.
   The correct general route is Theorem 1.
8. **Inherited:** the K=1 strip boundary remains structurally uncontrolled
   (`AGENT_BOUNDARY_CONTROL.md` Section 6), with zero recursion impact at the
   measured range.

**Integrity boundary.** This note classifies death boundaries of the exact
finite-cylinder recursion; it adds no inverse-limit theorem, no claim about
`9088/19685`, and no cryptographic implication.
