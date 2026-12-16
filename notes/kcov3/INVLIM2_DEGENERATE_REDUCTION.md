# Degenerate fixed-`a` case: reduction to one Fourier lemma

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifacts: `results/polar_binary_form.json`, `results/invlim2_triple_invariance.json`,
`results/invlim2_xor5_norm_law.json` (all `all_pass: true`).

Status: completed reduction. The former ternary Fourier lemma is now proved as Theorem TN in `TERNARY_NORMUNIT_FOURIER.md`.

## 1. Hard-case inversion

Fix `(a1,a2)` in the degenerate case

```text
1+C1 and 1+C2 both nonunits,   C_i=N(a_i),   H=1+C1+C2 unit.
```

Then `C1,C2` are units, hence unit norm values, so `C1,C2 in 1+q^2O`. In the residue
ring modulo `q^2`,

```text
H = 1+C1+C2 = 1+1+1 = 1,
```

so `H in 1+q^2O` as well.

Since `C_i` is a unit, `a_i` is a unit. Put

```text
w_i=sigma(a_i)b_i.
```

Multiplication by `sigma(a_i)` is invertible, so `w1,w2` remain independent uniform
algebra elements. Norm multiplicativity gives `N(b_i)=N(w_i)/C_i`. Therefore the
b-dependent quadratic part becomes

```text
F = N(w1+w2) + alpha N(w1) + beta N(w2),
alpha=H/C1, beta=H/C2.
```

The coefficients `alpha,beta` are units and in fact lie in the norm-unit class
`1+q^2O`. Meanwhile

```text
W = H(X1+X2+X3) + F,
```

where `X1,X2,X3` are the independent noise norm draws. Because `H` is a norm unit,
multiplication by `H` permutes norm fibers. Thus the noise summand has exactly the
unscaled xor-three law and no transpose/sign correction is needed.

## 2. Proved pure-polar Fourier law

Theorem PB in `POLAR_BINARY_FORM.md` proves that for the pure polar form

```text
B(w1,w2)
```

every nonzero additive character of height `h>=1` has normalized Fourier coefficient
`2^-2h`, positive. The unique nonzero height-zero character has coefficient one because
the polar form has identically zero constant digit.

## 3. Remaining lemma

**Lemma TF (now Theorem TN).** For units `alpha,beta`, every positive-height additive
character of

```text
T_alpha,beta = alpha N(w1)+beta N(w2)+N(w1+w2)
```

has exactly the same Fourier coefficient as the pure polar form, namely `2^-2h` at
height `h`.

Exact finite evidence is stronger than the lemma statement: at q-lengths 3,4,5, the
full distribution of `T_alpha,beta` is independent of the unit coefficients for every
tested pair. Artifact rows:

```text
L3 unit_pairs=15 bad=0
L4 unit_pairs=63 bad=0
L5 unit_pairs=255 bad=0
```

Negative information: the stronger all-coefficient statement is false when the diagonal
perturbations are not unit-derived/even, so any proof must use the unit/even structure.

## 4. Degenerate fixed-`a` theorem

By Theorem TN, at every positive-height character `c` of height `h`, Theorem PB
and the norm Fourier spectrum give

```text
hat T(c)=2^-2h = |Phi(c)|^2,
```

positive. The noise factor is `Phi(c)^3`. Since `Phi(c)=±2^-h`,

```text
Phi(c)^3 hat T(c)=Phi(c)^5.
```

At the unique nonzero height-zero character, `Phi(c)=0`, so both the actual degenerate
`W` Fourier coefficient and the xor-five target vanish regardless of the height-zero
defect of `T`. At the zero character both coefficients are one. Fourier inversion then
gives the exact finite-precision identity

```text
law(W | fixed degenerate a1,a2) = law(X1+...+X5).
```

Thus the nondegenerate completion theorem plus Theorem TN proves the fixed-`a`
identity in all cases.

## 5. Sharpened proof target

The remaining problem is not the original coupled inverse-limit distribution. It is a
finite quadratic-form Fourier lemma:

```text
positive-height character sums of
alpha N(u)+beta N(v)+N(u+v)
are invariant under unit coefficients alpha,beta.
```

The pure polar triangular-rank calculation is already proved. The missing step is to
show that even diagonal norm perturbations preserve the positive-height hyperbolic
character sums. A promising route is induction on character height using triangularity:
at height `h`, the highest input digit layer interacts only through the polar cross
term, while unit-derived diagonal perturbations are lower order. The low-height defect
need not be controlled because the noise character vanishes there.

## Boundary

This note now supports a proved degenerate fixed-`a` identity through Theorem TN. The
consolidated unit-stratum consequences are in `INVLIM2_UNIT_STRATUM_THEOREM.md`. The
total nonunit-stratum problem and `invlim(2)=9088/19685` remain open.
