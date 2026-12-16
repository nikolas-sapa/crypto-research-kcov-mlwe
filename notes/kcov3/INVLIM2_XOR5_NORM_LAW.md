# Exact xor-five norm valuation/critical-bit law

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/invlim2_xor5_norm_law.json` (`all_pass: true`).

## Theorem X5

Let `X_1,...,X_5` be independent inverse-limit norm draws and let

```text
S = X_1 + X_2 + X_3 + X_4 + X_5
```

where addition is xor in the additive group of the two-adic base ring. For every `v>=0`
and critical bit `cb in {0,1}` at position `v+1`, the exact joint cylinder probability is

```text
P(v_q(S)=v, [q^(v+1)]S=cb)
  = 2^-(v+2) (1 + (-1)^cb 2^-4(v+1)).
```

Consequently

```text
P(v_q(S)=v) = 2^-(v+1)
```

and

```text
P([q^(v+1)]S=1 | v_q(S)=v)
  = 1/2 - 2^-(4v+5).
```

In particular the critical-bit deficit is exactly

```text
epsilon_v = 2^-(4v+5) = (1/32)16^-v.
```

## Proof

Let `Phi(c)` be the additive Fourier coefficient of one norm draw. Theorem FS gives, for a
nonzero character whose highest bit is `h`,

```text
Phi(c)=(-1)^(c_(h-1))2^-h,
```

while the unique nonzero height-zero character has coefficient zero. Since `S` is an xor
of five independent copies, its coefficient is `Phi(c)^5`.

The event `(v,cb)` is a prefix cylinder of length `r=v+2`: positions `0,...,v-1` are zero,
position `v` is one, and position `v+1` is `cb`. Finite Fourier inversion over that prefix
gives

```text
P(v,cb)=2^-r sum_{c<2^r} Phi(c)^5 (-1)^(<c,x>),
```

where `x` is the prefix pattern. Group nonzero characters by highest bit `h`. For fixed
`h`, the sum over lower character digits vanishes unless the lower prefix bits are exactly
the unit vector at position `h-1`. For the present prefix this happens only at `h=v+1`.
That unique surviving height contributes

```text
2^-5(v+1) * 2^(v+1) * (-1)^cb
= 2^-4(v+1)(-1)^cb.
```

Adding the trivial character and multiplying by the prefix normalization `2^-(v+2)` gives
the displayed joint probability. Summing the two critical-bit values gives
`2^-(v+1)`, and taking the `cb=1` ratio gives the conditional deficit. The inverse-limit
statement is cylinder-compatible; finite-precision computations prove the same formula for
every pure valuation cylinder with `v<=K-2`. ∎

## Machine validation

`experiments/verify_invlim2_xor5_norm_law.py` checks three independent things at
precisions `K=3,...,7`:

1. exact integer xor convolution of the truncated norm distribution;
2. Fourier inversion from the proved spectrum formula;
3. the closed form above.

All pure valuation/critical-bit cylinders pass. Xor-four and xor-six negative controls
have nonzero mismatches against the xor-five closed law.

## Role in the fixed-`m=2` proof

This theorem proves the distribution side of the unit-stratum reduction. The remaining
link is the exact finite identity observed through q-precision 6:

```text
law(W | H=h) = law(X1+...+X5)    for every unit h.
```

That identity is strongly validated but is **not yet proved**. Therefore Theorem X5 does
not by itself prove the unit critical ladder or `invlim(2)=9088/19685`.

## Boundary

Uniform-bit rank-one independent-covariance model only. No key recovery, plaintext
recovery, deployed-scheme attack, standardized-scheme impact, or contradiction of BJTW is
implied.
