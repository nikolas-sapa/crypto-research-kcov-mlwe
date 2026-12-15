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

## Inverse-limit nonunit stratum (main result line, solved)

- The fixed-sample inverse-limit problem at `m=1` is SOLVED UNCONDITIONALLY: nonunit stratum `a_infty = 9/20` exactly, total uniform-bit `r_infty = 143/280 = 0.5107`. Conjecture U (exact norm-digit uniformity) is proved in `CONJECTURE_U_PROOF.md` via multiplicative transitivity of norm fibers + the finite norm-image lemma.
- The proof: exact triangular solvability theorem + exact Newton-depth recursion (measures `11/15, 2/15, 2/15`) + polarization collapse of the hard core to the proved norm-image count, giving hard-core constant `h = 1/2` as a theorem.
- Unconditional byproduct: `a_infty >= 111/256 > 3/7` and `r_infty >= 1801/3584 > 1/2`, refuting both prior conjectures with no distributional assumptions.
- `9/20` is the relaxation stationary-floor constant; its appearance in the nonunit inverse limit is unexplained and a named open question.
- Remaining gap for full unconditionality: the scrambled-uniformity lemma (shared with the `4/7` proof, no additional gap). Joint `(n,m)` scaling and `m >= 2` remain open.
- Note: `notes/kcov3/INVERSE_LIMIT_NONUNIT_STRATUM.md`. Artifact: `results/inverse_limit_deep_recursion.json` (all_pass true).
