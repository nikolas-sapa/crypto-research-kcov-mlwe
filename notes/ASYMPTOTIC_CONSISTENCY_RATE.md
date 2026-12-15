# Asymptotic random-consistency rate

> **Status update (2026-12-15, kcov3): this problem is now solved.**
> The inverse-limit nonunit stratum is exactly `a_infty = 9/20` and the total uniform-bit
> rate is `r_infty = 143/280`, modulo the same scrambled-uniformity lemma used in the
> `4/7` unit proof below. Both conjectures here (`a_infty = 3/7`, `r_infty = 1/2`) are
> false; the refutations are unconditional theorems. The proof uses exact triangular
> coefficientwise algebra, a Newton-depth recursion, and the polarization collapse of
> the hard core to the norm-image count. See `notes/kcov3/INVERSE_LIMIT_NONUNIT_STRATUM.md`.
> The unit-stratum `4/7` theorem, valuation laws, and shallow-stratum analysis below
> remain correct and are reused by the new proof. This file is retained as the
> historical record of the prior state.

Status: partial theorem, sharp conjecture. Full derivation and artifacts are in `scratch/kcov-next/asymptotic-rate/report.md`.

## Proved

Using `q=t sigma(t)=t^2/(1+t)`, every element of `F2[[t]]` is uniquely `a+bt` with `a,b in F2[[q]]`, and

```text
N(a+bt)=a^2+qab+qb^2.
```

The 2-adic norm image has the explicit form

```text
N(O_K) = {0} union { q^j u : j>=0, u in 1+q^2 O_L }.
```

Thus norm membership depends only on the coefficient immediately after the leading nonzero coefficient.

For uniform secrets/errors, the covariance valuation law is exact:

```text
P(K=0)=1/2,
P(K=1)=1/8,
P(K=k)=2^-k - 3*2^-(2k+1), k>=2.
```

In the unit-`H` stratum, the limiting random-consistency rate is exactly

```text
u_infinity = 4/7 = 0.5714285714...
```

This proves the previously conjectural `4/7` scaling law.

## Bracket and conjecture

For the nonunit-`H` stratum, the current rigorous bound is

```text
3/8 <= a_infinity <= 15/32.
```

The sharp justified conjecture is `a_infinity=3/7`. If true, total uniform-bit random consistency is exactly

```text
r_infinity = (4/7 + 3/7)/2 = 1/2,
```

so exact consistency has limiting advantage `1/2` in the uniform-bit model.

Current rigorous total bracket:

```text
0.4732142857 <= r_infinity <= 0.5200892857.
```

Monte Carlo agrees with the `1/2` conjecture:

| `n` | random consistency | 95% CI |
|---:|---:|---|
| 32 | 0.5100667 | [0.504410, 0.515724] |
| 64 | 0.504375 | [0.493419, 0.515331] |
| 128 | 0.519 | [0.488032, 0.549968] |

High-entropy Gaussian-like parity laws are close to uniform bits. It is conjectured, not proved, that every fixed nondegenerate `0<p_odd<1` has the same limit.

## Worst case

The universal rank-one random-branch upper bound remains `3/4`. Zero covariance can saturate the unit branch, and high-nilpotent covariance remains the nonzero asymptotic obstruction. The `1/2` statement is therefore distribution-dependent, not a replacement for the universal parity floor.
