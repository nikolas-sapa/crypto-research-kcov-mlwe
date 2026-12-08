# Independent theorem audit

## Rank-one and HNF game

Checked formulation: `x in R^(d+m)`, `b=[A|I_m]x`, leak `E=x*x`. Rank-one KCov-RLWE is `d=1`, with `x=(s,e_1,...,e_m)`. Square HNF module form is `m=d`, hence `x in R^(2d)`.

## Exact modulus conditions

Required conditions are exactly:

1. `n` is a power of two;
2. `q` is even, so the quotient map `Z/qZ -> Z/2Z` exists;
3. the covariance hint is the exact covariance of the same hidden vector;
4. the random branch uses independent uniform `b` while retaining the same style of covariance hint.

No primality, splitting, invertibility or noise-width condition is used. Pure powers of two and even composite moduli are both covered.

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

## Gaps and cautions

1. The theorem proves advantage of this distinguisher, not optimality among all distinguishers.
2. Exact affine-linear exhaustion is now proved, but nonlinear leakage is not excluded.
3. Exact small-dimension experiments show nonlinear information for uniform-bit test distributions; efficient asymptotic exploitation remains open.
4. Construction-level transfer requires exact covariance recovery from the descriptor. Approximate or intentionally randomized descriptors need separate analysis.
