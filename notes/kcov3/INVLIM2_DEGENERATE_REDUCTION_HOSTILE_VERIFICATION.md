# Hostile verification memo: degenerate conditional reduction

Date: 2026-12-16. Artifact inputs: `results/polar_binary_form.json`,
`results/invlim2_triple_invariance.json` (both `all_pass: true`).

## Audit

1. **Inversion validity.** Accepted. In the degenerate case `C_i` is a unit norm, so
   `a_i` is invertible and `w_i=sigma(a_i)b_i` is a measure-preserving reparameterization.
2. **Coefficient algebra.** Recomputed: `(H+C1)/C1=H/C1+1`; the unscaled diagonal terms
   combine with the polar form into `N(w1+w2)`, yielding the stated `alpha,beta` form.
3. **Norm-unit class.** Accepted. `C1,C2,H` are all `1 mod q^2`; ratios remain in that
   class. Consequently multiplication of the independent noise norms by `H` is an exact
   fiber permutation.
4. **Fourier complementarity logic.** Accepted conditionally. If Lemma TF holds, positive
  -height products are exactly `Phi^5`; the height-zero mismatch is annihilated because
   `Phi=0` there.
5. **Evidence status.** The q-length 3/4/5 artifact is strong finite evidence but not a
   proof. It compares full distributions, stronger than the required positive-height lemma.
6. **Negative control.** The all-coefficient test fails, confirming that the result cannot
   be generalized naively and that even/unit structure is essential.

## Verdict

The conditional reduction is accepted as correctly derived. Lemma TF remains the exact
open mathematical gap. No unconditional degenerate or fixed-H theorem is claimed.
