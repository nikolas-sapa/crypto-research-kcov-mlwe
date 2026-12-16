# Hostile verification memo: nondegenerate fixed-`a` identity

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifacts: `results/invlim2_fixeda_completion.json`, `results/scaled_norm_xor.json`.

## Line-by-line attack

1. **Expansion of `N(y)`.** Accepted. Norm multiplicativity gives `N(y_i)=C_iN(b_i)`;
   mixed terms form exactly `B(y1,y2)`, so the cancellation producing coefficients
   `1+C2` and `1+C1` is correct in characteristic two.
2. **Polar adjointness.** Accepted. Since `sigma` is an algebra automorphism,
   `B(sigma(a1)b1,sigma(a2)b2)=B(b1,a1 sigma(a2)b2)`.
3. **Completion pivot.** Accepted only under the stated hypothesis `c=1+C2` unit. The
   scalar inverse exists modulo every finite q-precision.
4. **Coefficient simplification.** Recomputed independently:
   `(1+C1)+C1C2/c = [c(1+C1)+C1C2]/c = H/c`; no missing sign because the ring has
   characteristic two.
5. **Triangular change of variables.** Accepted. `z1=b1+u,z2=b2` is invertible for every
   fixed `a`, hence exact uniformity and independence are preserved.
6. **Scale product.** Accepted. The five scales are `(H,H,H,c,H/c)` with product `H^4`;
   every unit square lies in `1+q^2O`, so Theorem SX5 applies.
7. **Scope.** The proof does not cover the positive-density degenerate case in which both
   `1+C_i` are nonunits. No full fixed-H or unit-ladder theorem is claimed.

## Verdict

The nondegenerate fixed-`a` identity is accepted as proved under its stated unit-pivot
hypothesis. It is a partial case, not the full unit-stratum theorem.
