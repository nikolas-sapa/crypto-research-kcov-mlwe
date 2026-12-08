# Norm-image support modulo 2

The parity test is the first linear slice of the mod-2 leakage, not the whole story.

For rank one, write the consistency equation as

```text
F(z) = H N(z) + L_y(z) + D
```

and complete the residual:

```text
W = H D + N(y).
```

Then

```text
N(Hz + y) + W = H F(z).
```

When `H` is a unit, quadratic consistency is exactly the question `W in N(R_2)`.
For one sample, `W` is the scalar Gram residual modulo 2:

```text
W = (1 + A sigma(A)) E + B sigma(B).
```

In the real branch it is visibly a norm:

```text
W = N(s + sigma(A)e).
```

So every real transcript puts a public, efficiently computable value in the
nonlinear image of the norm map. Random transcripts often fail that test.

`src/norm_membership.py` implements the norm-membership test using local-unit
coordinates and lattice membership. `src/constrained_norm.py` handles the
coset-restricted case. `experiments/support_distinguisher.py` combines those
tests with the affine branch that appears when `H=0`.

The implementation is a research prototype. It is polynomial-time in design,
but it uses exact integer lattice routines and has not been optimized.

## Measured toy-model behavior

At `n=8,m=1`, exact small-dimensional analysis gives:

| test | advantage |
|---|---:|
| augmentation parity alone | 0.25 |
| efficient congruence/affine prototype | 0.4462432861328125 |
| exact quadratic consistency | 0.455413818359375 |
| full transcript statistical-distance bound | 0.463226318359375 |

Those numbers are for the uniform-bit test distribution. They are not a
worst-case theorem.

## Boundary

The support test is real-complete and keeps the parity floor. That part is
distribution-independent. Strict improvement over the floor is not.

Zero covariance is the cleanest obstruction: the norm residual then passes for
reasons unrelated to the hidden sample. High-nilpotent covariance cosets are
also unfavorable. Small module-rank experiments are cautionary as well; the
large rank-one effect does not yet carry over to higher rank.

The right statement is therefore narrow:

> real KCov transcripts modulo 2 always satisfy a nonlinear norm-image support
> condition, and this condition explains most of the observed small-dimension
> leakage in the uniform-bit model.

The open problems are exact polynomial-time quadratic consistency, robustness
under realistic Gaussian covariance distributions, 2-adic lifting, and the
module-rank asymptotics.
