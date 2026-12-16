# Conservative press kit draft, not for release yet

Status: internal draft. The ePrint revision was submitted on 2026-12-15 and is awaiting public posting. Do not send before it posts and an independent expert checks the work.

## One-sentence pitch

A new exact algebraic analysis maps both the power and the hard limits of covariance leakage in a strengthened lattice-cryptography model, proving precise decision-level leakage rates while also showing why those methods cannot become full key recovery in the uniform-bit setting.

## 100-word nonexpert summary

Lattice-based cryptography protects data against future quantum computers. Researchers often test stronger-than-normal leakage models to understand where future attacks might come from. This work studies Known-Covariance Ring/Module-LWE, a model that reveals exact second-order information about hidden secrets and noise. It derives exact mathematical laws for how much binary information leaks, validates them with reproducible code, and proves a sharp boundary: two hidden degrees of freedom cannot be recovered by the affine methods studied. The work does not break deployed encryption or standardized post-quantum schemes. Its value is scientific: it tells designers and cryptanalysts exactly where this leakage line stops.

## Safe quote

> “The important result is not a claim that deployed encryption is broken. It is a sharp boundary result: exact covariance leakage reveals more decision-level structure than expected, but the same algebra also proves a hard obstruction to turning that leakage into full affine key recovery.”

## Claims that may be used

- Exact fixed-precision relaxation rates are derived by a valuation recurrence, not merely fitted.
- The six previously computed rates match exactly.
- The method predicts the next two rates: `242790283/536870912` and `3875057547/8589934592`.
- Exact artifacts are public and reproducible.
- Tail-translation invariance caps affine extraction at rank `n-2`.
- Narrow nonuniform noise can statistically reweight tail translates in a small exact Bayesian model.
- (Follow-up, post-revision) Exact norm-digit uniformity (Theorem U) is proved and hostile-verified.
- (Follow-up, post-revision) The fixed-sample inverse limit is PROVED with corrected constants: unit `4/7`, nonunit `3923/8680`, total `1269/2480` — hostile-verified, artifact all_pass. The earlier candidates `9/20`/`143/280` are refuted as inverse-limit values (off by `17/8680`); `9/20` remains the relaxation floor. Joint scaling is also proved: acceptance tends to `9/20` along every joint precision/sample path (precision-uniform Fourier mixing). Note the honest history: an intermediate proof attempt was falsified by hostile review and corrected within a day — worth mentioning as methodology, never hide it.
- (Follow-up) Exact norm-digit uniformity proved as a finite algebra theorem.
- (Follow-up) Exact-test distinguishing advantage is capped at `11/20` regardless of precision or sample count, an unconditional structural limitation.

## Red lines

Never say or imply:

- Kyber, ML-KEM, or any standardized deployed scheme is broken;
- key recovery or a complete encryption attack;
- contradiction of BJTW search-hardness evidence;
- real-world systems are affected;
- the affine-hull prototype is a proved general witness-recovery algorithm;
- statistical posterior inference is algebraic key recovery.

## Journalist FAQ

**Does this break post-quantum encryption?**  
No. It analyzes a stronger leakage model. Standardized deployed schemes are not affected.

**What is new?**  
Exact binary consistency rates now have a structural algebraic derivation, and the work separates what exact leakage can prove from what noisy Bayesian inference can only estimate.

**Why does it matter?**  
It sharpens the boundary between decision-level leakage and key recovery. Boundary results prevent both overstatement and underestimation of leakage risk.

**What is the strongest caveat?**  
Known-Covariance LWE is not ordinary deployed LWE. Exact covariance is a strong cryptographic abstraction.

**Can independent researchers check it?**  
Yes. The repository contains exact rational scripts, exhaustive finite censuses, machine-readable outputs, and negative controls.

## Suggested outreach order after revision

1. Technical blog post by the author.
2. Direct circulation to lattice/PQC researchers for comment.
3. Hacker News or cryptography-community discussion, framed as research artifacts.
4. The Quantum Insider or specialist PQC press.
5. Security press only after independent expert validation.

## Evidence links

- ePrint: https://eprint.iacr.org/2026/3290
- Zenodo archive: https://doi.org/10.5281/zenodo.25239563
- GitHub release: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe/releases/tag/kcov-ii-revision-20261215-r1
- Repository: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe
- Audit release: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe/releases/tag/kcov-ii-audit-20261215
