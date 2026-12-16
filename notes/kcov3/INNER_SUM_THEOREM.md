# Inner exponential sum theorem (proof draft)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Status: PROOF DRAFT — machine-validated exhaustively at L3 and sampled at L4
(`results/inner_sum.json`, all checks pass, effective negative controls), but the
general-L proof below has NOT yet passed the hostile line-review gate. Finite-precision
statements are exact as artifacted; the general theorem is a draft.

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

1. (support) `S != 0` iff `lambda` vanishes on digit positions `>= top` within each
   component;
2. (magnitude) nonzero `|S| = 2^{2L - top}`;
3. (position 0) the bottom digit `N(b)[0] = x[0]` exactly, so position-0 digits of
   `chiD` contribute only a linear character; characters with `top = 0` follow exact
   linear cancellation.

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
is linear in `y` with coefficient vector `c_y = lin_y + x^T M`. The inner character
sum vanishes unless `c_y` restricted to positions... [WRITE EXACTLY: the support
law emerges because `x^T M` has support only on positions `< top` of `y` — the
triangularity — so lambda components on positions `>= top` cannot be canceled].

**Lemma (radical count).** On the support set, the number of solutions `x` of the
consistency system is `2^{dim ker M + ...}` — giving magnitude `2^{2L-top}` after
the double counting is divided. [HOSTILE FLAG: the exact exponent bookkeeping
must match the machine-validated values: 2^6/2^5/2^4 at L3 for top 0/1/2 —
write the counting line by line and check each against the artifact].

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
