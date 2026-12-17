# Inner exponential sum theorem (proof draft)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Status header corrected 2026-12-16 (post-fix independent re-read, see
`INNER_PROMOTION_G1G2.md`). The two prior claims below were stale:
(a) "sampled at L4" — `results/inner_sum_l4_exhaustive.json` records a completed
exhaustive L4 run (1024 characters, all pass); (b) "has NOT yet passed the hostile
line-review gate" — the hostile line review is complete
(`INNER_SUM_HOSTILE_REVIEW.md`): both computational attacks (kernel exactness
L3-L5, image consistency L4) survived, the three required repairs are present in
the text below, and the post-fix independent re-read is recorded in
`INNER_PROMOTION_G1G2.md`, which also promotes the sign law (the `## Sign` and
`## What is NOT yet done` sections below are superseded by `AGENT_SIGN_LAW.md`
and `INNER_PROMOTION_G1G2.md`). The support/magnitude theorem is PROMOTED:
proved for general L by the width-uniform proof below, re-verified exactly and
exhaustively at L3-L7 in `results/inner_promotion_g1g2.json`.

## Setting

Work in the digit algebra `R_L = F2[q]/(q^L)`: elements are width-`L` digit vectors,
addition is componentwise xor, multiplication is carry-free convolution. Write
`N(x,y) = x^2 + q xy + q y^2` for elements `b=(x,y)`. Since the characteristic is 2,
squaring is Frobenius-linear: `(sum x_i q^i)^2 = sum x_i q^{2i}` (machine-validated,
zero exceptions, precisions 2-5).

For a character `chiD` on `N(b)` digits and a linear character `lambda` on the full
digit vector of `b=(x,y)`, define

```text
S(chiD, lambda) = sum_{b in R_L^2} (-1)^{ chiD.N(b) + lambda.b }.
```

## Theorem (draft)

Let `top = max{ p >= 1 : chiD has a digit at position p }`, or `top = 0` if no such
position exists. Then:

1. (support) for characters with quadratic reach (`top >= 1`): `S != 0` iff
   `lambda` vanishes on digit positions `>= top` within each component.
   Characters with `top = 0` are exempt from this clause and follow item 3;
2. (magnitude) nonzero `|S| = 2^{2L - top}` in all cases;
3. (position 0) the bottom digit `N(b)[0] = x[0]` exactly, so position-0 digits of
   `chiD` contribute only a linear character. Characters supported only at
   position 0 are exactly linear: `S` is nonzero precisely when `lambda` is the
   cancelling character, with magnitude `2^{2L}`. For characters with `top >= 1`
   the position-0 digit of chiD is absorbed by the pairing and does not alter
   the support box (machine-validated: chiD=2 and chiD=3 supports identical).

## Proof

Write the exponent as a digitwise F2 function. Position `p` of `N(b)` receives:
- from `x^2`: digit `x[p/2]` when `p` even, else nothing (Frobenius-linear);
- from `q y^2`: the digit of `y^2` at position `p-1`, i.e. `y[(p-1)/2]` when `p`
  odd, else nothing — both linear contributions are exact digit relocations;
- from `q xy`: the convolution digit `(xy)_{p-1} = XOR_{i+j=p-1} x[i] y[j]` — the
  ONLY quadratic contribution.

Hence the exponent is `E(b) = L(b) + Q(b)` where `L` is linear and

```text
Q(b) = sum over p in supp(chiD), p>=1 of  sum_{i+j=p-1} x[i] y[j].
```

The quadratic part is a pure bilinear pairing between the `x`-digits and `y`-digits
with matrix `M` concentrated on anti-diagonals `i+j = p-1`.

**Lemma (pairing rank).** `rank(M) = top`. Proof: every nonzero entry of `M` lies
on some anti-diagonal `i+j = p-1` with `p <= top`, hence in a row `i <= p-1 <=
top-1` — at most `top` nonzero rows, so `rank(M) <= top`. Conversely, position
`top` in supp(chiD) contributes exactly the anti-diagonal entries `(i, top-1-i)`
for all valid indices, and since `top <= L-1` every `i in 0..top-1` has
`j = top-1-i` valid: these are `top` entries in distinct rows and distinct columns
(a partial permutation of size `top`). Lower positions of chiD contribute only to
strictly lower anti-diagonals — each position feeds exactly one anti-diagonal — so
they can never cancel the top one. Hence `rank(M) >= top`, and equality holds.
This lemma is now clean; no hostile flag remains on it.

**Lemma (triangular absorption).** Sum over `y` first. For fixed `x`, the exponent
is linear in `y` with coefficient vector `c_y = lin_y + x^T M` (here `lin` collects
both `lambda` and the Frobenius-relocation digits of chiD). The `y`-sum equals
`2^L` when `c_y = 0` and `0` otherwise, so only `x` solving `x^T M = lin_y`
contribute. Since column `j` of `M` is zero for every `j >= top` (entries require
`i+j = p-1 <= top-1`), the vector `x^T M` is supported on positions `< top`;
consequently if `lin_y` has any digit at a position `>= top` the system is
inconsistent and `S = 0`. This is the `y`-half of the support law.

**Lemma (kernel = high positions).** The left kernel of `M` is exactly the space
of `x` supported on digit positions `>= top`. Proof: if `x` is supported on
positions `>= top` then `(x^T M)[j]` is a sum over entries `M[i][j]` with
`i >= top`, but every nonzero entry has `i <= top-1` — so `x^T M = 0`; that space
has dimension `L - top`. Since `rank(M) = top`, the left kernel has dimension
exactly `L - top`, hence equality. QED clean.

**Lemma (completion of support and magnitude).** Suppose `lin_y` vanishes on
positions `>= top`. The image of the map `x -> x^T M` has dimension `rank(M) = top`
and is contained in the space of vectors supported on positions `< top` (columns
of `M` beyond `top-1` vanish), which itself has dimension `top`; hence the image
EQUALS that space exactly, and the system `x^T M = lin_y` is consistent for every
in-box `lin_y` — computationally falsification-tested at L4 with zero violations.
The solution set is an affine space of dimension `L - top` — a coset of the kernel.
The remaining exponent on this coset is linear in `x`; it is constant on the coset
iff `lin_x` vanishes on the kernel, which by the kernel lemma means exactly that
`lin_x` vanishes on positions `>= top` — the `x`-half of the support law. When
constant, the sum is a single sign times `2^L` (from the `y`-sum) times `2^{L-top}`
(coset size), giving `|S| = 2^{2L - top}` exactly; when nonconstant the coset
sum is zero. QED — the counting matches the machine-validated values
`2^6/2^5/2^4` at `L=3` for `top = 0/1/2` exactly. No hostile flag remains on the
magnitude bookkeeping.

**Application boundary (firewall).** This theorem concerns the full-width inner
sum over `b in R_L^2`. In the inc-piece composition the witness components are
truncated to width `L-1`; that truncation acts on the OUTER level (it shapes which
`lambda` arise through the multiplication matrices), not on the inner sum itself.
Any use of this theorem inside the composition must carry the truncation at the
outer level only — mixing the two has been the source of every refuted naive law
in this campaign.

**Lemma (Frobenius digits never disturb the box).** The linear digits contributed
by chiD position `p` land at positions `p/2` or `(p-1)/2`, both strictly below `p`
for `p >= 1`. Hence at positions `>= top` the linear part `lin` coincides with
`lambda` exactly — which is why the support law is a clean box condition on
`lambda` alone, matching the artifact exactly.

**Position 0.** `N(b)[0] = x[0]^2 = x[0]` since position 0 receives no cross term
(the q-factor shifts it away) and Frobenius fixes position 0. Hence chiD digits at
position 0 add exactly the linear character `x[0]` — absorbed into lambda, and for
`top >= 1` the pairing absorbs it entirely (support unchanged — machine-validated:
chiD=2 and chiD=3 supports identical).

## Sign

The sign at nonzero characters is itself a digit of the same algebra: at L3,
`sign = (-1)^{(lx.ly)[1] + ly[0]}` for the top character (exact fit, all 16 lambda).
General form to be determined by the same triangular analysis — the sign is the
quadratic residue of the elimination, a recursive instance of the same problem
one dimension down. [OPEN but finite.]

## Machine validation status

- exhaustive at L3: all 128 (chiD,lambda-truncated) characters — support, magnitude,
  linear-cancellation, pairing-rank agreement, zero mismatches;
- 64-character sample at L4: zero mismatches;
- wrong-law control (lowest-position dependence) fails as required;
- full-width support law verified exactly on the 64-character lambda space.

## What is NOT yet done

- the three flagged proof lines;
- general-L induction (the triangular structure is uniform in L, so the proof
  should lift directly once the rank lemma is exact);
- the width-truncation of the witness components in the inc piece (the composition
  uses full-width lambda; the truncation enters at the outer level, verified
  numerically but to be incorporated in proof);
- hostile line review.

## SIGN TABLES (exact, L3) — partial decoding status

chiD=4 (top2): known law sign = (-1)^((lx.ly)[1]+ly0) — zero mismatches, all 16.
chiD=2 (top1) sign table over its position-0 box (rows lx, cols ly):

```text
       ly=0 1 2 3
lx=0:  +  + . .
lx=1:  -  + . .
lx>=2: .  . . .   (outside support)
```

f(lx0,ly0) = lx0 + lx0.ly0 over F2 — again linear-plus-product, same algebra.
chiD=6 (top2 with position-1 digit) differs from chiD=4 by the absorbed linear
shift, confirming signs transform under position-1 chiD digits as the triangular
elimination predicts, but the fully general closed form is not yet written.
The sign law is NOT load-bearing for magnitude/support applications downstream;
it matters only for exact interference-character values. Status: open finite
problem, partially decoded, evidence exact.
