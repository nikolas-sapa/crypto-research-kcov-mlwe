# Research dossier: ramified even-modulus attacks on Known-Covariance Ring/Module-LWE

Date: 2026-12-08  
Repository: `crypto-research-kcov-mlwe`  
Research rule followed throughout: established facts, hypotheses, experimental observations and negative results are labelled separately.

## Executive summary

This project began with a broad scan of lattice-based, post-quantum, symmetric, protocol and implementation cryptography. The selected problem concerns **Known-Covariance Ring-LWE and Module-LWE**, leakage-strengthened LWE assumptions introduced for simulation-secure threshold encryption and recently analyzed from both hardness and cryptanalytic directions.

The recent Gram-determinant attack of Bkakria (ePrint 2026/2638) breaks rank-one decisional KCov-RLWE for broad odd-prime modulus families, but explicitly leaves pure power-of-two moduli outside its divisor-reduction method. This project closes that modulus gap by a different and simpler mechanism: the maximally ramified point `X=1` modulo 2.

### Main established result

Consider the HNF-shaped covariance game

```
x small in R^(d+m),  A uniform in R_q^(m×d),
b = [A | I_m] x,     leak E = x^⋆x,
```

and the decisional variant in which `b` is replaced by independent uniform `u` while the same covariance leakage is exposed. Rank-one KCov-RLWE is the case `d=1`; the square HNF form used for Known-Covariance M-LWE by Boudgoust-Jeudy-Tairi-Wen is the case `m=d` and `x∈R^(2d)`.

For **every even modulus `q`**, including every pure power-of-two modulus, reduction modulo 2 followed by augmentation at `X=1` gives an exact polynomial-time distinguisher. The test uses only scalar bits:

```
α_j = XOR_i aug(A_ij)  for each random column j,
β   = XOR_i aug(b_i),
ε   = aug(E).
```

If every `α_j=1`, the real branch satisfies `β=ε` with probability exactly 1. In the uniform branch the same equality holds with probability exactly 1/2. Since the all-ones column-parity gate occurs with probability `2^{-d}`, the distinguisher has acceptance probabilities `2^{-d}` and `2^{-(d+1)}`, hence absolute advantage `2^{-(d+1)}`.

For rank one (`d=1`), this is a constant advantage **1/4 for every sample count `m≥1`**, independent of `n`, `q`, the noise distribution and the size of the secret/error coefficients. For fixed module rank `d`, the advantage remains a nonzero constant; for example it is `1/16` at `d=3` and `1/32` at `d=4`.

The result is assumption-level. It does not recover keys, does not contradict the search-hardness evidence of BJTW, and does not by itself constitute a full IND-CPA attack on the complete Micciancio-Suhl threshold-PKE construction.

### Why this matters

Micciancio and Suhl explicitly state that one-sample KCov-RLWE would suffice for the simplest version of their ring-based public-key skeleton. The original assumption placed no odd-prime restriction on `q`, and power-of-two or mixed-radix even moduli are natural in lattice implementations. The attack is exact, distribution-independent and uses only public data. It also applies directly to the HNF module form whose search version received positive hardness evidence in BJTW, sharpening the difference between search hardness and decisional pseudorandomness under exact covariance leakage.

The mathematical mechanism is not the finite-field CRT splitting used by Bkakria. Modulo 2, `X^n+1=(X+1)^n`; all roots coalesce at `X=1`. That ramified point makes conjugation invisible after augmentation and turns the covariance leak into a public linear consistency condition.

---

# Part I — Frontier assessment

## I.1 Method of the scan

The scan prioritized primary literature from the IACR Cryptology ePrint Archive, recent CRYPTO/EUROCRYPT/ASIACRYPT/PKC/CHES/TCC work, NIST standardization artifacts and implementation-focused security venues. Direct ePrint PDF access was intermittently Cloudflare-blocked, so metadata and PDFs were cross-checked through the public `opencryptology.org` mirror. Bibliographic metadata used in this repository is stored in `bibliography/eprint_metadata.json` and `bibliography/references.bib`.

This was not a keyword-only novelty check. For the selected area, the central algebra, stated scope and limitations of Micciancio-Suhl (2023/1728), Boudgoust-Jeudy-Tairi-Wen (2025/1472) and Bkakria (2026/2638) were read directly. For other areas, papers were used to classify whether an initially attractive problem was already crowded, solved or too close to the excluded previous project.

## I.2 Lattice cryptography

The most important pattern is that several long-standing heuristic independence assumptions are now being replaced by exact or correlation-aware analyses.

1. **ML-KEM decryption failure.** The convolution-induced correlation direction is already active. "Thorns in Polynomial Convolution" (2026/1022) analyzes dependence and tail structure in structured-lattice decryption noise; "Tight Analysis of Decryption Failure Probability of Kyber in Reality" (2022/212) gives tighter Kyber analysis; formally verified correctness bounds appear in 2025/1562; Stehlé's "ML-KEM's Failure Probability is Tiny, Provably" (2026/3104) gives machine-checked bounds close to the heuristic values. A new generic independence/correlation project here would likely be derivative.
2. **Hybrid attacks and dual sieves.** The independence heuristic in dual attacks has been directly examined in 2023/302 and 2023/1238. GPU sparse-LWE hybrid attacks (2025/1990), attack benchmarking (2024/1229) and ring-aware hybrid decoding ("Careful with the Ring", 2026/366) make this a fast-moving area. It is also too close to the excluded previous rotation/independence project.
3. **Leakage-strengthened LWE variants.** This area is less settled. Known-Covariance Ring-LWE was introduced as an explicit open assumption in 2023/1728. Boudgoust-Jeudy-Tairi-Wen (2025/1472) give general module-LWE hardness results and search-hardness evidence for a module version at rank `d>1`, while Bkakria (2026/2638) gives decision attacks at ring rank one for many odd-prime families. The interaction between ramification, even moduli, module rank and decision/search separation remains technically interesting.
4. **Implementation correctness.** Public-key linting (2025/1241), incomplete ciphertext comparison attacks (2026/1682) and hybrid-combiner implementation work (2026/3182) show that implementation-level PQ security is active and increasingly crowded.

## I.3 Other post-quantum cryptography

- **HQC and quasi-cyclic codes.** Independence and covariance issues in decoding-failure analysis have already been revisited in 2025/018, 2026/795, 2025/2259 and 2025/2218. The obvious DFR-independence opening is largely closed.
- **Classic McEliece.** Concrete ISD estimates already incorporate memory, time-memory tradeoffs and optimized implementations (2023/428, 2024/393). Incremental cost corrections remain useful but are difficult to make both novel and significant.
- **Hash-based signatures.** Winternitz reuse has been reanalyzed (2023/1905); SPHINCS+/SLH-DSA tight proofs and multi-target security have strong recent treatments (2024/910, 2026/632). Generic reuse or multi-target questions are no longer untouched.
- **Isogeny cryptography.** Post-SIDH work is heavily focused on endomorphism-ring computation, claw/search complexity and new assumptions. Important, but high-entry-cost and competitive.

## I.4 Symmetric cryptography

- **Poseidon/Poseidon2.** Algebraic cryptanalysis is very active, including Gröbner-basis/subspace methods (2025/954) and weak-matrix/operation-skip attacks (2026/306). There are real openings in compression-mode instantiations and parameter-margin reconciliation, but the area is specialized and crowded.
- **ARADI/LLAMA.** The margin has already been heavily reduced by differential, impossible-boomerang, related-key and algebraic attacks. Further small round improvements are unlikely to be conceptually important unless they expose a new structure.
- **AI-assisted cryptanalysis.** Automated invariant/counterexample discovery is promising as a method, but weak as a standalone research question. It is most credible when paired with a human-verifiable algebraic theorem, as in the small negative invariant search performed here.

## I.5 Protocols, zero knowledge and composition

- **Fiat-Shamir.** Implementation mistakes are catalogued in "Fiat-Shamir in the Wild" (2024/1565), practical false-statement attacks against a GKR-based protocol appear in 2025/118, and the provable-versus-conjectured security gap for non-interactive FRI is documented in 2024/1161. This is important but already visible.
- **Hybrid KEMs and binding.** ML-KEM binding limitations under malicious keys are known (2024/523), real-world combiners are systematically mapped in 2025/1416, X-Wing is analyzed in 2024/039, and implementation-level combination risks are now treated in 2026/3182. The broad question is well covered.
- **PQ secure messaging.** PQXDH, Signal-like handshakes, MLS operations and group-messaging signcryption have active formal and attack literature. Remaining openings are mostly system-specific.
- **Threshold cryptography.** The simulation-security/noise-flooding interface remains important. Known-covariance assumptions are a particularly sharp example of a plausible leakage assumption introduced to solve a protocol problem before its cryptanalysis was understood.

## I.6 Overall assessment

The best research opportunity was not a broad standardized-primitive break. It was a **precise mismatch between a leakage assumption and the algebraic modulus regimes in which it had not yet been analyzed**. Such a result can directly change parameter guidance and proof strategies even without recovering keys.

---

# Part II — Opportunity map

Scores use the requested weights: scientific significance 25%, novelty 20%, mathematical depth 15%, feasibility of evidence 15%, publishability 15%, tools/reproducibility 10%. Component scores are `S/N/D/F/P/T` out of 10. Weighted totals are out of 10.

## II.1 Ranked table

Scores below are pre-selection prior estimates. The successful direct consistency attack was not known when the weights were assigned; posterior knowledge would lower the novelty of some follow-up module-rank questions but does not change the documented selection process.

| Rank | Opportunity | S | N | D | F | P | T | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Ramified/even-modulus decision attacks on KCov-RLWE | 8.5 | 8.0 | 6.5 | 9.5 | 7.5 | 10.0 | **8.25** |
| 2 | Module-rank Cauchy-Binet residual analysis for KCov-M-LWE | 8.0 | 8.0 | 8.5 | 5.0 | 8.0 | 8.0 | **7.62** |
| 3 | Generic odd-modulus one-sample KCov decision boundary | 8.0 | 7.0 | 8.5 | 4.0 | 8.0 | 8.0 | **7.28** |
| 4 | Countermeasures and parameter restrictions for covariance-leaking threshold PKE | 7.0 | 7.0 | 6.0 | 7.0 | 6.5 | 9.0 | **6.98** |
| 5 | Provable-versus-conjectured non-interactive FRI parameter gap | 8.5 | 6.0 | 8.0 | 4.0 | 8.0 | 6.0 | **6.93** |
| 6 | Direct encryption/simulation consequences of KCov distinguishers | 7.5 | 7.0 | 7.0 | 5.0 | 7.0 | 8.0 | **6.92** |
| 7 | BKZ simulator validation for module lattices in attack-critical regimes | 8.0 | 6.0 | 8.0 | 4.0 | 7.0 | 8.0 | **6.85** |
| 8 | Automated discovery of Fiat-Shamir transcript-validation flaws | 7.0 | 5.0 | 6.0 | 8.0 | 6.5 | 9.0 | **6.72** |
| 9 | AI-assisted invariant discovery for algebraic leakage assumptions | 6.5 | 6.0 | 6.0 | 7.0 | 6.0 | 10.0 | **6.68** |
| 10 | Poseidon2 compression-mode algebraic security reconciliation | 7.5 | 5.0 | 8.0 | 5.0 | 7.0 | 8.0 | **6.67** |
| 11 | Joint algebraic/protocol analysis of Poseidon-based Fiat-Shamir | 7.0 | 6.0 | 8.0 | 4.5 | 7.0 | 7.0 | **6.58** |
| 12 | Ring-aware sparse-secret hybrid attack cost reconciliation | 7.0 | 5.0 | 7.0 | 6.0 | 6.0 | 9.0 | **6.50** |
| 13 | Malformed/noncanonical ML-KEM implementation behavior | 7.0 | 5.0 | 6.0 | 7.0 | 6.0 | 9.0 | **6.50** |
| 14 | Classic McEliece memory-aware concrete ISD cost corrections | 7.0 | 5.0 | 7.0 | 5.0 | 6.0 | 8.0 | **6.25** |
| 15 | Threshold lattice signatures under nonce/fault composition | 7.0 | 5.0 | 7.0 | 5.0 | 6.0 | 8.0 | **6.25** |
| 16 | Concrete isogeny endomorphism/claw cost validation | 7.0 | 5.0 | 8.0 | 4.0 | 6.5 | 7.0 | **6.22** |
| 17 | Hybrid KEM implementation binding and misuse resistance | 7.0 | 4.0 | 6.0 | 7.0 | 5.0 | 9.0 | **6.15** |
| 18 | PQ secure-messaging binding/domain-separation composition | 7.0 | 4.0 | 6.0 | 6.0 | 5.5 | 8.0 | **5.97** |
| 19 | ML-KEM convolution-correlation exploitation beyond DFR estimates | 7.0 | 4.0 | 7.0 | 5.0 | 5.5 | 8.0 | **5.97** |
| 20 | HQC residual covariance tails after recent DFR analyses | 6.5 | 4.0 | 7.0 | 6.0 | 5.0 | 8.0 | **5.92** |
| 21 | ML-DSA leakage under dependent randomness and imperfect rejection | 7.0 | 4.0 | 7.0 | 5.0 | 5.0 | 8.0 | **5.90** |
| 22 | Stateful hash-signature reuse exact forgery cost | 6.0 | 3.5 | 5.5 | 7.0 | 4.0 | 9.0 | **5.58** |
| 23 | SLH-DSA multi-target concrete bit-security corrections | 6.5 | 3.5 | 6.0 | 5.0 | 4.5 | 8.0 | **5.45** |
| 24 | Incremental ARADI round-margin improvements | 5.5 | 3.0 | 6.5 | 5.0 | 4.0 | 8.0 | **5.10** |

## II.2 Opportunity details

### 1. Ramified/even-modulus decision attacks on KCov-RLWE, selected

- **Question:** Does exact covariance leakage create a polynomial-time decision distinguisher in the pure power-of-two and even composite modulus regimes outside Bkakria's odd-prime CRT attack?
- **Primitive:** rank-one KCov-RLWE over `Z[X]/(X^n+1)`.
- **Current understanding:** Micciancio-Suhl leave the ring assumption open; Bkakria solves broad odd-prime cases but not pure powers of two; BJTW gives positive search evidence only in module rank `d>1`.
- **Unresolved issue:** the maximally ramified modulus-2 root at `X=1` does not fit the square-free finite-field factorization framework.
- **Closest work:** Bkakria 2026/2638.
- **Meaningful contribution:** an exact theorem with quantified advantage, explicit scope and experimental validation.
- **Difficulty:** moderate algebraically, high in novelty judgment.
- **Computation:** small exact finite enumerations and Monte Carlo ring arithmetic.
- **Failure mode:** the real/random identity might collapse in both branches or reduction modulo 2 might not preserve uniformity. Both possibilities were tested and rejected.

### 2. Module-rank Cauchy-Binet residual analysis for KCov-M-LWE

- **Question:** At module rank `d>1`, does the covariance-completed Gram determinant still have a nonuniform sum-of-minors law?
- **Primitive:** Known-Covariance Module-LWE.
- **Current understanding:** BJTW give positive search evidence in this regime; Bkakria notes that the rank-one determinant collapse becomes a rectangular Cauchy-Binet sum.
- **Closest work:** BJTW 2025/1472 and Bkakria 2026/2638.
- **Contribution:** either a module-rank distinguisher or a rigorous explanation of why the sum of minors erases the signal.
- **Difficulty:** high: dependent minors, non-field CRT components and random-branch quadratic laws.
- **Computation:** moderate for small module ranks, hard for proof.
- **Preliminary observation:** small-scale zero-frequency experiments suggested rapid signal decay as the number of minors grew. This was not enough to select the direction.
- **Failure mode:** statistical closeness improves exponentially with rank, leaving no detectable decisional gap.

### 3. Generic odd-modulus one-sample KCov decision boundary

- **Question:** Can one-sample KCov-RLWE be attacked for odd moduli outside the self-reciprocal and completely split families already treated?
- **Primitive:** KCov-RLWE.
- **Current understanding:** Bkakria has global one-sample coverage in the self-reciprocal regime and local coverage in the split Gaussian case; generic nonsplit residue degrees are less clear.
- **Contribution:** a complete decisional phase diagram for prime moduli.
- **Difficulty:** high finite-field/distribution analysis.
- **Computation:** moderate, but proof-centered.
- **Failure mode:** large residue fields may make the covariance residual statistically close to uniform.

### 4. Countermeasures and parameter restrictions for covariance-leaking threshold PKE

- **Question:** Which modulus, sample-count or covariance-obfuscation restrictions restore a defensible assumption?
- **Primitive:** simulation-secure threshold PKE.
- **Current understanding:** known attacks invalidate only quantified families and do not give a full encryption break.
- **Contribution:** precise safe/unsafe parameter taxonomy, possibly with a modified leakage structure and proof.
- **Difficulty:** moderate to high. **Computation:** low.
- **Failure mode:** restrictions may be too severe to be useful, or a standard-assumption construction may already dominate.

### 5. Provable-versus-conjectured non-interactive FRI parameter gap

- **Question:** Can the 21-63 bit gap between deployed/conjectured and provable FRI security be narrowed by a new proof technique or attacked concretely?
- **Primitive:** FRI-based SNARKs. **Current understanding:** 2024/1161 documents the gap.
- **Contribution:** improved theorem or a reproducible attack lower bound.
- **Difficulty:** very high proof complexity. **Computation:** moderate benchmarking, but mathematical proof dominates.
- **Failure mode:** gap may be inherent to current proof techniques without yielding an attack.

### 6. Direct encryption/simulation consequences of KCov distinguishers

- **Question:** Can a real-versus-uniform public-key hybrid distinguisher be lifted to an IND-CPA or simulation-security attack?
- **Primitive:** Micciancio-Suhl ring-PKE skeleton.
- **Current understanding:** Bkakria explicitly stops at the hybrid/proof-step level.
- **Contribution:** either a full attack chain or proof that the remaining randomization prevents one.
- **Difficulty:** high protocol reasoning. **Computation:** low.
- **Failure mode:** encryption-time randomization may erase the public-key covariance correlation.

### 7. BKZ simulator validation for module lattices

- **Question:** Do commonly used BKZ simulators mispredict qary/module lattice reduction in attack-critical shapes?
- **Primitive:** lattice reduction. **Current understanding:** simulators are calibrated mostly on random lattice distributions and heuristics.
- **Contribution:** exact small-block validation plus correction model.
- **Difficulty:** high and experimentally expensive. **Computation:** very high.
- **Failure mode:** random-instance agreement may already be within noise, making the result incremental.

### 8. Automated discovery of Fiat-Shamir transcript-validation flaws

- **Question:** Can implementation diffing/model checking systematically find missing transcript inputs and weak domain separation?
- **Primitive:** deployed zero-knowledge systems. **Current understanding:** 2024/1565 already catalogs many flaws.
- **Contribution:** reusable checker with real false-positive/false-negative evaluation.
- **Difficulty:** moderate systems security. **Computation:** moderate.
- **Failure mode:** semantic diversity makes automation shallow or reproduce known bugs only.

### 9. AI-assisted invariant discovery for algebraic leakage assumptions

- **Question:** Can constrained search over small finite rings suggest human-provable attack invariants?
- **Primitive:** algebraic security assumptions. **Current understanding:** AI/ML cryptanalysis often lacks rigorous validation.
- **Contribution:** a verified discovery pipeline with negative controls.
- **Difficulty:** moderate. **Computation:** low.
- **Failure mode:** overfitting small-parameter artifacts. In this project, brute-force linear invariant search found only self-conjugacy constraints already present in both branches, illustrating the risk.

### 10. Poseidon2 compression-mode algebraic security reconciliation

- **Question:** Do compression-mode uses of Poseidon2 preserve the permutation's claimed margin against Gröbner-basis/subspace attacks?
- **Primitive:** Poseidon2-based hashing. **Current understanding:** permutation cryptanalysis is active (2025/954, 2026/306), but mode interaction is less clean.
- **Contribution:** exact degree/constraint model and attack cost validation.
- **Difficulty:** high algebra. **Computation:** moderate to high.
- **Failure mode:** attacks may not extend through the compression mode.

### 11. Joint algebraic/protocol analysis of Poseidon-based Fiat-Shamir

- **Question:** Can weak-round algebraic structure interact with transcript programming to lower practical attack cost?
- **Primitive:** proof systems using Poseidon. **Current understanding:** Fiat-Shamir implementation flaws and Poseidon cryptanalysis are usually separate.
- **Contribution:** cross-layer attack or formal separation.
- **Difficulty:** high. **Computation:** moderate.
- **Failure mode:** random-oracle abstraction may erase exploitable algebraic structure.

### 12. Ring-aware sparse-secret hybrid attack cost reconciliation

- **Question:** How much of the recently claimed bit-security loss survives memory-aware and implementation-aware cost models?
- **Primitive:** sparse-secret Ring/Module-LWE in FHE. **Current understanding:** 2026/366, 2025/1990 and 2024/1229 are already strong.
- **Contribution:** reconciled cost model with reproducible implementation.
- **Difficulty:** high. **Computation:** high.
- **Failure mode:** too close to existing benchmarking and the excluded previous research direction.

### 13. Malformed/noncanonical ML-KEM implementation behavior

- **Question:** Do noncanonical encodings or incomplete equality checks create practical key-reconstruction paths across implementations?
- **Primitive:** ML-KEM implementations. **Current understanding:** linting (2025/1241) and incomplete comparison attacks (2026/1682) are already strong.
- **Contribution:** cross-library systematic differential testing.
- **Difficulty:** moderate. **Computation:** moderate.
- **Failure mode:** most important cases may already be patched or documented.

### 14. Classic McEliece memory-aware concrete ISD cost corrections

- **Question:** Are optimized ISD bit-security estimates robust under realistic memory-bandwidth and parallelization constraints?
- **Primitive:** Classic McEliece. **Current understanding:** memory-aware analyses and fast implementations already exist (2023/428, 2024/393).
- **Contribution:** unified cost evaluator and validated corrections.
- **Difficulty:** high algorithmic detail. **Computation:** high.
- **Failure mode:** correction may be too small to matter.

### 15. Threshold lattice signatures under nonce/fault composition

- **Question:** Do partial nonce leakage and faulted threshold interactions compose worse than single-signer analyses predict?
- **Primitive:** threshold ML-DSA-like signatures. **Current understanding:** ML-DSA leakage/fault literature is very active.
- **Contribution:** formal composition bound or attack.
- **Difficulty:** high. **Computation:** moderate.
- **Failure mode:** existing protocols may already exclude the relevant reuse.

### 16. Concrete isogeny endomorphism/claw cost validation

- **Question:** Are asymptotic endomorphism-ring and claw-search costs accurate at cryptographically relevant sizes?
- **Primitive:** isogeny-based cryptography. **Current understanding:** active post-SIDH literature.
- **Contribution:** reproducible cost model with implementation evidence.
- **Difficulty:** very high mathematical and implementation burden. **Computation:** very high.
- **Failure mode:** independent researcher cannot reach meaningful parameter sizes.

### 17. Hybrid KEM implementation binding and misuse resistance

- **Question:** Do real combiners preserve binding and ciphertext consistency when one input KEM is malicious or malformed?
- **Primitive:** hybrid KEMs. **Current understanding:** systematic theory exists (2025/1416), and implementation risks are now treated in 2026/3182.
- **Contribution:** implementation-specific vulnerability catalog.
- **Difficulty:** moderate. **Computation:** moderate.
- **Failure mode:** too close to 2026/3182.

### 18. PQ secure-messaging binding/domain-separation composition

- **Question:** Can weak binding in one PQ component cascade into session confusion or key-compromise impersonation?
- **Primitive:** PQXDH/MLS-like messaging. **Current understanding:** several recent formal analyses and attacks.
- **Contribution:** precise composable counterexample.
- **Difficulty:** high protocol modeling. **Computation:** low.
- **Failure mode:** deployed domain separation may already prevent chaining.

### 19. ML-KEM convolution-correlation exploitation beyond DFR estimates

- **Question:** Can convolution-induced noise correlations improve key-recovery or ciphertext-validation attacks, not just DFR numerics?
- **Primitive:** ML-KEM. **Current understanding:** correlation structure is now systematically analyzed in 2026/1022.
- **Contribution:** attack using directional noise statistics.
- **Difficulty:** high. **Computation:** moderate.
- **Failure mode:** correlation may average out at attack-relevant dimensions.

### 20. HQC residual covariance tails after recent DFR analyses

- **Question:** Are any residual tail dependencies exploitable after covariance-aware HQC DFR models?
- **Primitive:** HQC. **Current understanding:** 2025/018, 2026/795, 2025/2259 and 2025/2218 already address much of this.
- **Contribution:** correction or side-channel use of remaining tails.
- **Difficulty:** high. **Computation:** moderate.
- **Failure mode:** problem already solved.

### 21. ML-DSA leakage under dependent randomness and imperfect rejection

- **Question:** Do small dependencies across signing randomness reduce the number of required leakage traces below current bounds?
- **Primitive:** ML-DSA. **Current understanding:** very low-leakage attacks and fault analyses are already published.
- **Contribution:** new dependence model and exact information-theoretic comparison.
- **Difficulty:** high. **Computation:** moderate.
- **Failure mode:** randomness generation in real implementations may make the model unrealistic.

### 22. Stateful hash-signature reuse exact forgery cost

- **Question:** What is the exact cost of exploiting limited state reuse in realistic parameter sets?
- **Primitive:** XMSS/LMS/Winternitz signatures. **Current understanding:** reuse has already been revisited in 2023/1905.
- **Contribution:** exact bit-level forgery complexity.
- **Difficulty:** moderate. **Computation:** low to moderate.
- **Failure mode:** mostly incremental.

### 23. SLH-DSA multi-target concrete bit-security corrections

- **Question:** Are multi-target losses correctly reflected in parameter labels and implementations?
- **Primitive:** SLH-DSA/SPHINCS+. **Current understanding:** tight analyses are recent and strong (2024/910, 2026/632).
- **Contribution:** correction only if a missed deployment model exists.
- **Difficulty:** moderate. **Computation:** low.
- **Failure mode:** problem already solved.

### 24. Incremental ARADI round-margin improvements

- **Question:** Can one more round be attacked by combining differential and algebraic techniques?
- **Primitive:** ARADI. **Current understanding:** full-round/near-full-round attacks already exist in several models.
- **Contribution:** incremental margin refinement.
- **Difficulty:** high. **Computation:** high.
- **Failure mode:** low significance even if technically successful.

---

# Part III — Selected research problem

## III.1 Precise research question

> Does exact covariance leakage in HNF-shaped Known-Covariance Ring/Module-LWE yield a polynomial-time decision distinguisher for even moduli, particularly the pure power-of-two moduli outside Bkakria's odd-prime CRT attack, and does the same mechanism extend beyond ring rank one?

## III.2 Motivation

Micciancio and Suhl introduced KCov-RLWE as a plausible but unproven assumption supporting their ring-based simulation-secure threshold-PKE skeleton. They explicitly left its hardness open and noted that one sample would suffice if the one-sample assumption were hard. BJTW later gave search-hardness evidence for a square HNF module version. Because the assumption deliberately leaks exact quadratic information, ordinary LWE intuition is insufficient. Understanding where the leakage is fatal is necessary before the construction or related module variants can be trusted.

## III.3 State of the art

1. **Micciancio-Suhl (2023/1728), IACR Communications in Cryptology 1(4), 2025:** introduces Known-Covariance RLWE and uses it in a ring-PKE sketch; leaves proof or disproof open.
2. **Boudgoust-Jeudy-Tairi-Wen (2025/1472), PKC 2026:** develops a general framework for M-LWE with high-entropy distributions and gives theoretical search-hardness evidence for the exact-covariance module variant in HNF form. The main reduction requires module rank `d>1`, does not cover ring rank one and uses parameter restrictions including suitable odd splitting primes.

A secondary Lattice Assumption Zoo summary compresses this to a statement that the general result can account for Known-Covariance RLWE leakage. The primary BJTW text is more limited: it explicitly states that the main theorem gives search hardness, requires `d>1`, and leaves the decision extension open. This dossier follows the primary source.

3. **Bkakria (2026/2638), ePrint first indexed 2026-10-26:** gives explicit polynomial-time decision attacks at ring rank one for broad odd-prime families through a public bordered Gram determinant and finite-field CRT factors. Pure power-of-two moduli remain outside the divisor extension. The paper does not claim a full attack on the complete threshold-PKE construction.

## III.4 Novelty audit

1. **What exactly is already known?** Odd-prime CRT families of rank-one KCov-RLWE are attacked by Bkakria. Search evidence exists for module rank `d>1`. Pure power-of-two moduli are explicitly outside Bkakria's prime-divisor framework.
2. **Closest paper:** Bkakria 2026/2638.
3. **Precise difference:** Bkakria uses square-free finite-field factors of `X^n+1` modulo odd primes and a quadratic Gram residual. This project uses linear consistency at the ramified augmentation point modulo 2. No Gram determinant, field splitting or finite-field CRT decomposition is needed.
4. **Is the difference mathematically meaningful?** Yes. The modulus-2 ring is local and maximally ramified. The proof technique and covered modulus families are disjoint from the odd-prime CRT method. Moreover, the same linear consistency argument covers the HNF module form for arbitrary fixed `d`, not only ring rank one.
5. **Would researchers care?** Yes. It closes a named open modulus family, applies to the one-sample case explicitly relevant to the motivating construction, and clarifies the decision/search boundary for KCov-M-LWE.
6. **Genuine contribution:** an exact distribution-independent theorem, quantified advantage for every fixed module rank, implementation validation and precise construction-level limitations.
7. **Evidence that the idea is not worth pursuing:** if the real consistency equation also held with probability one in the random branch, or if reduction modulo 2 failed to preserve the game. Both possibilities were checked; neither occurs.

## III.5 Hypotheses

- **H1:** modulo-2 augmentation turns the exact covariance leak into a public linear consistency condition.
- **H2:** on the all-ones column-parity event, the condition holds deterministically in the real branch but only with probability 1/2 in the uniform branch.
- **H3:** the advantage is `2^{-(d+1)}` for rank `d`, independent of the noise distribution.
- **H4:** compressing the transcript to the scalar Gram residual can lose information and create misleading sample-count degeneracies. This was tested as an auxiliary hypothesis.

H1-H3 are proved algebraically and validated experimentally. H4 is supported by the scalar-residual experiments: for even `m`, the all-ones Gram-residual gate degenerates even though the direct vector-bit attack still works.

---

# Part IV — Mathematical and technical investigation

## IV.1 Unified HNF covariance game

Let `n` be a power of two and `R_q=(Z/qZ)[X]/(X^n+1)`. Consider

```
x ∈ R^(d+m),   A uniform in R_q^(m×d),   b = [A | I_m]x,
E = x⋆x = Σ_{j=1}^{d+m} x_j bar(x_j).
```

This formulation covers two important cases.

- **Rank-one KCov-RLWE:** `d=1`. Write `x=(s,e_1,...,e_m)`. Then `b_i=a_i s+e_i` and `E=s bar(s)+Σ_i e_i bar(e_i)`, exactly the Micciancio-Suhl form.
- **Square HNF KCov-M-LWE:** `m=d` and `x∈R^(2d)`. Then `b=[A|I_d]x` with leak `x⋆x`, the form described by BJTW.

The decisional random branch replaces `b` by independent uniform `u` while generating the covariance in the same way. This is the natural decision analogue; BJTW's positive evidence is for search, so the decision result below does not contradict it.

## IV.2 Reduction and augmentation

Assume `q` is even. The canonical quotient `Z/qZ→Z/2Z` induces `ρ_2:R_q→R_2`. Reduction preserves uniformity of `A` and `u`, so the real and random experiments reduce exactly.

Over `F_2`, evaluation at `X=1` is a ring homomorphism `aug:R_2→F_2` because `1^n+1=0`. It satisfies `aug(bar(z))=aug(z)`. Since bits are idempotent,

```
aug(z bar(z)) = aug(z)aug(bar(z)) = aug(z)^2 = aug(z).       (1)
```

Consequently, if `X_j=aug(x_j)` and `ε=aug(E)`, then

```
ε = Σ_{j=1}^{d+m} X_j.                                      (2)
```

No noise-width, Gaussianity or independence assumption on the coordinates of `x` is needed for this identity.

## IV.3 Exact linear consistency theorem

Write

```
α_ij = aug(A_ij),   β_i = aug(b_i),
c_j = Σ_{i=1}^m α_ij  in F2,   β = Σ_{i=1}^m β_i  in F2.
```

In the real branch,

```
β_i = Σ_{j=1}^d α_ij X_j + X_{d+i},
```

because augmentation is a ring homomorphism and the identity block contributes `x_{d+i}`. Summing over rows gives

```
β = Σ_{j=1}^d c_j X_j + Σ_{i=1}^m X_{d+i}.                  (3)
```

If `c_j=1` for every random column `j=1,...,d`, comparison with equation (2) gives

```
β = Σ_{j=1}^d X_j + Σ_{i=1}^m X_{d+i} = ε.
```

Thus the real branch satisfies the public equality deterministically on the all-ones column-parity event.

In the random branch, each `b_i` is independent uniform, so each `β_i` and hence `β` is an independent uniform bit, even conditional on `A` and `E`. Therefore

```
Pr[β=ε | c_1=...=c_d=1] = 1/2.
```

The entries of `A` reduce to independent uniform bits modulo 2. Each column parity `c_j` is uniform, and the column parities are independent, so the gate has probability `2^{-d}`.

**Theorem 1 (even-modulus covariance consistency attack).** For every even `q`, arbitrary small-secret/error distribution, `m,d≥1`, and power-of-two `n`, the distinguisher accepting exactly when

```
c_1=...=c_d=1   and   β=ε
```

has acceptance probabilities

```
Pr[D(Real)=1] = 2^{-d},     Pr[D(Rand)=1] = 2^{-(d+1)},
```

hence absolute advantage exactly `2^{-(d+1)}`. It runs in polynomial time, using only reductions, augmentations and XORs.

**Corollary 1.** At ring rank one (`d=1`), decisional KCov-RLWE is insecure for every even modulus and every `m≥1` with constant advantage 1/4.

**Corollary 2.** At square HNF module rank `d`, the natural decisional KCov-M-LWE experiment is insecure for every even modulus with advantage `2^{-(d+1)}`. For fixed `d` this is non-negligible.

**Corollary 3.** No factorization of `q` is needed. The result covers pure powers of two and even composite moduli alike.

**Remark on the degree restriction.** Algebraically, Theorem 1 does not require `n` to be a power of two: evaluation at `X=1` modulo 2 exists for every positive `n` because `1^n+1=0` in `F2`, and `X` remains a unit modulo `X^n+1`. The power-of-two restriction is the motivating cyclotomic setting and is essential for the nilpotent local-ring coordinate used in Theorems 2 and 3.

**Theorem 2 (affine-linear exhaustion).** In the local coordinate `t=X+1` on `R_2`, augmentation is the only nonzero affine-linear secret-coordinate leakage obtainable by a linear functional of the coefficients of the norm `x sigma(x)`. Formally, for every `F2`-linear functional `L`, if `L(x sigma(x))` is affine-linear in the coefficients of `x`, then it is a scalar multiple of the constant coefficient in the `t`-basis. The full proof is recorded in `notes/AFFINE_LINEAR_EXHAUSTION_PROOF.md`; it uses the identity `t+sigma(t)=t sigma(t)` and a nilpotency-safe triangular power-sum argument. For a sum of covariance norms, the only exact affine-linear leakage of this linear-readout form is therefore the sum of the coordinate augmentations already used by Theorem 1.

Theorem 2 does not rule out nonlinear leakage. The next theorem shows that the additional nonlinear leakage is not merely information-theoretic.

## IV.4 Nonlinear order-three refinement

At rank one and `m=1`, work modulo 2 in the local coordinate `t=X+1`. Define the public Gram residual

```
W = (1+N(a))E + N(b),
```

where `N(x)=x sigma(x)`. In the real branch, direct expansion gives the exact completion

```
W = N(z),    z = s + sigma(a)e.                             (4)
```

To third local order,

```
N(z) = z0 + (1+z0)z1 t^2 + O(t^3).
```

Let `a0,a1,b0,b1,E0,E2,W2` denote the corresponding public local coefficients, and define the distinguisher

```
if a0=1:
    accept iff b0 = E0
if a0=0:
    r = b0+E0
    if r=1: accept iff W2 = 0
    if r=0: accept iff W2 = E2 + b1(1+b0) + a1 b0.
```

The `a0=1` branch is the augmentation test. On `a0=0`, elimination of the first-order error bits makes the displayed condition exact in the real branch for **every** secret/error distribution.

Let

```
p1  = Pr[E0=1],
p00 = Pr[E0=0,E2=0],
p01 = Pr[E0=0,E2=1]
```

under the induced distribution of the mod-2 reduction of the leaked covariance. In the random branch, independence of `b` gives

```
Pr_rand[accept] = 1/4 + (1/2)((3/4)p1 + p00 + (1/2)p01)
           = 1/2 + (1/8)p1 + (1/4)p00.
```

**Theorem 3 (order-three distribution-dependent refinement).** For every even `q`, power-of-two `n>=4`, and rank-one one-sample covariance game, the distinguisher above has real acceptance exactly 1 and advantage

```
Adv = 1/2 - (1/8)p1 - (1/4)p00.                           (5)
```

Write `x` and `y` for the `t`-basis coefficient vectors of the secret and error. In the uniform-bit mod-2 model, `x0,x1,y0,y1` are independent uniform bits, `E0=x0+y0` and `E2=(1+x0)x1+(1+y0)y1`, so `(p1,p00,p01)=(1/2,3/8,1/8)` exactly. Hence

```
Pr_real[accept]=1,   Pr_rand[accept]=21/32,   Adv=11/32=0.34375.
```

This strictly exceeds the augmentation advantage `1/4` and is polynomial-time. However, the advantage is not distribution-independent: covariance distributions concentrated on `E0=0,E2=0` reduce it to the baseline. Thus Theorem 3 refines, but does not replace, Theorem 1.

## IV.5 Linear-system interpretation

The attack can be viewed as consistency testing for the augmented linear system

```
β_i = Σ_j α_ij X_j + X_{d+i},
ε   = Σ_j X_j + Σ_i X_{d+i}.
```

Because the error block is an identity matrix, the first `m` equations can always be solved by choosing the error bits. Eliminating them leaves one potential constraint. That constraint exists exactly when the secret-column parity vector is all ones. This explains why a single bit of covariance leakage already gives a constant-gap test at rank one and why the gate cost depends only on `d`, not on `m`.

The gate is intrinsic to parity-linear consistency, not an artifact of summing rows. Let `P=[C|I_m]` be the scalar parity matrix of `[A|I_m]`, where `C` has column sums `c_1,...,c_d`. The covariance row is the all-ones vector. A linear relation between the sample equations and covariance exists exactly when the all-ones vector lies in the row space of `P`. Because the identity block forces the row-combination coefficients to be all ones, this condition is exactly `c_1=...=c_d=1`. Invertible changes of hidden coordinates cannot remove the obstruction: when the linear system and covariance functional are transformed consistently, membership of the covariance functional in the row space is invariant. Nonlinear higher-order information could in principle do more, but no linear parity manipulation can remove this gate.

## IV.6 Why this does not contradict plain Known-Norm LWE

The same parity algebra can be written down for unstructured Known-Norm LWE, but there the number of independent secret columns is the full secret dimension. The analogous all-ones gate has probability about `2^{-dim(s)}`, so the advantage is negligible in the usual high-dimensional parameterization. Ring/Module-LWE compresses many coefficient operations into multiplication by a small number of ring elements. At augmentation, each secret ring element contributes only one scalar column parity, so the gate probability is `2^{-d}` rather than exponentially small in the coefficient dimension `n`. This is precisely a structured-lattice leakage phenomenon.

This comparison also explains why the result does not contradict the polynomial equivalence of plain LWE and plain Known-Norm LWE proved by Micciancio-Suhl: their proof does not carry over to the ring covariance setting, which is exactly the open problem they stated.

## IV.7 Relation to the Gram-determinant attack

Bkakria's attack computes a scalar public residual `W=det Γ`. That object is central modulo odd primes but unnecessary for the even-modulus augmentation attack. Indeed, direct vector bits `aug(b_i)` contain more information than the scalar compressed residual.

The distinction was tested experimentally. For the Gram-residual augmentation and the all-ones event in the sample multipliers, odd `m` shows the expected separation, but even `m` algebraically degenerates in both branches. This is a compression artifact, not a security feature: the direct consistency test of Theorem 1 still has constant advantage for every `m` at `d=1`. This is a useful negative result against overinterpreting the scalar Gram statistic.

## IV.8 Relation to the threshold-PKE construction

Micciancio-Suhl's ring-PKE sketch exposes a padding descriptor `(F,λ)` derived from the covariance. Bkakria's Propositions 2-3 analyze when the covariance residue can be recovered from that descriptor and how a KCov distinguisher transfers to the real-versus-uniform public-key hybrid. The same transfer logic applies to Theorem 1 whenever exact recovery of `E mod q` is available. In particular, for an exactly represented descriptor `F=λI_n-σ_r^2 M_E` with public nonzero scale `σ_r^2`, the first column of `λI_n-F` is the scaled coefficient vector of the covariance. Exact division recovers the covariance, and the even-modulus distinguisher then applies with unchanged advantage to the covariance-coupled public-key hybrid.

The consequence is precise:

```
even-modulus decisional KCov assumption invalid
    -> corresponding covariance-coupled public-key hybrid distinguishable
    -> intended KCov replacement step unavailable
    x not automatically a full encryption attack.
```

## IV.9 What is not established

- No secret-key or error recovery is claimed.
- No statement is made about odd moduli outside Bkakria's attacked families.
- No full IND-CPA or simulation-security attack on the complete encryption construction is claimed.
- No contradiction with BJTW search hardness is claimed; their reduction uses different parameter restrictions and addresses search rather than decision.
- No claim is made that the advantage is optimal. Higher-order ramification data may yield stronger tests.

## IV.10 Failed/negative mathematical exploration

Before the direct consistency proof was isolated, the project investigated Gram-determinant residuals and Cauchy-Binet sums. Small experiments suggested that zero-frequency signals for module-rank residuals decay rapidly as the number of minors increases. That direction was not selected.

A brute-force search for unconditional linear invariants in the public mod-2 variables `(W,E,a,b)` of the scalar residual was also performed exhaustively for `n=2,4`. The only exact linear relations found were self-conjugacy constraints already present in both branches. No extra unconditional linear distinguisher was discovered in that restricted scalar-residual class. This does not constrain the direct consistency attack, which uses the individual `b_i` augmentations rather than only `W`.

A separate higher-order probe analyzed the norm map in the local coordinate `t=X+1`. It asked which linear functionals of norm coefficients are affine-linear functions of the input coefficients after cancellation of all cross-quadratic monomials. For `n=2,4,8,16,32`, exactly one independent nonzero informative functional was found: the constant coefficient in the `t`-basis, equivalent to augmentation. This computation now corroborates Theorem 2 rather than standing as the main evidence. Nonlinear higher-order ramification data is separate and was measured exactly below.

---

# Part V — Experimental results

## V.1 Methodology

The implementation uses exact coefficient arithmetic in `Z_q[X]/(X^n+1)`; no floating-point lattice arithmetic is involved. Experiments were designed to validate, not replace, the proof:

1. check ring arithmetic and Gram identities;
2. exhaustively verify the direct attack for every bitstring input in small `R_2`;
3. measure acceptance rates over dimensions, even moduli, sample counts, module ranks and noise distributions;
4. test controls that should destroy the real-branch identity;
5. compare the direct vector-bit test with the lossy scalar Gram-residual test;
6. validate exact covariance recovery from the padding-descriptor model;
7. probe whether higher-order mod-2 coefficients contain extra affine-linear leakage.

All Monte Carlo experiments use fixed seeds. Outputs are in `results/*.json` and logs in `results/*log*.txt`.

## V.2 Implementation validation

`experiments/validate_algebra.py` checks that the public one-sample Gram residual equals `(s-bar(a)e) conjugate(s-bar(a)e)` and that the simplified one-sample residual equals the recursive bordered-Gram determinant. All checks passed for `q∈{2,4,17,256,65536}` and `n=8`. This is implementation validation for the exploratory Gram machinery, not the proof of the main theorem.

## V.3 Exact exhaustive verification of the direct attack

`experiments/exhaustive_direct_f2.py` enumerates every `a,s,e,b` in `R_2` for rank one and `n=1,2,4`, using uniform `b` for the random branch.

Exact results:

| n | real accepts | random accepts | gap |
|---:|---:|---:|---:|
| 1 | 1/2 | 1/4 | 1/4 |
| 2 | 1/2 | 1/4 | 1/4 |
| 4 | 1/2 | 1/4 | 1/4 |

Conditional on odd `aug(a)`, real equality was exactly 1 and random equality exactly 1/2. This is complete finite verification for those rings.

`experiments/exhaustive_module_hnf_f2.py` additionally enumerates the square HNF form at `n=1` for `d=1,2`. The exact gaps are 1/4 at `d=1` and 1/8 at `d=2`, matching `2^{-(d+1)}`; conditional real equality is exactly 1 in both cases. Data: `results/exhaustive_module_hnf_f2.json`.

`experiments/independent_pure_python.py` is a second implementation using plain Python lists rather than NumPy. At `n=16`, 5,000 trials per branch, it reproduced exact real equality for `q∈{2,256,6}` and `m∈{1,4}`, with random-branch conditional rates around 1/2. Data: `results/independent_pure_python.json`.

## V.4 Monte Carlo validation, rank one

`experiments/validate_direct_even_modulus.py` tested 47 cases with 5,000 transcripts per branch per case. The grid covered:

- `n∈{4,8,16,32,64}`;
- pure power-of-two moduli `{2,4,16,256,65536}`;
- even composite moduli `{6,10,2·65537}`;
- sample counts `m∈{1,2,3,4,5}`;
- noise distributions: ternary, binary, rounded Gaussian and zero noise.

Results:

- real conditional equality on odd column parity: minimum 1.000000, maximum 1.000000;
- acceptance gaps: minimum 0.223400, maximum 0.268800, mean 0.249200, consistent with exact value 0.25 at 5,000 trials;
- the same behavior held for all tested sample counts and even zero noise, as expected from distribution independence.

Data: `results/direct_even_modulus_validation.json`.

## V.5 Monte Carlo validation, square HNF module form

`experiments/validate_module_hnf_even_modulus.py` implemented the exact BJTW-shaped object `x∈R^(2d)`, `b=[A|I_d]x`, leak `x⋆x`, with `n=8` and 20,000 transcripts per branch.

Representative gaps:

| d | q | measured gap | predicted |
|---:|---:|---:|---:|
| 1 | 256 | 0.24860 | 0.25000 |
| 2 | 256 | 0.11770 | 0.12500 |
| 3 | 256 | 0.06380 | 0.06250 |
| 4 | 256 | 0.03115 | 0.03125 |

For every cell, real equality on the gate was exactly 1.0000 up to no observed exceptions, while random equality stayed near 1/2. Even composite modulus `q=6` and zero noise behaved the same. Data: `results/module_hnf_even_modulus_validation.json`.

## V.6 Padding-descriptor transfer validation

`experiments/validate_padding_transfer.py` models the exact covariance-revealing descriptor `F=λI_n-2M_E` for integral covariance `E`, recovers `E` from the first column of `λI_n-F`, and then applies the direct distinguisher. At `n=16`, `q=256`, `m=1` and 5,000 trials per branch, recovery failed zero times. Real equality on the gate was exactly 1.0000; random equality was 0.5122 in this run. Data: `results/padding_transfer_validation.json`.

This validates the transfer mechanism only. It is not a complete implementation of the encryption scheme.

## V.7 Higher-order affine-leakage probe

`experiments/higher_order_linear_probe.py` performs exact linear algebra over `F2` in the local coordinate `t=X+1`. For `n∈{2,4,8,16,32}`, the dimension of coefficient functionals with vanishing cross-quadratic part was `n/2+1`, but only one independent functional induced nonzero affine-linear information about the input: coefficient position 0, equivalent to augmentation. Every other such functional vanished on all norm outputs. Data: `results/higher_order_linear_probe.json`.

This is exact computational corroboration of Theorem 2. It does not rule out nonlinear attacks.

`experiments/exact_mod2_information.py` and `experiments/exact_mod2_information_n8.c` measure exact statistical distance between full mod-2 real and random transcripts for the uniform-bit test distribution at `m=1`. At `n=1,2` the full statistical distance equals the augmentation marginal value 0.25. At `n=4` the values are 0.390625 versus 0.25, and at `n=8` they are 0.463226318359375 versus 0.25. Thus nonlinear information beyond augmentation exists information-theoretically in these small uniform-bit models. This is not an efficient attack and is not distribution-independent.

The nonlinear leakage now has a mechanism, not just a statistical measurement. Modulo 2, the rank-one Gram residual is a norm of a hidden linear combination in the real branch. This gives a public norm-image support condition. More concretely, Theorem 3 extracts an order-three local consistency equation. In the uniform-bit model it has exact advantage `11/32=0.34375`, strictly above the augmentation baseline `1/4`, and the test is polynomial-time. Exact derivation and validation are in `notes/NONLINEAR_INVESTIGATION.md` and `experiments/nonlinear_probe.py`.

Distribution sensitivity was tested in `experiments/nonlinear_distribution_probe.py` at 10,000 trials per branch. At `n=16,32,64,128`, binary, ternary and rounded-Gaussian test distributions all gave measured advantages approximately `0.341` to `0.351`; real acceptance was exactly `1.0`. Zero noise stayed at approximately `0.249` to `0.256`, the augmentation baseline. This supports the exact distribution-dependent interpretation of Theorem 3 while confirming that it does not improve the worst-case guarantee.

Norm-image support is stronger still in the uniform-bit model but less completely understood. Exact norm-membership aggregation gave conservative hybrid advantages `0.34375`, `0.43310546875` and `0.462332606315613` at `n=4,8,16`; Monte Carlo did not show collapse through `n=128`. A rigid valuation pattern suggests a conjectural limiting advantage `13/28≈0.464286`, but this scaling law is unproved. Zero covariance and high-nilpotent covariance cases prevent a strict worst-case improvement claim for the support statistic. Details and caveats are recorded in `notes/NORM_IMAGE_SUPPORT.md` and `notes/NONLINEAR_INVESTIGATION.md`; prototypes are `experiments/support_distinguisher.py` and `experiments/nonlinear_probe.py`.

A further prototype now decides **exact mod-2 quadratic consistency**, not merely norm-image support. The completion identity `N(Hz+y)+W=H F(z)` separates into three cases: norm membership for unit `H`, congruence-restricted norm preimage for nonzero nonunit `H`, and affine linear algebra for `H=0`. The solver is implemented in `src/exact_consistency.py` and was independently audited against brute-force existence with zero mismatches in randomized checks at `n=4,8` for `m=1,2`. At `m=1`, real acceptance was exactly 1; nondegenerate binary, ternary and rounded-Gaussian test distributions gave random acceptance roughly `0.47-0.55`, hence advantages roughly `0.45-0.53` through `n=32`. Multi-sample Monte Carlo suggests amplification beyond the parity floor even for zero covariance, with advantages around `0.46-0.54` at `m=2,3` in small tests. These results are strong experimental evidence, but the lattice-based solver still requires a formal correctness and complexity proof before being presented as a full algorithmic theorem. Details: `notes/EXACT_QUADRATIC_CONSISTENCY.md`.

## V.8 Negative controls

`experiments/negative_controls_direct.py` used `n=16` and 10,000 trials per branch.

| Control | real equality | random equality | Interpretation |
|---|---:|---:|---|
| even `q=256`, `m=1` | 1.0000 | 0.4957 | attack active as predicted |
| even `q=256`, `m=4` | 1.0000 | 0.5013 | no even-`m` degeneration in direct test |
| odd `q=17`, naive bit test | 0.5114 | 0.5109 | outside theorem; no valid mod-2 reduction |
| independent covariance, even `q` | 0.5104 | 0.5122 | covariance coupling is necessary |
| flipped covariance bit, even `q` | 0.0000 | 0.5043 | exact sensitivity to leaked covariance |

The odd-`q` row is not a valid reduction modulo 2 because `2∤17`; it is a sanity check only. The flipped-bit control shows that the measured effect depends exactly on covariance consistency.

## V.9 Scalar Gram-residual comparison

The older scripts `validate_even_modulus.py` and `multisample_parity.py` test the compressed Gram-residual statistic. They confirmed the scalar-residual theorem originally isolated during exploration, but also showed the even-`m` degeneration predicted for that compressed statistic. The direct attack supersedes it. These files are retained as negative/comparative evidence, not as the main result.

## V.10 Runtime and complexity

The direct attack uses `O(nm)` coefficient additions or bits of work to compute augmentations, plus no polynomial multiplication at all. It is linear in the transcript size. No lattice reduction, exhaustive search, noise decoding or Gram determinant is required.

## V.11 Limitations of experiments

- Monte Carlo dimensions are smaller than cryptographic dimensions. The theorem is exact and dimension-independent; experiments validate implementation and scope.
- The noise distributions are labelled test distributions, not exact discrete Gaussians. The theorem does not depend on them.
- No complete Micciancio-Suhl threshold-PKE implementation was tested; only the covariance-descriptor recovery step was modeled.
- The BJTW positive hardness parameters use suitable splitting primes, not even moduli; the module experiment is therefore a decisional result about even-modulus parameter families, not a contradiction of their theorem.

## V.12 Reproducibility

```sh
python3.12 experiments/validate_algebra.py
python3.12 experiments/exhaustive_direct_f2.py
python3.12 experiments/validate_direct_even_modulus.py --trials 5000
python3.12 experiments/validate_module_hnf_even_modulus.py --trials 20000
python3.12 experiments/negative_controls_direct.py --trials 10000
python3.12 experiments/independent_pure_python.py --trials 5000
python3.12 experiments/validate_padding_transfer.py --trials 5000
python3.12 experiments/higher_order_linear_probe.py
```

The scripts use fixed default seeds and regenerate JSON outputs. Exact package versions used here are listed in `README.md`.

---

# Part VI — Research conclusion

## VI.1 Established results

1. **Unified even-modulus attack.** HNF-shaped decisional Known-Covariance Ring/Module-LWE is distinguishable for every even modulus with advantage `2^{-(d+1)}`.
2. **Ring rank one.** For every `m≥1`, rank-one decisional KCov-RLWE has a constant-gap 1/4 distinguisher. This includes the one-sample case explicitly relevant to Micciancio-Suhl.
3. **Module rank.** The natural decisional HNF KCov-M-LWE experiment is insecure for fixed rank `d` at even moduli, with exact advantage `2^{-(d+1)}`.
4. **Distribution independence.** No restriction on the secret/error distribution is required.
5. **Pure power-of-two coverage.** The result fills the modulus family explicitly outside Bkakria's odd-prime divisor attack.
6. **Compression caveat.** The scalar Gram residual can lose the information needed for the attack; its even-`m` degeneration is not a security guarantee.
7. **Parity-linear optimality boundary.** Within exact parity-linear consistency tests, the all-ones gate is intrinsic: covariance consistency exists exactly when the covariance row lies in the row space of the public parity matrix.
8. **Construction-level transfer.** When the padding descriptor exposes the covariance exactly, the distinguisher transfers with unchanged advantage to the covariance-coupled public-key hybrid. This transfer step was implemented and validated, but the complete encryption scheme was not implemented.

## VI.2 What remains uncertain

- Whether odd moduli outside Bkakria's attacked families are decisionally secure.
- Whether nonlinear higher-order ramification coefficients modulo 2 yield efficient stronger or gate-free attacks. The affine-linear part is now proved exhausted by augmentation, but exact small-dimension measurements establish additional information-theoretic nonlinear leakage for the uniform-bit test distribution.
- Whether the attack can be lifted to key recovery or a complete encryption/simulation-security attack.
- Whether covariance randomization, modulus restrictions or alternate padding descriptors yield a defensible repaired assumption.

## VI.3 Importance

This is not a break of ML-KEM, standard Ring-LWE or any deployed standardized primitive. It is a targeted refutation of exact-covariance pseudorandomness in a broad modulus family. Its importance comes from precision and breadth: one short linear-algebraic observation covers rank one and HNF module rank, all sample counts and all even moduli. It also shows why modulus restrictions are not incidental when leakage assumptions are imported into protocol constructions.

The mathematical mechanism is simple once found. That lowers the claimed theoretical depth but increases confidence and reproducibility.

---

# Part VII — Publication assessment

## VII.1 Novelty judgment

The contribution appears genuinely novel as a specific result. Bkakria explicitly excludes pure power-of-two moduli and uses odd-prime CRT/Gram-determinant machinery. No prior use of the modulo-2 ramified augmentation consistency condition against KCov-RLWE or HNF KCov-M-LWE was found in the literature scan. The result is nevertheless a direct follow-up to very recent work, so accurate positioning is essential.

## VII.2 Significance judgment

- **Strong enough for an IACR ePrint research note:** yes. It exactly resolves a named open modulus family and extends naturally to the HNF module decision game.
- **Strong enough alone for a top-tier conference:** uncertain. The proof is very short and the consequence remains assumption-level.
- **Potentially strong enough for a focused cryptanalysis venue or merged paper:** yes. The construction-level transfer and the parity-linear optimality boundary add substance, but a stronger venue case would still benefit from nonlinear higher-order analysis or a repaired-assumption/countermeasure theorem.

## VII.3 Required before submission

1. Independent line-by-line verification of the exact KCov game definitions in Micciancio-Suhl, BJTW and Bkakria.
2. A careful comparison with other known-norm variants cited by Bkakria.
3. Explicit separation of the natural decisional HNF experiment from BJTW's search-hardness theorem.
4. Determine whether the measured nonlinear mod-2 information yields an efficient asymptotic distinguisher or is a small-dimension/statistical artifact.
5. Exact definitions of advantage conventions and clear statements that no key recovery is claimed.
6. Optional further independent review; a second pure-Python implementation is already included here.

## VII.4 Publication risk

The largest risk is that reviewers view the observation as simple or folkloric because its plain-LWE parity analogue is elementary. The correct response is not to exaggerate. The paper should be framed as a short exact modulus classification result, with the module generalization and scalar-compression caveat giving it additional substance.

---

# Part VIII — Research repository

This repository is the deliverable. It is separate from the previous rotation-independence research project and does not modify it.

## VIII.1 Artifact inventory

- `README.md` — reproduction and scope.
- `PROJECT_BRIEF.md` — two-paragraph external summary.
- `PUBLICATION_STRATEGY.md` — positioning, submission and presentation plan.
- `RESEARCH_DOSSIER.md` — this dossier.
- `src/ringops.py` — exact ring arithmetic.
- `src/kcov.py` — rank-one transcripts and exploratory Gram residuals.
- `experiments/` — direct attack validation, module validation, exhaustive checks, controls and exploratory Gram/invariant experiments.
- `results/` — generated data.
- `bibliography/references.bib` — BibTeX entries generated from verified metadata.
- `bibliography/ANNOTATED_BIBLIOGRAPHY.md` — source-by-source relevance notes.
- `bibliography/KEY_REFERENCES.md` — verified bibliographic details for the three central papers.
- `notes/SESSION_STATE.md` — research memory, rejected directions and intermediate conclusions.

## VIII.2 Integrity statement

No sources, citations, experiments or proofs were fabricated. The main theorem is proved in Part IV. Experimental observations are labelled as validation rather than proof. Negative and boundary results are reported. No real-world system or third-party deployment was tested.
