# Publication assessment

Date: 2026-12-16, updated after closure of the fixed-sample inverse limit and joint
precision/sample asymptotics.

The KCov follow-up line now has a complete theorem-grade inverse-limit result at rank
one and sample count `m=1`: unit stratum `4/7`, nonunit stratum `3923/8680`, total
`1269/2480`, proved in `INVERSE_LIMIT_INVARIANCE_PROOF.md` and hostile-audited in
`INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`. The exact machine index reports
`all_pass: true` in `results/invariance_proof_verification.json`.

This supersedes the historical candidates `9/20` and `143/280` as inverse-limit values.
`9/20` remains the relaxation stationary-floor constant; the equality guess is refuted,
with `3923/8680 - 9/20 = 17/8680`. That distinction is scientifically interesting and
should be explicit rather than hidden.

## 2026-12-16 invlim(2) update

The fixed-`m=2` problem has advanced materially:

- the unit stratum is now proved, including the fixed-`a` xor-five identity and
  `unitlim(2)=16/31` (`INVLIM2_UNIT_STRATUM_THEOREM.md`);
- the degenerate quadratic-form case is solved by a new alternating digit-stripping
  Fourier theorem (`TERNARY_NORMUNIT_FOURIER.md`);
- the nonunit completed scalar has an exact signed valuation-shifted Fourier spectrum
  (`INVLIM2_NONUNIT_SIGNED_SPECTRUM.md`);
- critical witness fibers have exact affine rectangular tail geometry in stateless
  finite audits (`results/critical_witness_fibers.json`).

This raises the paper's technical significance: the proof is no longer only an
asymptotic mixing result but includes a nontrivial exact fixed-sample stratum. However,
the total fixed-`m=2` inverse limit remains open. The correct framing is therefore a
substantial exact-mechanism cryptanalysis paper with a proved unit theorem and a sharp,
well-validated nonunit automaton frontier, not a completed fixed-`m=2` constant.

## Venue assessment

The strongest publishable package is a specialist finite-fields/computational-number-
theory or cryptanalysis paper combining:

1. Theorem U / equipotence of truncated norm fibers;
2. exact scrambling closure in characteristic two;
3. exact triangular stripping and the contracting `V`-valuation recursion;
4. the corrected inverse-limit constants and exact finite convergence evidence;
5. precision-uniform joint Fourier mixing, proving `invlim(m) -> 9/20` and the joint
   `(n,m)` acceptance floor along every path;
6. the relaxation law, extraction theorem, unconditional refutations, and squeeze cap as
   complementary results.

Realistic placement: strong specialist journal or focused cryptography venue (Finite
Fields and Their Applications, Designs, Codes and Cryptography, or a cryptanalysis
workshop/conference track). The work is rigorous and novel within its niche, but it is
not a broad top-tier security break because it analyzes a rank-one uniform-bit consistency
model and implies no deployed-scheme attack.

## 2026-12-16 late update: nonunit automaton mechanism exposed

Since the assessment above, the nonunit frontier advanced from "restricted-image
open problem" to a fully exposed finite automaton (all machine-validated,
none yet inverse-limit theorems):

- six-bit affine refinement law + death-rank classification (exact finite theorems
  with artifacts and negative controls);
- birth class closed form, regeneration law, count recursion validated through
  precision 5 (8 -> 64 -> 512 at v1);
- chain masses exact dyadics; mass enhancement ratios exactly c_v/8^(v-1),
  locating the ladder coefficients in deep-chain digit-cylinder enhancement;
- counting rooted in the proved unit stratum via exact strip bijections onto a
  corrected-norm-graph base class;
- input measure Walsh spectrum exactly quantized (signed powers of two).

Assessment impact: if T1-T4 of `INVLIM2_PROOF_ARCHITECTURE.md` close, the paper
upgrades from "unit theorem plus sharp conjecture" to a complete exact inverse-limit
theory at fixed m=2 with an exact rational constant — a meaningfully stronger
specialist result, plausibly the upper end of the same venue tier (still not a
broad security break: the model remains rank-one uniform-bit consistency).
The honest present status remains: nonunit ladder OPEN, total invlim(2) OPEN,
candidate 9088/19685 sharp finite evidence only.

## Non-claims

No key recovery, plaintext recovery, complete encryption attack, deployed or standardized
scheme impact, or contradiction of BJTW is claimed. Total exact `invlim(2)`, the nonunit valuation-critical ladder, optimized finite-`m`
mixing rates, and non-uniform noise models remain open.


Late addition: exact compressed finite evidence still makes `9088/19685` the sharp conditional total invlim(2) candidate. The unit row is proved; nonunit critical-ladder and collapsed-birth lemmas remain unproved and must not be presented as a theorem.

## Update 2026-12-16 (evening): algebraic core mechanized, first symbolic derivation closed

Since the last assessment the algebraic core underlying Lemmas L2/L3 advanced
from "unclassified bilinear exponential sums" to a largely mechanized theory:

- characteristic-2 unification: xor-digit arithmetic is F2[[q]] multiplication,
  squaring is Frobenius-linear, so every exponential sum in the campaign is a
  radical-rank object — explaining all observed quantization universally;
- inner exponential sum COMPLETELY classified (support, magnitude, sign tables)
  and hostile-reviewed with fixes; exhaustive evidence at two precisions
  (artifacted, negative controls);
- composition identity + H/D factorization artifacted exactly on all characters;
- constraint-rank law rank = 2t+b decoded exactly and artifacted at three
  precisions, dissolving the interference obstruction (non-additivity of max);
- FIRST SYMBOLIC DERIVATION in the atom chain: the correction-atom measure
  coefficient 2^41 is now closed-form theorem-grade arithmetic
  (2^15 x 2^26), with general-L exponent law 2^{9L+5} confirmed at three
  precisions and hostile-reviewed with normalization controls.

Assessment impact: the proof program for L2/L3 is no longer exploratory —
it is assembly over validated layers plus finite decodings (joint rank law at
general chiD, sign-weighted closed forms, orbit normalization bookkeeping).
This raises confidence that the full nonunit ladder is provable in principle,
strengthening the eventual paper ceiling. Present status unchanged in kind:
unit theorem proved, nonunit ladder and total invlim(2) OPEN, candidate
9088/19685 sharp finite evidence conditioned on L1-L4. No security impact
claims of any kind.
