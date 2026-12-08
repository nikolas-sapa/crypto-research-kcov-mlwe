# Annotated bibliography

This file records the specific use of each principal source in the frontier scan. When a venue could not be verified from primary metadata during the scan, the entry is labelled "ePrint" rather than guessing.

## Selected problem

1. **Daniele Micciancio and Adam Suhl**, "Simulation-Secure Threshold PKE from LWE with Polynomial Modulus." IACR Communications in Cryptology 1(4), 2025; ePrint 2023/1728; DOI `10.62056/a0zogy4e-`. Introduced simulation-secure threshold PKE with polynomial modulus, defined Known-Covariance RLWE, explicitly left its ring hardness open and noted that `m=1` would suffice if hard.
2. **Katharina Boudgoust, Corentin Jeudy, Erkan Tairi and Weiqiang Wen**, "Hardness of M-LWE with General Distributions and Applications to Leaky Variants." PKC 2026; ePrint 2025/1472. Proved search M-LWE hardness for broad bounded high-entropy distributions and applied it to the square HNF Known-Covariance M-LWE form for `d>1`; does not cover ring rank one and does not decide the decision variant.
3. **Anis Bkakria**, "Decision Attacks on Known-Covariance Ring-LWE via Public Gram Determinants." ePrint 2026/2638, 2026. Gave rank-one decision attacks for broad odd-prime families using a public bordered Gram determinant; pure power-of-two moduli explicitly remain outside the divisor-reduction extension.
4. **Vadim Lyubashevsky, Chris Peikert and Oded Regev**, "On Ideal Lattices and Learning with Errors over Rings." Foundational Ring-LWE background cited through Bkakria/Micciancio-Suhl rather than independently reanalyzed here.

## Lattice standards and attacks

5. **Dongshu Cai, Yijian Liu, Jiabo Wang and Xianhui Lu**, "Thorns in Polynomial Convolution: Correlation, Large Deviations, and Applications." ePrint 2026/1022. Systematically analyzes convolution-induced correlations relevant to structured-lattice decryption noise.
6. **Boyue Fang, Weize Wang and Yunlei Zhao**, "Tight Analysis of Decryption Failure Probability of Kyber in Reality." ePrint 2022/212. Gives tighter Kyber/ML-KEM failure-probability analysis.
7. **Authors as listed in metadata**, "Formally Verified Correctness Bounds for Lattice-Based Cryptography." ePrint 2025/1562. Formal correctness-bound verification for lattice schemes.
8. **Damien Stehlé**, "ML-KEM's Failure Probability is Tiny, Provably." ePrint 2026/3104. Machine-checked ML-KEM failure bounds close to heuristic estimates.
9. **Authors as listed in metadata**, "Does the Dual-Sieve Attack on Learning with Errors even Work?" ePrint 2023/302. Challenges dual-sieve independence heuristics.
10. **Authors as listed in metadata**, "On the Independence Heuristic in the Dual Attack." ePrint 2023/1238. Directly analyzes independence assumptions in dual attacks.
11. **Authors as listed in metadata**, "Careful with the Ring: Enhanced Hybrid Decoding Attacks against Module-LWE." ePrint 2026/366. Ring-aware hybrid decoding improvements; adjacent to the excluded previous project.
12. **Authors as listed in metadata**, "Accelerating the Primal Hybrid Attack against Sparse LWE using GPUs." ePrint 2025/1990. GPU implementation evidence for sparse-LWE hybrid attacks.
13. **Authors as listed in metadata**, "Benchmarking Attacks on Learning with Errors." ePrint 2024/1229. Attack benchmarking baseline.

## Implementations, binding and composition

14. **Authors as listed in metadata**, "Unbindable Kemmy Schmidt: ML-KEM is neither MAL-BIND-K-CT nor MAL-BIND-K-PK." ePrint 2024/523. Establishes malicious-key binding failures relevant to composition.
15. **Authors as listed in metadata**, "Binding Security of Combined KEMs: An Analysis of Real-World KEM Combiners." ePrint 2025/1416. Systematic binding treatment of real-world hybrid combiners.
16. **Authors as listed in metadata**, "X-Wing: The Hybrid KEM You've Been Looking For." ePrint 2024/039. Important concrete hybrid KEM.
17. **Authors as listed in metadata**, "The Best of Both KEMs: Securely Combining KEMs in Post-Quantum Hybrid Schemes." ePrint 2025/1444. Additional combiner analysis.
18. **Authors as listed in metadata**, "Public Key Linting for ML-KEM and ML-DSA." ePrint 2025/1241. Malformed-key validation and linting surface.
19. **Authors as listed in metadata**, "Incomplete Ciphertext Comparison in ML-KEM: From an IND-CCA2 Break to Key Recovery." ePrint 2026/1682. Implementation-level FO-check attack.
20. **Authors as listed in metadata**, "Combining Securely Is Hard: Understanding Security Risks in Hybrid Post-Quantum Cryptography." ePrint 2026/3182. Recent implementation-level hybrid-combiner risk analysis.

## Signatures, faults and hash-based cryptography

21. **Authors as listed in metadata**, "Exclusive Ownership of Fiat-Shamir Signatures: ML-DSA, SQIsign, LESS, and More." ePrint 2025/900. Addresses exclusive-ownership/BUFF-type properties.
22. **Authors as listed in metadata**, "Bird of Prey: Practical Signature Combiners Preserving Strong Unforgeability." ePrint 2025/1844. Strong-unforgeability-preserving combiners.
23. **Authors as listed in metadata**, "Less Than a Bit to Rule Them All – Key Recovery from Randomness Leakage in ML-DSA." ePrint 2025/820. Very low-leakage ML-DSA attack line.
24. **Authors as listed in metadata**, "Exploiting noisy single-bit leakage in ML-DSA." ePrint 2026/580. Continues low-leakage analysis.
25. **Authors as listed in metadata**, "Keep Track of Your Errors: Solving ILWE and Improving Attacks on ML-DSA." ePrint 2026/2091. Uses error structure/leakage to improve attacks.
26. **Authors as listed in metadata**, "The Security of ML-DSA against Fault-Injection Attacks." ePrint 2025/904. Fault-injection security analysis.
27. **Authors as listed in metadata**, "Improving Skipping Fault Correction Attacks on Randomized Dilithium." ePrint 2026/1448. Fault-attack refinement.
28. **Authors as listed in metadata**, "Oops, I did it again revisited: another look at reusing one-time signatures." ePrint 2023/1905. Winternitz/state reuse analysis.
29. **Authors as listed in metadata**, "A Tight Security Proof for SPHINCS+, Formally Verified." ePrint 2024/910. Tight formally verified hash-signature proof.
30. **Authors as listed in metadata**, "A tight security analysis of the FIPS-205 standard (SLH-DSA)." ePrint 2026/632. SLH-DSA concrete/tight security treatment.

## Code-based cryptography

31. **Authors as listed in metadata**, "On the Independence Assumption in Quasi-Cyclic Code-Based Cryptography." ePrint 2025/018. Revisits DFR independence assumptions.
32. **Authors as listed in metadata**, "On the Decoding Failure Rate of HQC." ePrint 2026/795. Current HQC DFR analysis.
33. **Authors as listed in metadata**, "HQC Beyond the Standard: Ciphertext Compression and Refined DFR Analysis." ePrint 2025/2259. Refined DFR analysis.
34. **Authors as listed in metadata**, "The Syndrome Weight Distribution in Quasi-Cyclic Codes, Applications to HQC." ePrint 2025/2218. Syndrome distribution and dependency analysis.
35. **Authors as listed in metadata**, "Security analysis of the Classic McEliece, HQC and BIKE schemes in low memory." ePrint 2023/428. Memory-aware attack-cost analysis.
36. **Authors as listed in metadata**, "Solving McEliece-1409 in One Day — Cryptanalysis with the Improved Birthday Algorithm." ePrint 2024/393. Concrete ISD implementation/cost evidence.

## Zero knowledge and symmetric cryptography

37. **Authors as listed in metadata**, "On the Concrete Security of Non-interactive FRI." ePrint 2024/1161. Quantifies provable-versus-conjectured FRI security gaps.
38. **Authors as listed in metadata**, "How to Prove False Statements: Practical Attacks on Fiat-Shamir." ePrint 2025/118. Practical Fiat-Shamir false-statement attack line.
39. **Authors as listed in metadata**, "Fiat-Shamir in the Wild." ePrint 2024/1565. Catalogues implementation and transcript mistakes.
40. **Authors as listed in metadata**, "Poseidon and Neptune: Gröbner Basis Cryptanalysis Exploiting Subspace Trails." ePrint 2025/954. Modern algebraic attack line on Poseidon-like primitives.
41. **Authors as listed in metadata**, "Skipping Class: Algebraic Attacks exploiting weak matrices and operation skipping." ePrint 2026/306. Weak-matrix/operation-skipping algebraic cryptanalysis.

Full machine-generated metadata is in `eprint_metadata.json`; BibTeX shells are in `references.bib`. Author fields for entries marked "authors as listed in metadata" are intentionally not retyped here to avoid transcription errors.
