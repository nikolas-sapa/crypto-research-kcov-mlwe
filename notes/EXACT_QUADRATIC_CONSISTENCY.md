# Exact mod-2 quadratic consistency at ring rank one

Status: research prototype with very strong brute-force validation. The precision-lifting algebra has survived independent audit, including exhaustive noncanonical-lift checks. The end-to-end algorithm is still not publication-proved: the cyclic-unit basis, coordinate extraction, constrained-coset reduction, lattice correctness and bit complexity need formal writeup. Input encoding is strict: ring elements must be canonical `n`-bit coefficient masks.

## Derivation

At ring rank one, write the hidden secret as `z` and reduce one or more samples modulo 2:

```text
b_i = a_i z + e_i,   E = N(z) + Σ_i N(e_i),   N(x)=xσ(x).
```

Substituting `e_i=b_i+a_i z` and expanding in characteristic 2 gives

```text
E + Σ_i N(b_i)
  = (1+Σ_i N(a_i))N(z) + zσ(y)+σ(z)y,
```

where

```text
y = Σ_i σ(a_i)b_i.
```

Define

```text
H = 1+Σ_i N(a_i),   D = E+Σ_iN(b_i),
F(z) = H N(z)+zσ(y)+σ(z)y+D,
W = H D+N(y).
```

Because `H` is a sum of norms, `σ(H)=H`. Direct expansion gives the completion identity

```text
N(Hz+y)+W = H F(z).                              (1)
```

Thus real transcripts are always consistent. The exact consistency question is whether any `z` satisfies the public quadratic equation.

## Cases

### Unit `H`

If `H` is a unit, multiplication by `H` is invertible. Then `F(z)=0` is equivalent to

```text
W = N(v),   v=Hz+y.
```

Hence consistency is exactly norm-image membership of `W`.

### Nonzero nonunit `H`

If `H` has positive valuation `k`, the change of variables `v=Hz+y` is not invertible. The correct exact condition is existence of `v` satisfying

```text
N(v)=W,   v-y in H A.
```

The implementation lifts the computation from precision `n` to precision `n+k` and decides this congruence-using local-unit coordinates and exact integer lattice membership.

### Zero `H`

If `H=0`, the quadratic term disappears. Consistency is the affine-linear equation

```text
zσ(y)+σ(z)y = D,
```

decided by ordinary `F2` linear algebra.

## Implementation

Files:

- `src/exact_consistency.py` — completion and branch dispatch;
- `src/norm_membership.py` — norm-image membership;
- `src/constrained_norm.py` — congruence-restricted norm preimages;
- `experiments/validate_exact_consistency.py` — validation and measurements.

## Validation performed

Independent parent-agent audit reruns compared the solver with brute-force existence:

```text
n=4,m=1: 1000 random transcripts, 0 mismatches
n=4,m=2: 1000 random transcripts, 0 mismatches
n=8,m=1:  300 random transcripts, 0 mismatches
n=8,m=2:  300 random transcripts, 0 mismatches
```

The checked-in experiment also reports exhaustive consistency at `n=2,m=1` with 0 mismatches and random brute-force validation at `n=8,m=2` with 0 mismatches.

These are correctness tests of the decision procedure on sampled/exhausted finite cases, not a substitute for a written correctness proof.

## Measured distinguishing behavior

The solver accepts every real transcript. At `m=1`, 1,000 trials per branch for `n=8,16` and 333 for `n=32` gave:

| n | distribution | random acceptance | advantage |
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

Thus exact quadratic consistency explains substantially more leakage than the order-three statistic for nondegenerate distributions. Advantages around `0.45-0.53` are far above the universal parity floor `0.25`.

A parity-bias sweep in `experiments/exact_consistency_bias_probe.py` tested the exact solver at the parity laws induced by narrow and moderate discrete Gaussians. At `n=16,m=1`, even the highly biased `p_odd=0.2129015628` case gave random acceptance `0.511` and advantage `0.489` over 1,000 trials per branch. At `n=16,m=2,4`, measured advantages were approximately `0.53-0.58` across `p_odd=0.2129,0.4152,0.5,2/3`. Because the mod-2 observer sees only coefficient parity, these Bernoulli sweeps exactly represent the corresponding coefficientwise iid integer noise laws at this layer.

## Zero-covariance and multi-sample behavior

Exact enumeration for zero covariance in the random branch gave:

```text
n=1,m=1: 0.75
n=2,m=1: 0.75
n=4,m=1: 0.75
n=4,m=2: 0.65625
```

Monte Carlo with 200 trials per branch gave approximately:

| n | m | distribution | random acceptance | advantage |
|---:|---:|---|---:|---:|
| 8 | 1 | binary | 0.595 | 0.405 |
| 8 | 2 | binary | 0.480 | 0.520 |
| 8 | 3 | binary | 0.440 | 0.560 |
| 16 | 1 | binary | 0.485 | 0.515 |
| 16 | 2 | binary | 0.505 | 0.495 |
| 16 | 3 | binary | 0.465 | 0.535 |
| 8 | 2 | zero | 0.540 | 0.460 |
| 8 | 3 | zero | 0.510 | 0.490 |
| 16 | 2 | zero | 0.500 | 0.500 |
| 16 | 3 | zero | 0.460 | 0.540 |

This is evidence that additional samples amplify nonlinear consistency leakage even in the zero-covariance case. It is not yet a theorem.

## Scope and open problems

1. The solver is a research prototype. Its unit-coordinate lattice machinery needs a formal correctness proof and complexity analysis.
2. Exact consistency is a distribution-independent real-complete test, but its advantage depends on the covariance distribution.
3. At `m=1`, zero covariance gives exact random acceptance `3/4` in tested small dimensions, exactly the parity floor. No strict universal improvement at `m=1` is established.
4. Multi-sample measurements suggest advantage above the floor even for zero covariance, but this is not proved.
5. A distribution-aware solver could use support constraints such as zero error and may be stronger than the universal algebraic test.
6. Module-rank generalization is untested.

## Research significance

This is a major strengthening of the nonlinear investigation. The question is no longer merely whether nonlinear information exists. Exact mod-2 quadratic consistency is efficiently testable in prototype form and captures advantages near one-half for standard nondegenerate toy distributions. The main remaining mathematical tasks are proof, complexity analysis, asymptotic random-pass bounds and module-rank extension.
