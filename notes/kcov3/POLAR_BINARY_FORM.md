# Exact Fourier law of the binary norm-polar form

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/polar_binary_form.json` (`all_pass: true`).

## Theorem PB

Let `u=(x0,x1)` and `v=(y0,y1)` be independent uniform elements of the q-pair algebra at
precision `L`, and let

```text
B(u,v)=q(x0 y1+x1 y0)
```

be the norm polar form. For a nonzero additive character of the base ring whose highest
bit is `h>=1`,

```text
E[chi_c(B(u,v))] = 2^(-2h).
```

For the unique nonzero height-zero character `c=1`, the coefficient is `1`, because the
polar value has zero constant digit identically.

## Proof

For fixed `u`, the exponent is linear in `v`. The inner character sum is therefore either
zero or maximal. It is maximal exactly when all linear functionals of the digits of `v`
vanish.

At character height `h`, only digit positions `0,...,h-1` of `(y0,y1)` can enter. The
vanishing conditions split into two independent triangular systems, one for `x0` and one
for `x1`. In each system the anti-diagonal coefficient is the leading character bit
`c_h=1`, so each system has rank `h`. Hence exactly `2h` independent linear constraints
are imposed on the `2L` input bits of `u`. The good-`u` probability is therefore
`2^(-2h)`. Whenever the inner sum is nonzero it is positive, proving the formula. For
`h=0`, no constraint arises because `B` has zero constant digit, so every `u` is good.
∎

## Machine audit

Exhaustive integer character sums at precisions 2,3,4 match the theorem. A mutated polar
form missing one cross term fails, so the negative control is effective.

## Role

This theorem is the analytic input for the degenerate fixed-`a` case of the invlim(2)
unit proof. It does not by itself prove that case; a unit-invariance lemma for the
ternary quadratic form remains open.
