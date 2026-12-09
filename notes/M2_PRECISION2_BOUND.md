# Universal two-sample improvement at precision two

Status: machine-checked finite theorem. The exact finite table has been corrected after independent enumeration; an earlier draft case split was not correct, although its maximum value was correct.

## Statement

Let `n>=4` be a power of two and consider exactly `m=2` rank-one samples. For every distribution of the covariance `E`, the random-branch acceptance probability of exact mod-2 quadratic consistency is at most

```text
21/32.
```

Real transcripts are accepted with probability one. Consequently the exact-consistency distinguisher at `m=2` has advantage at least

```text
1 - 21/32 = 11/32
```

for every secret/error covariance distribution and every power-of-two `n>=4`.

## Reduction to precision four

Work in the local coordinate `t=X+1`. If a witness exists at precision `n>=4`, reduction modulo `t^4` gives a witness at precision four. At precision four,

```text
v=t sigma(t)=t^2/(1+t)=t^2+t^3,
```

and the norm formula

```text
N(f+tg)=f^2+vfg+vg^2
```

shows that every sum of norms lies in the two-dimensional subring

```text
B=F2[v]/(v^2).
```

Thus every exact covariance reduction lies in `B`, and targets outside `B` are inconsistent. Inside `B`, every covariance class is uniquely `e0+e1 v` with `e0,e1 in F2`. For a fixed reduced covariance class, the reduced public vectors remain uniform. It therefore suffices to compute the exact acceptance count over all

```text
2^(4*4)=65,536
```

two-sample public transcripts `(a1,b1,a2,b2)` at precision four.

## Exact finite table

Independent brute-force enumeration gives:

| `(e0,e1)` | `E` in `t` coordinates | accepting publics | rate |
|---|---:|---:|---:|
| `(0,0)` | `0` | `43,008/65,536` | `21/32` |
| `(0,1)` | `v=t^2+t^3` | `43,008/65,536` | `21/32` |
| `(1,0)` | `1` | `40,960/65,536` | `5/8` |
| `(1,1)` | `1+v` | `28,672/65,536` | `7/16` |

The maximum is exactly `21/32`, proving the conditional random-pass bound. This is tight: the zero-covariance class attains it.

## Verification artifact

The enumeration covers all 16 reduced target masks. The four `B` classes above are the only classes with nonzero acceptance; the other 12 classes have zero accepting publics. The enumeration is implemented independently of the lattice-based exact-consistency solver in:

```text
experiments/validate_m2_precision2.py
results/m2_precision2_bound.json
```

The enumeration uses direct multiplication and norm tables in `F2[t]/(t^4)` only. It does not use Hermite normal forms, lattice membership, or the solver being validated.

## Consequence and boundary

This is the first established distribution-independent strict improvement over the universal parity floor `1/4`. It applies exactly at `m=2`.

It does not yet imply the same bound for `m>2`, does not give key recovery, and does not determine the asymptotic random-pass probability for nondegenerate covariance distributions. The precision-two table is a worst-case upper bound; actual random acceptance can be lower.
