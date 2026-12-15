# KCov-IV exact invlim(1) finite evidence and state-distribution controls

Date: 2026-12-16. Branch: `research/kcov-iv-followup-20261216`.

## Corrected exact `m=1` artifact

Artifacts: `experiments/invlim1_exact.c`, `experiments/invlim1_exact.py`,
`results/invlim1_exact.json`. The control passes: exact state convolution agrees with
direct brute-force enumeration at precision `K=3`.

Exact total random-branch acceptance:

| `K` | acceptance |
|---:|---|
| 3 | `41/64 = 0.640625` |
| 4 | `41/64 = 0.640625` |
| 5 | `591/1024 = 0.5771484375` |
| 6 | `591/1024 = 0.5771484375` |
| 7 | `17845/32768 = 0.544586181640625` |

This is exact finite evidence only. It supports the decreasing-toward-`143/280` candidate
but does not prove any inverse-limit value.

## Two implementation bugs caught hostilely

The first version of the convolution experiment was wrong in two independent ways:

1. the completed residual uses `H = 1 + N(A)` (xor `1` in characteristic two), not raw
   `N(A)`;
2. covariance `E` must be inserted into the high `D` coordinate of the packed
   `(H,y,D)` state, not the low `H` coordinate.

After correction, convolution matches direct brute force exactly at `K=3`.

## Correction of an erroneous invlim(2) warning

An earlier version of this note warned that the committed `invlim2` artifact had the same
packing defects. That warning was itself wrong: it was based on a transient mid-edit file.
The committed `experiments/invlim2_exact.c` already places covariance in the high `D`
coordinate and includes the global xor-`1` in the initial `H` coordinate.

To remove any reliance on coincidental aggregate acceptance agreement,
`experiments/verify_invlim_state_controls.py` now compares the complete `(H,y,D)` state
distribution from the Walsh-Hadamard convolution against direct hidden-variable
enumeration at `K=3` for both `m=1` and `m=2`. Artifact:
`results/invlim_state_controls.json`, `all_pass: true`. Negative controls verify that
omitting the global `H` xor-`1`, packing covariance into the low coordinate, or omitting
the polar term all change the result as required.

## Non-claims

No key recovery, plaintext recovery, complete encryption attack, deployed or standardized
scheme impact, or contradiction of BJTW is implied.
