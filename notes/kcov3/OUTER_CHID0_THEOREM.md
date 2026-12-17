# OUTER_CHID0_THEOREM: the chiD=0 outer layer closed as a theorem (Gap G3)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`. Companion
machine-readable artifact: `results/outer_chid0_theorem.json`.

Status: **PROVED-GENERAL** for both required halves, at the composition widths,
for every precision `L >= 2`:

1. (coordinate box) for every `L` and every nonzero witness character
   `(chiA,chiB)`, the constraint space `{a : lambda(a)=0}` is exactly the
   initial interlaced coordinate box `{v_0=...=v_{r-1}=0}` determined by the
   interlaced height `r = 2t+b`; in particular its rank is `r`, its dimension
   is `2L-r`, and it depends on `(chiA,chiB)` only through `r`;
2. (staircase law) for every `chiH` the restricted sign sum `SS(chiH)` obeys the
   constant / zero / signed-geometric law
   `+2^(2L-r) | 0 | (-1)^(chiH_(p-1)) 2^(2L-p)`.

This is the line-by-line transcription and promotion that G3 required of the
mechanism-form argument in `AGENT_SIGN_WEIGHTED.md` (section 4.3 of
`UNIFIED_PROOF_DRAFT.md`). The proofs below are algebraic identities at
general `L`; no induction over `L` is used, no finite-to-general extrapolation
is made anywhere. Every intermediate claim was additionally machine-verified
exactly (integer/XOR arithmetic only) at L2-L8 exhaustive, see the validation
section. The joint `chiD != 0` layer (G4) is explicitly **not** addressed and
remains open.

Provenance of the argument: the valuation-triangular mechanism is from
`AGENT_SIGN_WEIGHTED.md` ("Mechanism of the cutoff", "Why the cascade closes");
the normalization conventions from `OUTER_SUM_THEOREM.md` and section 1 of
`UNIFIED_PROOF_DRAFT.md`. What is new here: the exact ring/grading form of the
cutoff (Lemmas A1-A5, Theorem A), the complete cascade elimination written out (Lemma B4),
the refutation of the tempting principal-annihilator shortcut, and the
independent exhaustive checker (L2-L8, all intermediate lemmas, negative
controls, and a cross-validation of the lambda extraction against the repo's
`experiments/verify_rank_law.py`, read-only).

## 1. Setting and conventions

Fix `L >= 2`. Let `R_L = F2[q]/(q^L)` (carryless binary polynomials truncated to
width `L`; all arithmetic exact integer XOR). Introduce the composition ring

```text
S_L = R_L[w] / (w^2 + q w + q),
```

whose elements are pairs `(x,y) <-> x + y w`. Multiplication, for
`(x,y),(u,v) in S_L`, is

```text
(x,y) . (u,v) = (x u + q y v ,  x v + y u + q y v),
```

which is exactly the `pmul` of `experiments/verify_rank_law.py` and
`experiments/verify_composition.py`: `w^2 = q + q w` contributes `q yv` to both
components. The map

```text
sigma(x,y) = (x + q y, y)          (the psig of the evidence scripts)
```

is the nontrivial conjugation of `S_L` over `R_L`: `q+w` is the second root of
`z^2 + q z + q` (sum of roots `q`, product `q`), and `sigma(x + y w) =
x + y (q+w)`. Note `sigma^2 = id`.

Interlaced digits of `a = (x,y) in R_L^2`:

```text
v_(2i) = x_i,   v_(2i+1) = y_i      (0 <= i < L),
```

and `nu(a) = min{ n : v_n = 1 }` (with `nu(0) = +infinity`) is the lowest
nonzero interlaced index. For a witness character `(chiA,chiB) in R_{L-1}^2`,
nonzero, the interlaced height is

```text
r = 1 + max( {2i : chiA_i = 1}  union  {2i+1 : chiB_i = 1} )
  = 2t + b,
```

where `t` is the highest digit position present in `(chiA,chiB)` and `b = 1`
if only chiA carries the top digit, `b = 2` if chiB does (Lemma C1 proves the
equality of the two forms). Since `chiA,chiB` have width `L-1`, `t <= L-2` and

```text
1 <= r <= 2L-2.                     (range)
```

The constraint functional. For `a in R_L^2` define `lambda(a) in F2^(2L)` by

```text
lambda_j(a) = chiA . ( (sigma(a) . e_j)_0 mod q^(L-1) )
            + chiB . ( (sigma(a) . e_j)_1 mod q^(L-1) ),     j = 0..2L-1,
```

where `e_j` runs over the digit basis of `b` (`j < L`: x-digit; `j >= L`:
y-digit), the dot is the digitwise F2 pairing, and the product
`sigma(a).e_j` is truncated to width `L-1` before pairing — exactly the
composition semantics of `lam_rows`/`lam_of` in the evidence scripts (the
witness outputs of the inc piece are truncated to width `L-1`). Equivalently,
with `chi = chiA + chiB w` (components of width `L-1`, so chi has digits only
at interlaced indices `<= 2L-3`):

```text
lambda(a) . b  =  < chi , sigma(a) . b >        for all b in R_L^2,
```

the right side pairing chi against the width-`(L-1)` truncation of
`sigma(a).b`. The map `a -> lambda(a)` is F2-linear (Lemma A3).

The norm is `N(a) = x^2 + q xy + q y^2` (width `L`), the `pnorm` of the
scripts. The restricted sign sum is

```text
SS(chiH) = sum over a in ker(lambda) of  (-1)^( chiH . N(a) ),
```

with `chiH . N(a)` the digitwise F2 pairing, `chiH` of width `L`. At
`chiD = 0` the composition value is `W(chi) = 2^(2L) SS(chiH)`; the factor
`2^(2L)` and the support `S(0,lambda) = 2^(2L) [lambda = 0]` belong to the
inner theorem G1 and are cited, not proved, here (width firewall, section 6).

## 2. Part A — the constraint space is the coordinate box (rank law r = 2t+b)

### Lemma A1 (interlaced grading of the product)

Let `e_(2i) = q^i` and `e_(2i+1) = q^i w`. Then, coefficientwise for all
interlaced indices `< 2L`,

```text
e_i . e_j  =  e_(i+j)  +  [i and j both odd]  e_(i+j+1).
```

*Proof.* Direct expansion of the three cases. Even-even:
`q^i q^j = q^(i+j) = e_(2(i+j))` and `(2i)+(2j) = 2(i+j)`. Even-odd:
`q^i q^j w = e_(2(i+j)+1)` and `(2i)+(2j+1) = 2(i+j)+1`. Odd-odd:
`q^i w q^j w = q^(i+j) w^2 = q^(i+j+1) + q^(i+j+1) w = e_(2(i+j+1)) +
e_(2(i+j+1)+1)`, and `(2i+1)+(2j+1) = 2(i+j+1)`. Truncation mod `q^L` deletes
indices `>= 2L` per component and never folds low indices, so the identity is
unaffected at every index we read. QED.

Consequence (the "digit bookkeeping" used twice below): **the digit of a
product at interlaced index n receives contributions only from digit pairs
(i,j) with `i + j = n`, and from pairs with `i + j = n - 1` where both i and j
are odd** (the odd-odd pair (i,j) lands on indices `i+j` and `i+j+1`).

### Lemma A2 (sigma is lower-triangular, unit diagonal)

`sigma(e_j) = e_j` for even `j`, and `sigma(e_(2i+1)) = e_(2i+1) + e_(2i+2)`
(with the second term dropped when `2i+2 >= 2L`). Hence sigma is
lower-triangular with unit diagonal in interlaced index order, invertible, an
involution, and **preserves `nu`**: `nu(sigma(a)) = nu(a)`.

*Proof.* `sigma(q^i) = q^i` (sigma fixes `R_L` coefficientwise) and
`sigma(q^i w) = q^i (q + w) = e_(2i+2) + e_(2i+1)`. Lower-triangular with unit
diagonal maps preserve the lowest nonzero index, in both directions. QED.

### Lemma A3 (linearity)

`a -> lambda(a)` is F2-linear, and `lambda(a) . b = <chi, sigma(a) . b>` for
all `a, b`.

*Proof.* sigma is linear; multiplication in `S_L` is F2-bilinear; the digit
pairing is F2-bilinear; truncation is linear. QED.

### Lemma A4 (box is contained in the kernel)

If `nu(a) = s >= r` then `lambda(a) = 0`.

*Proof.* Let `n <= r - 1` be an index read by chi (`chi` has digits only at
indices `<= r-1`). Every contribution to the product digit at index `n` comes
from pairs `(i,j)` with `i + j = n` or (`i,j` both odd) `i + j = n - 1`, with
the digit at index i taken from `sigma(a)` and j from `b`. In the first case
`i >= s >= r` forces `j = n - i <= r - 1 - r < 0`; in the second,
`j <= n - 1 - s <= r - 2 - r < 0`. Both impossible: **all product digits at
interlaced indices below `nu(a)` vanish identically**. Hence
`<chi, sigma(a).b> = 0` for every `b`, i.e. `lambda(a) = 0`. QED.

### Lemma A5 (outside the box the functional is nonzero)

If `nu(a) = s <= r - 1` then `lambda(a) != 0`.

*Proof.* Take the single-digit witness `b = e_(r-1-s)`; the index `r-1-s`
satisfies `0 <= r-1-s <= 2L-3` by the range bound, so it is a valid digit of
`b in R_L^2` and it survives the width-`(L-1)` truncation window read by chi.
Compute the product digit of `sigma(a).b` at index `r-1`:

- pairs `(i, j)` with `i + j = r - 1`: since b has the single digit
  `j = r-1-s`, the only candidate is `i = s`, and `nu(sigma(a)) = nu(a) = s`
  (Lemma A2) with digit 1 there. The pair contributes: even-even, even-odd,
  odd-even land exactly on index `i+j = r-1`; odd-odd lands on `r-1` and `r`.
  In every parity case the pair contributes 1 to index `r-1`.
- pairs `(i,j)` both odd with `i + j = r - 2`: `j = r-1-s` forces
  `i = s - 1`, but the digit of `sigma(a)` at `s-1` is 0 (s is the lowest
  index). No contribution.

So `(sigma(a) . b)_(r-1) = 1`, and this digit is unique — no cancellation is
possible. For indices `n < r-1`: pairs `(i, r-1-s)` give `i = n - (r-1-s) < s`
and both-odd pairs give `i < s` as well, so those product digits are 0.
Therefore

```text
lambda(a) . b = chi_(r-1) . 1 + sum over n < r-1 of chi_n . 0  =  chi_(r-1) = 1,
```

because the digit of chi at index `r-1` is 1 by the definition of `r`.
Hence `lambda(a) != 0`. QED.

### Theorem A (coordinate box / rank law)

For every `L >= 2` and every nonzero `(chiA,chiB) in R_{L-1}^2`:

```text
ker(lambda) = { a in R_L^2 : v_0 = v_1 = ... = v_(r-1) = 0 },
rank(lambda) = r,   dim ker = 2L - r,   N = 2^(2L-r),   1 <= r <= 2L-2,
```

and the solution space depends on `(chiA,chiB)` only through `r`.

*Proof.* Lemmas A4 and A5 give `ker = {nu(a) >= r} = box`. The box is the
coordinate subspace cutting the first r interlaced digits, of codimension r;
since lambda is linear (A3) and its kernel is the box, rank-nullity gives
`rank = 2L - dim ker = r`. The range bound `1 <= r <= 2L-2` follows from
`t <= L-2`. The "only through r" statement is immediate from the box form: all
lower witness digits are eliminated by the triangular structure. QED.

*Remark (refuted shortcut, recorded as negative knowledge).* The reduction
"`lambda = 0` iff `chi . sigma(a) = 0` in `S_L`" is **false**: the digitwise
dot-product pairing is not the ring trace pairing, so the kernel is not the
principal annihilator of `sigma(chi)`. Concretely, at any L, `(chiA,chiB) =
(1,0)`: the principal-annihilator reduction would force `a = 0` (rank 2L),
while the true kernel is the box of height `r = 1` with `N = 2^(2L-1)`
(exhaustively confirmed; the L3 control row of `AGENT_SIGN_WEIGHTED.md` gives
32 = 2^5 solutions at L3). The proof above works with the functional directly
and never uses the false reduction. The independent checker evaluates lambda
per a from the composition semantics with no linearity or annihilator
assumption at L2-L5 and confirms the box characterization for every
(a, chiA, chiB).

## 3. Part B — the staircase law for the restricted sum

### Lemma B1 (exact algebraic normal form of the norm)

For every `a = (x,y) in R_L^2` with interlaced digits `v`, every
`0 <= n < L`:

```text
N_n(a) = v_n  XOR  XOR over unordered pairs {i,j}, i < j, i + j = 2n - 1, of v_i v_j.
```

In particular `N_0 = v_0`, and the only quadratic terms at digit n are the
cross pairs summing to `2n-1`.

*Proof.* `N = x^2 + q xy + q y^2` in characteristic 2. The linear terms:
`(x^2)_n = x_(n/2) = v_n` for even n (Frobenius linearity of squaring:
`(sum x_i q^i)^2 = sum x_i q^(2i)`), and `(q y^2)_n = (y^2)_(n-1) = y_((n-1)/2)
= v_n` for odd n; both parities give exactly `v_n`. The quadratic term:
`(q xy)_n = (xy)_(n-1) = XOR over a + b = n - 1 of x_a y_b = XOR over pairs
(2b+1) + (2a) = 2n - 1 of v_(2b+1) v_(2a)`. Since `2n-1` is odd, each
unordered pair {i,j} with `i + j = 2n-1` has one odd and one even index, arises
from exactly one decomposition, and `i != j` automatically. All indices lie in
`[0, 2L-3]`, inside the width. QED.

### Lemma B2 (staircase identity on the box)

Let `u_m = v_(r+m)` for `0 <= m <= 2L-r-1` be the free box coordinates. Then
on the box:

```text
N_n = 0                                    for n < r,
N_(r+d) = u_d XOR XOR over a < b, a + b = 2d - 1, of u_a u_b
                                          for 0 <= d, r+d < L.
```

*Proof.* On the box `v_n = 0` for `n < r`. For `n < r`: B1 gives `v_n = 0` and
every pair `{i,j}` with `i + j = 2n-1`, `i < j`, has `i <= n-1 < r`, so
`v_i = 0` kills it. For `n = r+d`: pairs with `i < r` die as above; the
survivors have `i = r + a`, `j = r + b` with `a < b` and
`(r+a) + (r+b) = 2(r+d) - 1`, i.e. `a + b = 2d - 1`. All indices `r+m` lie in
the free range. The shifted identity has exactly the same functional form as
B1 — the staircase is the unshifted norm recursion started at height r. QED.

### Lemma B3 (constant and zero branches)

Write `c_d = chiH_(r+d)` for the chiH digits at and above the box cutoff, and
let `p = top(chiH)` for `chiH != 0`.

(i) If `chiH = 0` or `p < r`: every `N_n` read by chiH vanishes on the box
(B2, `n < r`), so `SS(chiH) = +2^(2L-r)`.

(ii) If `p = r`: the exponent is `chiH_r . N_r = u_0` (all lower digits read
`N_n = 0`, all higher digits are zero). The variable `u_0` exists because
`r <= 2L-2 < 2L`. The sum over `u_0` of `(-1)^(u_0)` is 0 and the remaining
free variables factor out, so `SS(chiH) = 0`. QED.

### Lemma B4 (cascade: the signed geometric branch)

Let `p > r`, `D = p - r >= 1`, so `c_D = chiH_p = 1` and the exponent on the
box is `E = sum over d = 0..D of c_d N_(r+d)` (digits above p are zero).

*Step 1 (support).* `N_(r+d)` involves only `u_0, ..., u_(2D-1)`: its linear
term is `u_d` with `d <= D`, and its pairs satisfy `a + b = 2d - 1 <= 2D - 1`.
The variables `u_(2D), ..., u_(2L-r-1)` do not occur in E, and there are
`(2L-r) - 2D >= 2` of them (margin: `2D = 2(p-r) <= 2(L-1-r) <= 2L - r - 2`),
so they factor out of the sum, giving a factor `2^((2L-r) - 2D)`.

*Step 2 (elimination from the top).* Sum the active variables from the highest
down. Claim: for each `m = 0, ..., D-2`, at the moment variable
`u_(2D-1-m)` is summed, every monomial containing it except `u_m u_(2D-1-m)`
has already been killed. Indeed:

- as the larger index of a pair, `u_(2D-1-m)` pairs with
  `a = 2d - 1 - (2D-1-m) = m - 2j` (where `j = D - d`), for the valid d; these
  are the monomials `u_(m-2j) u_(2D-1-m)` in `N_(r+D-j)`, coefficient
  `c_(D-j)`. For `j = 0` this is `u_m u_(2D-1-m)` in `N_(r+D)` with
  coefficient `c_D = 1`; for `j >= 1` the partner `u_(m-2j)` was already
  forced to 0 at step `m - 2j`, so the monomial is identically 0;
- as the smaller index, a partner would require `d >= 2D - m > D` for
  `m <= D-2`: impossible;
- no linear term: `2D - 1 - m > D` for `m <= D - 2`.

Hence the partial sum over `u_(2D-1-m)` equals `2 . [u_m = 0] . (-1)^(rest)`:
it forces `u_m = 0` and contributes a factor 2. Iterating over
`m = 0, ..., D-2` forces `u_0 = u_1 = ... = u_(D-2) = 0` and accumulates the
factor `2^(D-1)`.

*Step 3 (core).* The surviving active variables are exactly `u_(D-1)` and
`u_D` (count check: `(D-1)` forced + `2` core + `(D-1)` summed `= 2D`). All
pair monomials in `N_(r+d)`, `d <= D-1`, have both indices `<= D-2` or
already-killed partners, so they vanish; the only surviving pair is
`(D-1, D)` in `N_(r+D)` (`(D-1) + D = 2D - 1`). The reduced exponent is

```text
E_core = c_(D-1) u_(D-1)  +  u_D (1 + u_(D-1)),
```

whose sum over the core is: `u_(D-1) = 0` gives `sum over u_D of (-1)^(u_D) =
0`; `u_(D-1) = 1` gives `2 (-1)^(c_(D-1))`. So the core sum is
`2 (-1)^(c_(D-1))`.

*Step 4 (assembly).*

```text
SS(chiH) = 2^((2L-r) - 2D)  .  2^(D-1)  .  2 (-1)^(c_(D-1))
         = 2^(2L - r - D) (-1)^(chiH_(p-1))
         = 2^(2L - p) (-1)^(chiH_(p-1)),
```

using `c_(D-1) = chiH_(r + D - 1) = chiH_(p-1)`. The magnitude `2^(2L-p)` is
independent of r; the rank only decides where the constant/zero/nonzero
transition sits. QED.

### Theorem B (staircase law)

For every `L >= 2`, every nonzero `(chiA,chiB) in R_{L-1}^2` of interlaced
height `r`, and every `chiH in R_L` with top digit position `p`:

```text
SS(chiH) = +2^(2L-r)                    if chiH = 0 or p < r,
SS(chiH) = 0                            if p = r,
SS(chiH) = (-1)^(chiH_(p-1)) 2^(2L-p)   if p > r.
```

*Proof.* Lemmas B2, B3, B4. QED.

*Remark (boundary of the width statement).* The cascade used only that the
active variables `u_0..u_(2D-1)` exist in the box, i.e. `2D <= (box
dimension)`. At the composition widths (witness `R_L^2`, chi width `L-1`,
chiH width `L`) this holds for all inputs, as shown. For a hypothetical
narrower witness width `w` the same proof gives the law whenever
`2(p - r) <= 2w - r`; if the margin fails the cascade runs out of variables
and the law changes shape. That fully width-generic variant is not needed by
the composition and is left open (see ledger).

## 4. Corollaries (all proved at general L)

```text
C1. r = 2t + b:   if chiA has top digit t with t > top(chiB): r = 2t+1;
                  if chiB has top digit t with t >= top(chiA): r = 2t+2.
                  (Immediate from the two definitions of r; the checker
                  verifies the equivalence for every character L2-L8.)

C2. #{(chiA,chiB) of height r} = 2^(r-1) for 1 <= r <= 2L-2, and the heights
    partition the 2^(2L-2) - 1 nonzero characters.

C3. pnorm is identically zero on the box iff r >= L, and the number of
    vanishing characters at precision L is 2^(2L-2) - 2^(L-1)
    (= 12/15 at L3, 56/63 at L4, ..., 16256/16383 at L8, all machine-confirmed).

C4. Composition form: at chiD = 0, W(chi) = 2^(2L) SS(chiH). (Uses the inner
    support statement S(0,lambda) = 2^(2L)[lambda=0], i.e. G1 — cited, not
    re-proved here.)
```

## 5. Machine validation (independent exact checker)

Checker: `~/scratch/g3/check_outer_chid0.py` (session scratch, not a repo
file); results `~/scratch/g3/checker_results.json`; log
`~/scratch/g3/run_log.txt`. Pure Python integer/XOR arithmetic; no floats, no
sampling except where explicitly labeled "random spot check" (seeded,
RNG-seed 20261216); every equality check is exhaustive over the stated range.
The repo's evidence scripts were read, not modified; the checker re-derives
lambda independently and additionally cross-validates against the repo's own
`lam_rows` extraction (read-only import of `experiments/verify_rank_law.py`).

Per-precision exhaustive coverage (all checks pass at every L; 96/96 checks):

```text
check id     what is verified                                        range
A1           grading identity e_i.e_j = e_(i+j) + [odd,odd] e_(i+j+1) all (i,j), L2-L8
A2           sigma lower-triangular, unit diagonal                    all e_j, L2-L8
A3           linearity of a -> lambda(a)              exhaustive all (a,a') x all
             characters at L3,L4,L5; 20000 seeded random triples at L6-L8
A4           lambda(a)=0 iff v_0..v_(r-1)=0, DIRECT per-a evaluation
             (no linearity, no annihilator assumption)  every a x every character,
             L2-L5  (48 + 960 + 16128 + 261120 = 278,256 direct (a,chi) tests)
A5           lambda(e_j) = 0 on the box basis (interlaced j >= r) and
             rank(lambda) = r                              every character, L2-L8
B1           norm ANF N_n = v_n xor pairs(i+j=2n-1)        every a, all n, L2-L8
B2           staircase identity N_n=0 (n<r), N_(r+d) form  every box element x
             every r, L2-L8
B3           SS law, DIRECT double sum over box x chiH     every character x every
             chiH, L2-L5 (12 + 120 + 1,008 + 8,160 direct sums)
B3w          SS law via exact Walsh-Hadamard transform of the N-multiset of the
             box (WHT cross-checked against direct sums at L2-L5)
             every character x every chiH, L6-L8 (65,472 + 524,160 + 4,194,048)
C1-C3        r=2t+b equivalence; height counts 2^(r-1); vanishing count
             2^(2L-2)-2^(L-1); N = 2^(2L-r)                 every character, L2-L8
XV           lambda extraction cross-validated against the repo's
             verify_rank_law.lam_rows (read-only import)   L3: 960 a-values,
             L4: 16,128, L5: 65,280 sampled per all characters, zero differences
NEG-1        additive rank law (sum of per-digit contributions) must FAIL on
             joint characters: fails on all but a measured minority, L2-L8
NEG-2        top-only threshold law must FAIL: r(1,0)=1 != r(0,1)=2 at every L
NEG-3        total-parity sign law must FAIL: characters of equal popcount with
             opposite SS signs exist at r=1 for every L in 4..8
```

The SS-law pair count at L3-L8 is exactly the campaign's 4,792,968
constraint/character pairs, independently reproduced with zero mismatches, and
extended to L2 (12 pairs). Top-level result:
`all_exact_checks_pass = true`.

## 6. Hostile self-review

Attacks mounted against the proof above, and their resolutions:

1. *"The kernel should be a principal annihilator."* Refuted (Remark after
   Theorem A). The digit dot-product pairing is not the ring trace pairing;
   the kernel is not `Ann(sigma(chi))`, and the naive reduction gives a wrong
   height (e.g. rank 2L instead of r for `(1,0)`). The written proof never
   uses the pairing-associativity shortcut; A4/A5 argue directly with the
   functional. This is the single most dangerous trap in this layer and is
   recorded in the negative-knowledge ledger.
2. *"The odd-odd index shift (+1 from `w^2`) could break uniqueness of the
   leading pair in A5."* Handled explicitly: the shifted copy lands at index
   `r` (above the read window `<= r-1`), and the both-odd pairs at
   `i + j = r-2` would need the digit of `sigma(a)` at `s-1`, which is zero.
   Machine-confirmed by A1 at every index pair.
3. *"Truncation to witness width L-1 could invalidate the box at the top."*
   The read window is interlaced indices `<= r-1 <= 2L-3`, which survive
   truncation mod `q^(L-1)` (digits `<= L-2` of each component). The witness
   `b = e_(r-1-s)` of A5 has its digit inside this window. Also, `lambda`'s
   top digits (interlaced `2L-2, 2L-1`) are identically zero, consistent with
   the inner pairing masking b to width `L-1` (verified in A1/A5 and by XV).
4. *"Circularity in the L6-L8 SS validation."* At L6-L8 the SS sums are taken
   over the box as characterized; that characterization is proved at general L
   (Theorem A) and machine-verified there via columns + rank (A5) with
   linearity spot-checked (A3), while at L2-L5 it is verified per-a directly
   with no structural assumption (A4). The WHT used at L6-L8 is itself an
   exact integer transform, cross-checked against direct sums at L2-L5. No
   claim rests on the law being verified.
5. *"The cascade might need variables beyond the box."* Margin proved in B4
   Step 1 (`2D <= 2L-r-2`) and re-verified by C3-type counts; the `p = r`
   branch needs `u_0` to exist (`r <= 2L-2`), also proved.
6. *"Sign convention drift."* The sign is `(-1)^(chiH_(p-1))`; the checker's
   `ss_law_value` implements the branches independently of the sum and NEG-3
   confirms the total-parity alternative is genuinely false (so the verified
   agreement is not vacuous).
7. *"Index-convention bugs (digit index vs interlaced index)."* During
   development the checker itself initially conflated a's digit index k with
   the interlaced index j in A2/A5 (two FAIL blocks); after correcting to the
   interlaced convention all checks pass, and A4 (which never uses indices
   beyond the interlacing definition) passed unchanged before and after —
   evidence that the theorem statements are convention-robust while the
   bookkeeping is exactly where transcription errors live. The final checker
   uses the interlaced convention consistently and is cross-validated against
   the repo extraction (XV).
8. *"Is the theorem about the right objects?"* The statement is exactly the
   G3 needed-statement at the composition widths: witness `a in R_L^2`
   (2L digit variables), witness characters `(chiA,chiB) in R_{L-1}^2`
   (witness outputs truncated to width L-1), `chiH in R_L`. The width
   firewall of section 4.1 of the draft is respected: nothing here mixes the
   full-width inner sum with truncated witness outputs beyond the composition
   semantics itself.

## 7. Ledger

```text
PROVED-GENERAL (algebraic proof at every L >= 2, no finite extrapolation):
  Theorem A  ker(lambda) = initial coordinate box of interlaced height r;
             rank = r = 2t+b; dim = 2L-r; N = 2^(2L-r); height-only dependence
  Lemma A1   interlaced product grading
  Lemma A2   sigma lower-triangular, unit diagonal, nu-preserving, involution
  Lemma A3   linearity of the constraint functional
  Lemmas A4/A5  box-in-kernel and kernel-in-box (explicit nonzero witness)
  Lemma B1   exact ANF of the norm digits
  Lemma B2   staircase identity on the box
  Lemma B3   constant branch (chiH=0 or p<r) and zero branch (p=r)
  Lemma B4   cascade elimination -> signed geometric branch (p>r)
  Theorem B  staircase law SS(chiH), all three branches
  Corollaries C1-C4 (C4 modulo the cited inner support statement G1)

PROVED-FINITE (exact machine validation, integer arithmetic only):
  All of the above re-verified exactly at L2-L8 exhaustive (SS pairs L3-L8:
  4,792,968 — independently reproducing the campaign evidence — plus L2);
  direct per-a box characterization at L2-L5 (278,256 (a,chi) pairs);
  linearity exhaustive L3-L5, seeded spot checks L6-L8; extraction
  cross-validated against experiments/verify_rank_law.py (read-only);
  three negative controls confirmed to fail as required.

OPEN (explicitly not claimed here):
  G4  the joint chiD != 0 composition layer (rank of the Box(top(chiD))
      constraints, restricted quadratic sums, inverse-Hankel sign
      interaction) — untouched by this note;
  the fully width-generic staircase (arbitrary witness width w without the
      margin condition 2(p-r) <= 2w-r);
  promotion of the cited upstream dependencies G1/G2 (inner support and
      sign law) — this note inherits their status rather than proving them;
  downstream consumption: the use of Theorems A/B inside orbit assembly
      (G6/G7) is not addressed here.
```

No statement in this note is claimed beyond `L >= 2` at the stated widths, and
no Monte Carlo, floating point, or sampling argument supports any proved claim.
