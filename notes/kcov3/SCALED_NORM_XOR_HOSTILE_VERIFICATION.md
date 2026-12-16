# Hostile verification memo: scaled norm xor theorem

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/scaled_norm_xor.json` (`all_pass: true`).

## Line-by-line audit

1. **Height-only xor-two spectrum.** Accepted. Squaring removes the sign in Theorem FS;
   height-zero coefficients remain zero after squaring.
2. **Transpose triangularity.** Accepted. In coefficientwise convolution the transpose
   has diagonal coefficient `u0=1` and zeros below the diagonal in the highest-bit order,
   so it is a permutation preserving exact highest bit.
3. **Norm-unit ratio.** Accepted. `ab in 1+q^2O` and `a^2 in 1+q^2O` imply
   `b/a=(ab)/a^2 in 1+q^2O` because the class is a group.
4. **Pair absorption.** Accepted. Multiplication by algebra unit `w` is a bijection, so
   replacing `z` by `wz` preserves uniformity exactly.
5. **Fivefold pairing.** Accepted. The quotient of units modulo `1+q^2O` is order two;
   trivial product means an even number of nontrivial classes, hence they can be paired.
6. **Negative controls.** Accepted after correcting an initial verifier semantics error:
   non-norm-unit products are required to mismatch, and they do. The control counts are
   positive at every precision.

## Verdict

Theorem SX2, Theorem SX2-pair, and Theorem SX5 are accepted as proved finite-ring
distribution theorems. Their application to the invlim(2) fixed-`a` identity is still
conditional on completion coverage, especially degenerate coefficient cases.
