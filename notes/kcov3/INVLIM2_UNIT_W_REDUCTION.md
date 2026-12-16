# invlim(2) unit stratum: reduction to completed-scalar statistics

Date: 2026-12-16. Status: exact algebraic reduction plus exact finite evidence. The two final distribution lemmas remain unproved.

Artifacts:

- `results/invlim2_critical_states.json`
- `results/invlim2_polar_lifting.json`
- `results/invlim2_critical_ladder.json`

## 1. Proved completion reduction

For the exact quadratic-consistency residual define

```text
H = 1 + sum_i N(a_i),
y = sum_i sigma(a_i)b_i,
D = E + sum_i N(b_i),
W = H D + N(y).
```

The general completion identity is

```text
N(Hz+y)+W = H F(z).
```

Consequently, whenever `H` is a unit,

```text
F(z)=0 for some z   <=>   W in N(A).
```

This is already a theorem in the exact-consistency proof and is independent of sample count. In the compressed m=2 exact harness, unit completion mismatch is zero at transitions `3->4`, `4->5`, and `5->6`.

## 2. Norm-image boundary criterion

In q-coordinates the nonzero norm image is

```text
N(A) = union_{j>=0} q^j(1+q^2 O).
```

At output precision `L`, an element of valuation `L-1` is automatically accepted because its critical bit lies outside the precision. At precision `L+1`, it is accepted exactly when the coefficient at position `L` is zero. Therefore, for a unit-H state,

```text
critical at transition L -> L+1
```

is equivalent, provided no finite boundary zero-tail exceptions intervene, to

```text
v_q(W)=L-1    and    [q^L]W=1.
```

The exact m=2 audit strengthens this from a generic criterion to exact finite fact: all unit critical mass at transitions `3->4`, `4->5`, and `5->6` is concentrated in that boundary cell, with no additional contribution from deep zero-boundary cases.

## 3. Exact finite distribution evidence

For unit-H states, exact compressed enumeration gives geometric valuation masses

```text
P(v_q(W)=v) = 2^-(v+1)
```

through the audited nonzero range. Conditional on valuation `v`, the critical-bit-one probability is

```text
p_v = 1/2 - 2^-(4v+5).
```

Equivalently,

```text
p_v = (2^(4v+4)-1) / 2^(4v+5).
```

Exact audited values include

| v | p_v |
|---:|---:|
| 0 | `15/32` |
| 1 | `255/512` |
| 2 | `4095/8192` |
| 3 | `65535/131072` |
| 4 | `1048575/2097152` |

The first four rows are validated independently at multiple precisions; the `v=4` row comes from transition `5->6`.

## 4. Conditional derivation of the unit critical ladder

If the two distribution laws above hold generally with inverse-limit cylinder compatibility, then at transition `L -> L+1`, put `v=L-1`. The critical probability is

```text
P(v=L-1) p_(L-1)
  = 2^-L [1/2 - 2^-(4(L-1)+5)]
  = 2^-(L+1) - 2^-(5L+1)
  = (2^(4L)-1)/2^(5L+1).
```

This is exactly the observed unit-stratum critical law. Telescoping it gives the unit inverse-limit candidate `16/31` already recorded in the critical-ladder memo.

## 5. Remaining hard lemmas

The reduction isolates exactly two unproved statements:

1. **Base critical-bit imbalance.**
   ```text
   P([q^1]W=1 | v_q(W)=0, unit H) = 15/32.
   ```
2. **Depth recurrence.**
   ```text
   epsilon_(v+1) = epsilon_v/16,
   epsilon_v := 1/2 - P([q^(v+1)]W=1 | v_q(W)=v, unit H).
   ```

Together with exact valuation geometricity these imply the general formula. The factor `16` is consistent with the factor-8 valuation stripping observed in the full ladder, but no proof is claimed yet.

## 6. Boundary

This note does not prove the full unit ladder and says nothing complete about nonunit `H`. It is a reduction of the unit problem to named finite distribution lemmas about one scalar completed element `W`. Exact finite evidence is machine-checkable, but inverse-limit claims remain conditional.
