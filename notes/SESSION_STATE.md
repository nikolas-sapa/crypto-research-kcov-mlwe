# Session state / research memory

Mission: produce full cryptography research dossier, select one important novel problem, do original math+experiments, create reproducible repository. Must not repeat prior rotation-independence/hybrid Ring-LWE project. Repo for this project: `/Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe`. Prior unrelated repo `/Users/nikolassapalidis/research` must not be modified.

Rules: use trash not rm; npm only for JS packages; no fabricated citations/results; report negative results; final dossier Parts I-VIII.

## Literature access
IACR PDFs are Cloudflare-blocked. `opencryptology.org` mirrors metadata/PDFs and exposes `/api/papers/YYYY/NNN`; use original eprint citations but verify metadata. Downloaded into `~/scratch/crypto-frontier-2026-lit`:
- 2026-2638 Bkakria, "Decision Attacks on Known-Covariance Ring-LWE via Public Gram Determinants" (`2026-2638.txt`).
- 2025-1472 Boudgoust-Jeudy-Tairi-Wen, "Hardness of M-LWE with General Distributions..." (`BJTW26.txt` and `2025-1472.txt`).
- 2023-1728 Micciancio-Suhl, "Simulation-Secure Threshold PKE from LWE with Polynomial Modulus" (`2023-1728.txt`).
- 2026-3104 Stehlé, "ML-KEM's Failure Probability is Tiny, Provably".

## Key frontier facts discovered
- ML-KEM decryption-failure correlation direction is largely closed: eprint 2026/1022 "Thorns in Polynomial Convolution" gives systematic correlation characterization; eprint 2022/212 tight Kyber failure analysis; 2025/1562 formally verified correctness bounds; 2026/3104 gives Lean-verified ML-KEM failure bounds within one bit of heuristic.
- Dual-sieve/FFT independence heuristics already challenged: eprint 2023/302, 2023/1238. Avoid: too close to prior independence-assumption work.
- Sparse-secret/FHE hybrid attacks are hot: 2024/1229 benchmarking, 2025/1990 GPU G+V, CRYPTO 2026 "Careful with the Ring" improves ring hybrid decoding up to 13 bits. Avoid: adjacent to prior rotation project.
- ML-DSA BUFF/EO mostly addressed by 2025/900; strong-unforgeability combiners by 2025/1844.
- Hybrid KEM binding theory comprehensively addressed by 2025/1416; implementation risks just appeared in 2026/3182 "Combining Securely Is Hard" (approved today), so implementation hybrid-KEM direction not novel.
- ML-DSA leakage/faults very active: 2025/820, 2026/580, 2026/2091, 2026/1448.
- HQC DFR dependency/correlation very active/solved-ish: 2025/018, 2026/795, 2025/2259, 2025/2218.
- Fiat-Shamir implementation flaws and concrete FRI security heavily studied: 2024/1565, 2024/1161, 2025/118.
- Poseidon algebraic cryptanalysis active: 2023/537, 2025/954, 2026/306.
- ARADI heavily attacked incl full-round related-key 2025/056, 12-round single-key 2025/1227, 14-round differential 2026 TOSC.

## Promising selected direction (not yet final)
Known-Covariance Ring/Module-LWE (KCov-RLWE/M-LWE).
- Micciancio-Suhl 2023/1728 introduced KCov-RLWE as nonstandard assumption for simulation-secure threshold PKE; explicitly left ring version open. Their ring assumption: distinguish `(a, a s + e, s sbar + sum e_i ebar_i)` from `(a, uniform, same covariance)`.
- BJTW 2025/1472/PKC 2026 gives first theoretical hardness evidence for module version of Known-Covariance M-LWE, but main reduction requires module rank d>1, explicitly excludes ring d=1, covers search hardness, uses impractical parameters. Appendix A details this.
- Bkakria 2026/2638 gives polynomial-time decision attacks at ring rank one for broad prime modulus families using exact covariance to build public bordered Gram matrix. Core algebra:
  Gamma = [[I_m+a a*, b],[b*,E]], b=as+e, E=sbar s+e*e.
  Hidden square factor L=[[I,a],[e*,sbar]], Gamma=L L*, so det Gamma=(s-a*e)^bar(s-a*e)=vbar v.
  Public inverse-free residual W=hE-h b*b+(b*a)(a*b), h=1+a*a.
  CRT localization: reciprocal pairs -> product channel; self-reciprocal factors q=-1 mod 2n -> Hermitian norm channel. Advantages Omega(n/(f q^f)) or Omega(n/q). Pure power-of-two moduli and large q^f remain open. Attack is decision-level, not full PKE break.
- Candidate research question: does the same covariance-completed Gram determinant yield a decision distinguisher for Known-Covariance Module-LWE at module rank d>1, where Bkakria says the hidden factor is rectangular and Cauchy-Binet yields a sum of minors? This is exactly the positive-hardness regime of BJTW, so even a limited attack/negative validation would matter.
- Important alternate subquestions: pure power-of-two moduli rank one; direct implications for public padding descriptor in Micciancio-Suhl Ring-PKE sketch.

## Algebra for module generalization (working derivation)
Let A in R_q^(m x d), s in R^d, e in R^m, b=As+e, E=s* s+e* e in R.
Define rectangular hidden matrix M=[[I_m,A],[e*,s*]] of shape (m+1)x(m+d). Then
M M* = [[I_m+A A*, b],[b*,E]] = Gamma is public.
Thus W=det Gamma is public. Cauchy-Binet gives real W=sum_T z_T zbar_T over (m+1)-subsets T of columns, where z_T are hidden minors. For d=1 only one minor -> Bkakria rank-one collapse. For d>1 sum of r=binom(m+d,m+1)=binom(m+d,d-1) minors.
Hypothesis: in CRT components these minors behave as independent affine forms in public A coordinates, making W a sum of r products/norms rather than an arbitrary bilinear/ Hermitian form. This distributional mismatch may distinguish real from random, especially small d. Need test empirically and then derive exact finite-field model. Risk: signal vanishes rapidly with r or random branch has same sum-like law; then negative result.

## Current implementation status
Created `src/kcov_probe.py` but Python 3.15 lacks numpy (`ModuleNotFoundError`). Need either find python with numpy or rewrite in pure Python. Do not waste too much time. Check `/opt/homebrew/bin/python3.*`, maybe python3.13/3.12 has numpy. If not implement pure Python lists. The current file depends on numpy and may need rewrite. Experiments should simulate small power-of-two cyclotomic rings mod q, especially completely split q ≡ 1 mod 2n (n=4,q=17; n=8,q=17? 17 ≡1 mod16 yes), compute exact transcripts and W, evaluate at CRT roots, compare zero frequencies real/random for d=1,2,3 and m values. Validate rank-one reproduces Bkakria signal before trusting module generalization.

## Opportunity map skeleton (need eventually 20 scored)
1 KCov-M-LWE module-rank Gram/Cauchy-Binet decision attack (leading candidate)
2 KCov-RLWE pure power-of-two modulus attack
3 BKZ simulator validation module lattices
4 sparse-secret FHE practical attack cost reconciliation
5 exact ML-KEM DFR correlation (reject: mostly solved)
6 HQC DFR covariance tails (reject: mostly solved)
7 dual-sieve FFT independence (reject: heavily studied + adjacent)
8 ML-DSA EO/BUFF gaps (mostly solved)
9 malformed/noncanonical ML-KEM encodings in implementations (now occupied by linting + 2026/3182)
10 hybrid KEM combiner binding gaps (mostly solved)
11 Poseidon2b compression-mode algebraic attacks (active)
12 Poseidon-based Fiat-Shamir combined cryptanalysis (active)
13 FRI provable-vs-conjectured parameter gap (open but highly theoretical)
14 zkVM soundness automated bug discovery (new/hot, but systems not math)
15 ARADI algebraic/differential margin (active)
16 automated neural cryptanalysis comparability/scaling
17 stateful hash signature reuse exact forgery (mostly solved)
18 SLH-DSA multi-target concrete security (2026/632 tight analysis)
19 threshold lattice signature nonce reuse/fault boundaries (active)
20 isogeny endomorphism-ring claw-search cost validation (active)
21 code-based ISD memory-aware security estimates (active)
22 post-quantum secure messaging binding/domain separation (mostly analyzed)
23 verifiable FO decapsulation implementation correctness (active)
24 AI-assisted algebraic counterexample discovery for leakage assumptions (possible but vague)
Need detailed scores/literature in final dossier.

## Immediate next steps
1. Finish experimental probe; validate/invalidate module-rank signal.
2. If signal exists, derive ideal finite-field distribution and prove at least local theorem; if absent, consider pure power-of-two rank-one or pivot.
3. Build reproducible repo: README, dossier, experiment scripts, results, bibliography.

## Final update (2026-12-08)

The module-rank Cauchy-Binet direction was experimentally falsified as the main contribution: zero-probability signals decayed rapidly with rank and scalar Gram-residual parity degenerated for even sample counts. The final selected contribution is instead the direct ramified even-modulus consistency attack:

- reduce the HNF covariance transcript modulo 2;
- augment at `X=1`;
- accept exactly when all random-column parity bits are 1 and summed `b` parity equals covariance parity;
- exact advantage `2^{-(d+1)}`; rank one advantage 1/4 for every even modulus and every `m>=1`.

The final mathematical derivation, opportunity map, novelty audit, experiments, negative controls, limitations and publication assessment are in `RESEARCH_DOSSIER.md`. This file is retained only as intermediate research memory; where it conflicts with the dossier, the dossier is authoritative.
