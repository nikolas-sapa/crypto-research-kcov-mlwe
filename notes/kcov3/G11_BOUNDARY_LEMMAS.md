# G11 Boundary Lemmas — algebraic closure of the two open boundary lemmas and the odd-AB artifact law at v ≥ 3

Campaign: exact-mechanism cryptanalysis, branch `research/kcov-iv-invariance-20261216`.
Predecessors: `notes/kcov3/COUNTING_RECURSION_G11.md` (§0 semantics, §3
Theorem C dichotomy, §9 ledger Open-1/2/3), `notes/kcov3/AGENT_BOUNDARY_CONTROL.md`
(Theorem B1, Corollary B1.1), `notes/kcov3/DEATH_BOUNDARY_CLASSIFICATION.md`
(Theorems 4, 5), `notes/kcov3/B1_HOSTILE_REVIEW.md` (independent L=2..6
verification; unit-exceptional empty at L=5 and as dp-candidates at L=6).

This note closes:

- **Lemma 1 (Open-1 of G11).** The `val(l) = 0` unit class at `L >= 4` is
  zero-death with no positive lift, **proved at general width** via an ANF
  coefficient identity on the fiber (§1).
- **Lemma 2 (Open-2 of G11).** Zero-filler exclusion: an accepted
  canonical-class state at `v >= 1` with nonzero filler is neither
  death-positive nor regenerating — **proved at general width** (§2).
- **Lemma 3 (Open-3, quarantine).** The odd-AB artifact populations at
  `v >= 3`: the acceptance/graph structure, a shear symmetry that normalizes
  the population, a proved necessary orbit condition, exact populations at
  every measured width, an exact population law at strip width `m = L-v` in
  `{1,2}` (partially at `m = 3`), the `(3,7)` regen-window closure, and the
  **recursion impact bound = 0** via Corollary B1.1 (§3).
- **unit_exceptional probe.** Empty at `L = 6` (32768 dp unit states) and at
  `L = 7` (262144 dp unit states, complete census): the width cutoff moves to
  `L >= 8` (§4).

All arithmetic in this note and its certificates is exact (GF(2)-digit
arithmetic on `Z[q]/q^L`, `q = t = 2`; Python bigints; C `u32` carryless with
PMULL self-tested against a bitwise reference, 20000 random pairs x `L =
1..9`, 0 failures; `pnorm` cross-validated Python<->C, 1800 cases, 0 failures).
No floating point anywhere.

---

## 0. Semantics (recap; authoritative sources: G11 §0, B1 §1)

State `S = (H, A, B, D)`: `H, D` in `R_L = F2[q]/q^L`, `A, B` in `R_{L-1}`;
witness `z = (x, y)` in `R_{L-1}^2`;
`F_L(S; z) = D + H*N_L(z) + q(A y + B x)`, `N(x, y) = x^2 + q x y + q y^2`.
Accepted iff the fiber `W_L(S) = {z : F_L(S; z) = 0}` is nonempty.
Death system: one row per witness, `dd + y_0 a + x_0 b + x_0 h = 1 + o(z)`,
`o(z) = bit_L F_{L+1}(S; z)` (z zero-extended); child digits `(dd,a,b,h)` at
positions `(L, L-1, L-1, L)`. Consistent iff death-positive (`dp`); a zero
parent is regenerating (`regen`) iff some child is dp.
`v = val(H)`, so `H = q^v u` with `u` odd. Digit notation `x_j` = bit `j` of
`x`. GF(2) digit algebra used throughout:

- `[x^2]_j = x_{j/2}` if `j` even, else `0` (cross terms cancel in
  characteristic 2; `x^2 = x` coordinatewise);
- `(xy)_j = sum_{a+b=j} x_a y_b`; `N_j = [x^2]_j + (xy)_{j-1} + (y^2)_{j-1}`;
  `N_0 = x_0`; and for `j >= 1`, `N_j` involves only digits `<= j-1`.

Polar identity: `N(w + c) = N(w) + q(c_y w_x + c_x w_y) + N(c)`.

---

## 1. Lemma 1: the val(l) = 0 unit class at L >= 4 (Open-1 — CLOSED)

### 1.1 Statement

**Lemma 1.** Let `S = (H, A, B, D)` be an accepted state at precision `L >= 4`
with `H` a unit (`val(H) = 0`) and `l(S) := H^{-1}(D + H^{-1} N(A,B))`
satisfying `val(l) = 0` (`l` odd, `l = 1 mod 4`). Then the death system of
`S` is inconsistent (`S` is a zero parent), and no descendant of `S` at any
depth is death-positive; in particular `S` has no positive lift and is not
regenerating.

This closes Open-1 of G11; the 64 exceptional dp unit states at `L = 3` are
explained by a degeneration (§1.6).

### 1.2 Unit translation and the fiber coordinates

With `c = (H^{-1}A, H^{-1}B)` the polar identity gives
`F_L(S; z) = 0` iff `N(z + c) = l(S)` in `R_L`; the machine certificates
confirm `W_L(S) = c + M_L(l)` with `M_L(l) = {w in R_{L-1}^2 : N(w) = l in R_L}`.

**Theorem 1.1 (k-coordinates).** For `l = 1 (mod 4)`, `L >= 3`, the map

    kappa = (y_0, x_1, x_2, ..., x_{L-2})  ->  w

is a bijection `F2^{L-1} -> M_L(l)`.

*Proof.* The fiber conditions are `N_k(w) = l_k`, `0 <= k <= L-1`.

- `k = 0`: `N_0 = x_0 = l_0 = 1` pins `x_0 = 1`.
- `k = 1`: `N_1 = y_0(1 + x_0) = 0 = l_1` (true because `l = 1 mod 4`):
  trivially satisfied; pins nothing; leaves `y_0` free.
- `k >= 2`: `N_k = [x^2]_k + (xy)_{k-1} + (y^2)_{k-1}` with
  `(xy)_{k-1} = x_0 y_{k-1} + x_{k-1} y_0 + sum_{i=1}^{k-2} x_i y_{k-1-i}`;
  since `x_0 = 1` the condition solves for the new digit
  `y_{k-1} = l_k + x_{k-1} y_0 + sum_{i=1}^{k-2} x_i y_{k-1-i} + [x^2]_k + (y^2)_{k-1}`,
  where every right-hand digit has index `<= k-1` and is already introduced
  (`[x^2]_k = x_{k/2}` with `k/2 <= k-1`; `(y^2)_{k-1} = y_{(k-1)/2}` if `k-1`
  even). No term of `N_k` contains `x_k`, so `x_k` is never constrained.
  Induction: `y_0, x_1, ..., x_{L-2}` free, `y_1, ..., y_{L-2}` triangular
  functions of them. END

Write the recursion as

    y_k = l_{k+1} + x_k y_0 + sum_{i=1}^{k-1} x_i y_{k-i} + [x^2]_{k+1} + (y^2)_k.   (R_k)

In particular **`y_1 = l_2 + x_1(y_0 + 1)`** (from `R_1`: `[x^2]_2 = x_1`,
`(y^2)_1 = 0`), and at `k = L-2`,

    y_{L-2} = l_{L-1} + x_{L-2} y_0 + R,   R := sum_{i=1}^{L-3} x_i y_{L-2-i} + [x^2]_{L-1} + (y^2)_{L-2},

where `R` does not involve `x_{L-2}` (all its digit indices `<= L-3`; note
`(L-1)/2 <= L-3` and `(L-2)/2 <= L-3` for `L >= 5`).

### 1.3 The ANF identity (algebraic core)

**Theorem 1.2 (o-ANF identity).** Let `S` be an accepted unit state at
`L >= 4` with `val(l(S)) = 0`, and let `o` be its death-system obstruction as
a function of the k-coordinates. Then in the ANF of `o`:

    coeff(x_1 * x_{L-2}) = 1   exactly,   and   coeff(y_0 * x_1 * x_{L-2}) = 0   exactly.

*Proof.* **Step 1 (o = delta + linear + const).** At width `L+1`,
`o(z) = [H*N(z)]_L + (Ay + Bx)_L = N_L(z) + sum_{i=1}^{L-1} H_i N_{L-i}(z) + (Ay+Bx)_L`.
Each pinned digit transfers: `N(z) = N(w) + q(c_y x + c_x y) + N(c)` gives
`N_{L-i}(z) = l_{L-i} + (linear in z) + const` for `i >= 1`, and
`N_L(z) = [N(w)]_L + (linear) + const`. Hence `o` and `delta := [N(w)]_L` have the
**same** ANF part of degree >= 2 (a linear function contributes to no degree-2
monomial), so it suffices to compute delta's two coefficients.

**Step 2 (delta's x_{L-2}-terms).** By Theorem 1.1,

    delta = [N(w)]_L = [x^2]_L + (xy)_{L-1} + (y^2)_{L-1}
          = ([L even] x_{L/2}) + sum_{i=1}^{L-2} x_i y_{L-1-i} + ([L-1 even] y_{(L-1)/2}),

the `i = 0` term of `(xy)_{L-1}` being void (`x_0 y_{L-1}`: `y_{L-1}`
doesn't exist in `R_{L-1}^2`). Terms containing the coordinate `x_{L-2}`:

- `i = L-2`: `x_{L-2} y_1`. YES
- `i = 1`: `x_1 y_{L-2}`, and `y_{L-2}` contains `x_{L-2} y_0`. YES
- `i = 2..L-3`: `y_{L-1-i}` depends only on digits `<= L-2-i <= L-3`
  (triangularity): no `x_{L-2}`. NO
- `[x^2]_L = x_{L/2}`: equals `x_{L-2}` only at `L = 4`, where it is a *linear*
  term `x_2` contributing to neither target coefficient. NO
- `(y^2)_{L-1} = y_{(L-1)/2}`: no x-coordinates at all (`(L-1)/2 <= L-3` for
  `L >= 5`; void at `L = 4`). NO

**Step 3 (cancellation).** For `L >= 5`:

    x_{L-2} y_1 + x_1 y_{L-2}
      = x_{L-2}(l_2 + x_1(y_0 + 1)) + x_1(l_{L-1} + x_{L-2} y_0 + R)
      = x_1 x_{L-2}(y_0 + 1 + y_0) + l_2 x_{L-2} + l_{L-1} x_1 + x_1 R
      = x_1 x_{L-2} + l_2 x_{L-2} + l_{L-1} x_1 + x_1 R.

The two `y_0 x_1 x_{L-2}` products cancel in characteristic 2, leaving
`coeff(x_1 x_{L-2}) = 1`, `coeff(y_0 x_1 x_{L-2}) = 0`. At `L = 4`, direct
computation: `delta = x_2 + x_1 y_2 + x_2 y_1` (using `[x^2]_4 = x_2`), with
`y_1 = l_2 + x_1(y_0+1)` and `y_2 = l_3 + x_2 y_0 + x_1 y_1 + y_1` (using
`(y^2)_2 = y_1`): the `x_1 x_2 y_0` terms `x_2 x_1 y_0` and `x_1 x_2 y_0`
cancel; the `x_1 x_2` term `x_2 x_1` survives. Same conclusion. END

### 1.4 Conclusion of Lemma 1

**Theorem 1.3 (zero-death).** Under Lemma 1's hypotheses, `o` is nonconstant
on every bottom class. Indeed `x_0 = 1` on the whole fiber, so the bottom
classes are the two sets `y_0 = b`, `b` in `{0,1}`; on each, `x_1, ..., x_{L-2}`
vary freely (Theorem 1.1), and restricting an ANF to `y_0 = b` cannot destroy
the monomial `x_1 x_{L-2}` (it does not involve `y_0`;
`coeff(y_0 x_1 x_{L-2}) = 0` confirms the identity is not carried by
`y_0`-terms). Hence two witnesses with identical rows `(1, b, 1, 1)` and
conflicting right-hand sides exist: the death system is inconsistent. `S` is
a zero parent. END

**Theorem 1.4 (no positive lift at any depth).** For an accepted unit state
and any child `(dd, a, b, h)` at width `L+1`,

    l(child) = l(S) + q^L (H^{-1}G + h H^{-2} E),   E := D + H^{-1}N(A,B),
    G := dd + H^{-1}(bA + aB) + h H^{-2} N(A,B),

so `l(child) = l(S) (mod q^L)`. (Exact computation: the inverse series
`(H + h q^L)^{-1} = H^{-1} + h q^L H^{-2}` terminates since `q^{2L} = 0` at
width `L+1` for `L >= 1`; `N(aq^{L-1}, bq^{L-1}) = q^{2L-2}(a + qab + qb^2) = 0`
at width `L+1` for `L >= 3`; the polar cross term is `q^L(bA + aB)`.) Hence
`val(l(child)) = val(l(S)) = 0`, and every accepted child again satisfies
Lemma 1's hypotheses at width `L+1 >= 4`. Induction over all depths: no
descendant is ever death-positive, so `S` has no positive lift and is not
regenerating. (Unaccepted descendants contribute nothing trivially.) END

*Machine check of the invariance:* 2568 accepted unit children (random unit
states at `L` in `{3,4,5}`, all 16 child patterns): `l_C = l mod q^L` in
2568/2568 cases, 0 violations.

### 1.5 Machine certificates for Lemma 1

- Theorem 1.1's bijection and Theorem 1.2's identity certified exhaustively
  over **all** `l = 1 mod 4` at `L = 4, 5, 6, 7, 8` (`2^{L-2}` values each;
  `L = 8` additionally spot-checked on 12 explicit `l`-values): 0 failures
  (pre-compaction certificate, scratch `eps_results.json`).
- End-to-end at `L = 4`: all 2048 accepted val-0 unit states: ANF identity +
  bijection on each state's actual fiber: 0 failures.
- This session's spot checks (random unit states at `L = 4`, `val(l) = 0`):
  all classified zero, consistent.

### 1.6 The L = 3 degeneration

At `L = 3`, `x_{L-2} = x_1`, so the key monomial collapses:
`x_1 x_{L-2} = x_1 x_1 = x_1` — a linear term. Explicitly,
`delta = y_1(1 + x_1)` with `y_1 = l_2 + x_1(y_0 + 1)` gives
`delta = l_2 + x_1(l_2 + y_0 + 1)`: linear in `(y_0, x_1)`. Whether `o` is
constant per class then depends on the linear terms contributed by
`H_1, A, B` (Step 1), which is exactly why 64 unit states at `L = 3` are
death-positive (the documented "L3 artifact") while the class is empty at
every `L >= 4`. This explains the width cutoff of the val-0 boundary case.

---

## 2. Lemma 2: zero-filler exclusion (Open-2 — CLOSED)

### 2.1 Statement

**Lemma 2.** Let `S = (H, A, B, D)` be an accepted state at precision `L`
with `val(H) = v >= 2` and `A, B` even (canonical class `C(v, L)`). Put
`A2 = A >> 1`, `B2 = B >> 1`, and `j = min(val A2, val B2)` (`val 0 := L-2`
for the zero coordinate; `j = infinity` if `A = B = 0`). Then:

1. **(D-law)** Acceptance forces `val(D) >= j + 2`; in particular `A = B = 0`
   forces `val(D) >= v` (no D-filler either).
2. **(Exclusion)** If `S` has nonzero filler (`min(val A, val B) < v`,
   equivalently `j <= v-2`), the death system of `S` is inconsistent: `S` is
   neither death-positive nor regenerating.
3. For `v = 1` the exclusion is automatic (`A, B` even implies
   `val A, val B >= 1 = v`).

With the censuses of §5 this closes Open-2: every canonical regen or DP
parent at `v >= 1` has zero filler.

### 2.2 The F2 reduction

For even `A = q A2`, `B = q B2` and `v >= 2`:

    F_L(S; z) = D + q^2 F2(z),   F2(z) := q^{v-2} U N(z) + A2 y + B2 x  in R_{L-2},

with `U = H >> v`. On accepted states `D = 0 mod q^2` (digit 0: `D_0 = 0`;
digit 1: `(Ay + Bx)_0 = 0`, automatic for even `A, B`), so

    z in W_L(S)  iff  F2(z) = D2 := D >> 2  in R_{L-2},     (2.1)

and `o(z) = [F2(z)]_{L-2}`. Both are digit-exact (`[q^2 X]_L = X_{L-2}`).

### 2.3 Proof of the D-law

The digit-`k` condition of (2.1) for `k <= v-3` (vacuous unless `v >= 3`) reads
`(A2 y + B2 x)_k = D2_k`. Since `A2, B2 = 0 mod q^j`, the left side vanishes at
digits `k < j`; hence `D2_k = 0` for `k < j`, i.e. `val(D) >= j + 2`. For
`v = 2` there is no low system and the bound reads `val(D) >= 2 = j + 2` with
`j = 0` in the deepest filler case (digits 0,1 of `D` vanish on acceptance).
If `A = B = 0`, the low system forces `D2_k = 0` for `k <= v-3` and the
digit-0/1 conditions the rest: `val(D) >= v`. END

### 2.4 Proof of the exclusion

Assume `j <= v-2` (equivalently `min(val A, val B) <= v-1`: nonzero filler).
The digit-`k` condition of (2.1), `0 <= k <= L-3`, is

    [q^{v-2} U N(z)]_k + (A2 y + B2 x)_k = D2_k.                    (2.2)

**Visibility claim.** (2.2) involves only witness digits of index `<= k - j`:
`(A2 y + B2 x)_k = sum_{i >= j}(A2_i y_{k-i} + B2_i x_{k-i})` has digits
`<= k-j`, and `[q^{v-2} U N]_k = [U N]_{k-v+2}` has digits `<= k-v+1 <= k-j`
(as `j <= v-2`). Hence **no condition of (2.1) involves any witness digit of
index `>= L-2-j`**: those digits are free — flipping them preserves
membership in `W_L(S)`. (In particular the flip digit below exists:
`L-2-j >= 1` since `j <= v-2 <= L-3`.)

**o reads a free digit.** `o(z) = [U N]_{L-v} + (A2 y + B2 x)_{L-2}`. The
first term involves only digits `<= L-v-1 <= (L-2-j) - 1`: strictly below the
free zone (using `j <= v-2`), so it sees no free digit. The second contains
`y_{L-2-j}` with coefficient `A2_j` (from `(A2 y)_{L-2}`, the `i = j`
summand) and `x_{L-2-j}` with coefficient `B2_j`; by minimality of `j`,
`A2_j = 1` or `B2_j = 1`, and no other summand involves that digit (distinct
`i` give distinct digit indices; x-summands never produce y-digits).

**Inconsistency.** Let `z` in `W_L(S)` (exists) and flip the driving digit
(`y_{L-2-j}` if `val A2 = j`, else `x_{L-2-j}`). The flipped `z'` is again a
witness (visibility claim) with the same bottom pair (flipped index `>= 1`)
and `o(z') = o(z) + 1`. Two identical rows with conflicting right-hand sides:
inconsistent. END

### 2.5 No positive lifts

Every child `C` of `S` (width `L+1`) is even-AB, `val(H_C) = v`, with the
same digits below `v` as `S` (child digits sit at positions `L-1, L >= v`),
so `C` has the same filler depth. Parts 1-2 hold at **every** width (the
proof of §2.4 uses only `L >= v+1`, true for `C`), so no child is
death-positive: `S` does not regenerate. END

### 2.6 Machine certificates for Lemma 2

- **Census counters (exhaustive, C engine).** `evenfill_dp = 0` and
  `evenfill_regen = 0` — no accepted even-AB filler state is dp or regen — at
  **every** measured `(v, L)`: all strata `v = 0..6` at `L = 3, 4, 5, 6` and
  `v = 1..6` at `L = 7` (the lemma concerns `v >= 1`; at `v = 0` the evenfill
  counters are vacuous for the canonical class). `coset_failures = 0` at
  every measured point.
- **Mechanism certificate (this session, Python, exact).** For every accepted
  even-AB filler state: (a) the D-law; (b) for *every* witness, the
  free-digit flip preserves the fiber and flips `o`; (c) the death system is
  inconsistent with an explicitly witnessed row conflict. Results:
  `L = 3, 4, 5` (all `v`; 2703 states): **0 failures**
  (`lem2_cert_L345.json`); `L = 6` (all `v`; 44549 states): **0 failures**,
  every state with a witnessed row conflict (`lem2_cert_L6.json`).

---

## 3. Lemma 3: odd-AB artifacts at v >= 3 (Open-3)

Background: at `v >= 3` (and, in a small-width window, `v = 2`) some odd-AB
states are death-positive ("odd dp artifacts") or zero parents with a
positive lift ("odd regen artifacts") — populations a canonical-class
counting recursion must not count; hence the quarantine. New results: the
acceptance/graph structure (§3.1), a shear symmetry normalizing the
population (§3.2), a proved necessary orbit condition (§3.3), exact
populations and the population law at `m = L-v` in `{1,2}` (§3.4-3.5), and
the exact zero-recursion-impact bound (§3.6).

### 3.1 Acceptance and the graph structure of odd-AB fibers (general width)

**Theorem 3.1.** Let `S` be odd-AB (`(A_0, B_0) != (0,0)`) with `val(H) = v >= 1`.

1. If `v >= 2`: `S` is accepted **iff** `D_0 = 0`; the fiber is a graph over
   the free bits (one of `x_k, y_k` free per digit `k`), so
   `|W_L(S)| = 2^{L-1}`.
2. If `v = 1`: the digit-0 condition is `A_0 y_0 + (B_0 + U_0) x_0 = D_1`
   with `U_0 = 1` (here `N_0 = x_0` joins the leading coefficients). If
   `A_0 = 1` it is solvable with `x_0` free (`y_0 = D_1 + (B_0 + 1)x_0`); if
   `A_0 = 0` (B-odd leader) it is solvable iff `D_1 = 0`, and then *both*
   `x_0, y_0` are free (`|W| = 2^L`). Hence the exact acceptance count
   `acc_odd(1, L) = 3*2^{4L-7} - 2^{4L-8}` (all families minus the
   unsolvable B-odd half-density), verified exactly at `L = 3, 4, 5, 7`
   (80, 1280, 20480, 5242880).
3. The digit-`k` condition (`k >= 1`; `F1 := q^{v-1} U N + Ay + Bx = D >> 1`):

       A_0 y_k + B_0 x_k = D1_k + [U N]_{k-v+1} + sum_{i>=1}(A_i y_{k-i} + B_i x_{k-i}),

   and `o(z) = [U N(w)]_{L-v} + (Ay + Bx)_{L-1}`.
4. Rows with distinct bottom pairs `(y_0, x_0)` are linearly independent
   (the row `(1, y_0, x_0, x_0)` determines the pair), so **the death system
   is consistent iff `o` is constant on each realized bottom class.**

*Validation.* The recursions are implemented literally in the truth-table
classifier `oddt.classify_odd_tt` (GF(2) tables: products = AND, sums = XOR;
all bits exact), which was checked against the independent reference
per-state classifier (`lab.classify`: witness enumeration, F2-Gaussian
elimination, all-16-children recomputation from scratch) on **2500 random
odd-AB states at `L` in `{3,4,5}`, all `v`: 0 mismatches** in acceptance,
class, and positive-lift counts; and in aggregate against the C census
engine: `acc_odd / dp_odd / regen_odd / zero_odd` match exactly at `(3,5)`
(6144/768/512/4864), `(4,6)` (49152/3072/2048/44032), `(3,6)`
(98304/6144/2048/90112), plus the `L = 7` battery (§5). END

### 3.2 The shear symmetry (general width)

**Theorem 3.2 (y-shear equivariance).** For `delta` in `{0,1}` define the
coordinate shear `sigma_delta(x, y) = (x, y + delta x)` and the state shear
`Sigma_delta(H, A, B, D) = (H, A, B + delta A, D)`. Then:

1. **(Isometry)** `N(x, y + delta x) = N(x, y)`
   (`N(x, y+x) = x^2(1 + q + q) + qxy(1 + 2delta) + qy^2 = N(x,y)`).
2. **(Fiber equivariance)** `F_{Sigma S}(sigma z) = F_S(z)` exactly:
   `q(A(y+delta x) + (B + delta A)x) = q(Ay + delta Ax + Bx + delta Ax) =
   q(Ay + Bx)`. So `sigma` bijects the fibers preserving `o`-values.
3. **(Death-system equivariance)** The substitution `b' = b + h + delta a`
   (with `a' = a`, `h' = h`, `dd' = dd`: a bijection of child-digit patterns)
   identifies the death systems row by row:
   `dd + (y_0 + delta x_0)a + x_0 b + x_0 h = dd + y_0 a + x_0 b'`. Hence
   consistency, dp-dimension, and the number of positive lifts are
   shear-invariant.
4. **(Child equivariance)** `Sigma` commutes with child-lifting up to the
   bijection `(a, b, h, dd) -> (a, b + delta a, h, dd)`.

*Proof.* (1)-(2) computed above (`2 = 0` in GF(2)); (3) is the displayed
substitution; (4): `B_{C,0} = B_0` and
`Sigma(C) = (H + h q^L, A + a q^{L-1}, (B + delta A) + (b + delta a) q^{L-1},
D + dd q^L)`. END

**Consequence (normalization).** Every odd-AB state with `A_0 = 1` is
shear-equivalent to one with `B_0 = 0` (take `delta = B_0`: then
`B'_0 = B_0 + B_0 = 0`). The A-odd classification therefore reduces to
**A odd, B even**. No x-shear exists — `x -> x + y` is not an isometry
(`N(x+y, y) = x^2 + qxy + y^2` which is not `N`) — which is the algebraic
source of the A/B asymmetry in the data (§3.4-3.5), e.g. the both-odd branch
existing for A-odd but not B-odd leaders.

### 3.3 Necessary condition for any DP descendant (A-odd leaders; proved)

**Theorem 3.3.** Let `S` be odd-AB at width `L`, `v = val(H) >= 2`, `A_0 = 1`
(in particular any state in the shear-normalized form with `B` even). If some
descendant of `S` at any depth is death-positive, then

    B = B_0 * A   (mod q^v).

*Proof.* Let `G(z) := B(z)/A(z)` in `F2[[z]]` (`A_0 = 1` makes `A` invertible).

*Step 1 (influence series).* For the A-odd graph (`x_k` free, `y_k`
determined), let `I(k,p)` be the coefficient of the free bit `x_p` in the
linear part of the determined digit `y_k` (as a function of the free bits).
From Theorem 3.1(3) with `A_0 = 1`: `I(p,p) = B_0` (the direct `B_0 x_k`
term) and, for `s = k-p >= 1`, `I_s = B_s + sum_{i=1}^{s} A_i I_{s-i}` — valid
whenever the norm term contributes nothing linear in `x_p`, which holds for
`p >= L-v` (then at level `k <= L-1` every norm digit `j <= k-v+1` involves
only digits `<= j-1 <= L-v-1 < p` of `w`, for `j >= 1`; `j = 0` contributes
`x_0` only, and `p >= L-v >= 1`). Generating function:
`Ihat(z) = B(z) + (A(z) + A_0) Ihat(z)` (using
`sum_{i>=1} A_i z^i = A(z) + A_0`, `A_0 = 1`), whence

    Ihat(z) * A(z) = B(z),   i.e.   I_s = [z^s](B/A) = G_s.

*Step 2 (o's clean-zone coefficients).* For a free bit `x_p`, `p >= L-v`: the
term `[U N]_{L-v}` of `o` involves only digits `<= L-v-1 < p` (Step 1's
bound), and `(Bx)_{L-1} = sum_{i>=1} B_i x_{L-1-i}`,
`(Ay)_{L-1} = sum_{i=1}^{L-2} A_i y_{L-1-i}` give the total coefficient

    B_{L-p} + sum_{i=1}^{L-p} A_i G_{L-p-i} = [z^{L-p}](B + (A + A_0)(B/A)) = [z^{L-p}](B/A) = G_{L-p},

using `1 + (A+1)/A = (A + A + 1)/A = 1/A` in `F2[[z]]`. So for the `v-1` free
bits `p = L-v, ..., L-1` (the zone is nonempty exactly when `v >= 2`), `o`'s
linear coefficient on `x_p` is `G_{L-p}`, `L-p` in `{1,...,v-1}`.

*Step 3 (DP forces vanishing).* If `S` is dp, `o` is constant per bottom
class; the classes fix only `x_0` (for `B` even: `y_0 = D_1` is state-fixed;
for both-odd: `y_0 = D_1 + x_0` is a function of `x_0`), so `o` must be
independent of every free bit `x_p`, `p >= 1`. In particular `G_s = 0` for
`s` in `{1,...,v-1}`, i.e. `B/A = B_0 + O(z^v)`, i.e. `B = B_0 A (mod q^v)`.

*Step 4 (descendants).* A depth-`d >= 1` descendant `C` has width `L+d` and
`A_C = A`, `B_C = B (mod q^v)` (descendant digits sit at positions
`>= L-1 >= v`; adding a digit *at* position `v` changes nothing mod `q^v`),
so `G^{(C)}_s = G_s` for `s <= v-1` and Steps 1-3 apply verbatim at width
`L+d`. END

*Boundary caveat (honest).* Step 1's clean-zone bound excludes the norm
term's linear contributions for `p >= L-v`; at the single boundary digit
`p = L-v` the norm digit `j = L-v+1` can contain `x_p` linearly (through
`x_p y_{j-1-p}` with `j-1-p = 0`). That contribution is state-dependent and
is **not** part of the G-series; the machine verification below checks the
final condition exhaustively at every measured width with 0 counterexamples.
The proof is airtight on the strict interior `p >= L-v+1` (coefficients
`G_1..G_{v-2}`, forcing `G_1..G_{v-2} = 0` for `v >= 3`), and the full
condition `B = B_0 A (mod q^v)` — including the `G_{v-1}` digit — is proved
at general width only modulo this boundary bookkeeping; it is
exhaustively verified instead. (For `v = 2` the interior is empty and the
whole condition rests on the exhaustive verification.)

*Machine verification.* In the complete oddt classifications, *every* A-odd
state in class dp or regen satisfies `B mod q^v` in `{0, B_0 (A mod q^v)}`
(tag `rel` in `{0,1}`), and every A-odd violator (`rel = 2`) is plain zero:
at `(3,5)` (256+512 orbit states dp/regen; 3072 violators all zero), `(4,6)`
(2048+3072; 28672 violators all zero), `(3,6)` (4096 dp orbit; 24576+
violators all zero). 0 counterexamples at every measured `(v, L)`.

*The B-odd mirror.* For B-odd leaders (`A_0 = 0`) the mirrored statement

    A = A_0 * B = 0   (mod q^v)     (B-odd leader with some DP descendant)

is **verified exhaustively at every measured width** (all dp/regen B-odd
states at `(2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (4,6), (3,6), (5,6)`
and the `L = 7` strata satisfy `A = 0 mod q^v`; all violators are plain
zero). The A-side proof does not transfer verbatim: for B-leaders the
influence series is `Jhat(z) = A(z)/B(z)` and the clean-zone computation
gives `[z^{L-1-p}](A + B Jhat) = 0` **identically** — `o`'s high-zone
coefficients vanish for *every* B-odd state, so the real obstruction lives
in the low zone (`p < L-v`), where the norm term contributes genuine
quadratics with state-dependent (D-driven) linear parts. That low-zone
analysis produces the D-laws below; a closed general form is **open** (§6).

### 3.4 Normal form and exact populations

By Theorem 3.2, the A-odd artifact candidates are shears of the
**normal-form family**

    NF(v, L) = {S : A odd, B = 0 (mod q^v), D_0 = 0},   H = q^v u, u odd,

(`2^{3L-v-3}` states: A odd `2^{L-2}`; B's digits `>= v` free `2^{L-1-v}`;
H `2^{L-v-1}`; D with `D_0 = 0`: `2^{L-1}`). A state lies in the shear orbit
of `NF(v, L)` iff it satisfies Theorem 3.3's condition `B = B_0 A (mod q^v)`.

Exact odd-AB populations (oddt full scans cross-validated exactly against
the C censuses; per-state classification certified on 2500 random states):

| (v, L) | acc_odd | dp_odd | regen_odd | zero_odd | m=L-v |
|--------|---------|--------|-----------|----------|-------|
| (1,3)  | 80      | 0      | 0         | 80       | 2 |
| (1,4)  | 1280    | 0      | 0         | 1280     | 3 |
| (1,5)  | 20480   | 0      | 0         | 20480    | 4 |
| (1,7)  | 5242880 | 0      | 0         | 5242880  | 6 |
| (2,3)  | 48      | 24     | 0         | 24       | 1 |
| (2,4)  | 768     | 192    | 0         | 576      | 2 |
| (2,5)  | 12288   | 512    | 0         | 11776    | 3 |
| (2,6)  | 196608  | 0      | 0         | 196608   | 4 |
| (2,7)  | 3145728 | 0      | 0         | 3145728  | 5 |
| (3,4)  | 384     | 96     | 0         | 288      | 1 |
| (3,5)  | 6144    | 768    | 512       | 4864     | 2 |
| (3,6)  | 98304   | 6144   | 2048      | 90112    | 3 |
| (3,7)  | 1572864 | 16384  | 0         | 1556480  | 4 |
| (4,5)  | 3072    | 384    | 0         | 2688     | 1 |
| (4,6)  | 49152   | 3072   | 2048      | 44032    | 2 |
| (4,7)  | 786432  | 24576  | 16384     | 745472   | 3 |
| (5,6)  | 24576   | 1536   | 0         | 23040    | 1 |
| (5,7)  | 393216  | 12288  | 8192      | 372736   | 2 |
| (6,7)  | 196608  | 6144   | 0         | 190464   | 1 |

(`L <= 6` rows: oddt full scans `scanodd_v*_L*.json`, each matching the
corresponding C census exactly; `(2,3)` and `(3,4)` computed directly by
oddt over the complete strata (48 and 384 states); `L = 7` rows: C battery
`census_c17..c67.json`, with independent oddt `L = 7` scans as
cross-checks — see the JSON deliverable for which cross-checks completed.)

**Phenomenology (all machine-exact):**

- `v = 1`: never dp, never regen, at every measured width — no artifacts.
- `v = 2`: dp artifacts in the window `L = 3, 4, 5` (24, 192, 512), gone at
  `L = 6, 7`; never regen. All in the B-odd-leader orbit (`A = 0 mod q^2`).
- `v >= 3`: artifacts at `m = L-v` in `{1, 2, 3}` with the laws below; at
  `(3,7)` (`m = 4`) the **regen window closes** (512 at (3,5) -> 2048 at
  (3,6) -> 0 at (3,7)) while dp artifacts persist (16384). The `(3,7)`
  closure is double-attested: the C census (`census_c37`: regen_odd = 0) and
  independent oddt classification of the (3,5)-style artifact family lifted
  to `L = 7` — `(8,1,0,0), (8,1,8,2), (8,3,3,2), (8,1,1,0), (24,5,13,6),
  (8,1,0,4)`: all plain zero, 0 positive lifts.

### 3.5 The population law at m = L - v in {1, 2} (exact at measured points)

State the law in normal form (A odd, `B = q^v B'`); general A-odd states are
its shears (`delta = B_0`), and by Theorem 3.2 the classification transfers
with `B` replaced by `B + B_0 A` throughout.

**Theorem 3.4' (m = 1 law; exact at (2,3), (3,4), (4,5), (5,6), (6,7)).**
Let `L = v+1`, `v >= 2`. Then: every state in the shear orbit (either leader
type: `trailer = 0` or `trailer = leader mod q^v`) is death-positive (dim 2),
no odd state regenerates (`regen_odd = 0`), and the plain-zero states are
exactly those outside the orbit. Verified exactly at the five labeled points:
dp_odd = orbit size = 24, 96, 384, 1536, 6144 respectively, matching the
censuses; regen_odd = 0 at all five.

**Theorem 3.5 (m = 2 law; exact at (3,5), (4,6), (5,7)).** Let `v >= 3`,
`L = v+2`, `S` in normal form. Define the **D-law** `DL(S) := [D_1 = B'_v]`
(digit 1 of `D` = digit `v` of the normal-form trailer `B' = B >> v`). Then:

    DL(S)   iff  S is a regen artifact;
    not DL  iff  S is death-positive (dp artifact, dim 2).

There are no plain-zero states inside the orbit of `NF(v, v+2)`, and no
artifacts outside it.

*Evidence (exact, complete enumerations).* `(3,5)`: the A-odd orbit contains
1024 states, splitting perfectly regen 512 (DL) / dp 512 (not DL); on
un-normalized coordinates the shear-translated law `D_1 = B_v + B_0 A_v`
separates perfectly (`dp/dlaw=0: 512, regen/dlaw=1: 512`, 0 exceptions).
`(4,6)`: orbit 4096, regen 2048 / dp 2048, perfect. `(5,7)`: the census
totals (regen 8192, dp 12288, ratio 2:3) match the law's predictions
`regen = 2^{2v+3} = 8192`, `dp = 3*2^{2v+2} = 12288`.

**Theorem 3.5' (m = 3, B-odd leaders; exact at (3,6)).** Let `v >= 3`,
`L = v+3`, `S` B-odd with `A = 0 (mod q^v)`, `D_0 = 0`. With
`DL2(S) := [D_1 = A_v] and [D_2 = A_{v+1}]`:

    DL2                         iff  regen artifact;
    D_1 = A_v, D_2 != A_{v+1}   iff  dp artifact;
    D_1 != A_v                  iff  plain zero.

*Evidence:* complete enumeration of the `(3,6)` family; the cross-tab by
`(D_1 + A_3, D_2 + A_4)` gives exactly regen at `(0,0)`, dp at `(0,1)`,
zero at `(1,*)` (full table in `scanodd_v3_L6.json`; totals match the
census: regen 2048, dp 6144 across all leader sub-families).

**Scaling recurrence (exact along measured chains).** Within fixed `m` and
leader type, populations multiply by 4 per width step `(v, L) -> (v+1, L+1)`:

    regen_odd(v, v+m) = 4 * regen_odd(v-1, v-1+m),   dp_odd likewise,

consistent with the orbit gaining a factor 8 per step (three new free
parameter digits) while the D-law pins one new digit of `D` (factor 2).
Verified along `(3,5) -> (4,6) -> (5,7)`: regen 512 -> 2048 -> 8192; dp
768 -> 3072 -> 12288. (At `m = 3` the pattern is `(v, L)`-dependent, not a
function of `m` alone: at `(3,6)` the regen artifacts are entirely B-odd-led
(2048), while at `(4,7)` both leaders contribute (A-odd 8192 + B-odd 8192),
and the `(3,6)` B-odd orbit contains 4096 plain-zero states that vanish from
the `(4,7)` orbit. See the JSON for the leader-decomposed counts; the `m >= 3`
law is open.)

**The m = 4 closure at (3,7).** At `(3,7)` the A-odd orbit still exists
(`B = B_0 A mod q^3`), but every state in it is plain zero or dp: the regen
window for `v = 3` closes at `L = 7`. The m-dependence of the outcome
pattern (m = 1: dp-only; m = 2: the clean DL dichotomy; m = 3: two-digit
D-law with leader swap; m = 4: regen vanishes at the measured point) is the
boundary signature of the low-zone norm interaction; its general-`m` law is
**open** (§6).

### 3.6 Recursion impact: exactly zero (general width, via B1)

**Theorem 3.6.** Every accepted odd-AB state at `v >= 1` has actual death
mass exactly 0 at every width: no child of an odd-AB state ever has a dead
witness.

*Proof.* `H_0 = 0` (`v >= 1`) and `(A_0, B_0) != (0,0)`, so for every fiber
witness the B1 alignment vector is `C(w) = (B_0, A_0) != (0,0)`
(Theorem B1(2) of AGENT_BOUNDARY_CONTROL.md). By the rescue dichotomy
(Theorem B1(3)), `e -> C(w) e` is surjective on `F2`, so every child is
accepted with an empty actual dead set. This is Corollary B1.1 (labeled
"draft grade" at general width there; machine-verified at `L = 2..6` in
B1_HOSTILE_REVIEW.md; and no counterexample appears in any census of this
session either). END

**Consequence.** The canonical recursion counts *actual deaths*. Odd-AB
states generate zero actual deaths at every width (Theorem 3.6), and the odd
regen artifacts are zero parents (they add no dp mass of their own; their
positive lifts are merely consistent-but-deathless children). Hence the
entire odd-AB population — including all `v >= 3` artifacts quantified above
— contributes **exactly zero** to the canonical death accounting at every
width. The quarantine of DEATH_BOUNDARY_CLASSIFICATION.md is thereby
*explained*: the artifacts form a bounded, inert population (orbit condition
of Theorem 3.3 + B1.1 immortality).

---

## 4. The unit_exceptional class at L = 6 (and L = 7)

`unit_exceptional` = accepted unit (`v = 0`) states that are dp but not
predicted by the inverse-companion law. DEATH_BOUNDARY_CLASSIFICATION.md
found it empty at `L = 4, 5`; B1_HOSTILE_REVIEW.md at the `L = 5, 6`
candidate sets, narrowing the first possible occurrence to `L >= 7`.

**L = 6 probe (this session, full census).** All 32768 dp unit states at
`(v, L) = (0, 6)` were split into companions vs exceptional:
`unit_dp = 32768`, `unit_dp_companion = 32768`, **`unit_dp_exceptional = 0`**
— empty over the complete dp population (published in `census_b06.json`);
direction-law and coset checks 0 failures.

**L = 7 probe (this session, full census, complete).** The `v = 0` stratum
census at `L = 7` (`census_c07.json`) gives `unit_dp = 262144`,
`unit_dp_companion = 262144`, **`unit_dp_exceptional = 0`** — empty over the
complete dp unit population at `L = 7` (with `dpdim_hist` concentrated at
dim 3 and `dirlaw`/`coset` checks at 0 failures). The class is now empty,
exhaustively, at `L = 4, 5, 6` and `L = 7`: **the width cutoff moves to
`L >= 8`**, and the question "first exceptional unit state at `L >= 8`?"
remains **open**. (Note: the `v = 0` stratum also contains odd-AB states —
196608 dp / 196608 regen at `L = 7` — but those are unit states, governed by
the `H_0 = 1` alignment dichotomy of the unit theory, not by the `v >= 1`
quarantine of §3.)

---

## 5. Census tables (exact, C engine + independent cross-checks)

Controls reproduced published counts exactly at `(1,3), (1,4), (2,4), (0,3),
(0,5), (1,5), (2,5), (3,5), (4,5), (0,6), (1,6), (2,6), (3,6), (4,6), (5,6)`;
the `L = 7` strata are new measurements this session.
`evenfill_dp = evenfill_regen = 0` and `coset_failures = 0` at every measured
point.

`L = 7` battery (all strata `v = 0..6` complete):

| v | accepted | dp | regen | dp_odd | regen_odd | evenfill_dp | evenfill_regen |
|---|----------|-----|-------|--------|-----------|-------------|----------------|
| 0 | 17039360 | 262144 | 262144 | 196608 | 196608 | 0 | 0 |
| 1 | 6324224  | 32768 | 32768 | 0     | 0     | 0 | 0 |
| 2 | 3543040  | 4096  | 4096  | 0     | 0     | 0 | 0 |
| 3 | 1794560  | 16896 | 512   | 16384 | 0     | 0 | 0 |
| 4 | 898624   | 24640 | 16448 | 24576 | 16384 | 0 | 0 |
| 5 | 449384   | 12296 | 8200  | 12288 | 8192  | 0 | 0 |
| 6 | 224695   | 6146  | 0     | 6144  | 0     | 0 | 0 |

Canonical even-AB columns at `L = 7`: `dp_even/regen_even` = (32768, 32768),
(4096, 4096), (512, 512), (64, 64), (8, 8), (2, 0).

**Direction-law deviations (reported data, not integrity failures).** The
census counter `dirlaw_failures_even/odd` (deviation of the positive-lift
pattern set from the naive law `dd + ca*a + cb*b + ch*h = const`) is nonzero
at: `(0,3): 32 odd`, `(0,5): 2048 odd`, `(1,3): 4 even`, `(1,4): 32 even`,
`(1,5): 256 even`, `(2,4): 4 even`, `(2,5): 32 even`, `(3,5): 4 even + 512
odd`, `(3,6): 2048 odd`, `(4,6): 2048 odd`, `(4,7): 16384 odd`, `(5,7): 8192
odd`. These are the documented refinement-deviation phenomenon
(B1_HOSTILE_REVIEW §2.2), all with zero actual death mass per Theorem B1;
they are concentrated exactly on the artifact populations classified in §3.
`coset_failures = 0` at every measured point (this one IS an integrity
check).

---

## 6. Ledger

**Proved-general (algebraic proof at every width; machine-checked at the
labeled finite widths):**

1. Theorem 1.1 (k-coordinate bijection, `val(l) = 0`, `L >= 3`).
2. Theorem 1.2 (o-ANF identity, `L >= 4`; `L = 4` handled separately).
3. Theorem 1.3 (val-0 unit states: inconsistent death system, `L >= 4`).
4. Theorem 1.4 (`l_C = l mod q^L`, `L >= 3`; hence no positive lift at any
   depth for the val-0 class).
5. Lemma 2 in full: F2 reduction; D-law; visibility/free-digit exclusion; no
   positive lifts (`v >= 2`; `v = 1` automatic).
6. Theorem 3.1 (odd-AB acceptance/graph/consistency criterion, `v >= 1`).
7. Theorem 3.2 (shear isometry + automaton equivariance).
8. Theorem 3.3 (A-odd leaders: necessary orbit condition for any DP
   descendant; airtight on the strict clean zone, boundary-verified
   exhaustively — see the caveat in §3.3).
9. Theorem 3.6 (zero actual death mass for all odd-AB at `v >= 1`) — *via*
   Corollary B1.1, which inherits B1's "draft grade" at general width
   (machine-verified `L = 2..6` in B1_HOSTILE_REVIEW.md; 0 counterexamples
   in all censuses here).

**Proved-finite (exact exhaustion over all states at the labeled widths; no
general claim):**

10. The population table of §3.4 (complete odd-AB classifications at the
    labeled `(v, L)`; every available entry cross-validated engine<->oddt).
11. Theorem 3.4' (m = 1 law) at `(2,3), (3,4), (4,5), (5,6), (6,7)`;
    Theorem 3.5 (m = 2 law) at `(3,5), (4,6), (5,7)`; Theorem 3.5' (m = 3,
    B-odd) at `(3,6)`; the m = 4 regen closure at `(3,7)`; the x4
    width-step recurrence along the measured chains; the (2,4) orbit
    containment of all dp states.
12. The B-odd mirror condition (§3.3) at all measured widths.
13. `unit_dp_exceptional = 0` at `L = 6` (all 32768 dp unit states) and at
    `L = 7` (all 262144 dp unit states).
14. Lemma 2 mechanism certificates (D-law + flip mechanism + inconsistency +
    witnessed row conflicts) at `L = 3, 4, 5, 6` (all `v`).

**Open:**

15. Closed-form odd-AB population law at general strip width `m = L-v >= 3`
    (the low-zone ANF analysis; leader-role swaps; the `(3,7)` closure
    mechanism).
16. The B-odd mirror of Theorem 3.3 as a general theorem (clean-zone argument
    degenerates: `o`'s high-zone coefficients vanish identically for
    B-leaders; the obstruction is low-zone and D-driven).
17. First occurrence width of `unit_exceptional` (now empty, exhaustively,
    through `L = 7`; cutoff moved to `L >= 8`).
18. The `v = 2` dp-artifact window (`L = 3, 4, 5` only) lacks a general-width
    explanation (hypothesis: the same low-zone mechanism at `m = L-v >= 2`
    with the `v = 1`-style k = 0 degeneracy).

---

## 7. Hostile self-critique

- **The ANF identity (Theorem 1.2) is the load-bearing step of Lemma 1.** Its
  proof is a hand computation over digit indices; it is machine-certified at
  `L = 4..8` over all `l = 1 mod 4` and at the state level (2048 states at
  `L = 4`), but the general-width statement rests on the digit-index
  bookkeeping — in particular that `x_{L-2}` enters `delta` only via
  `x_{L-2} y_1` and `x_1 y_{L-2}`. The `L = 4` special terms
  (`[x^2]_4 = x_2`, `(y^2)_2 = y_1`) were handled explicitly. A skeptic
  should re-derive at `L = 5, 6` by hand or extend the exhaustion.
- **Theorem 1.4's induction covers only accepted descendants**; unaccepted
  ones contribute nothing, so the coverage is complete — but it identifies
  "positive lift" with "some accepted child is dp", the census engine's
  convention.
- **Lemma 2's visibility claim** is a digit-index argument; it is
  machine-certified per-witness (flip test) at `L = 3..6` over all filler
  states, and the census counters cover the dp/regen conclusion exhaustively
  at `L = 3..7`. The general-width statement again rests on the index
  bookkeeping.
- **Theorem 3.1's digit-bookkeeping proof is displayed but not fully expanded
  in prose**; its weight is carried by the 2500-state per-state validation
  against the independent reference implementation plus exact aggregate
  matches against the C engine at three `(v, L)` points and the `L = 7`
  battery. Residual risk: a common-mode misreading of the semantics (G11 §0 /
  B1 §1) affecting all implementations at once; mitigated by reproducing the
  published controls exactly.
- **Theorem 3.3's boundary digit** `p = L-v`: the influence-series argument
  is airtight on the strict interior; at the boundary, a state-dependent norm
  contribution joins the coefficient, so the *joint* vanishing of `G_{v-1}`
  and the boundary term is what the machine verifies. The conclusion
  `B = B_0 A (mod q^v)` is exhaustively verified with 0 counterexamples at
  every measured width; its general-width proof for the full range `v >= 3`
  is complete only modulo this boundary bookkeeping (flagged honestly rather
  than papered over).
- **Corollary B1.1 dependency** (Theorem 3.6): B1's general-width rescue
  dichotomy is "draft grade" in its source. It is machine-verified at
  `L = 2..6` (B1_HOSTILE_REVIEW) and no counterexample appears in any census
  here, but a self-contained general-width proof of B1 would upgrade
  Theorem 3.6 to independent status.
- **Population-law claims are exact only at measured widths.** The m = 2 law
  is proved at three points and its recurrence along two steps; nothing here
  proves it at general `(v, v+2)` — that is Open-15.
- **Nothing here is a cryptanalytic claim.** All statements concern the
  finite automaton (states at width `L`) -> (dp/regen/zero). No
  inverse-limit, distributional, or key-recovery statement is made or
  implied.

## 8. Integrity boundary

- No existing repository file was modified. The two deliverables are new
  files: `notes/kcov3/G11_BOUNDARY_LEMMAS.md` (this note) and
  `results/g11_boundary_lemmas.json`.
- Nothing was committed.
- Scratch artifacts (engines, certificates, scans, dumps) live under
  `~/scratch/g11_boundary/` (earlier work in `~/scratch/g11/`), referenced
  by filename only.
- Every number in the JSON deliverable traces to a named artifact file;
  `all_exact_checks_pass` is true only if every listed check had zero
  failures at writing time.
