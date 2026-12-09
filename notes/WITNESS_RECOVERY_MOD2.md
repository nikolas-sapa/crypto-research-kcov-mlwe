# Witness recovery and multiplicity modulo 2

Status: validated research prototype. The constructive lattice solver agrees with brute force in small dimensions, but it still inherits the proof-audit caveats of the exact consistency implementation.

## Positive result

The exact rank-one consistency solver can be made constructive. In each branch it recovers a witness `z`:

- unit `H`: construct a norm preimage and invert the completion map;
- zero `H`: solve the affine `F2` system;
- nonunit `H`: construct a constrained lifted norm preimage and divide by the unit part of `H`.

Files:

- `src/witness_recovery.py`
- `experiments/validate_witness_recovery.py`

Local validation: exhaustive `n=4,m=1` plus randomized `n=8,m=2`, 4,296 cases, zero failures. The broader scratch validation covers 13,396 cases with zero existence mismatches, count mismatches, invalid witnesses, or failed equations.

The same lattice data also gives exact witness counts without enumerating the witness set.

## Negative multiplicity result

This does **not** give secret recovery.

For every power-of-two `n>=2`, no consistent rank-one mod-2 instance has a unique witness. A stronger structural theorem is now available for `n>=4`: the consistency equation is invariant under translation by the two-dimensional tail ideal `t^(n-2)A_n`, so every nonempty witness set is a union of four-element cosets and every witness count is divisible by four. See `notes/TAIL_TRANSLATION_INVARIANCE.md`. On the unit-`H` branch the ambiguity is exponential. The small-dimension minimum is `2^(n/2)`: 4 witnesses at `n=4`, 16 at `n=8`.

Exact uniform-bit measurements:

| `n` | `m` | mean witnesses | unique witnesses |
|---:|---:|---:|---:|
| 4 | 1,2,4 | exactly 8 | 0 |
| 8 | 1,2,4 | exactly 38 | 0 |

A returned witness was valid in every test, but matched the true secret only about as often as picking one valid witness: roughly 15% at `n=4` and 3% at `n=8`. If the unit-branch count formula extends in the expected way, the minimum ambiguity at `n=256` is already `2^128`.

## Partial linear leakage

Witness sets still often determine linear combinations of the secret. Individual coefficient bits were exactly balanced in every measured corpus, so the leakage is not coefficient-wise recovery.

Exact small-dimension results:

| corpus | transcripts with fixed linear functionals | mean fixed dimension | secret augmentation fixed |
|---|---:|---:|---:|
| `n=4,m=1,2,4` | 87.5% | 1.125 | 62.5% |
| `n=8,m=1` | 98.046875% | 2.25390625 | 66.015625% |
| `n=8,m=2,4` | 92.7734375% | 1.955078125 | 64.2578125% |

Some of the augmentation leakage is already explained by the original parity test. The new point is that the full witness set often fixes additional non-augmentation linear functionals: 50% of `n=4` transcripts and about 64-72% of `n=8` transcripts.

Error augmentation leakage is also substantial. For `m>=2`, roughly 82% of sample positions had constant error augmentation across witnesses in the measured small dimensions.


## Tail cap on affine aggregation

The tail-invariance theorem caps affine-hull extraction at `n-2` independent functionals. The two invisible directions are actual translation directions of every witness set, not merely unobserved noise. In `X` coordinates they are the two alternating coefficient vectors.

A reused-secret probe (`experiments/affine_reuse_probe.py`, `results/affine_reuse_probe.json`) concatenated exact affine constraints across independent real transcripts with the same secret parity vector. No inconsistent constraint, solver failure, or wrong recovered candidate occurred, but full rank was never reached. Example final mean ranks were 19.34/32 after 24 one-sample transcripts at `n=32` and 26.07/128 after 48 one-sample transcripts at `n=128`. Longer exploratory runs show saturation near `n-2`, exactly as predicted by the tail theorem. Thus reused-secret affine aggregation is not by itself full parity recovery.

The tail obstruction is exact for uniform-bit noise. For narrow/nonuniform noise, tail translates need not have equal posterior weight, so posterior-aware recovery remains open.

## Open algorithmic problem

The original polynomial-time machinery returned one witness and the exact count. The affine-hull problem is now solved in prototype form: `notes/AFFINE_HULL_LEAKAGE.md` gives a polynomial-time common-linear extraction algorithm with cryptographic-scale benchmarks. This turns the measured small-dimension linear leakage into a scalable partial-leakage primitive, though not full key recovery.

Safe claim:

> exact consistency is constructively solvable, but a witness is only one member of a large ambiguity set; the cryptographically important object is the shared affine structure of that set.
