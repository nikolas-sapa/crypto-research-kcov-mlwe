# Nondegenerate fixed-`a` xor-five identity

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifacts: `results/invlim2_fixeda_completion.json`, `results/scaled_norm_xor.json`
(both `all_pass: true`).

## Setting

Fix sample public elements `a1,a2` and write

```text
C_i=N(a_i),   H=1+C1+C2,   y_i=sigma(a_i)b_i,   y=y1+y2.
```

Let

```text
D=X1+X2+X3+N(b1)+N(b2),   W=H D+N(y),
```

where `X1,X2,X3` are independent noise norm draws and `b1,b2` are independent uniform
algebra elements. The goal is the fixed-`a` distribution of `W`.

## Proved polar completion

The expansion of `N(y)` gives the exact b-dependent part

```text
F=(1+C2)N(b1)+(1+C1)N(b2)+B(y1,y2).
```

Polar adjointness gives

```text
B(y1,y2)=B(b1,a1 sigma(a2)b2).
```

Assume the nondegeneracy condition

```text
c:=1+C2 is a unit.
```

Set

```text
u=c^-1 a1 sigma(a2)b2.
```

Because `c` is sigma-fixed, `c B(b1,u)=B(b1,cu)=B(y1,y2)`. Expanding
`c N(b1+u)` and using norm multiplicativity gives

```text
F=c N(b1+u)+(H/c)N(b2).
```

The substitutions

```text
z1=b1+u,   z2=b2
```

form a triangular invertible transformation of `(b1,b2)`, so `z1,z2` remain independent
uniform algebra elements.

## Distribution conclusion in the nondegenerate case

After completion,

```text
W = H X1 + H X2 + H X3 + c N(z1) + (H/c) N(z2).
```

Thus `W` is an xor of five independent unit-scaled norm draws with scales

```text
(H,H,H,c,H/c).
```

Their product is

```text
H^3 c (H/c)=H^4.
```

Every unit square lies in `1+q^2O`, so `H^4 in 1+q^2O`. Theorem SX5 therefore gives

```text
law(W | fixed a1,a2) = law(X1+...+X5).
```

In particular, whenever at least one of `1+C1`, `1+C2` is a unit (the other case follows
by interchanging the samples), the fixed-`a` xor-five identity is proved.

## Exact machine support

- `results/invlim2_fixeda_completion.json`: zero polar-adjoint or completion failures in
  deterministic exact tests at q-lengths 3,4,5.
- `results/scaled_norm_xor.json`: exact scaled convolution law at q-lengths 3,4,5, with
  negative controls for products outside the norm-unit class.
- `results/invlim2_fixeda_completion.json` also validates exhaustive q-length-2 fixed-`a`
  equivalence and representative q-length-3 probes, including degenerate cases not covered
  by the theorem above.

## Remaining gap

Both `1+C1` and `1+C2` can be nonunits. Since unit norm values lie in `1+q^2O`, those
coefficients then have valuation at least two. The completion pivot is therefore singular
and the argument above does not apply. This degenerate case has positive density and must
be handled before the general fixed-H identity or unit critical ladder is claimed.

## Boundary

This note proves only the nondegenerate fixed-`a` distribution identity. It does not yet
prove the full fixed-H identity, the unit critical ladder, or `invlim(2)=9088/19685`.
