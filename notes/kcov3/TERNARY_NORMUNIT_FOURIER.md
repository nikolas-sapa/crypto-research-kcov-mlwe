# Positive-height Fourier theorem for the norm-unit ternary form

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/ternary_normunit_fourier.json` (`all_pass: true`).

## Theorem TN

Let `u,v` be independent uniform elements of the q-pair algebra, let `a,b in q^2O`, and
put

```text
Q_{a,b}(u,v)=B(u,v)+aN(u)+bN(v),
```

where `B` is the norm polar form. Equivalently, for `alpha=1+a` and `beta=1+b` in the
norm-unit class `1+q^2O`,

```text
Q_{a,b}(u,v)=alpha N(u)+beta N(v)+N(u+v).
```

For a nonzero additive character of height `h>=1`,

```text
E[chi_c(Q_{a,b}(u,v))] = 2^(-2h),
```

and the coefficient is positive. For the unique nonzero height-zero character the
coefficient is `1`, since `Q_{a,b}` has zero constant digit.

## Proof

Only input digits of q-degree `<h` can affect character positions `<=h`: the polar form
already carries a factor `q`, while the diagonal perturbations are even. Consequently the
character sum may be computed with inputs truncated to precision `h` and output precision
`h+1`. Write the normalized sum as `M_h(a,b,c)`.

### One-digit stripping lemma

Assume `h>=2` and that `a,b` are even. Separate the top input digit of `v`:

```text
v=v'+q^(h-1) eta,
```

where `eta` is a single algebra digit (one binary digit in each of the two components).
At positions `<=h`, the only occurrence of `eta` in the polar term is the endpoint
convolution

```text
q^h(x0,0 eta1+x1,0 eta0),
```

where `x0,0,x1,0` are the two constant digits of `u`. The diagonal perturbations do not
contribute any dependence on `eta` at these positions: multiplication by an even
coefficient shifts the polar correction beyond position `h`, and the squared top digit is
also shifted beyond position `h` for `h>=2`.

Thus the inner sum over `eta` vanishes unless both constant digits of `u` vanish, in
which case it contributes a factor `4`. When they vanish write `u=q u'`. Factoring one
power of `q` from the whole exponent shifts the character down by one digit. The three
terms transform as

```text
B(q u',v')      = q B(u',v'),
aN(q u')        = q[(q a)N(u')],
bN(v')          = q[(b/q)N(v')].
```

The residual variables have precision `h-1`. The factor `4` from the `eta` sum divided by
the factor `16` in the input normalization gives

```text
M_h(a,b,c) = (1/4) M_(h-1)(q a, b/q, c>>1).       (X)
```

The symmetric statement, stripping the constant digit of `v` instead, is

```text
M_h(a,b,c) = (1/4) M_(h-1)(a/q, q b, c>>1).       (Y)
```

At the boundary `h=1` the same identities are checked directly as a finite four-case
local lemma; the machine artifact exhausts all even residue classes. For `h>=2` the
triangular argument above is exact.

### Two-digit recurrence

Now suppose `a,b in q^2O`. After an X-strip both transformed coefficients remain even, so
a Y-strip may be applied. The coefficient transformations cancel:

```text
(q a, b/q) --Y--> ((q a)/q, q(b/q)) = (a,b).
```

Therefore, for every `h>=2`,

```text
M_h(a,b,c) = (1/16) M_(h-2)(a,b,c>>2).
```

### Base cases

At height `h=0`, the only nonzero character is the constant-bit character. Since `B` and
the even diagonal terms have zero constant digit, the exponent is identically zero and

```text
M_0=1.
```

At height `h=1`, the one-digit strip gives `M_1=(1/4)M_0=1/4`.

Iterating the two-digit recurrence to the appropriate base case gives

```text
M_h(a,b,c)=2^(-2h).
```

Positivity is immediate because the recurrence uses positive counting factors and the
base values are positive. ∎

## Exact machine audit

`results/ternary_normunit_fourier.json` exhaustively validates, at heights 1, 2 and 3:

- the one-digit stripping recurrence for even coefficients;
- the composed two-digit recurrence for `q^2` coefficients;
- the final positive law `2^-2h` at heights 1,2,3;
- nonzero failures for odd/non-even negative controls.

## Role

This proves Lemma TF of `INVLIM2_DEGENERATE_REDUCTION.md` in exactly the norm-unit case
needed there. It does not by itself prove the full fixed-H identity; that requires the
completion and degenerate reduction arguments that consume this theorem.
