# KCov-IV publication assessment update

Date: 2026-12-16, after the inverse-limit invariance proof.

## Current theorem status

The fixed-sample rank-one `m=1` inverse-limit problem is now closed in
`INVERSE_LIMIT_INVARIANCE_PROOF.md` and hostile-audited in
`INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`:

```text
unit-H stratum     4/7
nonunit-H stratum  3923/8680
total              1269/2480
```

The proof uses exact finite algebra, Theorem U, the corrected scrambling closure, a
restricted primitive norm draw, and a contracting self-similar valuation recursion. It
does not use the falsified fresh-uniform deep-quotient assumption. Machine artifact:
`results/invariance_proof_verification.json` (`all_pass: true`). Exact finite nonunit rows
at q-adic precision `L=4,5,6` halve their residuals from `3923/8680` with ratio `1.99915`.

The old inverse-limit candidates `9/20` and `143/280` are refuted as inverse-limit values.
`9/20` remains the separate relaxation stationary constant. This distinction must be
preserved in every writeup.

## Publication assessment

This is now a strong specialist follow-up paper rather than only a methods/negative-results
note. The core contribution is a complete exact asymptotic analysis of a nonlinear
consistency test in a ramified characteristic-two inverse limit, with independently
interesting techniques: multiplicative transitivity of truncated norm fibers, triangular
coefficientwise solvability, restricted norm-image statistics, and exact self-similar
valuation recurrences. The self-correction history strengthens rather than weakens the
paper if presented compactly and honestly.

Realistic venue tier: a strong specialist venue in finite fields, computational number
theory, or cryptographic analysis (for example Finite Fields and Their Applications,
Designs, Codes and Cryptography, or a focused cryptography workshop/conference track).
It is not, by itself, a top-tier broad-security result: the model is rank-one,
uniform-bit, fixed-sample `m=1`, and no deployed or standardized scheme is broken.
Overstating practical impact would weaken credibility.

## Required boundaries in the manuscript

- Claim exactly `m=1`, rank one, uniform-bit inverse limit.
- Do not claim key recovery, plaintext recovery, a complete encryption attack, deployed
  or standardized scheme impact, or contradiction of BJTW.
- Do not identify the relaxation constant `9/20` with the nonunit inverse limit; their
  exact difference is `17/8680`.
- Treat `m>=2`, joint `(n,m)` scaling, and non-uniform noise models as open.
- Keep the hostile-review memo and exact artifacts linked from the paper supplement.
