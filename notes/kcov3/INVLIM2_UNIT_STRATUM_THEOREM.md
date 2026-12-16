# invlim(2) unit stratum theorem

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifacts include `results/invlim2_xor5_norm_law.json`,
`results/scaled_norm_xor.json`, `results/invlim2_fixeda_completion.json`,
`results/ternary_normunit_fourier.json`, and `results/invlim2_critical_states.json`
(all `all_pass: true`).

Status: theorem-grade proof draft for the **unit stratum only**. The nonunit strata and
therefore the total fixed-`m=2` inverse limit remain open.

## 1. Fixed-`a` distribution theorem

Fix sample public elements `(a1,a2)` for which

```text
H=1+N(a1)+N(a2)
```

is a unit. Write

```text
y=sigma(a1)b1+sigma(a2)b2,
D=X1+X2+X3+N(b1)+N(b2),
W=H D+N(y),
```

where the `X_i` are independent noise norm draws.

**Theorem FA.** Conditional on fixed `(a1,a2)`, the finite-precision law of `W` is
exactly the xor of five independent norm draws:

```text
law(W mod q^L | a1,a2) = law(X1+...+X5 mod q^L).
```

### Proof

There are two cases.

#### Nondegenerate case

If either `1+N(a2)` or `1+N(a1)` is a unit, the proved completion identity in
`INVLIM2_FIXED_A_NONDEGENERATE.md` gives five independent unit-scaled norm draws with
scale product `H^4 in 1+q^2O`. Theorem SX5 removes those scales exactly.

#### Degenerate case

If both completion coefficients are nonunits, then `C1,C2,H` all lie in the norm-unit
class `1+q^2O`. The inversion `w_i=sigma(a_i)b_i` gives

```text
W=H(X1+X2+X3)+T,
T=alpha N(w1)+beta N(w2)+N(w1+w2),
alpha=H/C1, beta=H/C2.
```

Because `H` is a norm unit, multiplication by `H` exactly permutes norm fibers, so the
noise summand has the unscaled xor-three law. Since `alpha,beta in 1+q^2O`, Theorem TN
applies: every positive-height Fourier coefficient of `T` is the positive quantity
`2^-2h`.

Let `Phi(c)` be the one-norm Fourier coefficient. At height `h>=1`,

```text
Phi(c)^3 · 2^-2h = Phi(c)^5,
```

because `Phi(c)=±2^-h`. At the unique nonzero height-zero character, `Phi(c)=0`, so the
height-zero defect of `T` is annihilated. Thus every nonzero character of `W` agrees
with the xor-five target. Fourier inversion proves the finite-precision distribution
identity. ∎

## 2. Fixed-`H` identity

**Corollary FH.** For every exact odd unit residue `h`,

```text
law(W mod q^L | H=h) = law(X1+...+X5 mod q^L).
```

Indeed the exact-`H` fiber is a disjoint union of fixed-`(a1,a2)` fibers, and Theorem FA
says every one of those fibers has the same law. The result is therefore not merely an
average over different unit classes.

This is exactly the identity validated independently through precision 6 in
`results/invlim2_critical_states.json`.

## 3. Unit critical-boundary theorem

The completion identity

```text
N(Hz+y)+W=H F(z)
```

implies, for unit `H`,

```text
F(z)=0 for some z  <=>  W in N(A).
```

The nonzero norm image is the disjoint union

```text
N(A)={0} union union_{j>=0} q^j(1+q^2O).
```

At transition `L -> L+1`:

- if `v_q(W)<=L-2`, the critical bit is already inside precision `L`, so acceptance status
  does not change;
- if `v_q(W)=L-1`, the leading digit is the highest visible digit at precision `L` and the
  critical bit first enters at precision `L+1`; the state is critical exactly when that
  bit is one;
- if `v_q(W)>=L`, the residue at precision `L` is zero and the critical bit is still
  outside precision `L+1`, so no additional critical mass arises.

Hence the critical event is exactly

```text
v_q(W)=L-1   and   [q^L]W=1.
```

## 4. Unit critical ladder

Theorem X5 gives, for an xor of five independent norm draws,

```text
P(v_q(S)=v, [q^(v+1)]S=cb)
  = 2^-(v+2)(1+(-1)^cb 2^-4(v+1)).
```

Therefore, at `v=L-1` and critical bit one,

```text
crit_unit(L)
  = 2^-(L+1)(1-2^-(4L))
  = 2^-(L+1)-2^-(5L+1)
  = (2^(4L)-1)/2^(5L+1).
```

This is no longer conditional: the fixed-H identity supplying the input distribution is
now proved.

## 5. Unit inverse limit

At q-precision 1 every residue is in the truncated norm image, so the initial unit acceptance is one and transitions start at `L=1`. Summing critical losses over the transition ladder gives

```text
sum_{L>=1} crit_unit(L)
  = sum_{L>=1} 2^-(L+1) - sum_{L>=1} 2^-(5L+1)
  = 1/2 - 1/62
  = 15/31.
```

Thus the unit-stratum inverse-limit acceptance ratio is

```text
unitlim(2)=1-15/31=16/31.
```

Cylinder compatibility is exact because every finite identity above is proved directly
from the same inverse-limit variables reduced modulo `q^L`; both sides are reduction-compatible.

## 6. Boundary

This theorem does **not** prove the total fixed-`m=2` inverse limit. Nonunit `H` fibers
have different valuation-stratified laws. Consequently

```text
invlim(2)=9088/19685
```

remains a sharp conditional candidate, not a theorem. The proved large-`m` floor `9/20`
is unchanged and is not a fixed-`m=2` value.
