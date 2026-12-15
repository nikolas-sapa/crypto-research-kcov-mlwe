# Even-modulus attacks on Known-Covariance Ring/Module-LWE

This repository contains the reproducible artifacts for a cryptography research
project studying Known-Covariance Ring-LWE and Module-LWE, especially the
modulus families left open by the 2026 Gram-determinant attack of Bkakria.

Main results: in the HNF-shaped decisional covariance game, reduction modulo 2
and augmentation at `X=1` give an exact linear consistency test with advantage
`2^{-(d+1)}`. At ring rank one this is a constant 1/4 gap for every `m`.
The project now also contains a proof that rank-one mod-2 quadratic consistency
is decidable in deterministic polynomial time. At exactly `m=2`, a machine-checked
precision-four enumeration proves random acceptance at most `21/32` and hence a
distribution-independent advantage of at least `11/32` for every power-of-two
`n>=4`. A new exact finite-group random-walk analysis extends this to an
asymptotic advantage lower bound of `13/32` as the sample count grows. Higher-precision
exact finite walks improve the proved asymptotic lower bound to `4213/8192`
for `n>=8` and `18305141/33554432` for `n>=16` (precision thirteen, validated
against direct enumeration in every covariance class), subject to the stated
random-branch independence condition. The exact two-sample worst-class bound
for `n>=16` is `9113483/16777216`, hence advantage at least `7663733/16777216`. The repository also contains a validated affine-hull
prototype that extracts a small number of exact linear functionals of the true
secret-parity vector from real transcripts. This is partial parity leakage,
not key recovery. Experiments for nondegenerate distributions often measure
advantages near one-half, but those rates remain distribution-dependent evidence
rather than asymptotic theorems.


## KCov-II independent audit branch artifacts

The current branch adds a second-stage audit in `notes/kcov2/`: correctness labels
for the published theorem chain, a structural valuation-recurrence derivation of the
six-rung relaxation law, exact nonuniform-noise posterior controls, and a publication
boundary assessment. Start with `notes/kcov2/README.md`.

New exact reproduction commands:

```sh
python3 experiments/validate_six_rung_recurrence.py
python3 experiments/realistic_noise_posterior_exact.py
```

The six-rung artifact is exact rational arithmetic plus exhaustive small-precision
censuses. The posterior artifact is exhaustive at `n=4,m=1`; neither uses Monte Carlo.
The six-rung proof is currently a theorem candidate with explicit referee-sensitive
formalization points, and the affine-hull algorithm remains prototype-validated.

## Layout

- `RESEARCH_DOSSIER.md` — frontier assessment, opportunity map, novelty audit,
  mathematical derivation, experiments, conclusion and publication assessment.
- `PROJECT_BRIEF.md` — two-paragraph external summary.
- `PUBLICATION_STRATEGY.md` — publication positioning, venues and presentation plan.
- `src/ringops.py` — negacyclic ring arithmetic.
- `src/kcov.py` — rank-one KCov transcript generation and exploratory Gram residuals.
- `experiments/validate_direct_even_modulus.py` — main rank-one validation grid.
- `experiments/validate_module_hnf_even_modulus.py` — square HNF module-rank validation.
- `experiments/exhaustive_direct_f2.py` — exact exhaustive verification for small `n`.
- `experiments/negative_controls_direct.py` — falsification controls.
- `experiments/validate_algebra.py` — ring/Gram implementation consistency checks.
- `experiments/independent_pure_python.py` — second implementation without NumPy ringops.
- `experiments/validate_padding_transfer.py` — covariance recovery from the padding-descriptor model.
- `experiments/higher_order_linear_probe.py` — exact probe for extra affine-linear leakage in
  higher-order mod-2 norm coefficients.
- `experiments/support_distinguisher.py` — norm-image/support prototype for nonlinear
  mod-2 leakage at rank one.
- `experiments/nonlinear_probe.py` — exact and Monte Carlo validation of the order-three
  nonlinear consistency test.
- `experiments/nonlinear_distribution_probe.py` — distribution sensitivity of that test
  for binary, ternary, rounded-Gaussian and zero noise.
- `experiments/validate_exact_consistency.py` — exact mod-2 quadratic-consistency
  solver validation and distribution measurements.
- `experiments/audit_exact_consistency.py` — decisive solver correctness audit:
  exhaustive `n=4,m=2`, non-power precision constrained-norm tests, conversion
  microtests and a precision-lift negative control.
- `experiments/validate_m2_precision2.py` — machine-checked exact finite table
  for the universal two-sample `21/32` random-pass bound.
- `experiments/validate_precision2_random_walk.py` — exact precision-four
  finite-group random-walk bounds through `m=6` and the stationary `19/32` rate.
- `experiments/validate_precision5_random_walk.py` — precision-five/six
  random-walk crosscheck.
- `experiments/validate_residual_random_walk_ladder.py` — exact precision-seven
  and precision-nine random-walk ladder artifact.
- `experiments/validate_precision11_random_walk.py` — precision-eleven/twelve
  random-walk replication artifact.
- `experiments/validate_precision13_random_walk.py` — precision-thirteen/fourteen
  random-walk replication artifact (long exact enumeration).
- `experiments/audit_affine_hull.py` — brute-force correctness audit for
  affine-hull extraction.
- `experiments/affine_security_probe.py` — corrected distribution probe for
  affine-hull secret-parity leakage.
- `experiments/validate_even_modulus.py` and `experiments/multisample_parity.py` —
  retained scalar Gram-residual comparison experiments, not the main attack.
- `experiments/discover_f2_invariants.py` — unsuccessful search for extra
  unconditional scalar-residual linear invariants.
- `experiments/exploratory/` — initial Gram/Cauchy-Binet probes retained for provenance,
  not part of the main reproduction path.
- `results/` — generated JSON and logs.
- `bibliography/` — machine-generated bibliography metadata and BibTeX.
- `notes/SESSION_STATE.md` — intermediate research memory and rejected leads.

## Reproduction

The experiments were run with Python 3.12, NumPy 2.4.3 and SymPy 1.14.0 on macOS.
Install the pinned dependencies first; Python 3.15 is not currently a supported
reproduction interpreter because the pinned NumPy build does not install cleanly
there.

```sh
cd crypto-research-kcov-mlwe
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3.12 experiments/validate_algebra.py
python3.12 experiments/exhaustive_direct_f2.py
python3.12 experiments/validate_direct_even_modulus.py --trials 5000
python3.12 experiments/validate_module_hnf_even_modulus.py --trials 20000
python3.12 experiments/negative_controls_direct.py --trials 10000
python3.12 experiments/independent_pure_python.py --trials 5000
python3.12 experiments/validate_padding_transfer.py --trials 5000
python3.12 experiments/higher_order_linear_probe.py
python3.12 experiments/support_distinguisher.py --n 8 --m 1 --trials 1000
python3.12 experiments/nonlinear_distribution_probe.py
python3.12 experiments/validate_exact_consistency.py --trials 1000
python3.12 experiments/validate_m2_precision2.py
python3.12 experiments/validate_precision2_random_walk.py
python3.12 experiments/validate_residual_random_walk_ladder.py
python3.12 experiments/validate_precision11_random_walk.py
python3.12 experiments/audit_affine_hull.py
python3.12 experiments/audit_exact_consistency.py --mode micro
```

The full `audit_exact_consistency.py --mode all` run is exact but takes several
minutes because it enumerates all 1,048,576 two-sample public instances at `n=4`.

If `python3.12` is unavailable, use another interpreter for which the pinned
NumPy and SymPy versions install cleanly. The Monte Carlo scripts overwrite their JSON outputs in `results/`.
Seeds are explicit in the scripts; the default validation seed is `20261208`.

## Scope warning

The result is an assumption-level decisional distinguisher. It does not by
itself recover keys, break IND-CPA security of the complete Micciancio-Suhl
threshold-PKE construction, contradict BJTW search hardness or prove anything
about odd-modulus families outside its scope. Constructive witness recovery and
partial linear leakage are active research prototypes, not established key-recovery
claims.
