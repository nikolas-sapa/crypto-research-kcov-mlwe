# Bounded nonlinear mod-2 investigation

Scope: rank one, one sample (`m=1`), power-of-two degree `n`, and the uniform-bit mod-2 test distribution used in `experiments/exact_mod2_information.py`. This note does not claim a distribution-independent improvement of the augmentation theorem. It separates efficient leakage from information-theoretic statistical distance.

The probe was deliberately restricted to two nonlinear statistics:

1. an order-three local coefficient consistency test in the coordinate `t=X+1`;
2. norm-image membership of the completed Gram residual.

No open-ended search over nonlinear functionals was performed.

## Algebra

Work in

```text
A = F2[t]/(t^n),   t = X+1,   N(x)=x sigma(x).
```

Coefficient `x0` in the `t`-basis is augmentation at `X=1`. The change from `X`-coefficients to `t`-coefficients is an `F2`-linear bijection, so uniform-bit ring elements remain uniform in the `t`-basis. Write a reduced one-sample transcript as `(a,b,E)`, with covariance `E=N(s)+N(e)`. In the real branch `b=as+e`; in the random branch `b` is independent uniform. In characteristic two the public Gram residual is

```text
W = (1+N(a))E + N(b).
```

The residual has the exact real-branch completion

```text
W = N(z),   z = s + sigma(a)e.                              (1)
```

Indeed, expanding `N(as+e)` gives `N(a)N(s)+N(e)+D+sigma(D)` for `D=as sigma(e)`. Substitution into `W` cancels the repeated terms and leaves `N(s)+N(a)N(e)+D+sigma(D)=N(s+sigma(a)e)`.

The experiment checked this identity on 2,000 random tuples at each of `n=4,8,16,32`, with zero failures.

## Statistic 1: order-three local consistency

### Derivation

Since `sigma(t)=t+t^2+O(t^3)`, for `z=z0+z1 t+z2 t^2+...`,

```text
N(z) = z0 + z1(1+z0)t^2 + O(t^3).                           (2)
```

Assume `a0=0`. Let `b0,b1,a1,E0,E2` denote the corresponding public `t`-basis bits and put `W2=[t^2]W`. In the real branch:

- `b0=e0`, so `r=b0+E0` equals the secret augmentation `s0`;
- `z0=s0`;
- if `r=1`, equation (2) forces `W2=0`;
- if `r=0`, the first-order equations give the exact public prediction

```text
W2 = E2 + b1(1+b0) + a1 b0.                                  (3)
```

Therefore the following test is real-complete for every secret/error distribution:

```text
if a0=1:
    accept iff b0 = E0
if a0=0:
    r = b0+E0
    if r=1: accept iff W2 = 0
    if r=0: accept iff W2 = E2 + b1(1+b0) + a1b0
```

The `a0=1` clause is the existing augmentation consistency. The `a0=0` clause is nonlinear in public transcript bits because `W` and the prediction contain quadratic ring products.

### Exact uniform-bit advantage

For a fixed random-branch covariance, conditional on `a0=0`, the pass probability is determined by its two lowest bits:

```text
E0  E2 | random pass probability on a0=0
1  any | 3/4
0  0   | 1
0  1   | 1/2
```

For uniform independent secret/error bits,

```text
Pr[E0=1]             = 1/2,
Pr[E0=0,E2=0]        = 3/8,
Pr[E0=0,E2=1]        = 1/8.
```

Hence the random pass probability conditional on `a0=0` is

```text
(3/4)(1/2) + 1(3/8) + (1/2)(1/8) = 13/16.
```

Including the `a0=1` half of the transcript space,

```text
Pr_real[accept] = 1,
Pr_rand[accept] = 1/4 + (1/2)(13/16) = 21/32,
advantage       = 11/32 = 0.34375.                          (4)
```

This holds for every power-of-two `n>=4` in the uniform-bit model. The test is efficiently computable in polynomial time, either by computing only the relevant low local coefficients or by naive ring multiplication. Thus the additional nonlinear leakage is not merely information-theoretic in this model.

More generally, let

```text
p1  = Pr[E0=1],
p00 = Pr[E0=0,E2=0],
p01 = Pr[E0=0,E2=1].
```

The same calculation gives exact random acceptance

```text
Pr_rand[accept] = 1/4 + (1/2)((3/4)p1 + p00 + (1/2)p01)
               = 1/2 + (1/8)p1 + (1/4)p00,
```

and hence exact distribution-dependent advantage

```text
Adv = 1/2 - (1/8)p1 - (1/4)p00.                         (5)
```

The real branch accepts with probability one for every distribution. The uniform-bit probabilities follow directly from the first two local coefficients: `E0=x0+y0` and `E2=(1+x0)x1+(1+y0)y1`, giving `(p1,p00,p01)=(1/2,3/8,1/8)` and advantage `11/32`.

A follow-up distribution probe, `experiments/nonlinear_distribution_probe.py`, measured the test at 10,000 trials per branch. At `n=16,32,64,128`, binary, ternary and rounded-Gaussian test distributions gave advantages approximately `0.341` to `0.351`, while zero noise stayed at approximately `0.249` to `0.256`. The covariance low-bit rates for the nondegenerate distributions were close to the uniform-bit values. Data: `results/nonlinear_distribution_probe.json`.

The exact aggregation in `results/nonlinear_probe.json` gives these values at `n=4,8,16`. Fixed-seed Monte Carlo in the original `X` basis gave advantages 0.33725 to 0.34755 at `n=4,8,16,32,64`, consistent with sampling error around the exact value 0.34375.

### Naive coefficient variant and why the consistency form matters

A simpler variant uses parity on `a0=1` and accepts `W2=0` on `a0=0`. It also has uniform-bit advantage `11/32`, but it is not real-complete and is not robust outside the uniform model. For the deterministic distribution `s=t`, `e=0`, its predicted advantage falls to `1/8`; the measured value was 0.1181. The exact consistency test above remains real-complete and has predicted advantage `1/2` on the same control; the measured value was 0.4991. The low-bit statistic therefore has to be framed as a consistency equation, not as an unconditional bias of one coefficient.

As a bounded sanity check, the experiment also scanned all nonzero `F2`-linear masks on up to the first eight `t`-coefficients of `W` in the exact conditional `a0=0` distribution. At `n=8,16`, where the full eight-bit window exists, the maximum marginal bias was `3/16`, already attained by coefficient 2; no linear combination in that low window improved it. This does not rule out higher-window or genuinely nonlinear combinations.

## Statistic 2: norm-image support

Equation (1) gives a stronger necessary condition: in every real transcript, the public value `W` must lie in the image of the norm map. In this bounded probe it was evaluated only on the `a0=0` branch, where completion also makes it the exact quadratic consistency condition. The existing prototype in `src/norm_membership.py` decides norm membership using local-unit coordinates and integer lattice membership. The probe used the hybrid test:

```text
if a0=1: use augmentation parity consistency;
if a0=0: accept iff W is a norm image.
```

The real branch accepts with probability one, for every secret/error distribution.

For the uniform-bit model, exact aggregation gave:

| n | random pass on `a0=0` | support advantage | TV of `W` marginal |
|---:|---:|---:|---:|
| 4 | 0.8125 | 0.34375 | 0.1875 |
| 8 | 0.6337890625 | 0.43310546875 | 0.3662109375 |
| 16 | 0.575334787368774 | 0.462332606315613 | 0.424665212631226 |

The support advantage is computed as

```text
1 - [1/4 + (1/2) Pr_rand[W in N(A) | a0=0]].
```

The norm-membership implementation was checked exhaustively against the true brute-force norm image for every element at `n=1,2,4,8,16`; there were zero mismatches. These numbers intentionally exclude the constrained-congruence test on `a0=1`; consequently the `n=8` value is lower than the 0.4462432861328125 prototype figure recorded in `notes/NORM_IMAGE_SUPPORT.md`.

Fixed-seed Monte Carlo rows were:

| n | conditional trials | random pass on `a0=0` | support advantage |
|---:|---:|---:|---:|
| 32 | 5000 | 0.5818 +/- 0.0070 | 0.4591 |
| 64 | 3000 | 0.577667 +/- 0.0090 | 0.461167 |
| 128 | 750 | 0.609333 +/- 0.0178 | 0.445333 |

These are noisy scaling measurements, not a proof. They do not indicate a collapse back to the parity floor, but the `n=128` interval is wide. For calibration at `n=8`, the full transcript statistical distance is 0.463226318359375, the conservative support hybrid has exact advantage 0.43310546875, and the order-three test has advantage 0.34375. Thus explicit efficient statistics account for much, but not all, of the small-dimension information-theoretic gap.

### Observed valuation scaling pattern

The exact `n=8` and `n=16` rows have only even valuations in random `W`, apart from the zero element. Interior strata show the rigid pattern

```text
mass at valuation 2k              = 2^{-(k+1)},
conditional norm-pass probability = 1/2 + 2^{-(2k+3)},
```

until the boundary valuations `n-2` and `n`, which always pass. If this pattern persists, summing the geometric series gives

```text
lim Pr_rand[W in N(A) | a0=0] = 4/7,
lim support advantage          = 13/28 = 0.464285714... .
```

This is an exact fit to the computed `n=8` and `n=16` values and is numerically plausible at `n=32,64`. It remains unproved and should be treated as a conjectural scaling law.

## What was established

1. Nonlinear mod-2 information can yield an efficient asymptotic distinguisher in the uniform-bit rank-one test distribution. The order-three consistency test has exact constant advantage `11/32`, exceeding augmentation's `1/4`.
2. The test is efficient in the ordinary polynomial-time sense. It does not require exhaustive transcript tables.
3. The completed Gram residual is a norm in the real branch. Norm-image support is a real-complete nonlinear consistency condition.
4. Exact uniform-bit advantages of this conservative support hybrid increase from `0.34375` at `n=4` to `0.462332606315613` at `n=16`. Monte Carlo does not show collapse through `n=128`, although it does not prove asymptotic behavior.
5. The extra leakage is compatible with the affine-linear exhaustion theorem. That theorem rules out affine-linear hidden-coordinate functionals of the norm; it does not rule out quadratic consistency functionals of the full public transcript.

## What was disproved or falsified

1. The full statistical-distance gap is not itself evidence of an efficient attack. The exact transcript TV is a table-decoding/information-theoretic quantity. The efficient evidence comes only from explicit statistics such as those above.
2. The order-three consistency test also has no strict distribution-independent improvement guarantee. Whenever the covariance distribution is concentrated on elements with `E0=0,E2=0`, every random `a0=0` transcript passes, so the advantage is exactly the baseline `1/4`. Zero covariance is the simplest instance, but nonzero high-valuation covariances can have the same low bits.
3. Norm-image support cannot give a strict distribution-independent improvement over `1/4` in general. If the covariance is zero, then in the random branch `W=N(b)`, so every random `a0=0` transcript passes. The random acceptance is then `3/4` and the advantage is exactly `1/4`.
4. High-nilpotent nonzero covariances are also unfavorable. Exact covariance-stratified computation gives maximum nonzero-covariance random pass probabilities `0.875` at `n=8` and `0.9921875` at `n=16`. Thus even excluding zero covariance does not yet yield a uniform worst-case improvement bound.
5. The naive `W2=0` coefficient bias is not distribution-independent. The `s=t,e=0` control drops its advantage below the augmentation baseline.
6. The experiments do not disprove every possible distribution-independent nonlinear improvement. They falsify that claim only for the statistics examined here.

## What remains uncertain

1. The exact asymptotic random pass probability of norm-image membership. The `4/7` scaling law is a precise fit to small exact rows but is unproved.
2. Whether the local-unit/HNF norm-membership prototype can be made both rigorously verified and practical at cryptographic dimensions. It is polynomial-time in design, but the current implementation is a research prototype with large constants.
3. Exact joint distributions of higher covariance coefficients for realistic small-secret, ternary, or rounded-Gaussian noise. The first distribution probe shows near-uniform low-bit behavior at `n=16,32`, but these are Monte Carlo measurements rather than exact distribution-specific theorems.
4. Whether higher local coefficients can be recursively eliminated to give a simple proof of the norm-support scaling law. The norm-membership lattice test is one such completion, but the probe did not derive a recurrence.
5. The `a0=1` branch still has additional exact quadratic consistency information. The constrained-congruence prototype in `experiments/support_distinguisher.py` was not reanalyzed here; extending the bounded low-bit proof across that branch is open.
6. No module-rank analogue was investigated.

## Does the contribution materially improve?

Yes for the uniform-bit toy model: there is now an explicit efficient asymptotic nonlinear distinguisher with exact advantage `11/32`, strictly above `1/4`, and norm-image evidence of a larger advantage around `0.46`.

No for the main distribution-independent even-modulus theorem at present: degenerate and high-nilpotent covariance distributions prevent a strict worst-case improvement claim. The safe research statement is:

> Nonlinear mod-2 leakage has efficient asymptotic content in the uniform-bit model, but the augmentation advantage remains the only proved distribution-independent constant guarantee.

That is still a useful refinement of the open problem. It explains part of the small-scale statistical-distance gap without overclaiming an efficient attack from statistical distance alone.

## Reproducibility

Run:

```sh
PYTHONDONTWRITEBYTECODE=1 /opt/homebrew/bin/python3.12 experiments/nonlinear_probe.py
```

Outputs: `results/nonlinear_probe.json` and `results/nonlinear_probe_log.txt`. The script uses fixed seeds. The exact rows are algebraic aggregations, not Monte Carlo estimates. Norm membership uses the existing SymPy-based prototype.
