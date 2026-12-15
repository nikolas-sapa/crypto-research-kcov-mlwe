# KCov-IV exact invlim(1) finite evidence and invlim(2) artifact warning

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

## Warning: current invlim(2) artifact is not valid evidence

The parallel `experiments/invlim2_exact.c` has both analogous issues: covariance is packed
into the low coordinate and the global xor `1` in `H` is not applied after convolution.
Its K=3 agreement with the direct control is therefore not adequate validation. Treat
`results/invlim2_exact.json` and any `invlim(2)` trend based on it as invalid until the
artifact is corrected and rerun against an independent distribution-level control.

## Non-claims

No key recovery, plaintext recovery, complete encryption attack, deployed or standardized
scheme impact, or contradiction of BJTW is implied.
