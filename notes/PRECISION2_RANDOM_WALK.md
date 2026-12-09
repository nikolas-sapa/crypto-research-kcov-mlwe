# Precision-four random-walk analysis for multi-sample consistency

Status: exact machine-checked finite-group theorem. This note supersedes the finite table in `M2_PRECISION2_BOUND.md` while preserving its `m=2` corollary.

## Low-bit reduction at precision four

Work in `A_4=F2[t]/(t^4)`, where `sigma(t)=t+t^2+t^3` and

```text
v=t sigma(t)=t^2+t^3,    B=F2[v]/(v^2).
```

Direct finite algebra gives two simplifications:

1. `N(x)=x sigma(x)` depends only on `x mod t^2`;
2. the low two coefficients of a product depend only on the low two coefficients of its factors.

Consequently, for every `m`, the norm terms in precision-four consistency depend only on

```text
z=x+wt,
a_i=alpha_i+gamma_i t,
b_i=p_i+q_i t,
```

for the witness and sample elements `z,a_i,b_i`. There are only four candidate reduced witnesses. This invariance does not apply to an arbitrary covariance target `E`; even inside `B`, the high coefficients distinguish `1` from `v`.

The verification artifact checks these finite identities exhaustively. This does not mean high coefficients are irrelevant at precision greater than four. It means they are invisible in the precision-four relaxation.

## Residual random walk

For each candidate `z in {0,1,t,1+t}`, define the residual

```text
F_z=N(z)+sum_i N(b_i+a_i z)+E.
```

A candidate is a precision-four witness exactly when `F_z=0`. Every norm summand lies in `B`. Hence, if the reduced target `E` is outside `B`, no witness exists. Legitimate covariance targets are sums of norms and therefore lie in `B`. For `E in B`, every residual `F_z` lies in `B`, so encode `B` as two bits and the vector `(F_0,F_1,F_2,F_3)` as an element of `G=(F2)^8`.

For one sample `(a,b)`, define the increment vector

```text
Y(a,b)=(N(b+a z))_{z=0,1,t,1+t}.
```

Assume the random-branch independence model: conditioned on the covariance, the reduced pairs `(a_i,b_i)` are independent and uniform over the 16 low-bit possibilities. After `m` such samples, the residual vector is the initial vector plus the sum of `m` independent increments. Thus its conditional distribution is exact, with no Monte Carlo error.

In the byte encoding used by the artifact, the distinct increments and multiplicities are:

```text
0:1, 25:2, 34:1, 70:2, 85:4, 100:2, 136:1, 145:2, 170:1.
```

They generate a subgroup `H<G` of order `32`. Zero occurs with positive probability, so the random walk is lazy and aperiodic. The four covariance-dependent initial states are

```text
100, 49, 206, 155,
```

all of which lie in `H`. Therefore, for every reduced covariance class, the residual distribution converges to the uniform distribution on `H` as `m` tends to infinity. Convergence is uniform over the four classes because there are only finitely many initial states; equivalently the maximum class acceptance rate converges to the same value. This also covers covariance laws varying with `m`, provided the random-branch public transcripts remain independent of the covariance.

Exactly `19` of the `32` elements of `H` have at least one zero candidate coordinate. Hence the limiting precision-four acceptance probability is

```text
19/32 = 0.59375.
```

Because consistency at any higher precision `n>=4` implies consistency after reduction to precision four, this gives

```text
limsup_{m->infty} Pr_rand[exact consistency] <= 19/32
```

for every covariance distribution independent of the public transcript and every power-of-two `n>=4`. Real completeness therefore gives

```text
liminf_{m->infty} Adv_exact >= 1-19/32 = 13/32 = 0.40625.
```

This is a rigorous upper-bound relaxation, not a claim that high-precision random acceptance equals `19/32`. Actual high-precision random acceptance may be smaller, in which case the real advantage is larger.

## Exact finite rates

The same convolution gives exact finite precision-four rates. Covariance indices are `e=e0+2e1`, where `E=e0+e1v`.

| `m` | `0` | `1` | `v` | `1+v` | maximum | advantage lower bound |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | `3/4` | `5/8` | `3/8` | `5/8` | `3/4` | `1/4` |
| 2 | `21/32` | `5/8` | `21/32` | `7/16` | `21/32` | `11/32` |
| 3 | `81/128` | `77/128` | `69/128` | `77/128` | `81/128` | `47/128` |
| 4 | `39/64` | `77/128` | `39/64` | `71/128` | `39/64` | `25/64` |
| 5 | `309/512` | `305/512` | `297/512` | `305/512` | `309/512` | `203/512` |
| 6 | `153/256` | `305/512` | `153/256` | `299/512` | `153/256` | `103/256` |

The maximum column is an upper bound on high-precision random acceptance for the same `m`. At `m=2`, this recovers the independent exhaustive table in `M2_PRECISION2_BOUND.md`.

## Artifact

```text
experiments/validate_precision2_random_walk.py
results/precision2_random_walk.json
```

The artifact verifies the low-bit reductions by direct precision-four arithmetic, constructs the subgroup, checks covariance initial states, counts accepting stationary states, and reproduces the exact finite rows by integer convolution.

## Consequence and boundary

This is a distribution-independent asymptotic improvement over the parity floor for rank-one exact consistency:

```text
parity floor:           1/4  = 8/32
asymptotic lower bound: 13/32
```

It still does not give key recovery, does not determine the exact high-precision random-pass probability, and does not address general module rank. The next mathematical target is a coordinate proof of the subgroup structure and exact high-precision amplification analysis.
