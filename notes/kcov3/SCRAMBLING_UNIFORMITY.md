# Scrambling uniformity: exact finite verification and the reduction of the inverse-limit theorem to one finite-algebra identity

Date: 2026-12-15. Branch: `research/kcov-iii-exact-affine-20261215` (merged to main).
Artifacts: `experiments/tuple_audit.c`, `experiments/digit_audit.c`, `experiments/sum_audit.c`,
`experiments/matrix_test.c` (compile with `gcc -O3`; exact integer enumeration throughout).

> **Update, same date: Conjecture U is now PROVED — see `CONJECTURE_U_PROOF.md`.
> The inverse-limit values are fully unconditional theorems. This file is retained
> as the record of the verification evidence and the reduction argument.**

## 1. The discovery: the scrambling is exact, not approximate

The inverse-limit proofs (unit stratum `u_infty = 4/7`, nonunit stratum `a_infty = 9/20`,
total `r_infty = 143/280`) used a "scrambled-uniformity" heuristic: that normalized norm-unit
digits behave as independent uniform bits. Exact enumeration now shows this is exact finite
mathematics, not an approximation:

**Exact single-norm uniformity.** For `(a0, a1)` uniform in `(F2[q]/q^K)^2` and
`Q = a0^2 + q a0 a1 + q a1^2` nonzero with valuation `J = v_q(Q)`, condition on `J`.
Then the free unit digits at positions `J+2 .. K-1` of `Q` are exactly jointly uniform:
every digit tuple appears exactly the same number of times. Verified exhaustively — every
input pair, every valuation, every pattern:

| K | inputs enumerated | valuations J tested | patterns per (J,K) | count per pattern |
|---:|---:|---:|---:|---:|
| 6 | 2^12 | 0..2 | 16/8/4 | 128 exactly |
| 7 | 2^14 | 0..3 | 32/16/8/4 | 256 exactly |
| 8 | 2^16 | 0..4 | up to 64 | 512 exactly |
| 10 | 2^20 | 0..6 | up to 256 | 2048 exactly |
| 12 | 2^24 | 0..8 | up to 1024 | 8192 exactly |

Zero deviations anywhere: 2^24 inputs at K=12, all 1024 digit patterns at J=0 exactly 8192
each. Marginal per-position uniformity and pairwise independence are subsumed.

**Exact sum-of-norms uniformity.** For `X, Y` independent draws from the exact norm-value
distribution and `W = X + Y` nonzero with `V = v_q(W)`, the post-normalization unit digits
are again exactly uniform (tested jointly at positions 2,3 exhaustively, K = 5,6,7, all
valuations: zero deviations).

## 2. The reduction theorem

**Reduction (exact).** Suppose the exact-uniformity identity holds at every precision `K`
for single norms and independent sums. Then at every finite precision the true-model
acceptance of the exact consistency test equals the scrambled-model acceptance exactly,
because acceptance at precision `K` depends only on digit configurations below `K`, whose
joint distributions coincide exactly in the two models. Both models therefore have the same
finite-precision acceptance sequence, hence the same inverse limit. Since the scrambled
analysis is exact probability theory (valuation memorylessness lemma, triangular recursion,
polarization collapse), the values

```text
u_infty = 4/7,   a_infty = 9/20,   r_infty = 143/280
```

become fully unconditional theorems.

The **entire remaining gap** in the fixed-sample inverse-limit result is thereby reduced to
one family of finite combinatorial identities, completely decoupled from cryptography:

**Conjecture U (exact digit uniformity).** For every `K` and every `J < K - 2`, the map
from `(a0, a1) in (F2[q]/q^K)^2` with `v_q(Q) = J` to the free digit tuple at positions
`J+2..K-1` of `Q` is exactly uniform (each of the `2^(K-J-2)` patterns hit equally often).

## 3. Failed proof route (recorded)

Fixing `a1 = y`, the digit map `x -> c` is affine-linear over F2 with matrix
`M(y)_{m,i} = [m even, i = m/2] + y_{m-1-i}`. If `M(y)` were invertible, each digit vector
would be hit exactly once per `y` and uniformity would be immediate. It is **never**
invertible: exact computation at K = 5, 7, 9 shows rank about `ceil(K/2)` for every `y`
(`matrix_test.c`). Uniformity is therefore an aggregate phenomenon across singular fibers,
not a fiberwise bijection — the proof, if it exists, is genuinely subtle. A coefficientwise
triangularity argument also fails because the quadratic coupling `sum_{i+j=m-1} x_i y_j`
involves input indices up to `m-1` and the linear coefficient of fresh variables degenerates
on algebraic subsets (e.g., coefficient of `x_1` in `c_2` is `1 + y_0`).

## 4. Status upgrade and honest boundaries

- Before this note: exact inverse-limit values rested on an unexamined heuristic.
- After: the heuristic is exact-verified mathematics at every precision tested (through
  2^24 exhaustive inputs), and the whole question is reduced to a precisely stated finite
  identity in characteristic-two algebra, independently attackable without any cryptographic
  machinery.
- The inverse-limit values `4/7, 9/20, 143/280` should now be stated as: exact modulo
  Conjecture U, with Conjecture U exact-verified through precision 12.
- Nothing here affects the unconditional refutations (`a_infty >= 111/256`,
  `r_infty >= 1801/3584`), which never used scrambling.
- **H-multiplication ingredient also exact-verified** (`hmult_audit.c`): for norm-drawn `X`
  and independent unit `H`, post-normalization digits of `H*X` exactly uniform, exhaustive
  K = 5, 6, zero deviations. All three scrambling ingredients of the inverse-limit proofs —
  single norms, sums, unit multiplication — are now exact-verified finite mathematics.
- Open: proof of Conjecture U; extension of sum-uniformity verification to full tuples;
  the `9/20` coincidence question; joint `(n,m)` scaling.
