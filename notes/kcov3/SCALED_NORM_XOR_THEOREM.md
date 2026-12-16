# Unit-scaled xor sums of norm draws

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/scaled_norm_xor.json` (`all_pass: true`).

## Theorem SX2: multiplication invariance of xor-two norm sums

Let `X,Y` be independent norm draws modulo `q^K`, let `S=X+Y` denote their xor sum, and
let `u` be any fixed unit of `O_K`. Then

```text
law(uS) = law(S).
```

### Proof

Use additive characters indexed by `c in F2^K`, with coefficientwise pairing. Theorem FS
gives the norm-draw Fourier coefficient

```text
Phi(c)=(-1)^(c_(h-1))2^-h
```

for a nonzero character of highest bit `h>=1`, and zero for the unique height-zero
nonzero character. Therefore the xor-two coefficient is

```text
E[chi_c(S)] = Phi(c)^2 = 2^-2h,
```

so it depends only on the height `h`, not on the lower bit that controls the sign.

For fixed unit `u`, write the multiplication transpose `T_u` defined by

```text
chi_c(u x)=chi_(T_u c)(x).
```

In coefficientwise q-multiplication,

```text
(T_u c)_j = sum_(i+j<K) u_i c_(i+j)       (xor).
```

Because `u_0=1`, this matrix is triangular with unit diagonal: output position `j`
depends only on input positions `k>=j`, and the coefficient at `k=j` is one. Hence `T_u`
is a permutation of characters and preserves the highest nonzero bit exactly.
Consequently the height-only Fourier spectrum of `S` is invariant. Fourier inversion on
the finite additive group gives equality of distributions. ∎

## Theorem SX2-pair: paired non-norm units cancel

Let `a,b` be units with

```text
ab in 1+q^2 O.
```

If `X,Y` are independent norm draws, then

```text
law(aX+bY)=law(X+Y).
```

### Proof

Every unit square is a norm-unit class element:

```text
a=1+qr  =>  a^2=1+q^2r^2 in 1+q^2O
```

because the cross term vanishes in characteristic two. Hence

```text
gamma=b/a=(ab)/a^2 in 1+q^2O.
```

By the finite norm-image lemma, every element of `1+q^2O` is a norm. Choose a unit `w`
with `N(w)=gamma`. Since `b=a gamma`,

```text
aX+bY = a(X+gamma Y).
```

If `Y=N(z)`, then `gamma Y=N(w)N(z)=N(wz)`, and multiplication by the algebra unit `w`
is a bijection of the input space. Thus `X+gamma Y` has the unscaled xor-two law.
Theorem SX2 says the outer multiplication by the unit `a` preserves that law. ∎

## Theorem SX5: fivefold unit-scaled convolution

Let `a1,...,a5` be units whose product lies in the norm-unit class:

```text
a1 a2 a3 a4 a5 in 1+q^2O.
```

If `X1,...,X5` are independent norm draws, then

```text
law(a1X1+...+a5X5)=law(X1+...+X5).
```

### Proof

The unit group modulo `1+q^2O` is the order-two class determined by the q-degree-one
coefficient. The product condition says the number of non-norm-unit scales is even.
Scales already in `1+q^2O` are absorbed individually into their norm inputs by the finite
norm-image lemma. Pair the remaining non-norm-unit scales arbitrarily. Each pair satisfies
Theorem SX2-pair and therefore contributes an unscaled xor-two convolution. Combining the
independent pairs and the individually absorbed scales gives an unscaled xor of exactly
five independent norm draws. ∎

## Exact audit and negative controls

`experiments/verify_scaled_norm_xor.py` checks at precisions `K=3,4,5`:

1. xor-two multiplication invariance for every truncated unit;
2. the pair law for every pair of truncated units;
3. the xor-five law for all `4^5` probe tuples with scales in `{1,3,5,7}`;
4. strict negative controls: products outside `1+q^2O` mismatch the unscaled law.

All rows pass.

## Boundary

This theorem concerns distributions of independent norm draws only. It does not by itself
prove the fixed-`a` completed-scalar identity because degenerate completion cases remain
separate. No inverse-limit acceptance constant is claimed here.
