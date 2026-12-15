# KCov-III findings

## Workstream 0

- No counterexample to the six-rung theorem statement found.
- Proof erratum: unit-norm degree-one coefficient in `Q(a,b)` is `(1+a0)b0`, not `a0b0`. Example `z=1+t` has `b0=1` but norm `1`. Lemma statement remains true and repair is local.
- Exact audit artifact: `results/six_rung_hostile_audit.json`.

## Workstream 1

- Exact fixed-n growing-m acceptance is the even-rung six-rung value with `s=n/2-1`; it is not a separate lower unknown.
- Diagonal limit `lim_n lim_m` is `9/20`; fixed-sample/inverse-limit scaling remains a distinct open problem.
- Exact artifact validates full high-bit invariance and finite-m chain at `n=4,8`.

## Workstream 2

- `integer_kernel_projection` is not an unrestricted integer-lattice kernel solver; exact counterexample `columns=[[1]], row_moduli=[2]` returns `[0]` rather than generating `2Z`.
- Correct input class formalized: power-of-two row moduli, domain orders dividing the common modulus, and order-annihilated columns. Cyclic-unit extraction systems satisfy it.
- Within that class, exponent-kernel generation is proved by finite-chain Smith diagonalization. Exact outside-class counterexample shows the divisibility condition is necessary.
- Remaining affine proof work is geometric hull/completion assembly, not the Smith kernel step.

## Affine-hull completion update

- The remaining geometric hull/completion obstruction is now closed in `AFFINE_HULL_THEOREM.md`: norm-fiber directions, constrained unitary kernels, and all completion branches are proved.
- `affine_hull_public_t` is therefore theorem-grade for canonical inputs at power-of-two public precision, subject only to input-scope and tail-rank boundaries.

## Hostile affine verification

- No in-scope counterexample found. Constrained geometry exhaustive through precision 6, all unitary kernels through precision 7, and branch-targeted public tests all pass.
- Public `n=6` false positive is an out-of-scope negative control demonstrating that the power-of-two hypothesis is operationally necessary.
- The finite norm-image proof erratum in `paper/main.tex` has been corrected on this branch.
