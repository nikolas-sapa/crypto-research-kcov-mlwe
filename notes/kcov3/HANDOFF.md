# Handoff: state of the research line and next missions

> **2026-12-16 theorem update:** the `m=1` inverse-limit reduction is now closed in
> `INVERSE_LIMIT_INVARIANCE_PROOF.md` with constants `4/7`, `3923/8680`, and `1269/2480`.
> The older hostile note `THEOREM_U_HOSTILE_VERIFICATION.md` remains the historical record
> of why the earlier fresh-uniform proof failed. The unconditional refutations and squeeze
> cap remain valid.

## 2026-12-16 inverse-limit invariance status

The fixed-sample `m=1` inverse-limit problem in the rank-one uniform-bit model is now closed by exact algebra and hostile-verified in `INVERSE_LIMIT_INVARIANCE_PROOF.md` and `INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`: unit stratum `4/7`, nonunit stratum `3923/8680`, total `1269/2480`, with `O(2^-L)` error per q-adic digit-pair. This supersedes the prior candidates `9/20` and `143/280`, which are refuted as inverse-limit values (exact differences `17/8680` and `17/17360`) while remaining valid relaxation constants. Theorem U, the unconditional bounds, and the squeeze cap are unchanged. Joint `(n,m)`
asymptotic scaling is now closed by `JOINT_FOURIER_MIXING.md` (limit `9/20` along every
joint path); exact `invlim(2)`, finite-`m` rates, and non-uniform noise models remain open.
Artifact: `results/invariance_proof_verification.json` (`all_pass: true`).

Date: 2026-12-15. Everything below is live on `main` of
`github.com/nikolas-sapa/crypto-research-kcov-mlwe`.

## Proved and published

| Result | Where |
|---|---|
| Six-rung relaxation law `rho_s = 9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))` | `paper/main.tex`, hostile audit `notes/kcov3/SIX_RUNG_HOSTILE_VERIFICATION.md` |
| Fixed-n growing-m exact acceptance = even-rung law; diagonal `9/20` | `notes/kcov3/EXACT_FULL_PRECISION_ASYMPTOTICS.md` |
| Affine-hull extraction theorem (canonical inputs, power-of-two precision) | `notes/kcov3/AFFINE_HULL_THEOREM.md` + hostile audit |
| Inverse limit `m=1`: `a_infty = 3923/8680`, `r_infty = 1269/2480` | `notes/kcov3/INVERSE_LIMIT_INVARIANCE_PROOF.md` |
| Joint `(n,m)` random-branch acceptance limit `9/20` along every joint path | `notes/kcov3/JOINT_FOURIER_MIXING.md` + hostile audit |
| Unconditional refutations `a_infty >= 111/256 > 3/7`, `r_infty >= 1801/3584 > 1/2` | same |
| Scrambling ingredients exact-verified finite math (norms, sums, unit multiplication) | `notes/kcov3/SCRAMBLING_UNIFORMITY.md` |
| ePrint erratum package (norm-image proof line, needs submitter access) | `notes/kcov3/EPRINT_ERRATUM.md` |

## Mission 1: CLOSED — Conjecture U proved 2026-12-15 (`CONJECTURE_U_PROOF.md`)

Spec: `notes/kcov3/SCRAMBLING_UNIFORMITY.md` sections 1-3. Statement:

> For every K and every J < K-2, the map from `(a0,a1) in (F2[q]/q^K)^2` with
> `v_q(Q) = J` (Q = a0^2 + q a0 a1 + q a1^2) to the free digit tuple at positions
> J+2..K-1 of Q is exactly uniform.

Exact-verified through K=12 (2^24 exhaustive inputs, zero deviations). Conjecture U is
proved; the corrected `m=1` inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.

Known dead ends: fiberwise linear invertibility (`matrix_test.c`, rank ~K/2 always);
naive triangularity (quadratic coupling reaches index m-1, degenerate coefficients).

Untried promising angles: induction on K via lift-fiber counting with exact pairing;
character-sum/orthogonality over F2; ramified-extension norm structure
(`F2((t))/F2((t^2))`); the multiplicative group action of norm units.

Reproduce evidence: `gcc -O3 -o t experiments/tuple_audit.c && ./t 12`,
also `sum_audit.c`, `hmult_audit.c`, `matrix_test.c` in `experiments/`.

## Mission 2: REVISED — old `9/20` equality refuted for inverse limit

The relaxation stationary floor remains `9/20`, but the nonunit inverse limit is now
`3923/8680`. The earlier equality claim is therefore false; shared stripping machinery
still explains the common denominator structure. See `INVERSE_LIMIT_INVARIANCE_PROOF.md`.

## Mission 3: CLOSED ASYMPTOTICALLY — exact finite `invlim(2)` remains open

Squeeze theorem proved (liminf `>= 9/20` every path; advantage capped at `11/20`). The missing upper-side convergence is now proved by precision-uniform joint Fourier mixing: `invlim(m) -> 9/20`, hence random-branch acceptance tends to `9/20` along every joint `(n,m)` path in the independent-covariance uniform-bit rank-one model. See `JOINT_FOURIER_MIXING.md`, its hostile memo, and `results/joint_fourier_mixing.json` (`all_pass: true`). The exact value `invlim(2)` and optimized finite-`m` mixing rates remain open.

## User-action items (agent cannot do)

1. Apply ePrint erratum: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement text.
2. Decide whether/when to revise ePrint 2026/3290 with the inverse-limit results.
3. Venue decisions for cic2027/crypto2027 drafts.

## Integrity boundaries (never cross in writeups)

No key recovery, no plaintext recovery, no complete encryption attack, no deployed or
standardized scheme impact, no contradiction of BJTW. Conjecture U is proved; the `m=1`
inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.
