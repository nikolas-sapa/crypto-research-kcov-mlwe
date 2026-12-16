# Hostile verification memo: ternary norm-unit Fourier theorem

Date: 2026-12-16. Artifact: `results/ternary_normunit_fourier.json` (`all_pass: true`).

## Attacks and resolutions

1. **Input truncation.** Accepted. For a height-`h` character, input digits of degree at
   least `h` cannot reach positions `<=h` through the polar form or through even diagonal
   perturbations.
2. **Top-layer dependence.** Accepted. The only polar dependence of the top digit of `v`
   at positions `<=h` is through the constant digits of `u`; lower convolution positions
   would require a negative companion degree.
3. **Diagonal invisibility.** Accepted for `h>=2`. The even scalar coefficient contributes
   an additional q-shift, moving both polar and square top-digit corrections out of the
   audited character positions.
4. **Boundary `h=1`.** Not hidden. The general triangular argument is not used there;
   the boundary strip is a finite exact local lemma, exhausted in the artifact.
5. **Coefficient restoration.** Recomputed independently. X then Y sends
   `(a,b)->(qa,b/q)->(a,b)`, so the two-digit recurrence closes exactly for `q^2`
   coefficients.
6. **Normalization factor.** Accepted. The stripped residual has four fewer binary input
   digits; the raw inner sum factor `4` therefore gives normalized factor `1/4` per strip.
7. **Negative controls.** Accepted. Odd diagonal perturbations produce positive-height
   failures, so the theorem audits are not vacuous.

## Verdict

Theorem TN is accepted as proved in the stated norm-unit (`q^2` perturbation) case. It is
a finite positive-height Fourier theorem only; it does not assert all-coefficient
invariance or any nonunit-stratum result.
