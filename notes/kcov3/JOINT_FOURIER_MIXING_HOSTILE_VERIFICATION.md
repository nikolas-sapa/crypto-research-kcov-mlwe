# Hostile verification memo: joint Fourier mixing

Date: 2026-12-16. Target: `JOINT_FOURIER_MIXING.md`.
Artifact: `results/joint_fourier_mixing.json`.

## Verdict

Draft accepted for integration after correction of one implementation error found during
the audit. The theorem is strong but narrow: it proves precision-uniform joint mixing and
the limiting floor `lim_m invlim(m)=9/20`; it does not solve the exact value of
`invlim(2)`.

## Implementation error caught

The first audit binary used a shift-multiplication loop that both updated `yy` and shifted
by `i` again. This double shift corrupted multiplication whenever the multiplier had bit
one set and caused false failures in the rank and trace tests. The error was isolated by a
minimal `(0,1)x(0,1)` multiplication control. After correction to use the already-shifted
`yy` directly, all audits pass. This failure is recorded because it validates the hostile
workflow: the first positive theorem draft would otherwise have rested on inconsistent
finite evidence.

## Line-by-line attack surface

1. **Quadratic exponential lemma.** Accepted. The polar radical decomposition is standard
   for affine-quadratic Boolean functions. The zero-or-`2^(-r/2)` alternative is exactly
   what the exhaustive spectra show.
2. **Norm-rank proof.** Accepted in the revised direct form. The square terms have no mixed
   second difference in characteristic two, so the norm polar form is exactly the shifted
   cross term. The size-`h` anti-diagonal minors in the two input components give rank
   `2h`; lower character digits cannot remove those pivots. This removes the earlier
   compressed dependence on Theorem FS.
3. **Multiplication-rank law.** Accepted in the revised direct form. The explicit pair
   multiplication law exposes disjoint anti-diagonal pivot families; lower digits are
   lower-triangular noise. All nonzero characters at `K=1..4` match the leading-degree
   law, and the mutated-law control fails as expected.
4. **Block-rank lower bound.** Accepted. Diagonal norm blocks and the off-diagonal
   multiplication block are genuine submatrices, so their ranks lower-bound the joint polar
   rank. There is no cancellation objection: cancellation cannot reduce the rank of a
   fixed submatrix.
5. **No unit characters.** Accepted in q-pair coordinates. Earlier unit coefficients in
   flattened t-bit coordinates were artifacts of treating sigma-fixed base elements as
   independent t-bit vectors. In q-pair coordinates the norm monomials span the base ring,
   consistent with `N(t^i)=q^i`.
6. **Shell count.** Accepted as a crude bound. Height-`j` characters are bounded by the
   cumulative count `16^(j+1)`, so the tail is geometric once `m>=3`. The rate is weak but
   uniform in precision, which is all the corollary needs.
7. **Initial covariance.** Accepted only under explicit independence. The covariance
   Fourier factor is bounded by one precisely because it is independent of sample
   increments. Correlated adversarial covariance is outside scope and remains flagged.
8. **Uniform-Gram acceptance.** Accepted after resolving the apparent dimension mismatch.
   The trace term sees `y` only modulo `q^s` because of the outer `q`, so the two high
   Gram-`y` digits are inert for acceptance. Thus uniform full Gram states induce the same
   uniform raw `(c,u,w)` count as the stationary parametrization.
9. **Precision order.** Accepted. The bound is uniform in `K` before the precision limit,
   so no interchange-of-limits fallacy occurs. The separate squeeze theorem then handles
   joint paths.
10. **Overclaim check.** Accepted. The note does not claim `invlim(2)` exactly and does
    not claim operational key recovery.

## Exact computational evidence

- norm polar-rank and multiplication-rank laws exhaustive at `K=1..4`, zero mismatches;
- full joint polar-rank lower bound exhaustive at `K=2,3`, zero failures;
- exact Fourier spectra at `K=1,2,3`: no nontrivial unit coefficients, maximum proper
  magnitude `1/2`;
- uniform Gram acceptance exact matches at `K=1,2,3` in the Python artifact and at `K=4`
  in an independent optimized enumeration;
- wrong multiplication law fails, confirming negative-control sensitivity.

## Remaining limitations

1. The mixing rate is not optimized and does not give useful numerical constants at `m=2`.
2. Exact finite `invlim(2)` remains open; compressed exact evidence now favors the conditional candidate `9088/19685`, not `9/20`.
3. The theorem is asymptotic and uniform-bit only; it does not analyze nonuniform noise,
   module rank, or correlated covariance.
