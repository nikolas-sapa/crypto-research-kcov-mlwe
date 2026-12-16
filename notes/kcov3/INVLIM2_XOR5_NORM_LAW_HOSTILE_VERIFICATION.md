# Hostile verification memo: xor-five norm law

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/invlim2_xor5_norm_law.json` (`all_pass: true`).

## Adversarial checks

1. **Convolution versus Fourier inversion.** Exact integer xor convolution is compared
   with an independent Fourier-inversion calculation, not merely with the final closed
   form.
2. **Pure-cylinder boundary.** Checks are restricted to exact valuation cylinders
   `v<=K-2`; collapsed tail cylinders are not mislabeled as exact valuations.
3. **Negative controls.** The same closed law is tested against xor-four and xor-six
   convolutions. Both mismatch, so the verifier is not vacuously passing every power.
4. **Scope.** The artifact proves statistics of an xor of five independent norm draws. It
   does not prove the separate identity `law(W|H=h)=law(S)` and does not prove the
   critical ladder.

## Verdict

Theorem X5 is accepted as a proved corollary of Theorem FS. The fixed-H `W` identity
remains a precise unproved theorem target.
