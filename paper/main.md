# Working paper draft skeleton

Title: Exact Covariance Leakage at Ramified Points: Decision Attacks on Known-Covariance Ring/Module-LWE at Even Moduli

Status: working draft, not submission-ready.

## Abstract draft

Known-Covariance Ring-LWE strengthens ordinary Ring-LWE by exposing the exact covariance of the hidden secret and errors. Recent Gram-determinant attacks invalidate its decisional pseudorandomness for broad odd-prime modulus families, but pure power-of-two moduli remain outside that analysis. We give an exact decision attack for every even modulus through reduction modulo 2 and augmentation at the maximally ramified point `X=1`. At module rank `d`, a public parity-consistency test has acceptance probabilities exactly `2^{-d}` and `2^{-(d+1)}` in the real and uniform branches, hence advantage `2^{-(d+1)}`. At ring rank one this yields advantage 1/4 for every sample count, independent of the noise distribution. We prove that augmentation exhausts all linearly read affine-linear information contained in the modulus-2 covariance norm, characterize the gate through row-space consistency, instantiate the padding-descriptor transfer for the covariance-coupled public-key hybrid, and identify nonlinear norm consistency beyond augmentation. In particular, an order-three local consistency test is real-complete for every distribution and has exact advantage `11/32` in the uniform-bit mod-2 model, while its worst-case advantage remains distribution-dependent. Norm-image experiments suggest still larger leakage, but their asymptotic scaling is unproved. The results do not give full key recovery or a complete encryption attack, but they close the even-modulus decisional classification for exact covariance leakage and show that parity is only the first linear slice of the mod-2 leakage.

## 1. Introduction

- Micciancio-Suhl motivation.
- Bkakria odd-prime classification.
- Exact open gap: even and pure power-of-two moduli.
- Contributions, stated narrowly.

## 2. Preliminaries

- Power-of-two cyclotomic ring.
- Conjugation and covariance.
- HNF Ring/Module-LWE covariance game.
- Augmentation modulo 2.

## 3. Main even-modulus consistency theorem

- Reduction modulo 2.
- Exact real-branch identity.
- Exact random-branch probability.
- Theorem: acceptance probabilities and advantage.
- One-sample corollary.

## 4. Row-space characterization

- Parity linear system.
- Covariance row membership.
- Why coordinate transformations cannot remove the gate.
- Boundary of parity-linear attacks.

## 5. Affine-linear exhaustion theorem

- Local coordinate `t=X+1`.
- Involution and norm.
- Polar-form lemma.
- Power-sum triangularity lemma.
- Theorem: only augmentation survives affine-linearly.

## 6. Nonlinear mod-2 information

- Completed Gram residual and norm-image identity.
- Order-three local consistency test.
- Exact distribution-dependent advantage formula.
- Uniform-bit theorem: real acceptance `1`, random acceptance `21/32`, advantage `11/32`.
- Norm-membership/support prototype and conjectural scaling evidence.
- Distribution-sensitivity measurements for binary, ternary, rounded-Gaussian and zero noise.
- Explicit caveat: strict worst-case improvement remains unproved.
- Open problem: full quadratic consistency and asymptotic norm-support analysis.

## 7. Construction-level consequence

- Padding descriptor.
- Exact covariance recovery.
- Hybrid transfer.
- Explicit non-claims: no IND-CPA attack, no complete simulation attack.

## 8. Experimental validation

- Exhaustive direct verification.
- Module HNF Monte Carlo validation.
- Negative controls.
- Independent implementation.
- Padding transfer validation.

## 9. Countermeasure discussion

- Avoid even moduli where KCov is required.
- Do not expose exact covariance; randomize or hide descriptor.
- Open problem: prove repaired assumptions.

## 10. Conclusion

- Precise established modulus classification.
- Search/decision separation.
- Nonlinear leakage as the main open direction.

## Remaining draft work

1. Convert notation to LaTeX.
2. Verify every theorem against primary definitions one final time.
3. Complete bibliography.
4. Decide how much norm-support evidence belongs in the main body versus an appendix; the order-three theorem belongs in the main body.
5. Obtain independent mathematical review before submission.
