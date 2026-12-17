# Promotion note: G1 (inner support/magnitude) and G2 (inverse-Hankel sign law)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Scope: gap targets G1 and G2 of `UNIFIED_PROOF_DRAFT.md` section 5 only.
Machine-readable companion: `results/inner_promotion_g1g2.json`.
Scratch verification harness: `~/scratch/inner_promotion_g1g2/verify.py` (pure
Python ints, exact; no floats, no modular arithmetic on signs).

Sources re-read line by line for this promotion:

```text
INNER_SUM_THEOREM.md            (G1 theorem draft + proof)
INNER_SUM_HOSTILE_REVIEW.md     (G1 hostile review, post-fix)
AGENT_SIGN_LAW.md               (G2 derivation and exhaustive evidence)
UNIFIED_PROOF_DRAFT.md          (sections 4.1, 4.2, 5.G1, 5.G2)
results/inner_sum.json, results/inner_sum_l4_exhaustive.json,
results/agent_sign_law.json     (cited artifacts)
```

## 0. Ledger

```text
PROVED-GENERAL  Theorem A (inner support/magnitude, all L >= 1, all chiD in R_L,
                every full-width lambda): algebraic proof below, width-uniform,
                no induction on L, no finite extrapolation step.
PROVED-GENERAL  Theorem B (exact integer value of S(chiD,lambda) including sign,
                all L >= 1, all chiD, every full-width lambda): same elimination,
                algebraic proof below.
PROVED-FINITE   All machine re-verification in section 6: exhaustive L3-L8,
                every sub-check zero violations.
                Corroborating only; no general claim rests on it.
OPEN            Nothing inside G1/G2 scope. Explicitly NOT promoted here:
                composition uses of these theorems (G3 chiD=0 outer layer,
                G4 joint layer, the inc-piece measure bookkeeping of the
                hostile-review addendum, width-anchor piece coefficients).
```

Status-header corrections made (the only edits to existing files):
`INNER_SUM_THEOREM.md` header — see section 5.

## 1. Setting

`R_L = F2[q]/(q^L)`; elements are width-`L` bit vectors, bit `i` = digit of
`q^i`. For `b = (x,y) in R_L^2` write

```text
N(x,y) = x^2 + q*x*y + q*y^2        (carryless, reduced mod q^L)
```

and for a character `chiD` on the digits of `N(b)` and a full-width linear
character `lambda = (lx,ly)` on the digits of `(x,y)`:

```text
S(chiD, lambda) = sum_{b in R_L^2} (-1)^{ chiD.N(b) + lambda.(x,y) }.
```

`top(chiD) := max{ p >= 1 : d_p = 1 }`, `d_p` = digit `p` of `chiD`; `top = 0`
if no digit at a positive position is set (this class contains exactly `chiD in
{0,1}`). Since `chiD in R_L`, `top <= L-1`. All statements below quantify over
every `L >= 1`, every `chiD in R_L`, and every full-width `lambda`.

## 2. The unified elimination (proof core for both theorems)

Every step is an identity in `F2`, valid verbatim at every width `L`; nothing
below uses induction on `L` or a finite check.

**Lemma 0 (digit relocation).** In `F2[q]`, `x^2 = sum_i x_i q^{2i}` (cross
terms `x_i x_j q^{i+j}`, `i != j`, occur pairwise and cancel). Truncated mod
`q^L`, digit `2i` of `x^2` is `x_i` when `2i < L`. Writing `c_k = (x*y)_k` for
the convolution digits (`c_{-1} = 0`), digitwise:

```text
N(x,y)_{2i}   = x_i XOR c_{2i-1}
N(x,y)_{2i+1} = y_i XOR c_{2i}
```

In particular `N(x,y)_0 = x_0` exactly (no cross term reaches position 0).
Machine-verified exhaustively at L2-L8 (section 6, check
`norm_digit_decomposition`).

**Lemma 1 (bilinear normal form).** With digits `d_p` of `chiD` (read `0` above
`top` and above `L-1`),

```text
chiD.N(b) + lambda.(x,y)  =  x^T A y  XOR  u.x  XOR  v.y
A[i][j] = d_{i+j+1}          (i+j+1 >= L or > top  =>  entry 0)
u_i = d_{2i}  XOR lx_i
v_i = d_{2i+1} XOR ly_i.
```

Proof: digit `p` of `chiD` multiplies `N(b)_p`. Its quadratic share is
`d_p * c_{p-1}` — the `q*x*y` term — which for `p >= 1` contributes
`d_p x_i y_j` exactly when `i+j = p-1`, giving `A[i][j] = d_{i+j+1}`; for
`p = 0` it contributes `c_{-1} = 0` (this is the position-0 absorption). Its
linear shares are the Frobenius relocations `d_{2i} x_i` (even `p = 2i`) and
`d_{2i+1} y_i` (odd `p = 2i+1`), plus `lambda` itself. QED (identity).

**Lemma 2 (rank = top).** All nonzero entries of `A` lie in rows and columns
`0..top-1`. The principal `top x top` block `A_t` is anti-triangular with every
anti-diagonal entry `A[i][top-1-i] = d_top = 1`; hence `det(A_t) = 1` over `F2`
and `rank(A) = top` exactly.

(This sharpens the "partial permutation cannot be cancelled" argument of
`INNER_SUM_THEOREM.md` to a one-line determinant; the anti-diagonal entries are
all the top digit itself, so lower `chiD` digits cannot interfere by
construction. The same object `A_t` is what Theorem B inverts.)

**Lemma 3 (kernel = high positions).** The left kernel of `A` is exactly
`{ x : x_i = 0 for i < top }`, of dimension `L - top`. Proof: if `x` is
supported on positions `>= top` then `(x^T A)_j = sum_{i >= top} x_i d_{i+j+1}
= 0` because `i+j+1 >= top+1`; conversely the kernel dimension is `L - rank(A)
= L - top` by Lemma 2, and the high-position space has exactly that dimension.

**Lemma 4 (y-elimination).** `A` is Hankel, hence symmetric
(`A[i][j] = d_{i+j+1} = A[j][i]`). Summing over `y` first, the coefficient of
`y_j` is `(A^T x)_j + v_j = (A x)_j + v_j`, so

```text
S(chiD, lambda) = 2^L * sum_{ x : A x = v } (-1)^{ u.x }.
```

Rows `i >= top` of `A` vanish, so the system is consistent only if
`v_i = 0` for `i >= top`; when consistent, the solution set is a coset of the
left kernel, of size `2^{L-top}` (Lemma 3).

**Lemma 5 (Frobenius-box).** A `chiD` digit at position `p >= 1` contributes
linear digits only at positions `p/2` or `(p-1)/2`, both `< p <= top`. Hence at
positions `>= top`, `u = lx` and `v = ly` exactly: the consistency and
constancy conditions are a box condition on `lambda` alone, with no correction
terms. (For `i >= top`: `2i >= 2 top > top` and `2i+1 > top`, so the `chiD`
shares vanish.)

**Lemma 6 (completion / image-dimension).** The image of `x -> A x` has
dimension `rank(A) = top` (Lemma 2) and is contained in the space `W` of
vectors supported on positions `< top`, which has dimension `top`; hence the
image equals `W` exactly, and `A x = v` is consistent for every `v` supported
below `top`. (This is the explicit image-dimension argument required by the
hostile review; the counting-coincidence phrasing is retired.)

## 3. Theorem A (G1): support, pure-linear exception, magnitude

**Theorem A.** For every `L >= 1`, every `chiD in R_L`, every full-width
`lambda = (lx,ly) in R_L^2`, with `t = top(chiD)`:

1. **(pure-linear exception, `t = 0`).** Then `chiD in {0,1}` and the exponent
   `chiD.N(b) + lambda.b` is linear in `(x,y)`; exactly

```text
S(0,(0,0))  = +2^{2L},              S(0,lambda)  = 0 for lambda != 0;
S(1,(1,0))  = +2^{2L},              S(1,lambda)  = 0 otherwise.
```

   The nonzero `lambda` is precisely the cancelling linear character induced by
   the position-0 digit (`N(b)_0 = x_0`); note it is NOT inside any support box,
   because at `t = 0` there is no quadratic part to absorb it. This exception is
   part of the theorem statement, matching the hostile-review requirement.

2. **(support box, `t >= 1`).** `S(chiD,lambda) != 0` iff `lx` and `ly` both
   vanish on every digit position `>= t`. (Consistency needs `v_i = 0`, i.e.
   `ly_i = 0` for `i >= t` — Lemma 4; constancy of the coset sum needs
   `u_i = 0`, i.e. `lx_i = 0` for `i >= t` — Lemmas 3-4; both are box
   conditions on `lambda` alone by Lemma 5.)

3. **(magnitude).** On the support box, `|S(chiD,lambda)| = 2^{2L-t}` exactly:
   the `y`-sum contributes `2^L` (Lemma 4), the solution coset contributes
   `2^{L-t}` (Lemma 3), and the remaining factor is a sign.

4. **(position-0 clause).** For `t >= 1`, the digit `d_0` occurs in neither `A`
   (all its indices are `>= 1`) nor any consistency condition (`u_i, v_i` with
   `i >= t` have zero `chiD` share); it enters only the affine sign offset
   `alpha_0 = d_0` of Theorem B. Hence replacing `chiD` by `chiD + 1` changes
   neither the support set nor `|S|` at any `lambda`. (Clause 1 is the
   complementary fact that at `t = 0` the position-0 digit is the whole story.)

5. **(width firewall).** Theorem A speaks only about the full-width inner sum
   over `b in R_L^2` with full-width `lambda`. In every downstream composition
   (inc pieces, witness truncation to width `L-1`), the truncation acts at the
   OUTER level by determining which `lambda` arise; it is never a modification
   of the inner sum. Any application must instantiate the theorem with the
   ambient width of the sum actually being evaluated. Mixing widths has been
   the source of every refuted naive law in this campaign; this clause is part
   of the theorem.

Proof: Lemmas 0-6; the `t = 0` case is the explicit linear sum in item 1.
Every lemma is an identity at arbitrary `L`; there is no induction and no
finite-extrapolation step. QED.

## 4. Theorem B (G2): exact integer value, including sign

**Lemma 7 (inverse-Hankel inverse).** Let `t >= 1` and

```text
c(z) = 1 + d_{t-1} z + d_{t-2} z^2 + ... + d_1 z^{t-1}   in F2[z],
r(z) = r_0 + r_1 z + ... + r_{t-1} z^{t-1},   r(z) c(z) = 1 mod z^t,
r_0 = 1,   r_n = XOR_{k=1}^{n} d_{t-k} r_{n-k}   (1 <= n < t).
```

Reversing the columns of `A_t` (`C = A_t P`) gives an upper-triangular Toeplitz
matrix with first row `(d_t, d_{t-1}, ..., d_1) = (1, d_{t-1}, ..., d_1)`;
`C^{-1}` is upper-triangular Toeplitz with first row `r`; hence

```text
B := A_t^{-1} = P C^{-1},      B[i][j] = r_{i+j-(t-1)}  if i+j >= t-1, else 0.
```

(Verified algebraically above and certified by direct `F2` multiplication
`A_t * B = I` for every `chiD` at every tested precision; section 6,
`G2_B_inverse_certificate`. The recurrence for `r` was also cross-checked
against an independent series inversion; `G2_inverse_series_crosscheck`.)

**Theorem B.** For every `L >= 1`, every `chiD in R_L`, every full-width
`lambda`:

1. **(`t >= 1`, support box).** If `lambda` lies in the Theorem A box (both
   components vanish on positions `>= t`), then with
   `alpha_i = d_{2i}`, `beta_i = d_{2i+1}` (`0 <= i < t`, digits above `top`
   read as zero),

```text
S(chiD, lambda) = (-1)^f * 2^{2L-t},
f = (lx XOR alpha)^T B (ly XOR beta)          over F2, indices 0..t-1.
```

   Proof: on the box, `u_{<t} = lx_{<t} XOR alpha` and `v_{<t} = ly_{<t} XOR
   beta`; rows `i < t` of `A` involve only `x_{<t}` (Lemma 1), so consistency
   forces the unique value `x_{<t} = B v_{<t}` (Lemma 7), while `x_{>= t}` is
   free with `u_{>= t} = lx_{>= t} = 0` on the box. Lemma 4 then gives
   `S = 2^L * 2^{L-t} * (-1)^{u_{<t}.B v_{<t}}`. QED.

2. **(digit-expansion form).** Equivalently, with full untruncated carryless
   product digits `q<n> = (lx*ly)_n`,

```text
f = XOR_{h=0}^{t-1} r_h q<t-1+h>  XOR  XOR_i X_i lx_i  XOR  XOR_j Y_j ly_j  XOR  C,
X_i = XOR_{i+j>=t-1} r_{i+j-(t-1)} beta_j,   Y_j = XOR_{i+j>=t-1} r_{i+j-(t-1)} alpha_i,
C   = XOR_{i+j>=t-1} r_{i+j-(t-1)} alpha_i beta_j.
```

   This is the same `F2` form expanded; machine-verified identical to the
   matrix form for every in-box `lambda` at every tested precision
   (`G2_digit_expansion_equivalence`). The product digits are full-width: lower
   `chiD` digits activate boundary digits `q >= t` through `r` (e.g. `chiD=6,7`
   at `t=2` need `q<2>`), which is exactly why truncated-product fits fail.

3. **(pure-top corollary).** For `chiD = 2^t` (`c(z) = 1`, `r = 1`, `B` the
   anti-diagonal identity):

```text
t = 2m:   f = q<2m-1> XOR ly_{m-1};
t = 2m+1: f = q<2m>   XOR lx_m.
```

   Derived from item 1: for `chiD = 2^t` the inverse series is trivial
   (`c(z) = 1`, `r = 1`), so `B[i][j] = 1` iff `i+j = t-1`; the only possible
   nonzero offsets are `alpha_m = d_{2m}` with `2m = t` (t even, `m = t/2`) and
   `beta_m = d_{2m+1}` with `2m+1 = t` (t odd, `m = (t-1)/2`), and the paired
   partner digit (`beta_{m-1} = d_{t-1}` resp. `alpha_m = d_{t-1}`) vanishes,
   as does the `alpha*beta` cross term by parity. The alternation is exactly
   the alternation of whether the top digit sits on the x-side or the y-side
   of the Frobenius relocation. Verified against the general form at every
   tested precision (`G2_pure_top_corollary`); the naive extrapolation
   `q<2> XOR ly_0` for `t = 3` fails 32/64 points, as recorded in
   `AGENT_SIGN_LAW.md`.

4. **(pure-linear exception, `t = 0`).** Exactly as Theorem A item 1:
   `S(0,(0,0)) = S(1,(1,0)) = +2^{2L}` and zero elsewhere; the sign is `+`
   in both degenerate cases (the cancelling exponent is identically zero).
   There is no inverse-Hankel block at `t = 0`; the exception clause replaces
   the formula, and both theorems carry it verbatim.

5. **(width firewall).** As Theorem A item 5: this is the exact value of the
   FULL-width inner sum only; composition truncations act at the outer level.
   In particular the sign law must never be applied to a truncated `lambda`
   space without re-instantiating the theorem at the true ambient width.

## 5. Independent re-read: gaps, stale claims, dispositions

Line-by-line re-read of the four source documents. Findings:

```text
F1  STALE HEADER (corrected, permitted edit). INNER_SUM_THEOREM.md status line
    said "sampled at L4" and "the general-L proof below has NOT yet passed the
    hostile line-review gate". Both stale: (a)
    results/inner_sum_l4_exhaustive.json records a completed exhaustive L4 run
    (1024 characters, all pass); (b) INNER_SUM_HOSTILE_REVIEW.md records a
    completed hostile review whose two computational attacks survived and whose
    three required fixes are all present in the current theorem text. The
    review itself conditions promotion on "fixes and one independent re-read" —
    this note is that re-read. Header corrected; content of the file untouched.

F2  STALE CONTENT (flagged, not edited — outside the permitted edit).
    INNER_SUM_THEOREM.md "## Sign" section says the sign is "[OPEN but finite]"
    and "General form to be determined"; this is superseded by
    AGENT_SIGN_LAW.md (written later the same day) and by Theorem B here. Same
    for the "## What is NOT yet done" list (items 1-3 are fixed in the current
    text; the hostile review has happened). Both are flagged in the corrected
    header so no reader takes them as current.

F3  RANK-LEMMA SHARPENING (no error). The draft proves rank(M) = top via row
    support + an uncancellable partial permutation. Correct but indirect; the
    promotion replaces it with the anti-triangular determinant of A_t
    (Lemma 2), which simultaneously certifies invertibility for Theorem B.

F4  COMPLETION-LEMMA PHRASING (fixed upstream, confirmed). The hostile review
    required the image-dimension argument instead of a counting coincidence;
    the current text contains it; restated as Lemma 6 here.

F5  DRAFT ITEM 3 WORDING (closed in promotion). "Characters supported only at
    position 0 are exactly linear" does not name chiD = 0. Theorem A item 1
    states the t = 0 class explicitly as {0,1} with the exact cancelling
    lambdas and the + sign.

F6  AGENT_SIGN_LAW.md lacks (i) a packaged theorem statement with explicit
    quantifiers, (ii) any width-firewall statement, (iii) an explicit
    position-0 integration (d_0 enters only through alpha_0). All three are
    supplied by Theorem B items 1, 5, and the alpha_0 remark in Theorem A
    item 4 / Lemma 1. Its B_ij = r_{i+j-(t-1)} characterization is proved here
    (Lemma 7) rather than asserted.

F7  SIGN CONVENTION (confirmed). f = 0 means S > 0; reproduced against every
    published table (section 6).

F8  OUT-OF-SCOPE DEBT PRESERVED (not promoted, unchanged). The hostile-review
    addendum's 2^41 measure bookkeeping is verified at L4 only and is NOT
    promoted by this note; nor are G3-G18.
```

## 6. Re-verification record (exact, finite)

Harness: `~/scratch/inner_promotion_g1g2/verify.py`, pure Python integers;
values are counts of `(-1)^digit`, so no float and no overflow anywhere. The
full Walsh spectrum of `b -> (-1)^{chiD.N(b)}` is computed per `chiD` by an
exact integer FWHT over `R_L^2` and compared pointwise, for every `lambda` in
the FULL `2^{2L}` space, against the theorem predictions. The FWHT itself is
cross-validated against the literal double-sum definition for all `(chiD,
lambda)` at L3 and L4 (512 + 4096 points, 0 mismatches).

Machine-readable per-check results: `results/inner_promotion_g1g2.json`.
Summary (all at FULL width, all `chiD in R_L` including `chiD = 0`):

| check | L3 | L4 | L5 | L6 | L7 | L8 |
|---|---|---|---|---|---|---|
| norm digit decomposition (Lemma 0), points | 64 | 256 | 1024 | 4096 | 16384 | 65536 |
| G1 support+magnitude, (chiD,lambda) points | 512 | 4096 | 32768 | 262144 | 2097152 | 16777216 |
| G1 position-0 invariance, points | 192 | 1792 | 15360 | 126976 | 1032192 | 8323072 |
| G1 kernel attack (kernel = high positions), x-points | 48 | 224 | 960 | 3968 | 16128 | 65024 |
| G1 rank = top, chiD tested | 6 | 14 | 30 | 62 | 126 | 254 |
| G1 image consistency (all 2^t targets) | 20 | 84 | 340 | 1364 | 5460 | 21844 |
| G2 exact integer equality, points | 448 | 3840 | 31744 | 258048 | 2080768 | 16711680 |
| G2 nonzero values | 73 | 585 | 4681 | 37449 | 299593 | 2396745 |
| G2 digit-expansion equivalence, points | 72 | 584 | 4680 | 37448 | 299592 | 2396744 |
| G2 A_t*B = I certificate, chiD | 6 | 14 | 30 | 62 | 126 | 254 |
| G2 r-series crosscheck, chiD | 6 | 14 | 30 | 62 | 126 | 254 |
| G2 pure-top corollary, points | 20 | 84 | 340 | 1364 | 5460 | 21844 |

Zero violations in every cell. The G2 nonzero counts at L3/L4/L5 reproduce the
artifacted counts 73/585/4681 of `AGENT_SIGN_LAW.md` exactly (independent
re-derivation, different method: exact FWHT vs the original brute-force
comparison). The published L3 sign tables for `chiD = 1..7` and the L4
`chiD = 8` table were also re-checked entry by entry against the computed
spectra: 0 mismatches (112 + 64 entries).

Negative controls (all fail as required):

```text
G1 wrong-law control ("support = positions >= LOWEST set position"):
   violations 48 (L3), 672 (L4), 6672 (L5), 58752 (L6), 491760 (L7).
G2 single-product-digit control (f = q<j> XOR linear subset, with and without
   free affine constant): chiD = 6,7 need minimum 4/16 mismatches at every
   tested precision, both strict and affine — reproducing the artifact.
```

L8 extension: the same battery ran exhaustively at L8 (255 chiD, full 2^16
lambda space, 16,777,216 G2 exact-value points) with zero violations in every
check, including both negative controls. The finite evidence therefore stands at
exhaustive L3-L8, full width, full character range. Nothing general rests on it.

## 7. Hostile self-critique (attacks on this promotion)

Attacks launched against my own promotion; each with the outcome.

1. **FWHT convention attack.** If the interleaved index `x | (y<<L)` or the
   unnormalized transform were wrong, signs/magnitudes would scramble.
   Mitigation: exhaustive cross-check against the literal nested-sum
   definition at L3 and L4 over ALL `(chiD, lambda)` (4624 points, 0
   mismatches), plus exact reproduction of all published tables and of the
   artifact's nonzero counts 73/585/4681 at L3/L4/L5. SURVIVES.
2. **"Proved-general" audit.** Is any step secretly finite? Lemmas 0-7 are
   identities of polynomials over F2 at arbitrary `L`; the only place
   `L` enters is the truncation bound, handled explicitly (`top <= L-1`;
   kernel dimension `L - top`). No induction on `L`, no sampling argument, no
   "pattern holds at all tested precisions" step anywhere in the proofs. The
   finite checks are pure corroboration. SURVIVES.
3. **Boundary attack at `t = L-1`.** Box = both components `< 2^{L-1}`;
   kernel = `{0, q^{L-1}}`, dimension 1 = L - t; coset size 2^{L-t} = 2;
   magnitude 2^{2L-t} = 2^{L+1} — all consistent; verified at every L tested
   (e.g. `chiD = 2^{L-1}` rows). SURVIVES.
4. **Position-0 attack.** Claim: `d_0` never affects support or magnitude for
   `t >= 1`. Checked structurally (Lemma 1: `A` indices start at 1; Lemma 5:
   consistency/constancy conditions at positions `>= t` see no `chiD` share)
   and exhaustively (chiD vs chiD+1 identical nonzero sets and magnitudes at
   every lambda, L3-L8, 0 violations — including the artifact's chiD=2 vs
   chiD=3 claim). `d_0` DOES enter the sign via `alpha_0`, and the promotion
   says exactly that. SURVIVES.
5. **Pure-linear exception attack.** Could the `t = 0` clause hide in the box
   language? No: at `t = 0` the "box" would be `lambda = 0`, but `chiD = 1` is
   supported at `lambda = (1,0)`, outside any box — this is precisely the
   hostile-review catch, and the promoted statements carry `t = 0` as a
   separate clause with exact values and `+` signs (verified: L3 table for
   `chiD = 1` is the single `+` at `(lx,ly) = (1,0)`). SURVIVES.
6. **Firewall attack.** Could a reader apply Theorem B to the truncated
   witness sums of the inc-piece composition? The statements now name the
   object (full-width sum over `R_L^2`, full-width `lambda`) and both carry an
   explicit firewall clause; the known failure mode (mixing widths) is named.
   What is NOT proved here is any statement about truncated sums — recorded as
   out of scope. SURVIVES (as scoping, not as a composition theorem).
7. **Inverse-series attack.** `r` recurrence vs. independent polynomial
   inversion: identical for every `chiD` at L3-L8;
   `A_t * B = I` certified by direct multiplication for every `chiD`. The
   column-reversal identity of Lemma 7 was re-derived independently in this
   note. SURVIVES.
8. **Sign-convention attack.** `(-1)^f` with `f = 0` positive; every published
   table entry reproduced (176 entries). The `+2^{2L}` degenerate signs
   verified. SURVIVES.
9. **Digit-expansion "equivalently" attack.** The two forms are the same `F2`
   form expanded; checked exhaustively in-box at L3-L8 (up to 2396744 points
   at L8), 0 mismatches. SURVIVES.
10. **Evidence-coverage attack.** Exhaustive over `chiD` AND over the full
    lambda space at L3-L8 — not samples, not the "nonzero lambdas only" of the
    earlier artifacts. The one thing finite evidence cannot do here is rule out
    a width-dependent exception at some `L > 8`; but no proof step depends on
    `L` beyond polynomial identities, so no such exception can exist without
    contradicting an explicit lemma. SURVIVES.
11. **Stale-doc attack.** `INNER_SUM_THEOREM.md` still contains the outdated
    `## Sign` / `## What is NOT yet done` sections (content edits are outside
    this task's permission). Mitigation: the corrected header points every
    reader to this note and to `AGENT_SIGN_LAW.md`. RESIDUAL, DOCUMENTED.
12. **Overclaim attack.** Does this promotion silently promote G3+? No: section
    0 and section 8 list what is explicitly not established. SURVIVES.

Nothing was found that survives as a defect in the two promoted statements;
residuals are the documented out-of-scope items (attack 11 residuals, section 8).

## 8. What this promotion does NOT establish

- Any composition-layer statement (G3 chiD=0 outer layer, G4 joint layer,
  G5/G6 piece coefficients): the firewall clause of both theorems is exactly
  the boundary at which those gaps begin.
- The general-`L` measure-side bookkeeping of the hostile-review addendum
  (the `2^41` derivation remains an L4 fact).
- Anything about truncated-width inner sums; only full-width sums are covered.
- Width-anchor piece laws, orbit/backbone theorems, and all G7-G18 items.
