# Joint (n, m) scaling: squeeze theorem and proved inverse-limit floor

Date: 2026-12-15. Revised: 2026-12-16 after `JOINT_FOURIER_MIXING.md`.
Status: **joint asymptotic convergence theorem proved** in the independent-covariance
uniform-bit rank-one model. The exact finite value `invlim(2)` remains a separate open
question.

## 1. Setup

`acc(n, m)` is random-branch acceptance probability of exact quadratic consistency at
precision `n` with `m` samples in the uniform-bit model. Real-branch acceptance is `1`
(a true witness always exists), so the distinguishing advantage of the exact test is
`1 - acc(n, m)`.

Endpoint theorems:

- fixed `n`, `m -> infinity`: `acc -> floor(n)`, the even-rung six-rung value
  `9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))` with `s = n/2 - 1`;
- fixed `m = 1`, `n -> infinity`: unit stratum `4/7`, nonunit stratum `3923/8680`,
  total `1269/2480`. The superseded candidates `9/20` and `143/280` are not inverse-limit
  constants.

## 2. Theorem (monotone squeeze lower bound — unconditional)

`acc(n, m)` is nonincreasing in `m` (each added sample is an additional constraint on the
same witness `z`, so the acceptance event only shrinks). Therefore for every finite `(n,m)`:

```text
acc(n, m) >= floor(n) > 9/20,
```

and along every joint path `(n, m) -> (infinity, infinity)`:

```text
liminf acc(n, m) >= 9/20.
```

**Consequence.** In the uniform-bit model, the exact-consistency test's distinguishing
advantage is asymptotically capped at `11/20` regardless of precision growth or sample
budget. Random-branch acceptance can never be driven below `9/20`.

## 3. The squeeze reduction

For the upper side: for any fixed `m0` and all `m >= m0`, `acc(n, m) <= acc(n, m0)`, so
along joint paths with `m -> infinity`, `limsup acc <= invlim(m0)` for every `m0`, where

```text
invlim(m0) := lim_{n -> infinity} acc(n, m0)
```

is the fixed-sample-count inverse limit. Hence the entire joint-scaling problem reduces to
the one-dimensional convergence of `invlim(m0)` to the relaxation floor.

## 4. Proved convergence: former Conjecture J

`notes/kcov3/JOINT_FOURIER_MIXING.md` proves precision-uniform Fourier mixing of the full
joint Gram state. Its consequence is

```text
lim_{m -> infinity} invlim(m) = 9/20.
```

Adding a sample only adds constraints, so `invlim(m)` is nonincreasing. Therefore the
former Conjecture J is now a theorem in the stated model:

```text
along every joint path (n,m) -> (infinity,infinity),
lim acc(n,m) = 9/20.
```

The proof mechanism is not marginal mixing of `H` alone. It uses Boolean quadratic
polar ranks for the complete increment `(N(a), sigma(a)b, N(b))`, a height-wise Fourier
tail bound uniform in q-adic precision, and the exact identification of uniform Gram-state
acceptance with the six-rung stationary count.

Artifacts:

- `results/joint_fourier_mixing.json` (`all_pass: true`);
- hostile memo `notes/kcov3/JOINT_FOURIER_MIXING_HOSTILE_VERIFICATION.md`.

## 5. What remains open

The asymptotic convergence theorem does **not** determine the exact fixed-sample constant
`invlim(2)`. Exact finite evidence through `K=9` still supports the sharp conjecture

```text
invlim(2) is open (current sharp conditional candidate: 9088/19685, not 9/20),
```

but this is not proved. The difficulty is the precise finite coupling of `(H,y,D)` at
fixed small `m`; the Fourier theorem gives uniform convergence as `m` grows, not the exact
value at `m=2`.

Monte Carlo rows previously used as hypothesis generation remain non-load-bearing. Exact
finite evidence for `invlim(2)` is in `results/invlim2_exact.json` and
`notes/kcov3/KCOV_IV_INVLIM2_ATTACK.md`.

## 6. Boundaries

- Uniform-bit rank-one model with covariance independent of sample increments.
- No key recovery, plaintext recovery, deployed-scheme attack, or contradiction of lattice
  assumptions is claimed.
- The theorem is asymptotic. It does not give sharp finite-sample security constants or
  optimized mixing rates at small `m`.
