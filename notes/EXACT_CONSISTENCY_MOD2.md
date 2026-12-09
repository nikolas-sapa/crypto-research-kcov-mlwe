# Exact rank-one mod-2 consistency

Status update, post-submission audit: the decision proof is now written in `notes/EXACT_CONSISTENCY_PROOF.md`; constructive witness recovery and exact witness counting are implemented in `src/witness_recovery.py`; affine-hull extraction is implemented as a validated prototype in `src/affine_hull.py`. Sections below that call the solver decision-only or list those extensions as open are historical context.

Original status note: this note records the exact-consistency solver while its proof was still being audited.

## Problem

At ring rank one, the modulus-2 consistency question is:

```text
does there exist z in R_2 such that
    N(z) + sum_i N(b_i + a_i z) = E ?
```

Here `R_2 = F2[X]/(X^n+1)`, `n` is a power of two, and `N(x)=x sigma(x)`. In a real transcript, `z` is the secret parity vector and the equation holds exactly. In the random branch it usually fails.

## Completion

Use the local coordinate `t=X+1`, so

```text
R_2 = F2[t]/(t^n),   sigma(t)=t/(1+t).
```

Define

```text
H = 1 + sum_i N(a_i),
y = sum_i sigma(a_i)b_i,
D = E + sum_i N(b_i),
W = H D + N(y).
```

Then

```text
N(H z + y) + W = H F(z),
```

where `F(z)` is the consistency residual above.

There are three branches.

1. **Unit `H`.** Exact consistency is equivalent to `W` lying in the norm image.
2. **`H=0`.** The equation is affine-linear in `z` and is solved by GF(2) linear algebra.
3. **Nonzero nonunit `H`.** Let `k=v_t(H)`. Lift the completed equation to precision `r=n+k` and solve

```text
N(v)=W,    v-y in H A_r.
```

The lift is not zero-padding. `H,y,D,W` must be recomputed in precision `r` from the original inputs. Reduction from precision `r` to precision `n` is compatible with multiplication and conjugation in the `t` presentation. Naive zero-padding of exponents in the `X` basis is not.

The nonunit branch is the new step. If `H=t^k u` with `u` a unit, the congruence modulo `H` only constrains `v` modulo `t^k`. Working at precision `n+k` leaves enough room for the norm equation at precision `n` after factoring out the valuation of `H`.

## Decision procedure

The norm and constrained-norm tests use the cyclic unit-coordinate representation in `F2[t]/(t^r)`, followed by exact integer lattice membership. The implementation is decision-only: it does not yet output a witness `z`.

Files:

- `src/exact_consistency.py`
- `src/local_units.py`
- `src/norm_membership.py`
- `src/constrained_norm.py`
- `experiments/validate_exact_consistency.py`

## Validation status

Independent brute-force comparisons so far:

| test | cases | mismatches |
|---|---:|---:|
| exhaustive `n=2,m=1` | 64 | 0 |
| exhaustive `n=4,m=1` | 4,096 | 0 |
| randomized `(n,m)=(4,2)` | 100 | 0 |
| randomized `(n,m)=(8,2)` | 100 | 0 |
| project randomized `n=8,m=2` | 300 | 0 |
| earlier subagent suites, several branches and edge cases | 16,080 | 0 |

The nonunit-`H` regressions that the older necessary-only prototype accepted incorrectly are rejected by the exact solver.

Exact consistency accepts every correctly generated real transcript by construction. Distribution measurements from `results/exact_consistency_probe.json`:

| `n` | distribution | random acceptance | advantage |
|---:|---|---:|---:|
| 8 | binary | 0.543 | 0.457 |
| 8 | ternary | 0.551 | 0.449 |
| 8 | rounded Gaussian | 0.553 | 0.447 |
| 8 | zero | 0.735 | 0.265 |
| 16 | binary | 0.521 | 0.479 |
| 16 | ternary | 0.505 | 0.495 |
| 16 | rounded Gaussian | 0.546 | 0.454 |
| 16 | zero | 0.756 | 0.244 |
| 32 | binary | 0.541 | 0.459 |
| 32 | ternary | 0.505 | 0.495 |
| 32 | rounded Gaussian | 0.465 | 0.535 |
| 32 | zero | 0.775 | 0.225 |

These are Monte Carlo measurements, not asymptotic theorems. The zero-noise row is the expected worst-case warning: exact consistency still keeps the parity floor but need not improve it for degenerate covariance distributions.

## Security meaning

If the proof audit holds, the rank-one even-modulus result strengthens from a linear parity test to an exact polynomial-time quadratic consistency test.

The safe statement is:

> exact rank-one modulus-2 quadratic consistency is efficiently decidable; for the tested nondegenerate noise distributions, random transcripts are consistent with probability near one half, giving an advantage near one half.

The unsafe statement would be that the distribution-independent advantage is one half. It is not. Zero and high-nilpotent covariance distributions remain counterexamples. The universal distribution-independent guarantee is still the parity floor `1/4` at rank one.

This is not full key recovery. Small brute-force measurements also show that consistent witnesses are highly nonunique at `n=4,8`. Witness reconstruction may still leak linear constraints or partial parity information, but that is a separate question.

## Open items

1. Finish the adversarial proof audit, especially the cyclic-unit basis and lattice-membership correctness.
2. Prove or disprove the apparent `1/2` limiting random-consistency rate for nondegenerate distributions.
3. Make the solver constructive and measure witness multiplicity/linear leakage.
4. Benchmark optimized large-`n` implementations.
5. Analyze module rank and multi-sample asymptotics.
6. Connect the mod-2 test with the 2-adic filtration without overclaiming: higher precision appears to saturate near the same one-half regime.
