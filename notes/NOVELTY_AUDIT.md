# Focused novelty audit

## Closest sources checked

1. Micciancio-Suhl, ePrint 2023/1728 / CiC 2025. Definition 12 uses a general polynomially large modulus, exposes the same covariance in real and random branches, and explicitly leaves ring KCov open.
2. Bkakria, ePrint 2026/2638 including construction-transfer appendices. Covers broad odd-prime CRT families through Gram determinants. Pure power-of-two moduli are explicitly outside the divisor extension. No key recovery or full encryption break is claimed there either.
3. Boudgoust-Jeudy-Tairi-Wen, ePrint 2025/1472 / PKC 2026 including Appendix A. Gives search-hardness evidence for square HNF Known-Covariance M-LWE, requires module rank `d>1`, excludes ring rank one, uses prime unramified/splitting restrictions, and states the decision extension as open.
4. Wang-Lai-Liu, PKC 2024 / ePrint 2023/826. Concerns decision Ring/Module-LWE under linear leakage and gives hardness reductions in splitting regimes. The leakage is linear, not the exact quadratic covariance norm studied here; it does not contain the ramified augmentation consistency attack.

## Genuinely new components

1. Exact even-modulus rank-one decision distinguisher, including pure power-of-two moduli.
2. Constant advantage 1/4 for every sample count at ring rank one.
3. Exact `2^-(d+1)` advantage for the natural HNF module decision game at fixed rank `d`.
4. Row-space characterization showing that the all-ones gate is intrinsic to parity-linear consistency.
5. General proof that augmentation exhausts affine-linear leakage of the mod-2 norm.
6. Exact finite evidence that full mod-2 transcripts contain additional nonlinear information for a uniform-bit test distribution.

## Not new or not claimed

1. Odd-prime CRT/Gram-determinant attacks: Bkakria.
2. Padding-descriptor covariance recovery and hybrid transfer principle: Bkakria Propositions 2-3; here only instantiated and validated for the even-modulus distinguisher.
3. Positive search-hardness evidence for module rank `d>1`: BJTW.
4. Key recovery, IND-CPA attack, full simulation-security attack: not established.
5. Efficient use of nonlinear higher-order leakage: open.

## Novelty boundary

The contribution is novel as a modulus/ramification treatment and as an exact linear-consistency theorem. It is a close follow-up to Bkakria and must cite that paper as the immediate predecessor. The affine-linear exhaustion theorem appears separable and strengthens the paper, but it does not prove that augmentation is optimal among nonlinear attacks.
