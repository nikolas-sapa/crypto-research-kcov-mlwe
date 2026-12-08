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

Coefficients of `x` are its coefficients in the `t`-basis. The constant coefficient `x0` is evaluation at `t=0`, equivalently augmentation at `X=1`. Affine-linearity below means affine-linearity on the whole `F2`-vector space `A`, not merely on the support of a restricted secret distribution.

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

Since `N(0)=0`, the constant term `phi(0)` is zero. Thus `phi` is affine-linear exactly when this polar form vanishes for all `x,y`. Setting `y=1` gives

```text
L(x + sigma(x)) = 0,
```

so `L(sigma(x))=L(x)`. Conversely, if `L` is sigma-invariant, then

```text
L(x sigma(y)) = L(sigma(x sigma(y)))
              = L(sigma(x) y),
```

so the two terms in the polar form cancel in characteristic 2. This proves the lemma.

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

Let `p_i=t^i+u^i`. The power sums satisfy `p_0=0`, `p_1=v` and

```text
p_i = v p_{i-1} + v p_{i-2}
```

in characteristic 2. To make the triangularity argument rigorous despite nilpotency, first work in the formal polynomial ring `F2[V]`. Define

```text
P_0=0,   P_1=V,   P_i = V P_{i-1} + V P_{i-2}.
```

By induction, `P_i` is monic of degree `i`: the degree-`i` term comes only from `V P_{i-1}`, while `V P_{i-2}` has degree at most `i-1`. Therefore the transformation from `(P_1,...,P_r)` to `(V,...,V^r)` is triangular unipotent over `F2`, and every `V^i` is an `F2`-linear combination of `P_1,...,P_i`. Specializing `V` to `v` gives the corresponding relations in `A`.

Because

```text
p_j = t^j + sigma(t)^j = (1+sigma)(t^j),
```

every positive power `v^i` lies in `im(1+sigma)`. Nilpotency does not create a problem: since

```text
v^i = t^(2i)(1+t)^(-i),
```

`v^i=0` whenever `2i>=n`, in which case the claim is trivial. For smaller `i`, the specialized triangular identity above still gives the required representation.

In particular, for every `i>=1`,

```text
N(t^i) = t^i sigma(t^i) = (t sigma(t))^i = v^i in im(1+sigma).
```

## Theorem: augmentation exhausts linearly read affine norm leakage

With the notation above, if `phi(x)=L(x sigma(x))` is affine-linear in the coefficients of `x`, then

```text
phi(x) = c x0
```

for a constant `c in F2`. Thus the constant coefficient in the ramified `t`-basis, equivalently augmentation at `X=1`, is the only nonzero affine-linear secret-coordinate leakage obtainable by an `F2`-linear functional of the coefficients of the norm.

Proof. By Lemma 1, `L` is sigma-invariant. Therefore `L` vanishes on every element of `im(1+sigma)`, since

```text
L(z+sigma(z)) = L(z)+L(z) = 0.
```

Because cross terms vanish, the coefficient of the Boolean variable `x_i` in `phi` is its value on the monomial `t^i`, namely `L(N(t^i))`. Lemma 2 shows this value is zero for every `i>=1`. Hence only the coefficient of `x0` can survive. It is `L(N(1))=L(1)=c`. Therefore `phi(x)=c x0`.

## Extension to aggregate covariance

For an aggregate covariance

```text
E = sum_{k=1}^r x_k sigma(x_k),
```

consider

```text
Phi(x_1,...,x_r) = L(E) = sum_{k=1}^r L(x_k sigma(x_k)).
```

If `Phi` is affine-linear on the whole vector space `A^r`, setting all coordinate blocks except one to zero shows that each one-coordinate function is affine-linear. The one-variable theorem gives `L(x_k sigma(x_k))=c x_{k,0}`, with the same `c=L(1)` for every coordinate. Hence

```text
Phi(x) = c sum_{k=1}^r x_{k,0}.
```

## Scope boundary

This theorem classifies affine-linear hidden-coordinate information obtained through **linear functionals of the coefficients of the covariance norm**. It does not classify affine functions of the input that might be computed through nonlinear Boolean postprocessing of the norm, and it does not rule out nonlinear higher-order distinguishers. Exact small-dimension measurements in `results/exact_mod2_information.json` and `results/exact_mod2_information_n8.json` show that full mod-2 transcripts can contain additional nonlinear information for the uniform-bit test distribution.
