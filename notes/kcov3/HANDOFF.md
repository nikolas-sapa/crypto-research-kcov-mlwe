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

## 2026-12-17 waves 5-9: the nonunit m=2 ladder campaign

Four waves of exact-arithmetic agent results have landed and are committed
(f15c672 = waves 5-6, 2470e71 = waves 7-8; 25 agent notes in `notes/kcov3/`
with machine-readable companions in `results/`). A wave-9 round (G1 audit
promotion, pillar line review, G9 pairing theorem, EXCL promotion, G4 short
interior, width-8 census) is in flight; nothing below reflects it.

**Closed proved-general** (each cited to its note; full scoreboard in
`UNIFIED_PROOF_DRAFT.md` section 5):

- Inner sum: support/magnitude and exact sign promoted as theorems at every
  `L` (G1/G2, `INNER_PROMOTION_G1G2.md`).
- chiD=0 outer layer: coordinate-box rank law `r = 2t+b` and staircase law
  (G3, `OUTER_CHID0_THEOREM.md`).
- Joint chiD!=0 layer: rank/box law, staircase, far/half-sum/nearest branches
  at general `L`; `t=1` complete; collapse/hybrid/short-character laws over
  all existing cells L4-L8 (G4, `JOINT_LAYER_G4.md` + `G4_OPEN_CLASSES.md`;
  residuals: collapse-law algebra, hybrid sign boundary, one censused
  sub-case).
- Piece coefficients: single-block theorem at general `L` plus the H-layer
  law, and an exact polynomial-time orbit mechanization at every `L`
  (G5/G6, `PIECE_COEFFICIENT_THEOREM_G5G6.md`).
- Annihilator orbit theorem: normalization + h0-pair cancellation at all `L`,
  closed backbone form (G7, `ANNIHILATOR_ORBIT_THEOREM_G7.md`).
- Single-character support of digit marginals at general `L >= 4`
  (G8, `SINGLE_CHAR_SUPPORT_G8.md` + `G8_OPEN_ITEMS.md`).
- Death automaton: six-bit refinement law, witness resolution, death-rank
  law, deep-boundary closed forms — all `L >= 2`, `H=0` included
  (G10, `DEATH_AUTOMATON_G10.md`).
- Regeneration/counting: converse automaton theorem and recursion
  `DP(v,L+1) = 8 REGEN(v,L)` at general `(v,L)`, boundary lemmas closed,
  hostile-verified through width 7 (G11, `COUNTING_RECURSION_G11.md` +
  `G11_BOUNDARY_LEMMAS.md` + `WAVE7_HOSTILE_REVIEW.md`).
- Boundary control B1/B2, hostile-verified through L6
  (`AGENT_BOUNDARY_CONTROL.md` + `B1_HOSTILE_REVIEW.md`).
- Collapsed-birth lemma `B_{v+1} = B_v − d(v,v)` at general `v`
  (G16, `COLLAPSED_BIRTH_LEMMA.md`).
- Countable additivity, stratum masses, K=1 exclusion, Dsum telescoping
  (G17, `COUNTABLE_ADDITIVITY_G17.md`; wave-7 hostile audit survives).
- Carrier Open D (all-k backbone magnitude, incl. sign) closed
  (`CARRIER_ALLK.md`).

**Conditioned or refuted** (do not build on the superseded forms — full list
in `UNIFIED_PROOF_DRAFT.md` section 6.6):

- Regeneration orthogonality (G12): the literal per-coset transport statement
  is refuted (16 exact failures at 4→5); census-level transport is exact and
  is the actual mechanism (`REGEN_ORTHOGONALITY_G12.md`).
- G11 Theorem E broken as stated; refined law
  `mult_P(u,r) = 2^(2v−1)(mult_S(u,r)+mult_S(u,r+1))` supplied; counting
  recursion unaffected (`WAVE7_HOSTILE_REVIEW.md`).
- G9's dd-bias law: structured and exhaustive at L4-L6, nothing proved-
  general; the G8 backbone **count** law fails at L6 while the **magnitude**
  `2^(7L+9)` survives (`DD_BIAS_LAW_G9.md`).
- Atom aggregation (G15) conditional on hypotheses H1+H2+H3
  (`ATOM_AGGREGATION_G15.md`).
- The carrier Open B is a cubic Gauss sum (CUBE); the interior carrier sign
  law fails at boundary depth `k = L−1`; `CARRIER_OPEN_CD`'s CD2 symbolic
  certificates are superseded by `CARRIER_ALLK`'s proof.

**Status of `invlim(2)`:** `9088/19685` is a sharp conditional candidate with
the conditioning made exact by `G18_SUMMATION.md`: unconditional given the
closed-form ladder law `[LAW] d(v,L)` plus the (draft-grade) G16/G17
machinery, with closed forms `B_v`, `Sig_d(v)`, `A_{v,infty}` at general `v`
and three independent exact routes to the total. What still blocks `[LAW]`:
the carrier Open A/C cluster (Open D is closed), the G4 residuals
(transitive), and the H1+H2+H3 atom hypotheses; plus line-review promotion
of the G16/G17 digit lemmas. Wave 9 targets exactly several of these.

**Integrity boundaries unchanged:** no key recovery, no plaintext recovery,
no complete encryption attack, no BJTW contradiction. The `m=1` constants
`4/7`, `3923/8680`, `1269/2480` and the refutations/squeeze cap are
unaffected by the `m=2` campaign.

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

1. Apply ePrint erratum: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement
   text. Still pending.
2. Decide whether/when to revise ePrint 2026/3290 with the inverse-limit
   results. The `m=1` constants (`4/7`, `3923/8680`, `1269/2480`) are
   hostile-verified and revision-ready; the `m=2` ladder remains a conditional
   candidate (`9088/19685` conditional on [LAW] + H1-H3, see the 2026-12-17
   section above) — so either revise now with the explicit conditional status,
   or wait for the wave-9/10 closure of the carrier opens and the atom
   hypotheses. Decision needed.
3. Venue decisions for cic2027/crypto2027 drafts. Note: `paper/crypto2027.pdf`
   exists untracked in the working tree.

## Integrity boundaries (never cross in writeups)

No key recovery, no plaintext recovery, no complete encryption attack, no deployed or
standardized scheme impact, no contradiction of BJTW. Conjecture U is proved; the `m=1`
inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.
