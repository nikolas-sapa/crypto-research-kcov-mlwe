# Deep-quotient repair lane: critical-bit balance and the polarization shift

Date: 2026-12-16. Branch: `research/kcov-iv-followup-20261216`.
Status: active repair note; not yet a completed inverse-limit proof.

This note separates what the hostile audit falsified from what may still repair the
nonunit inverse-limit proof.

## 1. Falsified assumption

The prior proof treats the deep target `g=(E+Q(B))/q^2` as fresh uniform. Exact finite
enumeration falsifies that assumption even before conditioning on `B`: fixed short-prefix
cylinder counts for `(X+Y)/q^2`, with `X,Y` independent norm draws and `v_q(X+Y)>=2`, are
nonuniform through precision `K=8`. See `results/theorem_u_verification.json` and
`THEOREM_U_HOSTILE_VERIFICATION.md`.

This does **not** refute the constants `9/20` or `143/280`. It invalidates one proof step.

## 2. Norm-image membership is a low-bit property

A nonzero element `z` lies in the inverse-limit norm image exactly when

```text
z = q^j(1 + q^2 u)
```

for some `j>=0` and unit residual `u`. Thus membership depends only on:

1. the valuation `j=v_q(z)`;
2. the normalized degree-one bit `[q^(j+1)]z`, which must be zero.

High digits are irrelevant. Therefore full uniformity of `g` was always stronger than
needed. The correct object is the joint law of valuation and critical bit of the effective
target after the polarization shift.

## 3. Critical-bit balance of a sum of two norm draws

**Theorem DCB (deep critical-bit balance, inverse limit).** Let `X,Y` be independent norm
draws in the inverse-limit uniform-bit model, and write `W=X+Y`. Conditional on `W` being
nonzero, the normalized degree-one bit of `W` is fair and independent of `v_q(W)`. In
particular,

```text
P( [q^(v_q(W)+1)] W = 0 | v_q(W) >= 2 ) = 1/2.
```

**Proof.** By Theorem U, conditional on its valuation, a nonzero norm draw has the form
`q^J(1+q^2U)` with `U` uniform in high digits. Its valuation law is geometric,
`P(J=j)=2^{-(j+1)}`.

If the two valuations are unequal, condition on the lower valuation `v` and on which
summand is lower. The valuation gap `d` is geometric with `P(d)=2^-d` by memorylessness,
independently of `v`. The normalized degree-one bit of the sum is `1` exactly when `d=1`
and `0` when `d>=2`, hence it is fair and independent of `v`.

If the valuations are equal to `j`, the constant and degree-one terms cancel exactly:

```text
X+Y = q^(j+2)(U+V),
```

where `U,V` are independent uniform high-digit vectors. Conditional on the first nonzero
position of `U+V`, every later digit is uniform by Theorem U / the high-scrambling closure.
In particular, the digit immediately after the first nonzero digit is fair and independent
of the resulting valuation. Mixing the unequal and equal cases preserves exact fairness
and independence. ∎

This is the precise inverse-limit replacement for the false assertion that all normalized
digits of a sum are uniform. Finite-precision bit bias is a boundary effect; it does not
contradict the inverse-limit theorem.

**Corollary (base deep quotient).** If `G=(X+Y)/q^2` after conditioning on
`v_q(X+Y)>=2`, then in the inverse limit the normalized degree-one bit of `G` is fair.
Consequently, whenever the polarization-shifted hard-core target is exactly distributionally
equivalent to such a quotient, its norm-image hit probability is `1/2`.

Exact finite corroboration: for nonzero deep residues at quotient precision `L=K-2`, the
computed norm-image hit ratios are

```text
L=2: 2/3
L=3: 4/7
L=4: 8/15
L=5: 16/31
L=6: 32/63
```

which converge to `1/2` as the truncation boundary recedes. These finite ratios are not the
proof; they are exact cylinder evidence in `results/theorem_u_verification.json`.

## 4. Why the polarization shift cannot be ignored

The hard-core equation is algebraically equivalent to asking whether

```text
g + Q(b)
```

lies in the norm image. Here `b` is not independent noise: it is a stripped form of the
public coefficient vector `B`, while `g=(E+Q(B))/q^(r)` for a stripping depth `r` determined
by the recursion. The hostile audit is correct that one may not replace `g` by Haar noise.
The repair must instead compute the low-bit law of `g+Q(b)`.

A useful exact homogeneity identity is available. If `B=q^s b` exactly, then
`Q(B)=q^(2s)Q(b)`. Depending on the stripping depth, the target can therefore be rewritten
as a sum of a deep quotient of `E` and a unit-scaled norm draw. Because every `1+q^r` unit
with `r>=2` is itself a norm by the finite norm-image lemma, multiplication by such a unit
preserves the norm-draw distribution. This suggests a self-similar convolution structure,
but the stripping depths are coupled to the valuations of `B` and `E`; the reduction is not
yet proved.

## 5. Current verdict

- Proved: Theorem U; high-digit scrambling closure; inverse-limit critical-bit balance
  Theorem DCB.
- Falsified: fresh-uniform `g` as a proof assumption.
- Not yet proved: the exact joint low-bit law of `g+Q(b)` after stripping, hence the
  hard-core constant `h=1/2` and the inverse-limit values `9/20`, `143/280` remain
  unproven candidates.
- Unchanged unconditional results: `a_infty >= 111/256`, `r_infty >= 1801/3584`, and the
  monotone squeeze cap.

Next exact task: condition on the stripping depth `r` and `gamma`, express
`g+Q(b)` exactly as a sum of norm-draw terms using homogeneity and the `1+q^2` norm-unit
lemma, then compute its valuation/critical-bit law by finite exact algebra. If that law
has critical bit fair independent of valuation, the hard-core constant `h=1/2` is repaired;
if not, compute the corrected `h` and propagate it through `(71+2h)/160`.
