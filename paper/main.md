<!--
ARCHIVAL WORKING DRAFT. The canonical paper draft is paper/main.tex. This Markdown file is retained for provenance and may lag the TeX manuscript.

STATUS UPDATE (inverse-limit constants): the m=1 nonunit stratum and total inverse-limit constants quoted in older revisions of this file (`3/7` sharp conjecture) are superseded. The proved constants are: unit stratum `4/7`, nonunit stratum `3923/8680`, total `1269/2480`. The two-sample inverse limit is proved as `9088/19685`, unconditionally within the campaign model — the rank-one uniform-bit even-modulus setting (final verdict UNCONDITIONAL-CONFIRMED, `notes/kcov3/BS_SCOPE_RESOLUTION.md`; closing statement in `notes/kcov3/UNIFIED_PROOF_DRAFT.md` section 7). The relaxation stationary floor `9/20` is a separate quantity and is unaffected.
-->

# Exact Covariance Leakage at Ramified Points: Decision Attacks on Known-Covariance Ring/Module-LWE at Even Moduli

Status: expanded working draft, not submission-ready.

## Abstract

Known-Covariance Ring-LWE strengthens ordinary Ring-LWE by exposing the exact covariance of the hidden secret and errors. Recent Gram-determinant attacks invalidate its decisional pseudorandomness for broad odd-prime modulus families, but pure power-of-two moduli remain outside that analysis. We give an exact decision attack for every even modulus through reduction modulo 2 and augmentation at the ramified point `X=1`. At module rank `d`, a public parity-consistency test has acceptance probabilities exactly `2^{-d}` and `2^{-(d+1)}` in the real and uniform branches, hence advantage `2^{-(d+1)}`. At ring rank one this yields advantage `1/4` for every sample count, independent of the noise distribution. We prove that augmentation exhausts all linearly read affine-linear information contained in the modulus-2 covariance norm. We then show that this is not the end of the leakage: a nonlinear order-three consistency test is real-complete for every distribution and has exact advantage `11/32` in the uniform-bit modulus-2 model, with matching Monte Carlo behavior for binary, ternary and rounded-Gaussian test distributions through dimension 128. Exact quadratic-consistency experiments indicate still larger nonlinear leakage, often near advantage one-half for nondegenerate test distributions, although the lattice-based solver remains a research prototype and its asymptotic scaling is unproved. The results do not give key recovery or a complete encryption attack. They establish a sharp even-modulus decisional failure of exact covariance leakage and separate universal parity leakage from distribution-dependent nonlinear leakage.

## 1. Introduction

Micciancio and Suhl introduced Known-Covariance Ring-LWE as a leakage-strengthened assumption for simulation-secure threshold encryption. The assumption intentionally reveals quadratic covariance information about the hidden secret and error vector. Bkakria subsequently showed that this leakage gives decision attacks over broad odd-prime modulus families using public Gram determinants and finite-field decomposition. Pure power-of-two moduli were explicitly left outside that analysis.

This paper studies the complementary modulus regime. Reduction modulo 2 is maximally ramified for the power-of-two cyclotomic ring:

```text
F2[X]/(X^n+1) = F2[X]/((X+1)^n) ≅ F2[t]/(t^n),   t=X+1.
```

At the point `X=1`, conjugation becomes invisible. Exact covariance therefore becomes linear parity information rather than a genuinely quadratic hiding problem. This gives an exact decisional distinguisher for every even modulus. The same reduction also exposes nonlinear norm structure beyond parity.

### Contributions

1. An exact even-modulus consistency theorem for the HNF covariance game, with acceptance probabilities `2^{-d}` and `2^{-(d+1)}` at module rank `d`.
2. A rank-one corollary with constant advantage `1/4` for every sample count `m`, including `m=1`.
3. A row-space characterization of the all-ones parity gate.
4. A corrected affine-linear exhaustion theorem for linear functionals of the modulus-2 covariance norm.
5. An order-three nonlinear consistency theorem with exact distribution-dependent advantage and uniform-bit advantage `11/32`.
6. Exact mod-2 quadratic-consistency experiments showing advantages around one-half for nondegenerate test distributions, explicitly separated from proved results.
7. Construction-level transfer when the Micciancio-Suhl padding descriptor exposes exact covariance.

### Non-claims

The paper does not claim key recovery, a complete IND-CPA attack, a break of standardized lattice schemes, or a contradiction of BJTW search-hardness evidence. Nor does it claim a distribution-independent improvement over `1/4`; the stronger nonlinear advantage is distribution-dependent.

## 2. Preliminaries

Let `n` be a power of two and

```text
R = Z[X]/(X^n+1),   R_q = (Z/qZ)[X]/(X^n+1).
```

Conjugation is the involution induced by `X -> X^{-1}`. For a vector `x=(x_1,...,x_r)`, write

```text
N(x_i)=x_i bar(x_i),    x⋆x = Σ_i N(x_i).
```

The square HNF covariance game uses `x in R^(d+m)`, uniform `A in R_q^(m×d)`, and

```text
b = [A | I_m]x,    E = x⋆x.
```

In the real branch, `E` is exactly coupled to the same hidden vector. In the random branch, `b` is independent uniform while the covariance is generated in the same manner.

Reduction modulo 2 exists whenever `q` is even. For power-of-two `n`, write `t=X+1`; then `R_2 ≅ F2[t]/(t^n)`. The constant coefficient in the `t`-basis is evaluation at `X=1`, equivalently augmentation. Algebraically, the first theorem only needs evaluation at `X=1` modulo 2 and therefore extends to arbitrary positive `n`; the power-of-two restriction is essential for the nilpotent local-ring proofs that follow.

## 3. Main even-modulus consistency theorem

Define

```text
c_j = XOR_i aug(A_ij),   β = XOR_i aug(b_i),   ε = aug(E).
```

The distinguisher accepts exactly when

```text
c_1=...=c_d=1   and   β=ε.
```

Because augmentation is a ring homomorphism and conjugation fixes `X=1`,

```text
aug(z zbar)=aug(z)aug(zbar)=aug(z)^2=aug(z).
```

Thus `ε=Σ_j X_j`, where `X_j=aug(x_j)`. The row equations give

```text
β = Σ_j c_j X_j + Σ_i X_{d+i}.
```

On the event `c_1=...=c_d=1`, this equals `ε` deterministically in the real branch.

**Theorem 1.** For every even `q`, positive `n`, `m,d≥1`, and arbitrary secret/error distribution, the distinguisher above has

```text
Pr[D(real)=1] = 2^{-d},   Pr[D(random)=1] = 2^{-(d+1)}.
```

Its absolute advantage is exactly `2^{-(d+1)}`.

**Corollary.** At ring rank one, decisional KCov-RLWE is insecure for every even modulus and every `m≥1` with constant advantage `1/4`.

The advantage decreases exponentially with `d`, so the module statement is non-negligible for fixed or slowly growing rank, not for large asymptotic rank.

## 4. Row-space characterization

Let `P=[C|I_m]` be the binary parity matrix of `[A|I_m]`, where the columns of `C` have parities `c_1,...,c_d`. The covariance row is the all-ones vector. An exact linear consistency relation exists precisely when this vector lies in the row space of `P`. The identity block forces the row-combination coefficients to be all ones, so the condition is exactly

```text
c_1=...=c_d=1.
```

This is elementary binary linear algebra, but it exactly characterizes the gate in the KCov game. It also explains why the cost depends on `d` but not `m`. Scalar Gram compression can lose this information, especially for even `m`; direct vector parity is therefore essential.

## 5. Affine-linear exhaustion

Work in `A=F2[t]/(t^n)` and let `σ` denote conjugation. For an `F2`-linear functional `L`, consider

```text
φ(x)=L(xσ(x)).
```

The polar form is

```text
φ(x+y)+φ(x)+φ(y)=L(xσ(y)+yσ(x)).
```

Since `φ(0)=0`, affine-linearity forces `L` to be `σ`-invariant. Put `u=σ(t)=t/(1+t)` and `v=t+u`. Then `t+u=tu=v`, and the power sums `p_i=t^i+u^i` satisfy

```text
p_0=0,   p_1=v,   p_i=v p_{i-1}+v p_{i-2}.
```

A formal triangularity argument in `F2[V]`, followed by specialization `V=v`, avoids the failure of degree in the nilpotent quotient and proves

```text
N(t^i)=v^i in im(1+σ)   (i≥1).
```

**Theorem 2.** If `φ(x)=L(xσ(x))` is affine-linear on all of `A`, then `φ(x)=c x_0` for some `c in F2`. Hence augmentation is the only nonzero affine-linear input coordinate obtainable by a linear functional of the norm coefficients.

For aggregate covariance `Σ_k x_kσ(x_k)`, the same conclusion gives `cΣ_k x_{k,0}`. The theorem does not classify nonlinear postprocessing of the norm and does not rule out nonlinear distinguishers.

## 6. Nonlinear order-three consistency

At rank one and `m=1`, define the public residual

```text
W=(1+N(a))E+N(b).
```

In the real branch,

```text
W=N(z),   z=s+σ(a)e.
```

To third local order,

```text
N(z)=z_0+(1+z_0)z_1t^2+O(t^3).
```

Let `a0,b0,b1,a1,E0,E2,W2` be public local coefficients. Define

```text
if a0=1:
    accept iff b0=E0
if a0=0:
    r=b0+E0
    if r=1: accept iff W2=0
    if r=0: accept iff W2=E2+b1(1+b0)+a1b0.
```

The first branch is the augmentation test. On `a0=0`, elimination of first-order error coefficients makes the second test exact in the real branch for every distribution.

In the random branch,

```text
W2=E2+a1E0+(1+b0)b1.
```

Conditioned on `a0=0`, the pass probabilities are

```text
E0=1       -> 3/4,
E0=0,E2=0  -> 1,
E0=0,E2=1  -> 1/2.
```

Let

```text
p1=Pr[E0=1],   p00=Pr[E0=0,E2=0],   p01=Pr[E0=0,E2=1].
```

**Theorem 3.** For every even `q`, power-of-two `n≥4`, and the rank-one one-sample covariance game, the branching test has real acceptance exactly `1` and advantage

```text
Adv = 1/2 - (1/8)p1 - (1/4)p00.
```

In the uniform-bit model,

```text
E0=x0+y0,   E2=(1+x0)x1+(1+y0)y1,
```

so `(p1,p00,p01)=(1/2,3/8,1/8)` exactly. Therefore

```text
Pr_real[accept]=1,   Pr_rand[accept]=21/32,   Adv=11/32=0.34375.
```

This is an efficient nonlinear improvement over `1/4` in that model. Degenerate or high-nilpotent covariance distributions can reduce the advantage to the baseline, so the theorem does not supersede the distribution-independent guarantee of Theorem 1.

## 7. Norm-image evidence

The identity `W=N(z)` gives a stronger necessary condition: in the real branch, public `W` lies in the image of the norm map. A research-prototype membership test based on local-unit coordinates and exact integer lattice routines was validated exhaustively through small dimensions.

In the uniform-bit model, a conservative hybrid using augmentation on `a0=1` and norm membership on `a0=0` has exact advantages

```text
n=4:   0.34375
n=8:   0.43310546875
n=16:  0.462332606315613.
```

Monte Carlo rows do not indicate collapse through `n=128`. Exact valuation strata fit the conjectural limiting advantage `13/28≈0.464286`, but this scaling law is unproved. Zero covariance and high-nilpotent covariance prevent a strict worst-case improvement claim for this statistic.

This section should remain clearly separated from the proved theorem until the scaling law and implementation complexity are rigorously established.

## 7A. Exact quadratic-consistency prototype

The completion identity

```text
N(Hz+y)+W=H F(z)
```

reduces exact mod-2 consistency to norm membership when `H` is a unit, congruence-restricted norm preimage when `H` is nonzero and nonunit, and affine linear algebra when `H=0`. A prototype solver implements all three cases. Randomized parent-agent audits against brute-force existence found zero mismatches at `n=4,8` for `m=1,2`.

At `m=1`, real acceptance was exactly 1. Nondegenerate binary, ternary and rounded-Gaussian test distributions gave random acceptance roughly `0.47-0.55`, hence advantages roughly `0.45-0.53` through `n=32`. A parity-bias sweep also preserved advantage about `0.49` at `n=16,m=1` for the narrow-Gaussian parity law `p_odd=0.2129`; multi-sample `n=16` measurements were around `0.53-0.58`. Multi-sample tests suggest amplification even for zero covariance, with advantages around `0.46-0.54` at `m=2,3`. These are experimental results using a research prototype. Independent proof audit found no in-domain mathematical counterexample and validated the precision-lifting argument, but the end-to-end algorithm is not yet publication-proved: the cyclic-unit basis, coordinate extraction, constrained-coset reduction, lattice correctness and bit complexity still require formal writeup.

The decision solver can be made constructive: the same Smith/lattice systems yield a valid witness and exact witness count. This does not give secret recovery. Consistent instances never have unique witnesses for power-of-two `n>=2`, and the unit branch has exponential norm-kernel ambiguity. Small exact measurements do show shared affine leakage across the witness set, including secret augmentation fixed in roughly two thirds of transcripts and additional non-augmentation linear functionals in many cases. Computing that common-linear subspace at cryptographic dimensions without enumeration is open.

## 8. Construction-level consequence

Micciancio-Suhl's ring-PKE sketch exposes a padding descriptor of the form

```text
F=λI-σ_r^2 M_E.
```

When the descriptor is exactly represented and the scale is public and nonzero, its first column reveals the scaled covariance coefficient vector. Exact division recovers the covariance. Bkakria's covariance-hybrid transfer logic then applies to the distinguishers above.

Experimental validation at `n=16,q=256,m=1` recovered covariance with zero failures in 5,000 trials per branch. The resulting real conditional parity equality was exactly 1, while the random branch was near 1/2.

This is not an IND-CPA attack. It is a decisional failure of the covariance-coupled public-key hybrid under exact covariance recovery.

## 9. Experimental validation

Completed validation includes:

1. exhaustive rank-one modulus-2 checks at `n=1,2,4`;
2. exhaustive square-HNF checks at small rank;
3. rank-one Monte Carlo grids over pure powers of two and even composite moduli;
4. HNF module validation for `d=1..4`;
5. invalid odd-modulus, independent-covariance and flipped-covariance negative controls;
6. an independent pure-Python implementation;
7. covariance recovery from the padding-descriptor model;
8. exact order-three aggregation at `n=4,8,16`;
9. X-basis Monte Carlo validation of the nonlinear test through `n=64`;
10. distribution probes through `n=128` for binary, ternary, rounded-Gaussian and zero-noise test distributions.

In the distribution probes, real acceptance of the order-three test was exactly `1.0`. Nonzero test distributions gave advantages approximately `0.341` to `0.351`; zero noise gave approximately `0.249` to `0.256`, consistent with the baseline.

## 10. Related work and novelty boundary

Bkakria is the immediate predecessor. That work introduces the public Gram-determinant framework and exact divisor-transfer principle for KCov but analyzes odd-prime finite-field factors and explicitly leaves pure power-of-two moduli outside the extension. The present work does not extend its CRT classification; it analyzes the binary ramified point using direct parity and nonlinear norm consistency.

Reduction modulo ideals, evaluation at small finite-field images and ramified points are classical in ordinary Ring-LWE cryptanalysis. Those attacks exploit bias or smallness of reduced errors. Here the signal is exact covariance consistency and persists even when the reduced error distribution is uniform.

BJTW gives search-hardness evidence for a module covariance form under restrictive prime/rank hypotheses and explicitly leaves decision extensions open. There is no contradiction: the present result attacks decisional pseudorandomness in an even ramified modulus regime, with constant advantage at ring rank one.

The row-space observation is elementary coding/linear algebra newly instantiated for KCov. The affine-exhaustion theorem is a tailored exact formulation in the binary cyclic group algebra; the underlying involution, augmentation and autocorrelation structure is classical. These boundaries should be explicit in the final paper.

## 11. Countermeasures and open problems

Potential countermeasures include avoiding even moduli, hiding or randomizing exact covariance, or redesigning the construction so the descriptor does not expose exact covariance. None is proved secure here.

Principal open problems:

1. Finish the asymptotic exact-consistency rate proof. The unit-H stratum is proved to have limiting rate `4/7`, and the nonunit stratum constant is proved as `3923/8680` (total `1269/2480`), superseding the earlier `3/7` conjecture; see the companion inverse-limit analysis. The exact two-sample constant is proved as `9088/19685`, unconditionally within the campaign model (the rank-one uniform-bit even-modulus setting).
2. Determine whether any efficient distribution-independent nonlinear improvement over `1/4` exists.
3. Extend nonlinear consistency to multiple samples and module rank. Small-dimension module analysis indicates that the strong effect is primarily rank one: rank two retains only a small uniform-bit residue, while rank three and higher are close to parity saturation in the tested rectangular one-sample model.
4. Analyze approximate or randomized padding descriptors.
5. Determine whether low-bit mod-2 leakage can lift to higher 2-adic precision or key recovery.

## 12. Bibliography items to complete

- Micciancio-Suhl, *Simulation-Secure Threshold PKE from LWE with Polynomial Modulus*, ePrint 2023/1728 / CiC.
- Bkakria, *Decision Attacks on Known-Covariance Ring-LWE via Public Gram Determinants*, ePrint 2026/2638.
- Boudgoust-Jeudy-Tairi-Wen, ePrint 2025/1472 / PKC 2026.
- Wang-Lai-Liu, ePrint 2023/826 / PKC 2024.
- Peikert, *How (Not) to Instantiate Ring-LWE*, ePrint 2016/351.
- Chen-Lauter-Stange, ramified-prime Ring-LWE attack, ePrint 2015/971.
- Peikert-Regev-Stephens-Davidowitz, ePrint 2017/258 / STOC 2017.
- EHL 2014/784, ELOS 2015/106, Castryck-Iliashenko-Vercauteren 2016/239.
- Balogh-Bovdi, binary group-algebra involution/autocorrelation expansion, 2004.

## Remaining draft work

1. Convert to LaTeX with precise theorem numbering and notation.
2. Verify every definition against the primary sources.
3. Complete bibliographic metadata.
4. Perform one final adversarial read of Theorem 3.
5. Decide whether exact-consistency evidence is main-body or appendix material, and whether the solver proof can be completed before submission.
