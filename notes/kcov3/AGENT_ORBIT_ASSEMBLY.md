# Agent orbit assembly, precision 4

Exact investigation of `work/dist4_measure.pkl`. Machine-readable data, including all 286 subset scans and all 1024 correct-orbit character coefficients/factors, is in `results/agent_orbit.json`.

## Verdict

- Controls pass exactly: total mass `2^56`, base coefficient at `chi(D-top)=bit13` is `+2^41`, and every single-bit variation agrees with the supplied table.
- The structurally correct annihilator orbit has free character positions
  `F* = {0,1,2,4,5,7,8,10,11,12}`. Its 1024-character raw sum is exactly
  `140737488355328 = +2^47`.
- Dividing by the orbit size `1024 = 2^10` gives exactly `137438953472 = +2^37`, reproducing the established bookkeeping.
- Independent mass-domain control: the through-zero signed cylinder mass is exactly `+2^37`; multiplication by `2^10` gives the same raw orbit sum without FWHT enumeration.
- The numerical scan is not unique: exactly 4 of the 286 size-10 free-position sets sum to `2^47`. The extra matches are accidental degeneracies, not alternative cylinder structures.
- Pure H/D characters contribute net zero. The entire net orbit sum comes from interference characters with A or B support.
- Piece-by-piece reconstruction succeeds exactly at precision 4. A finite initial-factor rule and inc-factor magnitude/zero rule reproduce all 1024 orbit coefficients with zero mismatches.
- The noncanceling backbone is only 64 characters, each exactly `+2^41`; hence the backbone already sums to `64 * 2^41 = 2^47`. The other 960 characters, including 832 nonzero coefficients, cancel exactly.

## Input and controls

Cache SHA-256: `cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256`.

The cache is a Python list of 16384 exact integers, with 14336 nonzero entries, minimum 0, maximum `25701084299264`, and total mass

```text
72057594037927936 = 2^56
```

An independent rebuild through `verify_death_measure_exact.build_measure(4)` matches the cached measure exactly at all 16384 positions.

The unnormalized integer Walsh-Hadamard convention used throughout is

```text
W[chi] = sum_x (-1)^popcount(chi & x) mass[x]
```

with packed bits H=`0..3`, A=`4..6`, B=`7..9`, D=`10..13`.

Control table, all exact passes:

| variation from bit13 | coefficient |
|---|---:|
| none | `+2199023255552 = +2^41` |
| H pos0, bit0 | `0` |
| H pos1, bit1 | `+549755813888 = +2^39` |
| H pos2, bit2 | `+137438953472 = +2^37` |
| H pos3, bit3 | `+34359738368 = +2^35` |
| A pos0, bit4 | `+2199023255552 = +2^41` |
| A pos1, bit5 | `0` |
| A pos2, bit6 | `+137438953472 = +2^37` |
| B pos0, bit7 | `+2199023255552 = +2^41` |
| B pos1, bit8 | `+549755813888 = +2^39` |
| B pos2, bit9 | `+34359738368 = +2^35` |
| D pos0, bit10 | `+2199023255552 = +2^41` |
| D pos1, bit11 | `+2199023255552 = +2^41` |
| D pos2, bit12 | `-2199023255552 = -2^41` |

## Structural identification of the annihilator

The precision-3-to-4 cylinder construction in `experiments/verify_death_measure_exact.py:176-181` and `:266-271` varies exactly the newly added high bits

```text
H bit3 = packed bit 3
A bit2 = packed bit 6
B bit2 = packed bit 9
D bit3 = packed bit 13
```

so the cylinder direction subspace is `U = span{e3,e6,e9,e13}`, dimension 4. Fourier inversion over a coset of `U` uses the annihilator `U-perp`, dimension `14-4=10`. Characters in `U-perp` are supported only on cylinder-fixed positions. Excluding bit13 because the base character `chi0=e13` already occupies it, the ten free annihilator positions are

```text
F* = {0,1,2,4,5,7,8,10,11,12}
```

Equivalently: H bits `0,1,2`; A bits `0,1`; B bits `0,1`; D bits `0,1,2`.

This is not just a numerical guess. It is the exact coset/annihilator bookkeeping for a 4-dimensional digit cylinder, and it explains both the orbit size `2^10` and the normalization divisor `2^10`.

## Independent mass-domain control

The annihilator/coset Fourier identity gives

```text
sum_{eta in U-perp} W(e13+eta)
  = 2^10 * sum_{x in U} (-1)^(x13) mass[x]
```

because `(U-perp)-perp = U`. The right-hand side can be evaluated directly in the mass table at the through-zero cylinder direction. Exact result:

```text
sum_{x in U} (-1)^(x13) mass[x] = 137438953472 = +2^37
```

Multiplying by `2^10` gives the raw orbit sum `+2^47`, independently of the FWHT orbit enumeration.

The mass table has an even sharper zero-base cylinder pattern: for all 8 choices of the varying H/A/B high bits,

```text
mass at D-top 0 = 5025111736320
mass at D-top 1 = 5007931867136
difference      = 17179869184 = +2^34
```

and the signed mass is therefore `8 * 2^34 = 2^37`. This control is for the through-zero unphased direction sum. Nonzero base-state cylinders carry the phase caveat stated below.

## Exhaustive size-10 subset scan

All `binom(13,10)=286` choices of ten free positions excluding bit13 were tested. Every orbit consisted of the 1024 characters `e13 + eta`, where `eta` ranges over all subsets of the chosen positions.

Exactly four subsets hit `2^47`:

| free positions | excluded positions other than bit13 | relation to `F*` |
|---|---|---|
| `{0,1,2,4,5,7,8,10,11,12}` | `{3,6,9}` | structurally correct annihilator |
| `{0,1,3,4,5,7,8,10,11,12}` | `{2,6,9}` | accidental, replaces packed bit2/H-pos2 by bit3/H-pos3 |
| `{0,1,4,5,6,7,8,10,11,12}` | `{2,3,9}` | accidental, replaces packed bit2/H-pos2 by bit6/A-pos2 |
| `{0,1,4,5,7,8,9,10,11,12}` | `{2,3,6}` | accidental, replaces packed bit2/H-pos2 by bit9/B-pos2 |

Thus the raw value does not uniquely identify the orbit. The cylinder direction subspace is needed to select the first row.

Degeneracy evidence:

- Replacing free packed bit2 by packed bit6 leaves all 1024 compared coefficients pointwise identical.
- Replacing free packed bit2 by packed bit3 or bit9 is not pointwise invariant. In the 512 characters containing bit2, the replacement coefficient is exactly the original coefficient divided by 4 with the same sign; in the 512 characters not containing bit2 it is trivially unchanged. Both bit2-present halves sum to zero either way, so the aggregate degeneracy survives.

Scan-wide exact facts:

- Every one of the 286 subset sums is nonnegative.
- Every sum is divisible by `2^44 = 17592186044416`.
- 104 subsets sum to zero.
- The closest nonzero misses differ from `2^47` by exactly `2^44`: five subsets at `7*2^44` and one at `9*2^44`.

Histogram in units of `2^44`:

| sum / `2^44` | subset count |
|---:|---:|
| 0 | 104 |
| 1 | 25 |
| 2 | 83 |
| 3 | 3 |
| 4 | 48 |
| 5 | 2 |
| 7 | 5 |
| 8 | 4 |
| 9 | 1 |
| 15 | 1 |
| 16 | 5 |
| 17 | 4 |
| 22 | 1 |

Naive same-position-per-H/A/B interpretations:

| excluded positions | resulting sum | verdict |
|---|---:|---|
| H0,A0,B0, packed `{0,4,7}` | `+2^44` | fails target |
| H1,A1,B1, packed `{1,5,8}` | `0` | fails target |
| H2,A2,B2, packed `{2,6,9}` | `+2^47` | numerical match, but structurally wrong/accidental |

## Correct-orbit decomposition

For `F*`, exact aggregate data:

```text
orbit size             1024
nonzero coefficients    896
zero coefficients       128
positive sum           +316659348799488 = +144 * 2^41
negative sum           -175921860444160 =  -80 * 2^41
net sum                +140737488355328 =  +64 * 2^41 = +2^47
```

Signed exponent histogram over nonzero coefficients:

| coefficient | count |
|---|---:|
| `+2^41` | 96 |
| `-2^41` | 32 |
| `+2^39` | 128 |
| `-2^39` | 128 |
| `+2^37` | 256 |
| `-2^37` | 256 |

The lower two exponent classes cancel exactly. The net is entirely the imbalance `96-32=64` at exponent 41.

### Pure H/D versus interference

Here pure H/D means no A or B character support; interference means nonzero A or B support.

| class | characters | nonzero | net sum |
|---|---:|---:|---:|
| pure H/D | 64 | 56 | `0` |
| interference | 960 | 840 | `+140737488355328 = +2^47` |

Finer split:

| subtype | characters | nonzero | net sum |
|---|---:|---:|---:|
| D only | 8 | 8 | `0` |
| H and D only | 56 | 48 | `0` |
| A only | 192 | 168 | `0` |
| B only | 192 | 168 | `+35184372088832 = +2^45` |
| A and B | 576 | 504 | `+105553116266496 = 3 * 2^45` |

Hence interference is not a correction to the pure H/D orbit sum. It is the entire orbit sum.

### Fixed-A/B aggregation

Write `a` for the two low A character bits and `b` for the two low B character bits. For each fixed `(a,b)`, summing the 64 characters over the low H bits and low D bits gives exactly

```text
+2^44   if B character position 1 is present in b
0       if B character position 1 is absent from b
```

independent of `a` and independent of B position 0. There are 8 such `(a,b)` pairs with B position 1 present, giving

```text
8 * 2^44 = 2^47
```

exactly.

## Piece-by-piece reconstruction

The measure factorization was checked directly by rebuilding the initial and increment piece spectra exactly as in the measure construction:

```text
W_measure(chi) = W_initial(chi) * W_inc(chi)^2
```

The pointwise factorization has zero mismatches across all 16384 characters. The piece totals are consistent with the measure total:

```text
W_initial(0) = 16777216 = 2^24
W_inc(0)     = 65536    = 2^16
2^24 * (2^16)^2 = 2^56
```

Inside the correct orbit:

- `W_initial` is never zero.
- `W_inc` is zero for exactly 128 characters.
- All 128 zero measure coefficients are exactly those inc zeros.
- Nonzero inc magnitudes are only `2^13` (128 characters), `2^12` (256), and `2^11` (512).

### Exact finite initial-factor rule

Let `h0` be H character position 0 and `d2` be D character position 2. On all 1024 correct-orbit characters,

```text
W_initial = (-1)^(h0 xor d2) * 2^15
```

validated with zero mismatches. It is independent of the other orbit variables in this finite dataset.

### Exact finite inc magnitude/zero rule

Use variables:

```text
h0,h1,h2 = H character positions 0,1,2
a1       = A character position 1
b1       = B character position 1
d2       = D character position 2
```

The following table reproduces `abs(W_inc)` on all 1024 correct-orbit characters with zero mismatches:

| case | nonzero condition | `abs(W_inc)` |
|---|---|---:|
| `h2=1` | always | `2^11` |
| `h2=0, h1=1, b1=1` | iff `d2=h0` | `2^13` |
| `h2=0, h1=1, b1=0` | always | `2^12` |
| `h2=0, h1=0, b1=1` | always | `2^12` |
| `h2=0, h1=0, b1=0` | iff `h0=a1` | `2^13` |

Because the measure contains the squared inc factor, the inc sign drops out. Therefore, when inc is nonzero,

```text
W_measure = (-1)^(h0 xor d2) * 2^(15 + 2e)
where abs(W_inc) = 2^e
```

and otherwise `W_measure=0`. This rule reproduces every one of the 1024 correct-orbit measure coefficients exactly, with zero mismatches.

This is exact precision-4 finite algebra. It is not yet claimed as a general-precision theorem.

## Effective backbone and exact finite assembly

The only noncanceling characters are:

```text
b1 = 1
h1 = 1
h2 = 0
d2 = h0
```

with `h0,d0,d1,a0,a1,b0` unconstrained. Equivalently, in low-block integer notation,

```text
h_low3 in {2,3},  b1=1,  d2=h0
```

There are `2^6=64` such characters. For each one:

- the inc nonzero condition holds with exponent `e=13`;
- the initial sign is `(-1)^(h0 xor d2)=+1`;
- the measure coefficient is exactly `+2^(15+2*13)=+2^41`.

Therefore the backbone sum is

```text
64 * 2^41 = 2^6 * 2^41 = 2^47
```

All other cases cancel exactly:

1. If `h2=1`, the magnitude is independent of `h0`, while the sign flips under `h0`; pair cancellation.
2. If `h2=0,h1=1,b1=0`, the exponent is fixed at 12 independent of `h0`; pair cancellation.
3. If `h2=0,h1=0,b1=1`, the exponent is fixed at 12 independent of `h0`; pair cancellation.
4. If `h2=0,h1=0,b1=0`, the nonzero condition `h0=a1` is independent of `d2`, while the sign alternates in `d2`; cancellation over `d2`.
5. Only `h2=0,h1=1,b1=1` survives, and there the condition `d2=h0` makes the sign uniformly positive.

This is a complete finite reconstruction of the raw orbit sum, conditional on the exhaustively validated precision-4 piece rules above.

## Negative knowledge

- Raw orbit-sum uniqueness fails: four size-10 position sets give exactly `2^47`.
- In particular, a numerical match alone does not prove a cylinder/annihilator identification.
- Pure H/D analysis is insufficient: its net contribution is exactly zero.
- A-only contributions also net zero; the nonzero net comes from B-only (`+2^45`) and mixed A/B (`+3*2^45`) characters.
- The orbit is cancellation-dominated: 832 nonzero non-backbone coefficients cancel exactly, and only 64 backbone coefficients carry the final net value.
- The finite piecewise rules are exact at precision 4 but remain to be mechanized or proved at general precision.
- This note computes the raw unphased orbit sum requested. A particular base-state cylinder marginal can carry additional annihilator phase factors `(-1)^(eta.c0)`; those phases determine state-dependent signs and are outside this scan.

## Artifact map

- Full scan rows, all exact orbit entries, factor data, histograms, and machine-readable rules: `results/agent_orbit.json`
- Cache investigated: `work/dist4_measure.pkl`
- Cylinder construction evidence: `experiments/verify_death_measure_exact.py:176-181`, `:266-271`
