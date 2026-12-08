# Publication and presentation strategy

## Recommended positioning

Position the work as a **short exact cryptanalytic classification result**, not as a broad break of lattice cryptography. The strongest honest framing is:

> Exact covariance leakage is decisionally fatal throughout the even-modulus regime for ring and fixed-rank HNF module forms.

Avoid framing it as a full attack on threshold PKE. The construction-level consequence is a failure of the covariance-coupled public-key hybrid when the descriptor exposes exact covariance, not a demonstrated IND-CPA attack.

## Two-paragraph brief

`PROJECT_BRIEF.md` contains a polished two-paragraph summary suitable for a project page, email introduction or grant-style description.

## Best immediate output

1. Convert the main theorem, proof, module generalization and construction-transfer corollary into a compact paper.
2. Put it on IACR ePrint early because the area is moving quickly and priority matters.
3. Use the repository as supplementary material, with exact reproduction commands and negative results.

A realistic length is 8-12 pages plus appendices. Longer would hurt the result because the main mechanism is intentionally simple.

## Paper structure

1. **Introduction.** KCov motivation, Bkakria's odd-prime results, exact open modulus gap.
2. **Preliminaries.** HNF game, conjugation, augmentation, reduction modulo divisors.
3. **Main theorem.** Exact probabilities and advantage `2^{-(d+1)}`.
4. **Linear-system view.** Row-space explanation and optimality boundary for parity-linear tests.
5. **Construction-level consequence.** Exact padding-descriptor recovery and hybrid transfer, carefully separated from IND-CPA.
6. **Experimental validation.** Exhaustive tests, Monte Carlo summary, negative controls, independent implementation.
7. **Higher-order boundary.** Finite affine-linear probe as evidence and an explicit open problem.
8. **Countermeasure discussion.** Odd-modulus restrictions, covariance hiding/randomization, or avoiding exact covariance leakage, clearly labelled as unproven repair directions.
9. **Conclusion.** Precise scope and open questions.

## Strongest additions before submission

1. Prove or refute the general-`n` affine-linear exhaustion conjecture. This is currently finite evidence through `n=32`.
2. Compare in detail with Wang-Lai-Liu and other linear-leakage variants cited by Bkakria.
3. Attempt one serious nonlinear higher-order attack. Even a negative theorem would improve the paper.
4. Formalize the exact distributional hypotheses needed for the public-key hybrid transfer.
5. If feasible, propose one repair and prove what attack it blocks, without claiming full security.

## Venue strategy

### Fastest and safest

- **IACR Cryptology ePrint Archive**: appropriate as a research note. This establishes priority and invites technical scrutiny.

### Realistic peer-reviewed targets

- **ACISP**: plausible if the paper is polished as a focused cryptanalysis note.
- **LatinCrypt**: plausible for a compact algebraic cryptanalysis contribution.
- **CBCrypto / lattice workshops**: good fit for visibility among exactly the right researchers.
- **PKC or CT-RSA**: possible but uncertain. The result may be considered too short or narrow unless strengthened.
- **CRYPTO/EUROCRYPT/ASIACRYPT**: unlikely as a standalone result unless key recovery, a full construction attack or a strong general boundary theorem is added.

## Presentation narrative

The talk should use one simple visual story:

1. Covariance is exact quadratic leakage.
2. Modulo 2, the power-of-two cyclotomic ring becomes a local ring with one maximally ramified point.
3. At that point conjugation disappears.
4. The covariance becomes a linear checksum of hidden parity bits.
5. Ring/Module-LWE samples must satisfy that checksum.
6. Uniform samples satisfy it only half the time when the public parity gate is active.

This narrative is intuitive without minimizing the theorem. The most important slide is the limitation slide: no key recovery, no full IND-CPA attack, no contradiction of BJTW search hardness.

## Recommended title options

1. **Exact Covariance Leakage at Ramified Points: Decision Attacks on Known-Covariance Ring/Module-LWE at Even Moduli**
2. **Parity Attacks on Known-Covariance Ring-LWE at Power-of-Two Moduli**
3. **The Even-Modulus Failure of Known-Covariance Ring and Module-LWE**

Option 1 is most accurate. Option 2 is more memorable. Option 3 is broader but slightly more aggressive.

## Benefit maximization

The best path is not to oversell. The work gains credibility from precision, reproducibility and timing. Release the ePrint note once the affine-linear boundary and literature comparison are tightened, notify the relevant researchers only after the draft is stable, and use feedback to decide whether to expand it into a conference submission. If a stronger nonlinear or key-recovery result emerges before release, hold the submission long enough to evaluate it properly; otherwise do not delay priority for an uncertain extension.
