# Unit input-scaling identity for hard-core quadratic images

Date: 2026-12-16.
Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/unit_input_scaling_verification.json` (`all_pass: true`).

## Result

Let `B=F2[[q]]` or `F2[q]/(q^K)`, and write

```text
Q(u)=u0^2+q u0u1+q u1^2,
L_b(u)=q(b1u0+b0u1),
F_rho(u)=rho Q(u)+L_b(u)
```

for a unit `rho`.

**Lemma UIS.** For every unit `rho` and every input `u`,

```text
F_rho(u)=rho^-1 F_1(rho u).
```

Proof. Homogeneity gives `Q(rho u)=rho^2Q(u)` and `L_b(rho u)=rho L_b(u)`. Therefore

```text
rho^-1F_1(rho u)
=rho^-1(Q(rho u)+L_b(rho u))
=rho Q(u)+L_b(u)
=F_rho(u).
```

Since `u -> rho u` is a bijection, the identity is fiberwise:

```text
fiber_{F_rho}(y) ~= fiber_{F_1}(rho y),
Im F_rho = rho^-1 Im F_1.
```

Multiplication by a unit preserves valuation. Consequently:

1. the input-multiset valuation distribution of `F_rho` is independent of `rho`;
2. the valuation-stratum cardinality vector of `Im F_rho` is independent of `rho`.

This proves Conjectures MS and VS as stated in `RHO_INVARIANCE_PROOF_TARGET.md`. The
earlier searches for affine, triangular, or finite-automaton permutations were searching
for a shadow of this scalar homogeneity identity. The negative result that no linear
equivalence of the bare quadratic forms `rho Q` and `Q` exists for bit-one units is not a
contradiction: the identity uses both input scaling and output scaling, and it uses the
linear term's different homogeneity degree.

Exact verification: exhaustive checks at `K=3,4` report zero pointwise identity failures,
zero scaled-image failures, and zero valuation-signature failures. Even nonunits fail the
inversion premise, as required.

## Scope boundary

Lemma UIS proves image/valuation invariance, not by itself the inverse-limit acceptance
theorem. Acceptance is a measure of the image under the true correlated target law, and
unit-scaling that measure requires additional input. The completed proof is in
`INVERSE_LIMIT_INVARIANCE_PROOF.md`; it uses the restricted primitive norm draw and the
self-similar `V`-valuation recursion. In particular, the unrestricted hard-core hit
series discussed during the repair search is not the terminal recursion law, because the
stripped coefficient vector is conditioned on `mu(b)=0`.

No key recovery, plaintext recovery, complete encryption attack, deployed or standardized
scheme impact, or contradiction of BJTW is implied.
