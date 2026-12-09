# Focused novelty audit

## Executive verdict

No located source contains the exact even-modulus Known-Covariance RLWE distinguisher, the rank-one constant advantage `1/4`, the exact HNF module advantage `2^-(d+1)`, or the covariance-driven binary augmentation at `X=1`. The pure power-of-two modulus case remains a clear gap in Bkakria's odd-prime analysis.

The novelty boundary is narrower than a first formulation might suggest. Ramified/evaluation reductions and binary row-space parity are established tools, and Bkakria already supplies the immediate covariance/Gram framework. The safest framing is applied cryptanalytic modulus classification, not a new general theory of ramification or coding consistency.

## Closest sources checked

1. Micciancio-Suhl, ePrint 2023/1728 / CiC 2025. Definition 12 uses a general polynomially large modulus, exposes the same covariance in real and random branches, and explicitly leaves ring KCov open.
2. Bkakria, ePrint 2026/2638 including construction-transfer appendices. Covers broad odd-prime CRT families through Gram determinants. Lemma 10 already describes exact divisor reduction as a transfer principle. Pure power-of-two moduli are explicitly outside the analyzed divisor extension. No key recovery or full encryption break is claimed there either.
3. Boudgoust-Jeudy-Tairi-Wen, ePrint 2025/1472 / PKC 2026 including Appendix A. Gives search-hardness evidence for square HNF Known-Covariance M-LWE, requires module rank `d>1`, excludes ring rank one, uses prime unramified/splitting restrictions, and states the decision extension as open.
4. Wang-Lai-Liu, PKC 2024 / ePrint 2023/826. Concerns decision Ring/Module-LWE under linear leakage and gives hardness reductions in splitting regimes. The leakage is linear, not the exact quadratic covariance norm studied here.
5. Ordinary Ring-LWE ideal/evaluation work: EHL 2014/784, ELOS 2015/106, Castryck-Iliashenko-Vercauteren 2016/239, Chen-Lauter-Stange 2015/971, Peikert 2016/351, and Peikert-Regev-Stephens-Davidowitz 2017/258. These establish that ideal reductions, evaluation at small finite-field images, and ramified points are classical. They exploit error bias/nonuniformity, not exact covariance leakage, so the mechanism here is technically different.
6. Binary cyclic group-algebra literature, notably Balogh-Bovdi 2004 Lemma 3. It already gives the expansion of `xx*` into augmentation plus quadratic autocorrelation terms over the binary cyclic group algebra. This is close to the affine-linear exhaustion setting, although the exact linear-readout exhaustion corollary was not located verbatim.

## Components that appear new in this context

1. Exact even-modulus rank-one KCov decision distinguisher, including pure power-of-two moduli.
2. Constant advantage `1/4` for every sample count at ring rank one.
3. Exact `2^-(d+1)` advantage for the natural HNF module decision game at fixed rank `d`.
4. KCov-specific row-space characterization showing that the all-ones gate is intrinsic to parity-linear consistency.
5. Exact formulation of augmentation exhaustion for linearly read affine functionals of the mod-2 norm, tailored to KCov.
6. Efficient order-three nonlinear consistency test with exact uniform-bit advantage `11/32`.
7. Norm-image support evidence that uniform-bit mod-2 leakage is still larger, with exact small-dimension measurements.

## Established prior art that must be cited carefully

1. Odd-prime CRT/Gram-determinant attacks: Bkakria.
2. Padding-descriptor covariance recovery and hybrid transfer principle: Bkakria Propositions 2-3; here only instantiated and validated for the even-modulus distinguisher.
3. Positive search-hardness evidence for module rank `d>1`: BJTW.
4. Ideal reduction/evaluation-at-1/ramified-point methodology in ordinary Ring-LWE: established literature.
5. Row-space membership and all-ones parity gates: elementary binary linear algebra/coding theory, newly instantiated and quantified here rather than fundamentally new.
6. Binary cyclic group-algebra involution, augmentation and autocorrelation structure: classical; the exact exhaustion corollary appears new in this KCov formulation but should be framed cautiously.

## Not established

1. Key recovery, IND-CPA attack or full simulation-security attack.
2. A distribution-independent improvement over `1/4`.
3. A proved asymptotic advantage for norm-image support.
4. A module-rank analogue of the nonlinear order-three test.

## Reviewer risks

1. Hostile reviewers may call the result an immediate corollary of Bkakria's divisor reduction and public norm residual. Mitigation: emphasize direct row parity, all even moduli, constant exact advantage, every `m`, HNF rank extension, and scalar-Gram compression loss.
2. Ramified augmentation must not be described as unprecedented in Ring-LWE. It has clear precedent; the new ingredient is exact covariance-fed consistency rather than reduced-error bias.
3. The affine-exhaustion theorem should be called a tailored structural lemma or apparently new exact formulation, not a major standalone algebraic theorem.
4. Some even composite moduli were already covered indirectly by Bkakria when they contain suitable odd prime divisors. The unconditional pure power-of-two case is the sharp new gap.

## Recommended wording

Use:

> We give, to our knowledge, the first decisional Known-Covariance RLWE distinguisher covering pure power-of-two moduli. More generally, for every even modulus, reduction modulo 2 followed by binary augmentation at `X=1` gives an exact parity-consistency test.

And:

> Reduction modulo ideals and ramified evaluation maps are standard tools in Ring-LWE cryptanalysis. The distinction here is that the test does not rely on bias or smallness of the reduced error; exact covariance supplies a deterministic linear consistency equation.

Avoid:

- "first use of ramified augmentation in Ring-LWE";
- "the row-space characterization is a new mathematical principle";
- "entirely disjoint from Bkakria";
- "closes all even-modulus decisional classification" without qualification;
- "the affine theorem rules out all nonlinear leakage".

## Bottom line

Novelty survives as precise applied cryptanalysis and modulus coverage. It does not survive as a broad claim to new ramification, parity or group-algebra machinery.
