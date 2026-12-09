# Post-submission correctness audit

Date: 2026-12-09  
Branch: `research/nonlinear-mod2`  
Scope: changes after the manuscript freeze at commit `56d686a`. (The audit predates any actual submission; despite the file name, no ePrint submission had been made when it was written.)

## Audit result

No fatal mathematical or reproducibility blocker was found in the post-submission work. Two presentation/reproducibility issues were found and corrected:

1. Affine-hull language initially risked sounding like a fully proved exactness theorem. The paper now consistently calls it a candidate/validated prototype, and the limitations section explicitly lists the missing lattice-kernel proof.
2. `audit_exact_consistency.py --mode micro` overwrote the full audit artifact. The script now writes mode-specific filenames unless `--output` is supplied, preserving the full exhaustive artifact.

## Checks performed

- `validate_precision2_random_walk.py`: pass. Stationary precision-four random acceptance `19/32`, advantage `13/32`.
- `validate_precision5_random_walk.py`: pass. Precision-five/six stationary acceptance `267/512`, advantage `245/512`; all crosschecks pass.
- `validate_residual_random_walk_ladder.py`: pass. Precision-seven stationary acceptance `3979/8192`, precision-nine stationary acceptance `61323/131072`; paired-precision and one-sample crosschecks pass.
- `audit_affine_hull.py`: pass. Zero failures in targeted constrained-norm tests, exhaustive `n=4,m=1`, and brute-force `n=16` real-transcript checks.
- `affine_security_probe.py`: pass. 3,060 real transcripts; zero invalid witnesses, zero true-secret exclusions, zero wrong functional constants.
- `validate_witness_recovery.py` under Python 3.12 with pinned dependencies: pass, 4,296 checks, zero failures.
- `audit_exact_consistency.py --mode micro` under Python 3.12 with pinned dependencies: pass, zero mismatches.
- `paper/main.tex` builds with `tectonic`: 18 pages, no build failure.
- Repository/scratch copies of `src/affine_hull.py` differ only in scratch-specific import-path setup.

## Mathematical review notes

### Higher-precision random-walk theorem

The theorem was rechecked for the main logical requirements:

- relaxation direction: high-precision consistency implies lower-precision consistency;
- finiteization: candidate witnesses and increments depend only on the stated low-bit cutoff;
- exact increment enumeration rather than Monte Carlo sampling;
- lazy/aperiodic random walk because the zero increment has positive multiplicity;
- convergence to the generated subgroup uniformly over covariance classes;
- one-sample direct-union crosschecks independent of the convolution implementation.

No overclaim was found in the theorem statement. It remains a relaxation bound, not the exact high-precision random-pass probability.

### Affine-hull section

The subgroup-span proposition has a sound proof sketch. The full affine-hull algorithm depends additionally on the mixed-modulus lattice-kernel assembly. That assembly is extensively validated but not yet presented as a complete paper proof. The manuscript now states this limitation explicitly and avoids calling the affine-hull algorithm a theorem.

### Asymptotic inverse-limit analysis

The inverse-limit unit-stratum report remains research-note status. It is not integrated as a paper theorem. In particular, the total uniform-bit limit `1/2` remains conjectural because the nonunit-`H` rate `3/7` is unproved. No manuscript correction is required because the paper continues to list exact high-precision asymptotic rates as open.

## Remaining caveats

- Full independent software audit of lattice/oracle behavior remains open.
- Complete affine-hull lattice-kernel proof remains open.
- Module-rank nonlinear consistency remains unresolved, with singular Gram strata the main obstruction.
- No key recovery, ciphertext-only attack, complete encryption attack, or standardized-scheme consequence is established.

## Verdict

The post-submission manuscript changes are suitable for a carefully worded working revision. The higher-precision random-walk improvement is revision-ready. The affine-hull material is suitable only in its current explicitly prototypical form, not as a proved theorem.
