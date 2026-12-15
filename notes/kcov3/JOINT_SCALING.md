# Joint (n, m) scaling: monotone squeeze theorem, sharp conjecture, and the remaining obstruction

Date: 2026-12-15. Status: partial theorem + sharp conjecture with exact and Monte Carlo evidence.
This is the last open asymptotic question for exact consistency: acceptance when precision
`n` and sample count `m` grow together.

## 1. Setup

`acc(n, m)` = random-branch acceptance probability of exact quadratic consistency at
precision `n` with `m` samples in the uniform-bit model. Real-branch acceptance is `1`
(a true witness always exists), so the distinguishing advantage of the exact test is
`1 - acc(n, m)`.

Known endpoints (both theorems now):

- fixed `n`, `m -> infinity`: `acc -> floor(n)`, the even-rung six-rung value
  `9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))` with `s = n/2 - 1`;
- fixed `m = 1`, `n -> infinity`: `acc -> 143/280` (unit stratum `4/7`, nonunit `9/20`).

## 2. Theorem (monotone squeeze lower bound — unconditional)

`acc(n, m)` is nonincreasing in `m` (each added sample is an additional constraint on the
same witness `z`, so the acceptance event only shrinks). Therefore for every finite `(n,m)`:

```text
acc(n, m) >= floor(n) > 9/20,
```

and along **every** joint path `(n, m) -> (infinity, infinity)`:

```text
liminf acc(n, m) >= 9/20.
```

**Consequence.** In the uniform-bit model, the exact-consistency test's distinguishing
advantage is asymptotically capped at `11/20` regardless of precision growth or sample
budget. Random-branch acceptance can never be driven below `9/20`. This is a rigorous,
unconditional structural limitation of the exact quadratic-consistency test — and it uses
no unproven input anywhere.

## 3. The squeeze reduction

For the upper side: for any fixed `m0` and all `m >= m0`, `acc(n, m) <= acc(n, m0)`, so
along joint paths with `m -> infinity`, `limsup acc <= invlim(m0)` for every `m0`, where

```text
invlim(m0) := lim_{n -> infinity} acc(n, m0)
```

is the fixed-sample-count inverse limit. Hence:

**Reduction theorem.** If `invlim(m0) -> 9/20` as `m0 -> infinity`, then the joint limit
exists along every path and equals `9/20` exactly. The entire joint-scaling problem reduces
to the one-dimensional convergence of the fixed-sample inverse limits to the relaxation
floor.

## 4. Sharp conjecture

```text
Conjecture J.  invlim(m) is nonincreasing in m and invlim(m) -> 9/20 as m -> infinity.
Equivalently: for every joint path, lim acc(n, m) = 9/20.
```

Evidence:

- `invlim(1) = 143/280 = 0.5107` exactly (theorem), consistent with a decrease toward `0.45`.
- `floor(n)` decreases to `9/20` through `0.594, 0.521, 0.486, 0.468` (exact values), the
  other iterated limit.
- Monte Carlo (hypothesis generation only, explicitly non-theorem; oracle =
  `exact_consistency`, harness `experiments/joint_scaling_mc.py`, artifact
  `results/joint_scaling_mc.json`):

  | n | m=1 | m=2 | m=4 | m=8 | m=16 |
  |---:|---|---|---|---|---|
  | 32 | 0.514 | 0.449 | 0.473 | 0.440 | 0.459 |
  | 64 | 0.515 | 0.429 | 0.426 | 0.465 | 0.448 |

  The `m=1` rows match the theorem value `143/280 = 0.5107` within CI, validating the
  harness. All `m >= 2` rows cluster around `0.45` with overlapping CIs (+-0.025..0.035);
  the drop from `0.51` toward the floor region happens already by `m = 2` within noise.
  Consistent with Conjecture J but far too noisy to resolve the `invlim(m)` curve;
  point estimates slightly below `0.45` are noise within CI, since the squeeze theorem
  bounds every finite `(n,m)` acceptance strictly above `9/20`.

## 5. Named obstruction (why m >= 2 is hard)

The `m = 1` inverse-limit proof reduces acceptance to a single deep norm-form equation and
then exploits the polarization collapse plus fiber transitivity. For `m >= 2` the witness
`z` must satisfy `m` coupled norm equations simultaneously; each equation independently
recenters by polarization, but their valuation strata couple through the shared `z`, and
the stripping recursion becomes a multidimensional descent over the vector of per-sample
depths. The fiber-transitivity argument does not directly transfer because the solution
set is no longer a single norm fiber. This is a genuinely harder algebraic object — the
correct next target is `invlim(2)` exactly, where the two-equation system is the simplest
coupled case.

## 6. The Gram-completion reduction and exact H-spectrum analysis (new)

Structural discovery simplifying the `m`-sample problem: exact consistency does not solve
`m` independent equations. The Gram completion combines samples into one master object
(`src/exact_consistency.py`):

```text
H = 1 ^ N(a_1) ^ ... ^ N(a_m),   y = xor of sigma(a_i) b_i,   D = E ^ xor N(b_i),
W = H D + N(y),
```

and consistency is the same unit/nonunit/affine trichotomy as at `m = 1`. Consequently the
entire `m`-dependence of the random-branch acceptance enters only through the joint
distribution of `(H, y, D, W)` — no new algebraic machinery is needed conceptually.

Exact convolution analysis of the `H` distribution at precision K (xor-convolution of the
exact norm distribution by integer FWHT, `experiments`-side artifact) shows:

- `P(H unit) = 1/2` exactly for every `m` — a trivial but exact invariant (bit-0 of each
  norm is a uniform independent bit).
- the full distribution of `H - 1` is not uniform at finite `m` but converges to Haar
  uniform exponentially fast in `m` (xor-mixing; Fourier coefficients of the exact norm
  distribution have magnitudes `<` the zero mode, so their `m`-th powers decay
  geometrically). This is the exact mechanism behind the stationary floor being a limit in
  `m`, and it structurally supports rapid convergence of `invlim(m)` toward the floor.
- valuation spectra evolve with `m`; an earlier readout suggesting exact spectral
  invariance for `m >= 2` was a rounding artifact and is retracted.

What remains for a full solution: the joint distribution of `(H, y, D, W)` — especially
the covariance of `H` with `y` induced by shared `a_i` — and the inversion of the
scrambled-model recursion for general `m`. The single hardest concrete subproblem remains
`invlim(2)` exactly, now reduced to a two-sample joint digit-distribution analysis rather
than a coupled-equation solver.

## 7. Boundaries

- Uniform-bit model, rank one. No key recovery or deployed-scheme implications.
- Monte Carlo rows are hypothesis generation only; the squeeze lower bound and the
  reduction are theorems.
