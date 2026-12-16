# Hostile verification memo: invlim(2) unit stratum theorem

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.

## Line-by-line attack

1. **Case coverage.** Accepted. If `H` is unit, the constant-bit parity of
   `1+C1+C2` forces `C1,C2` either both even or both unit. In the first case a completion
   coefficient is unit; in the second both are nonunit, exactly the degenerate case.
2. **Nondegenerate proof.** Accepted subject to the previously audited completion and
   SX5 memos. Scale product is `H^4`, a square unit.
3. **Degenerate inversion.** Accepted. Norm multiplicativity gives the stated
   `alpha,beta`; the transformation is invertible because each `a_i` is a unit.
4. **Noise absorption.** Accepted. Every element of `1+q^2O` is a unit norm value, so
   multiplication by `H` permutes each independent noise norm fiber exactly.
5. **Fourier product.** Accepted. Theorem TN supplies positive `2^-2h`; cubing the noise
   sign and adding two positive factors gives the fifth-power sign and magnitude.
6. **Height-zero defect.** Accepted. Theorem FS gives zero noise character there, so no
   control of the ternary height-zero defect is needed.
7. **Finite-boundary logic.** Checked carefully. Exact valuation `L` at precision `L+1`
   is not critical because its critical bit lies one position outside that precision.
   Thus the concentration in `v=L-1` is a theorem, not merely an empirical observation.
8. **Cylinder compatibility.** Accepted for the unit ladder because the same inverse-limit
   variables are reduced consistently and all character identities hold at every finite
   precision.
9. **Scope.** The total `invlim(2)` candidate is still open. This memo accepts only the
   unit stratum and its inverse-limit ratio `16/31`.

## Verdict

The unit-stratum theorem is accepted as proved at theorem-draft level. The total
fixed-`m=2` constant remains unproved because nonunit strata are unresolved.
