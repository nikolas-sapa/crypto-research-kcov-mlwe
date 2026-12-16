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

## Non-claims

No key recovery, plaintext recovery, complete encryption attack, deployed or standardized
scheme impact, or contradiction of BJTW is claimed. Total exact `invlim(2)`, the nonunit valuation-critical ladder, optimized finite-`m`
mixing rates, and non-uniform noise models remain open.


Late addition: exact compressed finite evidence still makes `9088/19685` the sharp conditional total invlim(2) candidate. The unit row is proved; nonunit critical-ladder and collapsed-birth lemmas remain unproved and must not be presented as a theorem.
