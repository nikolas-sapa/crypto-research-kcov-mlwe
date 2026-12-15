# Boundary, novelty, and publication assessment

Date: 2026-12-15. Branch: `research/kcov-ii-boundary-20261215`.

## 1. Affine hull and witness extraction

### Proved negative boundary

The tail-translation lemma is theorem-grade. Every rank-one mod-2 witness set at power-of-two `n>=4` is invariant under the two-dimensional ideal `t^(n-2)A_n`. Therefore:

1. witness counts are divisible by four;
2. affine extraction recovers at most `n-2` independent linear functionals;
3. concatenating arbitrarily many reused-secret transcripts cannot remove that cap;
4. in the uniform-bit secret/error model the two tail directions are information-theoretically indistinguishable, so affine aggregation can never reach full rank.

This answers the aggregation question negatively. Full-rank affine extraction is impossible in that model.

### Prototype status

The constructive affine-hull algorithm remains `prototype-validated`, not theorem-grade. Zero failures are reported across exhaustive and brute-force-checked artifacts, including targeted constrained-norm cases, exhaustive `n=4,m=1`, brute-force `n=16` transcripts, and 3,060 corrected security-probe transcripts. Measured extracted linear dimension is typically small (about 2-4 through dimension 256), with augmentation fixed in roughly 45-80% of rows depending on branch and distribution.

Missing proof obligations remain:

1. finite-chain Smith/kernel generation exactly matching `_smith_2adic` and `integer_kernel_projection`;
2. exponent-kernel reduction;
3. cyclic-unit coordinate decomposition in the hull-specific mixed-modulus setting;
4. congruence-row correspondence;
5. completion bijection;
6. full bit-complexity bound.

Publication-safe status: a validated hybrid/prototype attack component may be publishable if clearly labeled. It must not be called a theorem-grade all-branch affine-hull algorithm.

### Exact gap to key recovery

The exact algebraic gap is at least the two tail directions. In the uniform-bit model those directions are not merely hard to compute; they are information-theoretically unrecoverable from the consistency transcript distribution. Nonuniform/noise-weighted posteriors can rank them statistically, as shown in `REALISTIC_NOISE_POSTERIOR.md`, but that is Bayesian inference rather than exact algebraic key recovery.

## 2. Module rank and singular Gram

Assessment from the existing exact artifacts and notes:

- The parity theorem extends exactly to HNF module rank `d` with advantage `2^-(d+1)`; validation matches the predicted gaps.
- Rank one is structurally exceptional for nonlinear consistency.
- Rank two retains a small exact uniform-bit nonlinear residue in small dimensions (`0.0234375` at `n=4`, `0.0253887177` at `n=8` in the cited rectangular tests).
- Rank three and above are close to parity-only in tested rectangular one-sample regimes.
- The invertible Hermitian completion stratum is mathematically promising, but the representation theorem is currently an expert proof outline rather than a fully audited paper proof.
- Singular Gram strata are the real obstruction. No efficient general solver or scaling law is established.

Conclusion: no theorem-grade module-rank nonlinear analogue currently exists. The defensible claim is a rank-dependent boundary, not a positive module attack. A follow-up focused on binary Hermitian forms over finite chain rings would need to prove the invertible representation theorem and solve or sharply classify singular strata.

## 3. Adversarial novelty audit update

The previous novelty audit remains substantially correct. New work changes the balance in one important way: the six-rung law now has a structural derivation rather than being only an empirical fit.

### Closest prior art and overlap

1. **Micciancio-Suhl 2023/1728.** Defines general Known-Covariance LWE-style games and exposes covariance in both branches. Does not contain the even-modulus ring rank-one binary augmentation consistency theory or the exact quadratic local-ring solver.
2. **Bkakria 2026/2638.** Closest cryptanalytic framework: Gram/covariance attacks across broad odd-prime CRT families and construction-transfer reasoning. Overlap is conceptual and significant. Non-overlap: pure power-of-two moduli, binary augmentation at the maximally ramified point, exact local quadratic consistency, fixed-precision xor random walks, and partial affine witness structure.
3. **BJTW 2025/1472.** Positive search-hardness evidence for square HNF KCov-M-LWE under different modulus/rank restrictions. No contradiction: current results are decision-level, often rank-one/small-rank, and do not recover secrets in their setting.
4. **Wang-Lai-Liu 2023/826.** Linear leakage/hardness reduction literature; technically distinct from exact quadratic covariance leakage.
5. **Classical ideal/evaluation reduction literature.** Ramified evaluation and ideal reduction are established methods. Novelty cannot be claimed for that mechanism in isolation.
6. **Binary cyclic group-algebra literature.** Involution, augmentation, and autocorrelation expansions are classical. The KCov-specific exact exhaustion corollary and cryptanalytic instantiation may be new, but broad algebraic novelty should not be claimed.
7. **Finite-chain-ring coding theory.** Chain-ring valuations, ideals, and quadratic/linear forms are classical tools. The exact valuation recurrence here may be a new application to KCov random-walk acceptance, but it should be framed as an exact cryptanalytic counting theorem rather than a new theory of chain rings.

### Wording that survives hostile review

Use:

> To our knowledge this is the first exact decisional analysis of pure power-of-two modulus Known-Covariance Ring-LWE through binary augmentation and quadratic consistency. The algebraic tools of ramified reduction and chain-ring arithmetic are classical; the contribution is their exact cryptanalytic instantiation, sharp acceptance counting, and boundary analysis.

Avoid:

- first use of ramification or augmentation in Ring-LWE;
- new general theory of finite chain rings;
- key recovery, IND-CPA break, deployed-system break;
- contradiction of BJTW;
- theorem-grade affine-hull extraction;
- exact full-precision asymptotic rates derived from relaxation rates.

## 4. Publication assessment

Recommended route: **major ePrint revision or short follow-up paper**, not merely a workshop note, provided the six-rung proof is completed to referee standard.

Reasons:

1. The six-rung valuation recurrence is a substantial theorem-grade strengthening: exact structural asymptotic relaxation law, next-rung predictions, and rank explanation.
2. The tail cap is a sharp negative boundary and improves scientific credibility.
3. Exact posterior analysis cleanly separates algebraic leakage from statistical inference.
4. The affine-hull prototype is publishable only as a validated prototype; trying to claim more would weaken the paper.

Minimum revision package:

1. expand Section 10 of `SIX_RUNG_THEOREM.md` into full formal lemmas;
2. add the exact recurrence validator and census artifact;
3. compute at least precision `15/16` if feasible and test prediction `242790283/536870912`; agreement would be strong evidence, but the theorem should not depend on it;
4. separate fixed-precision `m->infinity` relaxation asymptotics from exact precision-`n` fixed-sample acceptance throughout;
5. retain affine hull as prototype-validated or remove it from theorem claims;
6. include the posterior artifact as a clearly labeled toy parity-law analysis, not a realistic deployment evaluation.

If the lifting/intersection lemmas cannot be fully formalized, the correct outcome is still publishable as a sharp conditional derivation plus exact six-rung evidence, but not as a proved theorem. In that degraded outcome, a workshop note or carefully labeled research update is more appropriate than a major revision.

## 5. Non-claims preserved

No key recovery. No complete encryption attack. No attack on standardized deployed schemes. No contradiction of BJTW search-hardness evidence. No theorem-grade all-branch affine-hull algorithm is claimed here.
