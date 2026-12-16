# Signed valuation-shifted spectrum of completed nonunit `W`

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/nonunit_signed_spectrum.json` (`all_pass: true`).

Status: theorem-grade proof draft for the completed scalar distribution. This is still
not an acceptance theorem for nonunit `H`.

## Setting

After completion in a nonunit stratum,

```text
W = H X1 + H X2 + H X3 + c N(z1) + (H/c) N(z2),
```

where `v_q(H)=v>=1`, `c` is a unit, and all five norm draws are independent. Write
`H=q^v U` with `U` a unit and let

```text
epsilon = [q]c
```

be the q-degree-one bit of `c`.

## Theorem NSS

For a nonzero additive character `r` of height `h`,

```text
hat W(r) =
  0                                      if h=0,
  (-1)^(r_(h-1)+epsilon) 2^-h            if 1<=h<v,
  0                                      if h=v,
  (-1)^(r_(h-1)) 2^-(5h-4v)              if h>v.
```

## Proof

### Unit transpose sign lemma

Let `u=1+epsilon q+...` be a unit and let `r` have highest bit `h`. Multiplication
transpose is triangular and preserves height. At the anti-diagonal position,

```text
(T_u r)_(h-1)=r_(h-1)+epsilon,
```

because `r_h=1`; higher digits of `u` contribute only below that position. Therefore the
sign of a unit-scaled norm character is controlled exactly by the displayed bit.

Scalar multiplication by `q^v` shifts transpose characters down by `v` positions. Hence a
scale `q^v u` sends height `h` to height `h-v` when `h>v`, to a nonzero height-zero
character when `h=v`, and to the zero character when `h<v`.

### Low heights `1<=h<v`

The four `H`-type factors shift to the zero character and contribute one. Only the
unit-scaled `c N(z1)` factor remains. The norm spectrum and transpose sign lemma give

```text
(-1)^(r_(h-1)+epsilon)2^-h.
```

### Forbidden height `h=v`

Every `H`-type factor shifts to a nonzero height-zero character. The norm Fourier
coefficient vanishes there, so the product is zero.

### High heights `h>v`

Write the q-degree-one bit of `U` as `eta`. The q-degree-one bit of `U/c` is
`eta+epsilon`, because inversion preserves the q-degree-one bit of a unit and
multiplication adds those bits modulo two.

Each of the three `H X_i` factors has sign exponent `r_(h-1)+eta`. The `(H/c)` factor has
sign exponent `r_(h-1)+eta+epsilon`. The unit-scaled `c` factor has sign exponent
`r_(h-1)+epsilon`. The total sign exponent is therefore

```text
3(r_(h-1)+eta)
 + (r_(h-1)+eta+epsilon)
 + (r_(h-1)+epsilon)
= r_(h-1)             (mod 2).
```

Magnitudes multiply as before: four shifted factors contribute `2^-4(h-v)` and the
unshifted unit factor contributes `2^-h`, giving `2^-(5h-4v)`. ∎

## Corollary: two-class classification

The full distribution of the completed scaled convolution depends only on

```text
(v_q(H), epsilon=[q]c).
```

In particular it is independent of the unit part of `H` and all higher digits of `c`.
This proves the classification observed exactly at q-lengths 4 and 5 in
`results/nonunit_completion_classification.json`.

## Exact machine audit

The artifact checks every nonunit `H`, every unit `c`, and every nonzero character at
q-lengths 4 and 5:

```text
L4 tested=840 bad=0
L5 tested=7440 bad=0
```

A mutated law omitting the low-height `epsilon` flip fails, so the sign control is
load-bearing.

## Boundary

This theorem determines the distribution of completed `W`, but acceptance for nonunit
`H` is still not determined by that distribution alone. Since `H` is noninvertible, the
witness variable is confined to the proper affine submodule `y+H A`. The nonunit critical
ladder, collapsed-birth recurrence, and total `invlim(2)` remain open.
