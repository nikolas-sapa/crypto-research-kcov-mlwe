# Polynomial-time affine-hull leakage

Status: validated research prototype. Uniform-bit measurements only.

## Result

The affine hull of the rank-one mod-2 witness set can be computed in polynomial time without enumerating witnesses. The algorithm compactly generates the congruence-restricted unitary kernel, computes its invariant GF(2)-linear span, intersects with the maximal ideal, transforms through the precision-lifting completion map, and returns the affine direction space. Common secret-linear functionals are then `V^perp`.

Files:

- `src/affine_hull.py`
- `experiments/validate_affine_hull.py`

A structural exact case helps explain the leak: for an unconstrained nonzero norm fiber with valuation `2ell`, the affine hull depends only on `ell` and has `ell+1` independent linear constraints.

## Validation

Scratch validation reports zero mismatches, including:

- exhaustive constrained norm hulls through `r=4`;
- exhaustive public consistency at `n=4,m=1`;
- random real transcripts at `n=16` compared with brute force;
- exact compressed `n=4,8` multiplicity/linear-dimension histograms.

Repository reproducibility audit (`experiments/audit_affine_hull.py`, `results/affine_hull_audit.json`):

- 500 targeted feasible constrained-norm instances at `r=6,8,10`: zero failures;
- exhaustive public consistency at `n=4,m=1`: 4,096 cases, 608 consistent, zero failures;
- 30 random real transcripts at `n=16` checked against full brute force: zero failures.

Earlier smoke validation: 300 randomized `n=4,m=1` public cases, zero failures.

Distribution probe (`experiments/affine_security_probe.py`, `results/affine_security_probe_corrected.json`):

- 3,060 real transcripts at `n=8,16,32`, `m=1,2,4`;
- coefficient parity laws `p_odd=0.212901562805201,0.5,2/3`;
- zero invalid witnesses, zero true-secret exclusions, zero wrong functional constants;
- augmentation fixed in 45-80% of rows (weighted mean about 64.5%).

## Scaling and security significance

Python prototype timings for consistent uniform-bit transcripts at `m=1`:

| `n` | cold mean | warm mean |
|---:|---:|---:|
| 128 | 0.196s | 0.015s |
| 256 | 1.224s | 0.051s |
| 512 | 6.64s | 0.158s |

An example at `n=256,m=1` extracted four exact secret-linear functionals in 1.81 seconds; the constants matched the true secret.

Uniform-bit measurements give mean common-linear dimension roughly stable around 2-4 through `n=256`, with occasional larger tails. Secret augmentation is fixed in roughly 56-80% of measured rows. Nonunit branches carry most large leakage.

This is scalable partial linear leakage, not full secret recovery. Individual secret coordinate bits are not directly recovered. The exact meaning depends on the noise distribution; current leakage rates are for the uniform-bit toy model.


## Hard rank cap

`notes/TAIL_TRANSLATION_INVARIANCE.md` proves that every witness set is invariant under the two-dimensional tail ideal `t^(n-2)A_n`. Therefore common affine functionals can have rank at most `n-2`, even if constraints from arbitrarily many reused-secret transcripts are concatenated. In `X` coordinates the two invisible directions are the alternating coefficient vectors. Affine leakage is therefore inherently partial in the uniform-bit model.

## Paper-safe claim

> Exact mod-2 consistency not only distinguishes real transcripts; its witness ambiguity set has a polynomial-time-computable affine hull that often determines several exact linear functionals of the secret parity vector.

Do not claim full key recovery or distribution-independent linear leakage rates.
