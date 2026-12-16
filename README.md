# Exact Covariance Leakage at Ramified Points

[![IACR ePrint 2026/3290](https://img.shields.io/badge/IACR%20ePrint-2026%2F3290-006bff)](https://eprint.iacr.org/2026/3290)
[![audit release](https://img.shields.io/github/v/release/nikolas-sapa/crypto-research-kcov-mlwe)](https://github.com/nikolas-sapa/crypto-research-kcov-mlwe/releases)
[![Zenodo DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25239563.svg)](https://doi.org/10.5281/zenodo.25239563)
[![Python 3.12](https://img.shields.io/badge/python-3.12-006bff)](https://www.python.org/)

Reproducible artifacts for exact mod-2 covariance-leakage analysis of
Known-Covariance Ring/Module-LWE at even moduli, the family left open by the
2026 Gram-determinant attack of Bkakria.

<p align="center">
  <img src="docs/img/relaxation_convergence.svg" width="760" alt="Stationary relaxation acceptance converging to 9/20">
</p>

## 2026-12-16 theorem update: inverse-limit asymptotics closed

Current status on top of the ePrint version (notes in `notes/kcov3/`):

- **Theorem U is proved.** Exact norm-digit uniformity follows from multiplicative
  transitivity of truncated norm fibers. A strengthened deterministic artifact exhaustively
  checks norm fibers, fiber bijections, high-digit scrambling, independence, and negative
  controls (`results/theorem_u_verification.json`, `all_pass: true`).
- **Fixed-sample inverse limit is proved with corrected constants.** Exact unit scaling
  closes the nonunit hard core in `notes/kcov3/INVERSE_LIMIT_INVARIANCE_PROOF.md` and the
  hostile memo `INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`: unit `4/7`, nonunit
  `3923/8680`, total `1269/2480`, with `O(2^-L)` error per q-adic digit-pair. The old
  candidates `9/20` and `143/280` are refuted as inverse-limit values (differences
  `17/8680` and `17/17360`), while `9/20` remains the relaxation constant. Artifact:
  `results/invariance_proof_verification.json` (`all_pass: true`). The unconditional
  refutations `a_infty >= 111/256` and `r_infty >= 1801/3584` remain valid.
- **Joint precision/sample scaling is proved.** Precision-uniform Fourier mixing of the
  full Gram state gives `invlim(m) -> 9/20`; therefore random-branch exact-consistency
  acceptance tends to `9/20` along every joint `(n,m)` path in the independent-covariance
  uniform-bit rank-one model. See `notes/kcov3/JOINT_FOURIER_MIXING.md`, its hostile memo,
  and `results/joint_fourier_mixing.json` (`all_pass: true`). The fixed-`m=2` unit stratum is now proved
  (`unitlim(2)=16/31`); compressed exact evidence through q-length 7 supports the total
  conditional candidate `9088/19685` via the remaining nonunit valuation-critical ladder.
- **High-digit scrambling closure is repaired precisely.** Sums and unit multiplication
  preserve uniformity at positions `2+`; degree-one bits are not uniformly distributed in
  general and must be handled separately (`SCRAMBLING_CLOSURE_PROOF.md`).
- **Affine-hull extraction is theorem-grade** for canonical inputs at power-of-two
  precision, with a corrected six-rung proof erratum and hostile-audit memos.

An erratum package for the in-flight ePrint revision (finite norm-image proof line) is at
`notes/kcov3/EPRINT_ERRATUM.md`.

## Headline result

The stationary random-branch acceptance of the rank-one mod-2
quadratic-consistency relaxation follows an exact structural law, indexed by
relaxation rung `s` (precisions `2s+1`/`2s+2`):

```
rho_s = 9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))
```

This is a theorem in `paper/main.tex`, derived from valuation-stratified
lifting in the chain ring `F2[ϖ]/(ϖ^(s+1))` with `ϖ = t·σ(t)`, not a fit:
the denominator `7` is a geometric series in `8^(-g)`, the numerator factor
`5` is the critical residue probability `5/6`, `9/20` is the limiting
unit/nonunit valuation mixture, and the `16`-term is the finite-length
boundary correction. The law matches all six exactly enumerated rungs and
predicts the next two (`s=7: 242790283/536870912`,
`s=8: 3875057547/8589934592`).

| rung `s` | precisions | exact acceptance | decimal |
|---:|---|---|---:|
| 1 | 3/4 | `19/32` | 0.593750 |
| 2 | 5/6 | `267/512` | 0.521484 |
| 3 | 7/8 | `3979/8192` | 0.485718 |
| 4 | 9/10 | `61323/131072` | 0.467857 |
| 5 | 11/12 | `962443/2097152` | 0.458929 |
| 6 | 13/14 | `15249291/33554432` | 0.454464 |
| 7 | 15/16 | `242790283/536870912` | 0.452232 |
| 8 | 17/18 | `3875057547/8589934592` | 0.451116 |
| ∞ | — | `9/20` | 0.450000 |

## Results at a glance

| result | status | content |
|---|---|---|
| even-modulus parity distinguisher, advantage `2^{-(d+1)}` | proved | exact, rank-one constant `1/4` for every `m` |
| affine-linear exhaustion | proved | no further affine-linear leakage |
| exact rank-one quadratic-consistency decision | proved (math), prototype-validated (software) | deterministic polynomial time |
| two-sample worst-class bound `21/32`, advantage `≥ 11/32` | proved | machine-checked exact finite enumeration |
| asymptotic relaxation advantage `≥ 4213/8192` (`n≥8`), `≥ 18305141/33554432` (`n≥16`) | proved relaxation bounds | exact finite-group random walks |
| six-rung stationary law `rho_s` | theorem in manuscript | exact rational derivation, zero Monte Carlo |
| affine-hull witness extraction | prototype-validated | partial parity functionals only, rank cap `n-2` is a proved ceiling |
| exact full-precision asymptotic acceptance, `m=1` | proved | unit `4/7`, nonunit `3923/8680`, total `1269/2480`; relaxation limit remains `9/20` |
| joint precision/sample inverse-limit floor | proved | `invlim(m) -> 9/20`; joint-path random acceptance limit `9/20`; fixed-`m=2` unit stratum proved (`16/31`); total exact `invlim(2)` open, conditional candidate `9088/19685` |

## Theorem dependency map

```mermaid
flowchart TD
    A[reduction mod 2<br/>augmentation at X=1] --> B[parity distinguisher<br/>advantage 2^-(d+1)]
    A --> C[order-three nonlinear<br/>consistency]
    C --> D[exact quadratic-consistency<br/>decision procedure]
    D --> E[real completeness:<br/>real branch accepts w.p. 1]
    D --> F[finite-precision random walks<br/>lazy aperiodic xor walk on subgroup]
    F --> G[six-rung stationary law<br/>9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))]
    G --> H[relaxation asymptote 9/20<br/>not exact-test asymptotic]
    D --> I[affine hull of witness<br/>ambiguity set]
    I --> J[tail translation invariance<br/>rank cap n-2, proved ceiling]
    K[nonuniform noise] --> L[exact posterior reweighting<br/>statistical, not algebraic]
```

## Nonuniform noise: exact posterior boundary

<p align="center">
  <img src="docs/img/posterior_noise.svg" width="760" alt="Posterior mass on true tail coset under nonuniform noise">
</p>

Exact exhaustive Bayesian enumeration at `n=4, m=1` (all 4096 triples, no
Monte Carlo): narrow or biased noise reweights tail cosets far beyond the
uniform-bit floor. This is posterior statistical inference, not algebraic key
recovery, and does not contradict the proved affine rank cap. Details:
`notes/kcov2/REALISTIC_NOISE_POSTERIOR.md`.

## Non-claims

- No key recovery. No error recovery.
- No complete IND-CPA or simulation-security attack.
- No break of any standardized or deployed scheme (no Kyber/ML-KEM impact).
- No contradiction of Boudgoust–Jeudy–Tairi–Wen search hardness.
- No theorem-grade all-branch affine-hull algorithm; extraction is a validated prototype.
- The asymptotic `11/20` value is only a decisional acceptance gap in the exact-consistency game; it is not a finite-parameter security loss estimate or an operational attack.

## Reproduction

Python 3.12, NumPy 2.4.3, SymPy 1.14.0. Default validation seed `20261208`.

```sh
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

# exact artifacts, no Monte Carlo
python3 experiments/validate_six_rung_recurrence.py      # six-rung law, exhaustive censuses
python3 experiments/realistic_noise_posterior_exact.py   # exhaustive posterior table
python3 experiments/validate_precision2_random_walk.py   # stationary 19/32 walk
python3 experiments/audit_exact_consistency.py --mode micro
python3 experiments/validate_m2_precision2.py            # exact 21/32 table

# theorem-chain validators
python3 experiments/exhaustive_direct_f2.py
python3 experiments/validate_direct_even_modulus.py --trials 5000
python3 experiments/negative_controls_direct.py --trials 10000
python3 experiments/validate_residual_random_walk_ladder.py
python3 experiments/audit_affine_hull.py
```

`audit_exact_consistency.py --mode all` enumerates all 1,048,576 two-sample
public instances at `n=4` exactly (several minutes). Figure regeneration:
`python3 docs/img/generate_figures.py` (no dependencies).

## Layout

- `paper/main.tex` — manuscript with the full six-rung proof.
- `submission/` — revision PDF, anonymous CiC long-paper draft, source bundles, checksums, submission checklist.
- `notes/kcov2/` — second-stage audit: correctness labels, six-rung derivation, posterior analysis, publication boundary assessment. Start with `notes/kcov2/README.md`.
- `RESEARCH_DOSSIER.md` — frontier assessment and novelty audit.
- `experiments/` — all validators, probes, negative controls, and failed-approach records.
- `results/` — machine-readable JSON outputs.
- `docs/img/` — README figures and their generator.

## Scope warning

This is an assumption-level decisional distinguisher in the exact-covariance
game. It does not recover keys, does not break IND-CPA security of the complete
Micciancio–Suhl threshold-PKE construction, and says nothing about odd-modulus
families. Measured near-one-half advantages in experiments are
distribution-dependent evidence, not asymptotic theorems.
