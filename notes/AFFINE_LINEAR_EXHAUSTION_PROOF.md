# Affine-linear exhaustion of the mod-2 norm leakage

## Setting

Let `n` be a power of two and work in the local ring

```text
A = F2[t]/(t^n),   t = X+1.
```

Reduction modulo 2 identifies `R_2 = F2[X]/(X^n+1)` with `A`, because `X^n+1=(X+1)^n` in characteristic 2. Conjugation `X -> X^-1` induces an involution `sigma` on `A`. Since `X=1+t` and `1+t` is a unit,

```text
sigma(t) = X^-1 + 1 = 1/(1+t) + 1 = t/(1+t).
```

For `x in A`, write the norm-like covariance factor as

```text
N(x) = x sigma(x).
```

The coefficients of `x` mean its coefficients in the `t`-basis. The constant coefficient `x_0` is evaluation at `t=0`, equivalently augmentation at `X=1`.

## Lemma 1: affine-linearity forces sigma-invariance

Let `L` be an `F2`-linear functional on `A`, and define

```text
phi(x) = L(N(x)).
```

Then `phi` is affine-linear in the coefficients of `x` exactly when `L` is `sigma`-invariant.

Proof. The polar form is

```text
phi(x+y)+phi(x)+phi(y)
  = L(x sigma(y) + y sigma(x)).
```

A quadratic Boolean function is affine-linear exactly when this polar form vanishes for all `x,y`. Setting `y=1` gives

```text
L(x + sigma(x)) = 0,
```

so `L(sigma(x))=L(x)`. Conversely, if `L` is sigma-invariant, then

```text
L(x sigma(y)) = L(sigma(x sigma(y)))
              = L(sigma(x) y),
```

so the polar form vanishes. This proves the lemma.

## Lemma 2: positive monomial norms are additive traces

Put

```text
u = sigma(t) = t/(1+t),   v = t+u.
```

Then

```text
t+u = tu = v,
```

so `t` and `u` are roots of

```text
z^2 + v z + v = 0.
```

Let `p_i=t^i+u^i`. The power sums satisfy `p_1=v` and

```text
p_i = v p_{i-1} + v p_{i-2}
```

in characteristic 2. Consequently `p_i` is a polynomial in `v` whose highest-degree term is `v^i`. Hence, by triangular elimination, every positive power `v^i` is an `F2`-linear combination of the traces `t^j+u^j=(1+sigma)(t^j)`. In particular, for every `i>=1`,

```text
N(t^i) = t^i sigma(t^i) = (tu)^i = v^i in im(1+sigma).
```

## Theorem: augmentation exhausts affine-linear norm leakage

With the notation above, if `phi(x)=L(x sigma(x))` is affine-linear in the coefficients of `x`, then

```text
phi(x) = c x_0
```

for a constant `c in F2`. Thus the constant coefficient in the ramified `t`-basis, equivalently augmentation at `X=1`, is the only nonzero affine-linear secret-coordinate leakage available from the norm.

Proof. By Lemma 1, `L` is sigma-invariant. Therefore `L` vanishes on every element of `im(1+sigma)`, since

```text
L(z+sigma(z)) = L(z)+L(z) = 0.
```

Because cross terms vanish, the coefficient of the Boolean variable `x_i` in `phi` is its value on the monomial `t^i`, namely `L(N(t^i))`. Lemma 2 shows this value is zero for every `i>=1`. Hence only the coefficient of `x_0` can survive. It is `L(N(1))=L(1)=c`. Therefore `phi(x)=c x_0`.

## Consequence for KCov-LWE

For one ring element, no higher-order coefficient of the mod-2 covariance norm contains additional affine-linear information beyond augmentation. For a sum of such norms, the same conclusion applies coordinatewise: the only exact affine-linear hidden-coordinate leakage is the sum of the coordinate augmentations. This proves that the augmentation attack extracts all exact affine-linear covariance leakage in the modulus-2 local ring.

It does **not** rule out nonlinear higher-order distinguishers. Exact small-dimension measurements in `results/exact_mod2_information.json` and `results/exact_mod2_information_n8.json` show that full mod-2 transcripts can contain additional nonlinear information for the uniform-bit test distribution.
