# Hostile verification memo: norm Fourier spectrum theorem

Date: 2026-12-16. Target: `NORM_FOURIER_SPECTRUM.md`.

## Verdict

Theorem FS accepted after line-by-line review. Artifact `results/norm_fourier_spectrum.json`
reports `all_pass: true` for exhaustive character spectra at `K=2,...,7`.

## Attacks and resolution

1. **Boundary attack.** Finite truncation loses high digits, so a finite-only proof could
   fail near the top. Resolution: the finite distribution is the exact projection of the
   inverse-limit distribution; proving the character law in the inverse limit is sufficient.
2. **Fiber-multiplicity attack.** The proof uses the distribution of norm outputs, not just
   the norm image. Resolution: Theorem U is equiregularity within valuation strata, so the
   uniform-high-digit statement is distributional, not only imagewise.
3. **Critical-bit attack.** A norm draw is not uniform over a full valuation stratum: its
   normalized degree-one bit is forced zero. Resolution: the proof uses exactly that forced
   zero in stratum `j=h-1`; no full-stratum uniformity is assumed.
4. **Cancellation attack.** The `j=h` negative contribution and the entire deeper positive
   tail cancel exactly because their masses are both `2^{-(h+1)}`. This leaves only the
   critical stratum and explains the magnitude `2^-h`.
5. **Sign attack.** The sign is not always positive: in stratum `j=h-1`, the leading one at
   position `h-1` contributes when `c_(h-1)=1`. Exhaustive examples match, including
   positive `c=2` and negative `c=3` at `h=1`.
6. **Negative control.** The wrong no-cross quadratic form deviates at every tested
   precision, so the artifact is capable of falsifying the law.

## Remaining limitation

The mixing corollary controls only the marginal xor distribution. Acceptance at `m>=2`
depends on covariance with `y` and `D`; Theorem FS is a reduction step, not an invlim(2)
proof.
