# Sign-weighted constraint sums: exact decoded law

Date: 2026-12-16. Status: exact finite algebra decoded at the chiD=0 layer; L3 exhaustive control and extension complete. Machine-readable companion: `results/agent_sign_weighted.json`.

Extraction provenance: digit extraction was copied from `experiments/verify_rank_law.py` (`qmul/psig/pmul`, `lam_rows`) and checked against the independent direct `lambda(a)` extraction in `experiments/verify_composition.py` (`digit_matrix`, `lam_of`). No floating point or sampling is involved.

## Encoding

Write the interlaced digit sequence of `a=(x,y)` as

```text
v_(2i)   = x_i
v_(2i+1) = y_i        (0 <= i < L)
```

For a nonzero witness character `(chiA,chiB)`, define its interlaced height

```text
r = 1 + max({2i   : chiA has digit i} union
             {2i+1 : chiB has digit i})
```

If `t` is the top q-position and `b=1` when only chiA occurs at `t`, `b=2` when chiB occurs at `t`, this is exactly the artifacted rank law

```text
r = 2t + b.
```

The constraint system is homogeneous, so its solution set is a linear subspace (not merely a nontrivial affine coset). Exact row reduction gives the stronger coordinate law

```text
lambda(a)=0   iff   v_0 = v_1 = ... = v_(r-1) = 0.
```

Thus the solution space depends only on the interlaced height `r`; all lower witness digits of `(chiA,chiB)` are invisible after triangular elimination. This coordinate strengthening was verified for every nonzero witness character at L3 through L8 (zero exceptions).

Mechanism of the cutoff: `lambda(a)` is the coefficient vector of the linear functional `b -> chi.(sigma(a)b)`. The interlaced height of chi is `r`, so its top digit is `r-1`. Pair multiplication is valuation-triangular in these coordinates: the first nonzero interlaced digit of a product is the product of the two leading digits. If the leading digit of `sigma(a)` is at position `s<r`, choose the b digit at position `r-1-s`; the leading contribution lands exactly on the top chi digit and cannot be cancelled by higher digits (they would need negative b positions). Hence some lambda coefficient is nonzero. If `s>=r`, every product digit below position r vanishes and the functional is identically zero. Finally `psig(x,y)=(x+q y,y)` is triangular and preserves the first nonzero interlaced digit, so the same cutoff applies to the original digits of `a`. This is the valuation form of the triangular rank-law proof sketch; the line-by-line transcription remains a proof-writing obligation, but the finite coordinate statement itself is exact in the exhaustions reported here.

## Control reproduction at L3

Direct brute-force enumeration of `lambda(a)==(0,0)`, independent of the nullspace solver, reproduces the supplied control exactly:

```text
(chiA,chiB)  solutions  SS(chiH), chiH=0..7
(1,0)        32         [32, 32, 0, 0, 16, 16, -16, -16]
(0,1)        16         [16, 16, 16, 16, 0, 0, 0, 0]
(1,1)        16         [16, 16, 16, 16, 0, 0, 0, 0]
(2,0)         8         [8, 8, 8, 8, 8, 8, 8, 8]
```

## Exhaustive L3 table: all nonzero witness characters

Entries are exact integers. `dim` is the dimension of the constraint solution space in the six digit variables of `a`, and `N` is its cardinality.

```text
(chiA,chiB)  r  dim   N    pnorm=0?  SS(chiH), chiH=0..7
(0,1)        2   4   16    no        [16, 16, 16, 16, 0, 0, 0, 0]
(0,2)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(0,3)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(1,0)        1   5   32    no        [32, 32, 0, 0, 16, 16, -16, -16]
(1,1)        2   4   16    no        [16, 16, 16, 16, 0, 0, 0, 0]
(1,2)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(1,3)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(2,0)        3   3    8    yes       [8, 8, 8, 8, 8, 8, 8, 8]
(2,1)        3   3    8    yes       [8, 8, 8, 8, 8, 8, 8, 8]
(2,2)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(2,3)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(3,0)        3   3    8    yes       [8, 8, 8, 8, 8, 8, 8, 8]
(3,1)        3   3    8    yes       [8, 8, 8, 8, 8, 8, 8, 8]
(3,2)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
(3,3)        4   2    4    yes       [4, 4, 4, 4, 4, 4, 4, 4]
```

Aggregate over the 120 `(constraint,chiH)` entries: 106 are full positive, 10 are zero, and 4 have half magnitude (2 positive, 2 negative).

## Exact algebraic normal form of pnorm

The digitwise norm has the exact interlaced form, for every output position `n<L`:

```text
N_n(a) = v_n  xor  XOR_{i+j=2n-1, i<j} v_i v_j.
```

Derivation: `N=x^2+qxy+qy^2=x^2+q y(x+y)`. In characteristic two, the linear terms from `x^2` and `q y^2` are exactly `v_n` (the x term for even n, the y term for odd n). The cross convolution `qxy` at position n consists of products `y_a x_b` with `a+b=n-1`. In interlaced indices these are exactly the unordered pairs `(2a+1,2b)` summing to `2n-1`; since the sum is odd, every unordered pair has one odd and one even index and occurs once. This identity was also audited exhaustively for all `(x,y)` at L2 through L7: zero bad digit entries.

## Decoded sign law

Let the constraint height/rank be `r`, let `N=2^(2L-r)` be the number of constraint solutions, and for nonzero chiH let `p=top(chiH)` be its highest digit position. Then the exact finite law is

```text
SS(chiH) = +2^(2L-r)                         if chiH=0 or p < r
SS(chiH) = 0                                 if p = r
SS(chiH) = (-1)^(chiH_(p-1)) 2^(2L-p)        if p > r.
```

Equivalently, writing `D=p-r` in the last case,

```text
|SS| = N / 2^D,
```

because `2^(2L-r) / 2^(p-r) = 2^(2L-p)`. The magnitude in the nondegenerate branch is therefore independent of the constraint rank; the rank only determines where the constant/zero/nonzero transition occurs.

At L3 this compressed law is the entire table:

```text
r=1, N=32: p<1 full; p=1 zero; p=2 half, sign bit chiH_1
r=2, N=16: p<2 full; p=2 zero
r>=3:      every available p<=2 is below r, hence full
```

The half magnitude seen at L3 is only the first rung of the general geometric law: there the largest possible positive distance is `D=p-r=1`. At L4 the `D=2` branch appears with quarter magnitude, and in general the ratio is `2^(-D)`.

### Why the cascade closes

On the constraint space put `u_i=v_(r+i)`. The norm digits become a shifted staircase:

```text
N_r     = u0
N_(r+1) = u1 + u0 u1
N_(r+2) = u2 + u0 u3 + u1 u2
N_(r+3) = u3 + u0 u5 + u1 u4 + u2 u3
...
N_(r+d) = u_d + XOR_(i+j=2d-1, i<j) u_i u_j.
```

For `D=p-r>=1`, write `c_d=chiH_(r+d)`, so `c_D=1`. All cascade variables `u0,...,u_(2D-1)` exist inside the finite constraint space: the final index margin is `(2L-r-1)-(2D-1)=2(L-p)+r>0`. Variables above that range do not enter the weighted exponent and factor out. The base case `D=1` is directly

```text
c0 u0 + u1 + u0 u1 = c0 u0 + u1(1+u0),
```

whose two-variable sum is `2(-1)^c0`. For `D>=2`, the highest variable `u_(2D-1)` occurs only in the top quadratic monomial `u0 u_(2D-1)`; summing it forces `u0=0`. Descending the high variables then successively forces `u1,...,u_(D-2)=0`; their occurrences in lower quadratic digits are killed by the variables already forced to zero. What remains is the same two-variable form in `u0'=u_(D-1)` and `u1'=u_D`:

```text
c_(D-1) u_(D-1) + u_D + u_(D-1) u_D
= c_(D-1) u0' + u1'(1+u0'),
```

whose sum is `2(-1)^(c_(D-1))`. The `D-1` preceding high-variable sums contribute the remaining factor `2^(D-1)`, so the active quadratic sum has magnitude `2^D` on `2D` active variables and the full constrained sum has magnitude `2^(2L-r-D)=2^(2L-p)`. The sign is exactly the digit immediately below the top chiH position; still lower digits drop out in the forced-zero cascade.

This is the same sign recursion as the scalar norm Fourier spectrum, shifted by the constraint height `r`. For `r=0` it reduces to the unnormalized scalar law: height zero is balanced, and height `p>=1` has signed magnitude `2^(2L-p)`.

## Vanishing criterion for pnorm

The exact width-boundary criterion is

```text
pnorm(a) is identically zero on the constraint space
iff
r >= L.
```

Reason: all norm digits below position `r` vanish on the constraint space, while if `r<L`, digit `N_r` is the nonzero free linear variable `u0`.

At L3 this means `r=3` or `r=4`, equivalently the top witness position is 1 (either `chiA` or `chiB` contains the position-1 digit). Hence the vanishing set is not just `(2,0)`; it is the 12 characters

```text
(0,2), (0,3), (1,2), (1,3),
(2,0), (2,1), (2,2), (2,3),
(3,0), (3,1), (3,2), (3,3).
```

The count is exact generally:

```text
#{constraint characters of height r} = 2^(r-1)
#vanishing at precision L = sum_(r=L)^(2L-2) 2^(r-1)
                         = 2^(2L-2) - 2^(L-1).
```

Observed counts match exactly: L3 12/15, L4 56/63, L5 240/255, L6 992/1023, L7 4032/4095, L8 16256/16383.

This vanishing is a finite-width boundary phenomenon, not an intrinsic property of the witness character. Example: `(2,0)` has r=3. At L3 all sign sums are `+8`, but at L4 its row is `[32 x8, 0 x8]`; the newly present norm digit 3 is linear and balances the sum. At still larger width the higher staircase branches appear.

## L4 spot checks and cross-precision validation

Representative exact L4 rows, `chiH=0..15`:

```text
(chiA,chiB)  r    N    SS(chiH)
(1,0)        1  128    [128, 128, 0, 0, 64, 64, -64, -64,
                        32, 32, 32, 32, -32, -32, -32, -32]
(0,1)        2   64    [64, 64, 64, 64, 0, 0, 0, 0,
                        32, 32, 32, 32, -32, -32, -32, -32]
(2,0)        3   32    [32 x8, 0 x8]
(0,2)        4   16    [16 x16]
(4,0)        5    8    [8 x16]
```

These are not merely spot checks: the decoded law was tested exhaustively for every nonzero `(chiA,chiB)` and every chiH at L3 through L8.

```text
L   nonzero constraints   chiH values   pairs tested   mismatches   coordinate-space exceptions
3                 15             8            120              0          0
4                 63            16          1,008              0          0
5                255            32          8,160              0          0
6              1,023            64         65,472              0          0
7              4,095           128        524,160              0          0
8             16,383           256      4,194,048              0          0
total                                      4,792,968           0          0
```

The optimized cached extraction used for L6-L8 was checked row-for-row against the verbatim extraction at L3, L4, and L5 with zero differences.

## Hypothesis verdicts

1. **Constant below a threshold: confirmed, with threshold `r`.** `SS` is full positive exactly when all chiH digits lie below the constraint height `r` (including the trivial character). If `r>=L`, this includes every available chiH.
2. **Threshold is rank: confirmed and sharpened.** The relevant rank is not merely the q-top `t`; it is the interlaced height `r=2t+b`. At top `t=0`, `(1,0)` has threshold 1 while `(0,1)` and `(1,1)` have threshold 2, so a top-only threshold is impossible.
3. **Digit-parity sign flips: confirmed only in a narrow form.** In the nonzero Gauss branch the sign is `(-1)^(chiH_(p-1))`, where `p` is the top chiH digit. Lower digits other than `p-1` are irrelevant. Total parity is false: at L3 for r=1, chiH=4 gives `+16` while chiH=6 gives `-16`, despite chiH=6 having even total parity.

## Negative knowledge / dead ends

- **Top-position-only classification is dead.** Same witness top position can have different thresholds because the chiB digit at the top adds one more interlaced height.
- **Total-parity or weight-of-chiH sign laws are dead.** The sign depends only on the digit immediately below the top chiH digit; bit 0 and lower bits are spectators.
- **Treating `(2,0)` as intrinsically norm-killing is dead.** Its L3 vanishing is the `r>=L` boundary case. At L4 the same character has balanced sign sums for chiH 8..15.
- **A width-independent vanishing classification is dead.** The vanishing threshold moves with L as `r>=L`; ranks that vanish at one width become nonzero once the corresponding norm digit enters the precision window.
- **Affine-translate explanations were unnecessary.** The lambda system is homogeneous; row reduction gives a coordinate linear subspace. There is no affine shift contribution hidden in the sign sums.
- **Lower witness digits do not perturb the constraint space.** Any decoding that sums contributions over lower `(chiA,chiB)` digits repeats the already-refuted additive-rank mistake; only the interlaced maximum survives.

## Boundary

This is finite-precision exact algebra for the chiD=0 composition layer in the rank-one xor-digit model. It does not yet address the joint `chiD!=0` box constraints, orbit-sum assembly, key recovery, plaintext recovery, deployed-scheme impact, or any contradiction of standard lattice assumptions.
