# Width-anchor investigation: inc-piece witness variations

Date: 2026-12-16.
Status: exact finite investigation. L3-L7 are direct exact enumerations. The algebraic mechanism below is decoded and machine-checked, but not hostile line-reviewed as a theorem.

Machine-readable artifact: `results/agent_width_anchor.json`.

## Verdict

1. The L4 and L5 control tables reproduce exactly.
2. Absolute-position decrement laws are not width invariant.
3. Literal width-independent numerical laws are also false after top anchoring. Example: at top distance `d=0`, B has decrement `wl`, so the number still depends on width.
4. Nevertheless, top anchoring exposes a uniform width-parametric law. With `wl=L-1` and `d=(wl-1)-p`:

```text
raw_B(wl,d) = wl - 2d
raw_A(wl,d) = wl - 2d - 1

raw > 0:  coefficient = +2^(base_exponent - raw)
raw = 0:  coefficient = 0
raw < 0:  coefficient = +2^base_exponent
```

Here `base_exponent = 3L+1`. Every observed A/B row at L3,L4,L5,L6,L7 matches this rule exactly.

5. The zero contour explains the moving vanishing position and its parity:

```text
B vanishes for odd L at p=(L-3)/2, and has no single-digit zero for even L.
A vanishes for even L at p=(L-2)/2, and has no single-digit zero for odd L.
```

6. L5 two-digit variations inside one witness block show exact highest-digit dominance. The lower digit adds nothing, changes nothing, and does not rescue a zero.

## Controls reproduced

Known L4 table, base `2^13`:

```text
H: pos0 0,      pos1 +2^12, pos2 +2^11, pos3 +2^10
A: pos0 +2^13, pos1 0,      pos2 +2^11
B: pos0 +2^13, pos1 +2^12, pos2 +2^10
```

Known L5 table, base `2^16`:

```text
H: pos0 0,      pos1 +2^15, pos2 +2^14, pos3 +2^13, pos4 +2^12
A: pos0 +2^16, pos1 +2^16, pos2 +2^15, pos3 +2^13
B: pos0 +2^16, pos1 0,      pos2 +2^14, pos3 +2^12
```

Both match the campaign data exactly. The L5 row also matches `results/inc_piece_variations_l5.json` exactly.

## Exact single-digit tables

Notation: entries are exact coefficients in power-of-two form. A dash means the position does not exist. D rows are low-position variations added to the fixed chiD top digit.

### Witness blocks A and B

| L | wl | block | pos0 | pos1 | pos2 | pos3 | pos4 | pos5 |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 3 | 2 | A | +2^10 | +2^9 | - | - | - | - |
| 3 | 2 | B | 0 | +2^8 | - | - | - | - |
| 4 | 3 | A | +2^13 | 0 | +2^11 | - | - | - |
| 4 | 3 | B | +2^13 | +2^12 | +2^10 | - | - | - |
| 5 | 4 | A | +2^16 | +2^16 | +2^15 | +2^13 | - | - |
| 5 | 4 | B | +2^16 | 0 | +2^14 | +2^12 | - | - |
| 6 | 5 | A | +2^19 | +2^19 | 0 | +2^17 | +2^15 | - |
| 6 | 5 | B | +2^19 | +2^19 | +2^18 | +2^16 | +2^14 | - |
| 7 | 6 | A | +2^22 | +2^22 | +2^22 | +2^21 | +2^19 | +2^17 |
| 7 | 6 | B | +2^22 | +2^22 | 0 | +2^20 | +2^18 | +2^16 |

Base coefficients: L3 `2^10`, L4 `2^13`, L5 `2^16`, L6 `2^19`, L7 `2^22`, hence `base_exponent=3L+1` at every measured width.

### H and D controls

```text
L3: H=[0,+2^9,+2^8]
    D=[+2^10,-2^10]
L4: H=[0,+2^12,+2^11,+2^10]
    D=[+2^13,+2^13,-2^13]
L5: H=[0,+2^15,+2^14,+2^13,+2^12]
    D=[+2^16,+2^16,+2^16,-2^16]
L6: H=[0,+2^18,+2^17,+2^16,+2^15,+2^14]
    D=[+2^19,+2^19,+2^19,+2^19,-2^19]
L7: H=[0,+2^21,+2^20,+2^19,+2^18,+2^17,+2^16]
    D=[+2^22,+2^22,+2^22,+2^22,+2^22,-2^22]
```

Thus H remains `vanish at pos0, decrement p otherwise`. D remains flat at low positions and flips sign when the added position is `L-2`, immediately below the fixed top.

## Top-anchored tables

Entries below are decrements by top distance `d=(wl-1)-pos`. `V` means vanishing. `0` means unchanged from base.

### A decrements by d

| L | wl | d0 | d1 | d2 | d3 | d4 | d5 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 0 | - | - | - | - |
| 4 | 3 | 2 | V | 0 | - | - | - |
| 5 | 4 | 3 | 1 | 0 | 0 | - | - |
| 6 | 5 | 4 | 2 | V | 0 | 0 | - |
| 7 | 6 | 5 | 3 | 1 | 0 | 0 | 0 |

### B decrements by d

| L | wl | d0 | d1 | d2 | d3 | d4 | d5 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | V | - | - | - | - |
| 4 | 3 | 3 | 1 | 0 | - | - | - |
| 5 | 4 | 4 | 2 | V | 0 | - | - |
| 6 | 5 | 5 | 3 | 1 | 0 | 0 | - |
| 7 | 6 | 6 | 4 | 2 | V | 0 | 0 |

The width-parametric pattern is immediate in this indexing: both blocks descend by 2 per step away from the witness top, hit a zero contour or skip it by parity, then saturate at unchanged.

## Absolute indexing failure

Representative counterexamples:

```text
B pos1: L4 dec1, L5 vanish, L6 unchanged, L7 unchanged
A pos1: L3 dec1, L4 vanish, L5 unchanged, L6 unchanged, L7 unchanged
B pos2: L4 dec3, L5 dec2, L6 dec1, L7 vanish
A pos2: L4 dec2, L5 dec1, L6 vanish, L7 unchanged
```

No absolute-position law survives. Top anchoring is the correct organizing coordinate, but the intercept remains width-dependent.

## Vanishing positions and parity

Observed absolute vanishing positions:

| L | A zeros | B zeros |
|---:|---|---|
| 3 | none | pos0 |
| 4 | pos1 | none |
| 5 | none | pos1 |
| 6 | pos2 | none |
| 7 | none | pos2 |

Exact rule matched at all five widths:

```text
B: odd L, p=(L-3)/2
A: even L, p=(L-2)/2
```

Equivalently, the zero is the integer solution of the relevant top-anchored raw-score equation. B hits zero when `wl` is even. A hits zero when `wl` is odd. If the descending arithmetic progression skips zero, no single-digit zero occurs in that block.

## Joint two-digit variations within one block, exact L5

Base `65536 = 2^16`.

| block | positions | coefficient | highest-position single | verdict |
|---|---:|---:|---:|---|
| A | (0,1) | 65536 | 65536 | highest dominates |
| A | (0,2) | 32768 | 32768 | highest dominates |
| A | (0,3) | 8192 | 8192 | highest dominates |
| A | (1,2) | 32768 | 32768 | highest dominates |
| A | (1,3) | 8192 | 8192 | highest dominates |
| A | (2,3) | 8192 | 8192 | highest dominates |
| B | (0,1) | 0 | 0 | highest dominates |
| B | (0,2) | 16384 | 16384 | highest dominates |
| B | (0,3) | 4096 | 4096 | highest dominates |
| B | (1,2) | 16384 | 16384 | highest dominates |
| B | (1,3) | 4096 | 4096 | highest dominates |
| B | (2,3) | 4096 | 4096 | highest dominates |

All 16 A masks and all 16 B masks at L5 were measured. Mask 0 is the base; every nonzero mask, including triple and full masks, depends only on its highest set position. The same law holds in the direct enumeration at every width L3-L7: 248 block-mask entries checked, 238 of them nonzero masks, zero mismatches. This is further evidence that witness-top dominance, not additive digitwise decrement accumulation, is the correct mechanism.

## Mechanism decoded

This is a proof sketch supported by exact linear algebra. It is not yet a hostile-reviewed theorem.

Write `lambda=(lambda_x,lambda_y)` for the linear character induced on `b=(x,y)`. For chiD equal to the top digit, direct exhaustive lambda validation gives the inner top-character sign law:

```text
S(chiD_top,lambda) = 2^(L+1) (-1)^(Q + eps)

Q   = xor over i+j=L-2 of lambda_x[i] lambda_y[j]
m   = floor((L-2)/2)
eps = lambda_x[m]  if L is even
      lambda_y[m]  if L is odd
```

Derivation shape: the top norm digit is the anti-diagonal bilinear sum plus one parity-dependent Frobenius digit. Summing over y fixes `x_0..x_(L-2)` in reversed lambda order, up to that Frobenius shift; substitution gives exactly `Q+eps`.

Validation: all supported lambda pairs tested exhaustively with zero mismatches, 16 pairs at L3, 64 at L4, 256 at L5, 1024 at L6.

The parity alternation ultimately comes from the top Frobenius digit: the raw norm digit is on x for odd L and on y for even L. After y-elimination it appears in `eps` on the opposite lambda block, as shown above.

Let `X_i,Y_i` be the digit variables of `a`. Out-of-range linear forms are zero. After exact cancellation of the two `q sy.by` contributions, a single B digit at witness position `p` induces:

```text
lambda_x[j] = Y_(p-j)
lambda_y[j] = X_(p-j)        for 0 <= j <= p
```

A single A digit at position `p` induces:

```text
lambda_y[j] = Y_(p-1-j)      for 0 <= j <= p-1
lambda_x[j] = X_(p-j) xor lambda_y[j]    for 0 <= j <= p
```

Because witness positions stop at `L-2`, the induced lambda components at inner position `L-1` are identically zero. Hence the inner-sum support constraint is vacuous here and every `a` participates. The variation coefficient is therefore a pure quadratic character sum over the `a` variables. This vacuity is special to the fixed chiD-top layer; it does not apply to the chiD=0 constraint layer.

The anti-diagonal overlap counts are:

```text
h_B = max(0, 2p - L + 3) = max(0, 2p - wl + 2)
h_A = max(0, 2p - L + 2) = max(0, 2p - wl + 1)
```

These are the polar half-ranks. Rewriting with `p=(wl-1)-d` gives exactly:

```text
h_B positive branch = wl - 2d
h_A positive branch = wl - 2d - 1
```

When the overlap count is positive, the quadratic part is a perfect X/Y pairing and the coefficient remains nonzero with the corresponding decrement. When there is no overlap, the exponent is only linear. The induced Frobenius linear form coming from `eps` is nonzero exactly on the zero contour described above, producing the vanishing coefficient. Below that contour the linear form is absent, so the coefficient remains the full positive base.

A symbolic polar-rank/obstruction probe matches this law through L12. Treat L8-L12 as algebraic probes, not direct enumeration. The direct exhaustive state evidence in this artifact ends at L7.

## Computation and validation record

```text
L3:       4096 states,       58 distinct keys
L4:       65536 states,      442 distinct keys
L5:       1048576 states,    3514 distinct keys
L6:       16777216 states,   28090 distinct keys
L7:       268435456 states,  224698 distinct keys
```

Validation performed:

- L3-L5 independently enumerated in Python with numpy vectorization.
- L3 distribution matched a naive tuple-key Python enumeration exactly.
- L4 and L5 control rows reproduced exactly.
- L3-L7 independently enumerated with an optimized exact C++ harness in `/Users/nikolassapalidis/scratch/agent_width_anchor/`; state checksums matched exactly.
- The composition reduction matched all single-block A and B masks, not just singleton digits, at L3-L7 with zero mismatches in 248 automated mask checks.
- L6 and L7 are exact direct enumeration results. They are not extrapolations, but they were not computed in pure Python.

## Negative knowledge

- No width-independent absolute-position law exists for A or B.
- No strictly width-independent numerical decrement law exists even after top anchoring, since the top-row intercept is `wl` for B and `wl-1` for A.
- The L4 triangular reading of B was coincidence.
- Vanishing is not a fixed-block phenomenon. The vanishing block alternates with the parity of L.
- Within one witness block at L5, joint digits do not compose decrement-wise. Highest digit dominance is exact.
