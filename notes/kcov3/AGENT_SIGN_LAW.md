# Exact sign law for the inner exponential sum

**Verdict:** general exact law found. It is not always one digit of `qmul(lx,ly)` plus linear terms. The exact quadratic part is a high-order block of full carryless-product digits, with coefficients given by a reversed inverse power series determined by the lower digits of `chiD`. At L3 this law matches every nonzero lambda for every `chiD=1..7` with zero mismatches. The same exact integer-value law also matches exhaustively at L4 and L5.

Machine-readable data: `results/agent_sign_law.json`.

## Notation and controls

Tables below have rows indexed by `lx=0,1,2,3` and columns indexed by `ly=0,1,2,3`. Entries are sign only: `+` means positive, `-` negative, `0` zero. For a character with top digit `top=t`, every nonzero entry in the table has exact magnitude `2^(2L-top)`; at L3 these magnitudes are 64, 32, and 16 for `t=0,1,2` respectively.

`q<n>` means digit `n` of the full carryless product of the lambda bit vectors:

```text
q<n> = XOR_{i+j=n} lx_i ly_j.
```

Equivalently, `q<n>` is bit `n` of `qmul(lx,ly,W)` for any output width `W>n`. This width point matters: lower `chiD` digits select boundary digits such as `q2` at `t=2`, which are erased if the product is truncated to width 2.

Controls reproduced exactly:

- `chiD=4`: `f = q1 ^ ly0`, 0 mismatches on all 16 nonzero lambdas.
- `chiD=2`: position-0 box rows `++/-+`; exact affine-free form `f = q0 ^ lx0 = lx0 ^ lx0.ly0`, 0 mismatches on all 4 nonzero lambdas.
- `chiD=6`: rows `-++-/-+-+/++++/++--`, exactly as specified.

## Exhaustive L3 sign tables

### chiD=1, top=0, magnitude 64

```text
0000
+000
0000
0000
```

Linear degenerate case: nonzero only at `(lx,ly)=(1,0)`, with positive sign.

### chiD=2, top=1, magnitude 32

```text
++00
-+00
0000
0000
```

### chiD=3, top=1, magnitude 32

```text
-+00
++00
0000
0000
```

### chiD=4, top=2, magnitude 16

```text
+-+-
+--+
++++
++--
```

### chiD=5, top=2, magnitude 16

```text
+--+
+-+-
++--
++++
```

### chiD=6, top=2, magnitude 16

```text
-++-
-+-+
++++
++--
```

### chiD=7, top=2, magnitude 16

```text
-+-+
-++-
++--
++++
```

## Exact decoded exponents at L3

Write `S = (-1)^f 2^(2L-top)`. The canonical digit expansions are:

| chiD | exact exponent `f` |
|---:|---|
| 1 | linear degenerate case, positive at `(1,0)` |
| 2 | `q0 ^ lx0` |
| 3 | `q0 ^ lx0 ^ ly0 ^ 1` |
| 4 | `q1 ^ ly0` |
| 5 | `q1 ^ ly0 ^ ly1` |
| 6 | `q1 ^ q2 ^ lx1 ^ ly0 ^ ly1 ^ 1` |
| 7 | `q1 ^ q2 ^ lx1 ^ ly0 ^ 1` |

The important obstruction is already visible: `chiD=6,7` require the two-digit block `q1 ^ q2`. No single product digit can represent them.

## Systematic single-product-digit fit audit

The requested narrow family was tested exhaustively on nonzero lambdas:

```text
f = q<j> XOR (subset of lx0,lx1,ly0,ly1)
```

Two product-width versions were tested: the truncated width-2 product (`j=0,1`) and the full 2-bit input product (`j=0,1,2`). The exact-fit verdicts are identical. An affine constant was also tested separately.

Best mismatch counts and exact-fit counts:

| chiD | strict linear, best bad / exact fits | affine allowed, best bad / exact fits | interpretation |
|---:|---|---|---|
| 1 | 0 / many degenerate | 0 / many degenerate | one-point support, no evidentiary value |
| 2 | 0 / 4 equivalent | 0 / 4 equivalent | canonical `q0 ^ lx0` |
| 3 | 1 / 0 | 0 / 4 equivalent | strict linear fails; needs constant `1` |
| 4 | 0 / 1 | 0 / 1 | unique `q1 ^ ly0` |
| 5 | 0 / 1 | 0 / 1 | unique `q1 ^ ly0 ^ ly1` |
| 6 | 4 / 0 | 4 / 0 | no single-digit affine fit |
| 7 | 4 / 0 | 4 / 0 | no single-digit affine fit |

The counts of equivalent fits for `chiD=1,2,3` are inflated because unsupported lambda bits are fixed at zero on the support. The important exact verdicts are the zero/nonzero exact-fit entries and the canonical representatives above.

Therefore the narrow hypothesis is false in two distinct ways:

1. affine constants are sometimes forced (`chiD=3,6,7`);
2. a single product digit is insufficient even after allowing constants (`chiD=6,7`, minimum 4 mismatches out of 16).

## Exact general law

This is a derivation, not only a numerical fit.

Let `d_s` be bit `s` of `chiD`, and let `x_i,y_i` be the bits of `bx,by`. Define the convolution digit

```text
c_k(x,y) = XOR_{i+j=k} x_i y_j,    c_{-1}=0.
```

Because carryless squaring is linear digitwise over F2,

```text
(pnorm)_{2i}   = x_i XOR c_{2i-1}(x,y)
(pnorm)_{2i+1} = y_i XOR c_{2i}(x,y).
```

Hence the exponent is a bilinear/linear Boolean form

```text
E = x^T A y XOR u.x XOR v.y
```

where, before reduction,

```text
A_ij = d_{i+j+1}
u_i  = d_{2i}   XOR lx_i
v_i  = d_{2i+1} XOR ly_i
```

with nonexistent digits read as zero. Summing over `y` gives exact linear cancellation:

```text
S = 2^L sum_{x : A x = v} (-1)^{u.x}.
```

For a character whose highest nonzero position at least 1 is `top=t`, the only nonzero principal block of `A` is the invertible anti-triangular Hankel matrix `A_t` of size `t`. Reversing its columns gives an upper-triangular Toeplitz matrix whose first row is

```text
(1, d_{t-1}, d_{t-2}, ..., d_1).
```

Equivalently define the F2 polynomial

```text
c(z) = 1 + d_{t-1} z + d_{t-2} z^2 + ... + d_1 z^{t-1}
```

and its inverse series truncated at order `t`:

```text
r(z) c(z) = 1 mod z^t,     r(z)=r0+r1 z+...+r_{t-1} z^{t-1}.
```

Equivalently, all operations in F2,

```text
r0 = 1,
r_n = XOR_{k=1}^n d_{t-k} r_{n-k}     for 1 <= n < t.
```

Then `B=A_t^{-1}` is the Hankel matrix

```text
B_ij = r_{i+j-(t-1)}   if i+j >= t-1,
B_ij = 0               otherwise.
```

Define digitwise linear offset vectors for `0 <= i < t`:

```text
alpha_i = d_{2i}
beta_i  = d_{2i+1}
```

again reading digits above `t` as zero. On the nonzero support, the exact sign exponent is

```text
f = (lx + alpha)^T B (ly + beta)          over F2,
S = (-1)^f 2^(2L-t).
```

Expanded into carryless-product digits, this is

```text
f = XOR_{h=0}^{t-1} r_h q<t-1+h>
    XOR lx^T B beta
    XOR alpha^T B ly
    XOR alpha^T B beta.
```

Equivalently, without matrix notation, write

```text
f = XOR_{h=0}^{t-1} r_h q<t-1+h>
    XOR (XOR_i X_i lx_i)
    XOR (XOR_j Y_j ly_j)
    XOR C
```

where every sum is over F2 and

```text
X_i = XOR_{j : i+j >= t-1} r_{i+j-(t-1)} beta_j
Y_j = XOR_{i : i+j >= t-1} r_{i+j-(t-1)} alpha_i
C   = XOR_{i,j : i+j >= t-1} r_{i+j-(t-1)} alpha_i beta_j.
```

This is the precise digitwise F2 law. The product digits are full, untruncated convolution digits. The leading digit `q<t-1>` always occurs because `r0=1`; lower `chiD` digits can activate higher boundary digits through the inverse series `r`.

### Pure-top corollary

For a pure leading character `chiD=2^t`, all lower inverse coefficients vanish, so only `q<t-1>` remains. The leading digit inside `alpha` or `beta` gives the linear term:

```text
t = 2m   (even):  f = q<2m-1> XOR ly<m-1>
t = 2m+1 (odd):   f = q<2m>   XOR lx<m>
```

Checks:

- `t=1`: `q0 ^ lx0`
- `t=2`: `q1 ^ ly0`
- `t=3`: `q2 ^ lx1`
- `t=4`: `q3 ^ ly1`

The alternation is exact, not accidental.

### Why chiD=6,7 resist the narrow family

At `t=2`,

```text
c(z)=1+d1 z.
```

If `d1=1`, then modulo `z^2`,

```text
r(z)=(1+z)^{-1}=1+z,
```

so the quadratic block becomes `r0 q1 ^ r1 q2 = q1 ^ q2`. Thus `chiD=6,7` intrinsically require boundary digit `q2`. A width-2 truncation of `qmul(lx,ly,2)` deletes this digit.

## Hostile validation

The inverse-Hankel law was compared against direct brute-force evaluation of the original nested sum, comparing the exact integer value of `S`, not just its sign.

| precision | scope | characters tested | nonzero lambdas | exact-value mismatches |
|---:|---|---:|---:|---:|
| L3 | every `chiD=1..7`, every `(lx,ly)` in the full 4x4 box | 112 | 73 | 0 |
| L4 | every `chiD=1..15`, every `(lx,ly)` in the full 8x8 box | 960 | 585 | 0 |
| L5 | every `chiD=1..31`, every `(lx,ly)` in the full 16x16 box | 7936 | 4681 | 0 |

Thus the requested hostile L3 check is exact: **0 mismatches on all 73 nonzero lambdas**. The stronger exact-value exhaustive checks at L4/L5 are also clean.

## L4 chiD=8 spot check

`chiD=8` is pure `top=3`. The correct pure-top corollary is

```text
f = q2 ^ lx1,
```

not `q2 ^ ly0`. Full 8x8 sign table, rows `lx=0..7`, columns `ly=0..7`; every nonzero entry has magnitude `2^(8-3)=32`:

```text
++++++++
++++----
--++--++
--++++--
+-+-+-+-
+-+--+-+
-++--++-
-++-+--+
```

Validation:

- `q2 ^ lx1`: **0 mismatches out of 64**.
- naive extrapolation `q2 ^ ly0`: **32 mismatches out of 64**.
- exhaustive strict single-digit width-3 fit over all linear subsets: unique exact fit, product digit 2 plus `lx1`.

This is an important hostile control: the L3 `chiD=4` linear term `ly0` does not copy mechanically to higher odd top positions. The parity-correct pure-top law is required.

## Final assessment

Positive deliverable: the exact sign law is the inverse-Hankel law above. It explains every L3 table, predicts the L4 pure-top table exactly, and is exhaustively exact for all characters through L5.

Negative deliverable: the narrower hypothesis `one qmul digit XOR linear terms` is not the general mechanism. At L3 it fails strictly for `chiD=3`, and fails even affinely for `chiD=6,7` with a minimum of 4/16 mismatches. The missing ingredients are affine completion by the even/odd digit offsets and the higher full-product boundary digits selected by the inverse series.
