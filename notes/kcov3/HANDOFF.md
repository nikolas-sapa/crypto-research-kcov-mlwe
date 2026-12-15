# Handoff: state of the research line and next missions

> **2026-12-16 hostile-review correction:** rows below that describe the inverse-limit
> values as fully unconditional are superseded. Theorem U is proved; the inverse-limit
> joint-distribution reduction is reopened. Read `THEOREM_U_HOSTILE_VERIFICATION.md`
> first. The unconditional refutations and the monotone squeeze cap remain valid.

Date: 2026-12-15. Everything below is live on `main` of
`github.com/nikolas-sapa/crypto-research-kcov-mlwe`.

## Proved and published

| Result | Where |
|---|---|
| Six-rung relaxation law `rho_s = 9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))` | `paper/main.tex`, hostile audit `notes/kcov3/SIX_RUNG_HOSTILE_VERIFICATION.md` |
| Fixed-n growing-m exact acceptance = even-rung law; diagonal `9/20` | `notes/kcov3/EXACT_FULL_PRECISION_ASYMPTOTICS.md` |
| Affine-hull extraction theorem (canonical inputs, power-of-two precision) | `notes/kcov3/AFFINE_HULL_THEOREM.md` + hostile audit |
| Inverse limit: `a_infty = 9/20`, `r_infty = 143/280` (modulo Conjecture U) | `notes/kcov3/INVERSE_LIMIT_NONUNIT_STRATUM.md` |
| Unconditional refutations `a_infty >= 111/256 > 3/7`, `r_infty >= 1801/3584 > 1/2` | same |
| Scrambling ingredients exact-verified finite math (norms, sums, unit multiplication) | `notes/kcov3/SCRAMBLING_UNIFORMITY.md` |
| ePrint erratum package (norm-image proof line, needs submitter access) | `notes/kcov3/EPRINT_ERRATUM.md` |

## Mission 1: CLOSED — Conjecture U proved 2026-12-15 (`CONJECTURE_U_PROOF.md`)

Spec: `notes/kcov3/SCRAMBLING_UNIFORMITY.md` sections 1-3. Statement:

> For every K and every J < K-2, the map from `(a0,a1) in (F2[q]/q^K)^2` with
> `v_q(Q) = J` (Q = a0^2 + q a0 a1 + q a1^2) to the free digit tuple at positions
> J+2..K-1 of Q is exactly uniform.

Exact-verified through K=12 (2^24 exhaustive inputs, zero deviations). If proved,
`4/7, 9/20, 143/280` become fully unconditional theorems immediately — no other gap.

Known dead ends: fiberwise linear invertibility (`matrix_test.c`, rank ~K/2 always);
naive triangularity (quadratic coupling reaches index m-1, degenerate coefficients).

Untried promising angles: induction on K via lift-fiber counting with exact pairing;
character-sum/orthogonality over F2; ramified-extension norm structure
(`F2((t))/F2((t^2))`); the multiplicative group action of norm units.

Reproduce evidence: `gcc -O3 -o t experiments/tuple_audit.c && ./t 12`,
also `sum_audit.c`, `hmult_audit.c`, `matrix_test.c` in `experiments/`.

## Mission 2: PARTIAL — see NINE_TWENTY_COINCIDENCE.md (shared stripping machinery identified; exact equality still open)

Nonunit inverse limit equals the relaxation stationary floor exactly. Coincidence or
shared mechanism (both count norm-image objects)? Likely clarifies after Mission 1.

## Mission 3: PARTIAL — see JOINT_SCALING.md

Squeeze theorem proved (liminf >= 9/20 every path; advantage capped at 11/20). Reduced to one-dimensional convergence invlim(m) -> 9/20 (Conjecture J). Gram-completion reduction discovered: m-dependence enters only through joint (H,y,D,W) distribution; xor-mixing exponential in m. Hardest concrete subproblem sharpened to invlim(2) joint digit analysis. Release cut: kcov-iii-inverse-limit-20261215.

## User-action items (agent cannot do)

1. Apply ePrint erratum: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement text.
2. Decide whether/when to revise ePrint 2026/3290 with the inverse-limit results.
3. Venue decisions for cic2027/crypto2027 drafts.

## Integrity boundaries (never cross in writeups)

No key recovery, no plaintext recovery, no complete encryption attack, no deployed or
standardized scheme impact, no contradiction of BJTW. Inverse-limit exact values must be
stated as modulo Conjecture U until Mission 1 closes.
