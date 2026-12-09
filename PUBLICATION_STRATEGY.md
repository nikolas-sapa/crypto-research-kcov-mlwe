# Publication and presentation strategy

## Recommended positioning

Position the work as a **short exact cryptanalytic modulus-classification result**, not as a broad break of lattice cryptography. The strongest honest framing is:

> Exact covariance leakage is decisionally fatal throughout the even-modulus regime for ring and fixed-rank HNF module forms. Parity gives a universal constant-gap attack, while low-order nonlinear consistency gives strictly stronger distribution-dependent leakage.

Avoid framing it as a full attack on threshold PKE. The construction-level consequence is failure of the covariance-coupled public-key hybrid when the descriptor exposes exact covariance, not a demonstrated IND-CPA attack.

## Updated technical assessment

The nonlinear result materially improves the paper:

1. The universal theorem remains the distribution-independent `1/4` rank-one parity attack.
2. Affine-linear exhaustion now has a corrected general proof, with scope explicitly limited to linear readouts.
3. The order-three nonlinear theorem gives exact uniform-bit advantage `11/32`, strictly above `1/4`, and is efficient.
4. Distribution probes show the same approximate advantage for binary, ternary and rounded-Gaussian test distributions through `n=128`.
5. Exact quadratic consistency is now supported by a written deterministic polynomial-time correctness/complexity proof. Branch-aware validation covers all `1,048,576` two-sample instances at `n=4`, exhaustive non-power precisions `r=5,6`, conversion and affine microtests, and a negative control showing that the precision lift is necessary.
6. A machine-checked precision-four enumeration proves a universal two-sample random-pass bound of `21/32`, hence advantage at least `11/32`. Finite-group random-walk analyses at precisions up to thirteen extend the result to an exact two-sample advantage lower bound `7663733/16777216` for `n>=16` and an asymptotic universal advantage lower bound `18305141/33554432`. This is now the strongest distribution-independent nonlinear theorem.
7. Measurements still show advantages around one-half for nondegenerate test distributions and possible multi-sample amplification, but those rates remain distribution-dependent experiments.

This materially raises the contribution within its niche. The same impact cap remains: no key recovery and no complete construction attack. Constructive witness recovery and partial linear leakage are promising but not yet paper-grade key-recovery results.

## Two-paragraph brief

`PROJECT_BRIEF.md` contains the current public-facing summary.

## Best immediate output

1. Convert the main theorem, nonlinear refinement, module generalization and construction-transfer corollary into a compact paper.
2. Put it on IACR ePrint once the bibliography and notation are stable. Priority now matters more because the result has multiple independently interesting layers.
3. Use the repository as supplementary material, with exact reproduction commands and negative results.

A realistic length is 10-14 pages plus appendices. The nonlinear material should be included, but not oversold as a universal improvement.

## Paper structure

1. **Introduction.** KCov motivation, Bkakria's odd-prime results, exact open modulus gap.
2. **Preliminaries.** HNF game, conjugation, augmentation, reduction modulo divisors, ramified local ring.
3. **Main theorem.** Exact acceptance probabilities and advantage `2^{-(d+1)}`.
4. **Linear-system view.** Row-space explanation and boundary for parity-linear tests.
5. **Affine exhaustion.** Corrected local-ring proof, explicitly framed as linear-readout exhaustion.
6. **Nonlinear refinement.** Completed residual, order-three consistency theorem, exact distribution-dependent advantage, uniform-bit `11/32` corollary.
7. **Exact quadratic consistency.** Completion cases, deterministic polynomial-time proof, universal two-sample precision-four bound, branch-aware validation, measured advantages, and explicit software-audit caveats.
8. **Construction-level consequence.** Exact padding-descriptor recovery and hybrid transfer, carefully separated from IND-CPA.
9. **Experimental validation.** Exhaustive tests, Monte Carlo summary, negative controls, independent implementation, distribution probes.
10. **Countermeasure discussion.** Odd-modulus restrictions, covariance hiding/randomization, or avoiding exact covariance leakage, clearly labelled as unproven repair directions.

## Related-work wording

Must explicitly distinguish ordinary Ring-LWE evaluation/ramified attacks:

- those attacks exploit bias or smallness of reduced errors;
- the present attack uses exact covariance and works even when the reduced error is uniform;
- ramified augmentation itself is classical and should not be claimed as new.

Must also acknowledge that Bkakria supplies the immediate covariance/Gram framework and exact divisor-reduction principle. The contribution is the missing binary ramified analysis, not an unrelated line of work.

## Venue strategy

### Fastest and safest

- **IACR Cryptology ePrint Archive**: appropriate as a research note. This establishes priority and invites scrutiny.

### Realistic peer-reviewed targets

- **CBCrypto / lattice workshops**: best fit for visibility among the right researchers.
- **ACISP or LatinCrypt**: plausible if presented as focused algebraic cryptanalysis.
- **PKC or CT-RSA**: possible, now stronger because of the nonlinear theorem, but still uncertain.
- **CRYPTO/EUROCRYPT/ASIACRYPT**: unlikely without key recovery, a full construction attack or a proved asymptotic norm-consistency attack.

## Presentation narrative

Use one simple progression:

1. Exact covariance is quadratic leakage.
2. Modulo 2, the power-of-two cyclotomic ring becomes a local ring.
3. At the ramified point, the covariance becomes a parity checksum.
4. This gives a universal `1/4` decisional tell.
5. The linear boundary is exact.
6. Beyond that boundary, the hidden residual is still a norm.
7. Low-order nonlinear consistency raises the uniform-bit advantage to `11/32`.
8. Exact quadratic consistency is polynomial-time decidable.
9. At exactly two samples, precision-four analysis proves a universal `11/32` advantage lower bound, improved to `7663733/16777216` for `n>=16` at precision thirteen; the higher-precision random walks raise the asymptotic universal lower bound to `18305141/33554432`.
10. Larger near-one-half rates are experimental and distribution-dependent; witness consequences remain open.

The limitation slide remains essential: no key recovery, no full IND-CPA attack, no contradiction of BJTW search hardness.

## Recommended title options

1. **Exact Covariance Leakage at Ramified Points: Decision Attacks on Known-Covariance Ring/Module-LWE at Even Moduli**
2. **Parity and Nonlinear Norm Leakage in Known-Covariance Ring-LWE at Even Moduli**
3. **The Even-Modulus Failure of Known-Covariance Ring and Module-LWE**

Option 1 remains most accurate. Option 2 now reflects the strengthened nonlinear contribution.

## Publication readiness

Near submission-ready as a research note, subject to final review rather than new research. Before ePrint:

1. Complete the independent adversarial review of the exact-consistency proof.
2. Recheck exact definitions against Micciancio-Suhl and Bkakria.
3. Perform one final consistency pass over theorem numbering, bibliography and experimental claims.
4. Decide whether norm-support and witness-recovery evidence belongs in a short appendix or should be left to a follow-up.
5. Obtain explicit human approval of authorship, affiliation, title and submission timing.

The remaining scientific blocker is no longer solver correctness evidence but asymptotic interpretation: prove or disprove the conjectured high-precision random-pass rate near one-half for nondegenerate distributions, prove uniform finite-`m` worst-case bounds, and give a coordinate-level derivation of the precision-four subgroup structure. Those questions should not delay a carefully scoped first note indefinitely.
