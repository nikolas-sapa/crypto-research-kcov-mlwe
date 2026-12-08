# Independent theorem audit

## Rank-one and HNF game

Checked formulation: `x in R^(d+m)`, `b=[A|I_m]x`, leak `E=x*x`. Rank-one KCov-RLWE is `d=1`, with `x=(s,e_1,...,e_m)`. Square HNF module form is `m=d`, hence `x in R^(2d)`.

## Exact modulus and structural conditions

Required conditions:

1. `q` is even, so the quotient map `Z/qZ -> Z/2Z` exists;
2. `n` is a positive integer for Theorem 1;
3. `n` is a power of two for the nilpotent local-ring formulation used in Theorems 2 and 3;
4. `A` is product-uniform, hence coefficientwise independent uniform modulo 2;
5. the random-branch output is independent uniform, independent of `A` and the covariance hint;
6. the covariance hint is the exact covariance of the same hidden vector in the real branch;
7. advantage means the absolute acceptance gap, not the factor-1/2 guessing-probability convention.

No primality, splitting, invertibility or noise-width condition is used. Pure powers of two and even composite moduli are both covered.

The power-of-two condition is not algebraically necessary for Theorem 1 because `1^n+1=0` in `F2` for every positive `n`; it is the motivating cyclotomic setting and is necessary for the local presentation `F2[t]/(t^n)` used later.

The audit also noted an ambiguity in whether covariance is computed over integers or in `R_q`. Both formulations are compatible: either reduce integral covariance modulo 2, or further reduce covariance already computed modulo even `q`.

## Probability rederivation

Reduction modulo 2 is exact in both branches. At augmentation, `aug(z zbar)=aug(z)` because augmentation is a ring homomorphism and conjugation fixes `X=1`. Hence if `X_j=aug(x_j)`, then `aug(E)=sum_j X_j`.

Let `c_j=sum_i aug(A_ij)` and `beta=sum_i aug(b_i)`. In the real branch,

```text
beta = sum_j c_j X_j + sum_i X_{d+i}.
```

If every `c_j=1`, this equals `sum_j X_j+sum_i X_{d+i}=aug(E)` with probability 1. The independent uniform entries of `A` make each `c_j` an independent uniform bit, so the gate probability is `2^-d`.

In the random branch, `beta` is independent uniform even conditioned on `A,E`, so conditional equality has probability 1/2. Acceptance probabilities are therefore exactly `2^-d` and `2^-(d+1)`. Advantage of this distinguisher is exactly `2^-(d+1)`.

## One-sample case

For `m=1,d=1`, the gate is simply odd `aug(a)`. Real equality probability is 1, random equality probability 1/2, and unconditional acceptance rates are 1/2 and 1/4. This matches exhaustive verification.

## Module audit

No additional invertibility or splitting assumption enters at module rank `d`. However, advantage is exponentially small in `d`; the result is meaningful as a constant only for fixed small rank. The natural decisional HNF game is not identical to BJTW's positive search-hardness theorem, which uses prime unramified moduli and does not cover ring rank one.

## Order-three nonlinear audit

The completed residual identity

```text
W=(1+N(a))E+N(b)=N(s+sigma(a)e)
```

was independently re-derived. Expansion gives `N(z)=z0+(1+z0)z1 t^2+O(t^3)`.

For the random branch conditioned on `a0=0`, the key low-coefficient identity is

```text
W2 = E2 + a1 E0 + (1+b0)b1.
```

This makes the branching consistency test real-complete and gives the covariance-conditioned random pass table:

```text
E0=1        -> 3/4
E0=0,E2=0   -> 1
E0=0,E2=1   -> 1/2.
```

Hence the distribution-dependent advantage formula in Theorem 3 is correct. In the uniform-bit model, the low covariance coefficients depend only on four independent uniform input bits, giving `(p1,p00,p01)=(1/2,3/8,1/8)` and advantage `11/32`.

## Gaps and cautions

1. Theorem 1 proves advantage of the parity distinguisher, not optimality among all distinguishers.
2. Affine-linear exhaustion covers linear readouts of covariance coefficients, not arbitrary nonlinear postprocessing.
3. Theorem 3 is distribution-dependent. Degenerate or high-nilpotent covariance distributions can reduce its advantage to the baseline.
4. Norm-image support shows larger uniform-bit leakage, but its asymptotic scaling is unproved.
5. Construction-level transfer requires exact covariance recovery from the descriptor. Approximate or intentionally randomized descriptors need separate analysis.
