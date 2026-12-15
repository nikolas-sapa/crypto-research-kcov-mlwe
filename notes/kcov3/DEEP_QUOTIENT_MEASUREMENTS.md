# Deep-quotient measurements: true joint law vs scrambled prediction

Date: 2026-12-16. Status: measurement log, inconclusive by design — do not cite as
evidence for either direction without the corrections noted below.

## Purpose

After hostile review falsified the fresh-uniform deep-quotient assumption, the pivotal
question is quantitative: over the TRUE joint distribution, does the hard-core solvability
measure converge to `1/2` (scrambled value), to something else, or fail to converge?

## What was measured exactly

Finite probe model: `X, Y` independent exact norm draws at precision `K+2`, condition
`v(X+Y) >= 2`, quotient `g = (X+Y)/q^2 mod q^K` with exact integer weights. Hard-core
solvability at `rho=1`: `g + Q(b) in im Q mod q^K` (polarization collapse, proved).
Exact enumeration, no randomness:

| K | true joint rate | scrambled `h_K = 1/2+2^-K` | deviation | `rate - 1/2` |
|---:|---:|---:|---:|---:|
| 4 | 0.536348 | 0.562500 | -0.026 | 0.0363 |
| 5 | 0.523451 | 0.531250 | -0.008 | 0.0235 |
| 6 | 0.517517 | 0.515625 | +0.0019 | 0.0175 |
| 7 | 0.514672 | 0.507812 | +0.0069 | 0.0147 |

## Readout (honest)

- The true finite rates are NOT the scrambled finite values — hostile review's point is
  quantitatively confirmed, deviation sign even flips.
- `rate - 1/2` decreases (`0.036, 0.024, 0.018, 0.015`) but with decay ratios `0.64, 0.76,
  0.84` drifting toward 1. Four points cannot distinguish inverse-limit `h = 1/2` from
  `h > 1/2` or slow convergence. Genuinely ambiguous.
- `g` digit bias confirmed directly: `g mod 4` histogram mass concentrates on even
  residues (`0` and `2` overrepresented versus `1` and `3`).

## Model caveats (must fix before any conclusion)

1. The real deep target is `G = E + Q(B)` with `E = N(s) + N(e)` — THREE independent norm
   draws, not two. The third summand changes the quotient distribution.
2. The correct conditioning includes the deep-stratum entry conditions
   (`v_t(B) >= 2` etc.), not just `v >= 2` of the sum.
3. The hard core is reached only through the stripping recursion; the correct finite
   analog must compose the recursion over the true law, not just test the hard-core
   measure in isolation.
4. `rho` was fixed to 1; exactness there is proved (unit scaling bijection), fine.
5. Quotient precision truncation (`K+2 -> K`) is an approximation of the inverse limit.

## Correct next computation (specified precisely)

Exact finite-precision acceptance of the FULL nonunit-stratum deep test at precision `n`
over the true joint distribution — i.e., direct exact enumeration of the decision problem
the recursion approximates — at increasing `n`. The exact chain machinery in
`experiments/exact_full_precision_acceptance.py` already computes exact finite-`n`
acceptance values; extending those rows to `n = 16` (and extracting the nonunit
conditional) decides empirically whether the true sequence converges toward `9/20` at all,
before any proof-route repair is attempted. Estimated cost: the state space grows as
`2^(3n)`-ish for triples; `n = 16` needs the compressed/Walsh-Hadamard implementation,
hours-scale in C, feasible.

## Boundary

Nothing here weakens Theorem U, the refutations, or the cap. Nothing here yet decides
whether `9/20`/`143/280` are true constants with a broken proof or wrong constants.
