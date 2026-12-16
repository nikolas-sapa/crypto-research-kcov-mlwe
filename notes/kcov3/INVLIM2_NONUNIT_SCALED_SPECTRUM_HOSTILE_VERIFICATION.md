# Hostile verification memo: nonunit scaled spectrum

Date: 2026-12-16. Artifact: `results/nonunit_scaled_spectrum.json` (`all_pass: true`).

## Audit

1. **Completion applicability.** Accepted. Nonunit `H` forces exactly one `C_i` even, so
   the corresponding `1+C_i` is a unit and the completion pivot exists.
2. **Height shifting.** Accepted for scalar multiplication: transpose multiplication by a
   valuation-`v` scalar lowers positive character height by `v`; unit parts preserve height.
3. **Forbidden height.** Accepted. At `h=v` the shifted character is nonzero of height
   zero, where the norm spectrum vanishes. This is explicitly negative-controlled.
4. **Exponent arithmetic.** Accepted for magnitudes: four H-type factors contribute
   `4(h-v)` and the unit-scaled factor contributes `h`, total `5h-4v`.
5. **Scope rejection.** The theorem does not solve acceptance. Since `H` is nonunit,
   `y+H A` is a proper affine submodule and restricted-image lifting remains the hard
   problem.

## Verdict

The valuation-shifted magnitude law is accepted as a proved distribution-side lemma. It
is not evidence enough to claim the nonunit critical ladder or total `invlim(2)`.
