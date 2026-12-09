# Module-rank behavior of mod-2 consistency

Status: exact small-dimension analysis plus high-precision Monte Carlo. No efficient general module-rank quadratic solver is currently claimed.

## Main conclusion

Rank one is structurally exceptional. The strong nonlinear exact-consistency effect does not transfer directly to higher module rank.

The reason is dimensional. Every norm lies in an `n/2`-dimensional GF(2) subspace of symmetric ring elements with vanishing central coefficient. Exact consistency therefore gives at most `n/2` Boolean quadratic equations, while the number of free secret coefficient variables grows like `nd`. Only `n/2-1` equations are nonlinear; one is the known augmentation equation.

## Small-dimension findings

- Rank one: nonlinear excess over parity grows with samples. Exact `n=4` excess rises from `0.109375` at `m=1` to `0.1555175781` at `m=4`. At `n=8,m=4` it is about `0.2637`; at `n=16,m=4`, Monte Carlo gives about `0.298`.
- Rank one, worst fixed covariance coset: excess is zero at `m=1`, but positive from `m=2` in exact small cases. This is the most important multi-sample robustness signal.
- Rank two: a small uniform-bit residue survives. Exact rectangular `m=1` excess is `0.0234375` at `n=4` and `0.0253887177` at `n=8`. This is real but small, and fixed-coset cases still saturate the parity cap, so it is not a worst-case improvement.
- Rank three or higher: rectangular `m=1` consistency is essentially parity in the tested model. At `n=8,d=3`, 100,000 of 100,000 sampled publics were parity-maximal. Residual effects for `m>1` are only about `7e-4` and unresolved asymptotically.

## Interpretation

The sharp decomposition is by the all-ones parity gate `G`:

```text
excess = (1-2^-d)(1-p0) + 2^-d(1/2-p1),
```

where `p0` is consistency outside the gate and `p1` inside it. At rank three/four for rectangular `m=1`, measurements have `p0=1` and `p1=1/2`, hence zero nonlinear excess. At rank two, `p1=1/2` but `p0<1`; all excess comes from the ungated branch.

## Safe paper claim

> The exact nonlinear phenomenon is primarily a rank-one and small-rank effect. Multi-sample rank one is the important positive regime. Rank two retains a small uniform-bit residue, while rank three and higher are close to the parity-only boundary in current experiments. No efficient module-rank exact-consistency algorithm is claimed.

Primary open problem: representation theory of the module Hermitian quadratic form over `F2[X]/(X^n+1)`, especially whether rectangular rank-three universality and the rank-two scaling residue are theorems rather than small-dimension phenomena.

## Hermitian completion update

The module system can be written as

```text
F(z)=z^dagger H z+z^dagger r+r^dagger z+D,   H=I+A^dagger A, r=A^dagger b.
```

Matrix completion generalizes. In the invertible-`H` case, exact consistency becomes a Hermitian representation problem. A new representation theorem, currently expert-proof-outline rather than fully audited paper proof, says nonalternating invertible forms represent all of `V`, while alternating forms represent exactly the zero-augmentation subspace. Thus the invertible-Gram stratum is polynomial-time decidable.

For singular `H`, the adjugate identity uses `det H` as the correct scalar multiplier and precision lifting can sometimes help. No complete polynomial-time singular-Gram solver is known. This is the remaining algorithmic obstruction.

Exact stratification confirms the collapse mechanism: at `n=8,d=2,m=1`, all nonlinear excess comes from singular-determinant publics. Unit-determinant publics sit exactly at the conditional parity ceiling.
