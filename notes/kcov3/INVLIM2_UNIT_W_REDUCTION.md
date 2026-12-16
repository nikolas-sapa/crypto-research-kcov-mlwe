# invlim(2) unit stratum: reduction to completed-scalar statistics

Date: 2026-12-16. Status: completed reduction. The two final distribution lemmas are now proved through the fixed-`a` theorem chain; see `INVLIM2_UNIT_STRATUM_THEOREM.md`. This note is retained as the derivation record.

Artifacts:

- `results/invlim2_critical_states.json`
- `results/invlim2_polar_lifting.json`
- `results/invlim2_critical_ladder.json`
- `results/invlim2_xor5_norm_law.json`
- `results/invlim2_fixeda_completion.json`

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

## 5. Stronger exact finite identity

The enumerated `W` statistics are not merely similar to a norm convolution. At every audited precision they are exactly the statistics of an xor of five independent norm draws. The stronger statement validated in `results/invlim2_critical_states.json` is:

```text
law(W mod q^L | H=h) = law(X1+...+X5 mod q^L)
```

for every exact unit value `h`, through output precision `L=6`. Even-H fibers have zero mass as expected, every odd unit fiber is checked individually, and an xor-four negative control mismatches. Exact-H equality already holds at precision 3, so it is not a high-precision boundary accident.

This identity is sharp and is now proved through the fixed-`a` theorem chain. Exact-y invariance is false, so conditioning on `y` alone cannot be the mechanism. By contrast, the fixed-`(a1,a2)` route is now a positive proof lead: after correcting an exploratory multiplication-convention error, exhaustive q-length-2 computation shows that for every fixed unit-fiber pair `(a1,a2)`, the distribution of `W` over `(s,e1,e2,b1,b2)` is exactly xor-five. Representative degenerate and nondegenerate pairs also pass exhaustively at q-length 3. This does not yet prove the general theorem, but it is much stronger than the exact-H corollary.

A promising algebraic mechanism is polar completion. Write `C_i=N(a_i)` and `c=1+C_2`. When `c` is a unit, exact algebra gives

```text
B(y1,y2)=B(b1,a1 sigma(a2)b2),
u=c^-1 a1 sigma(a2)b2,
```

and the b-dependent quadratic part satisfies

```text
(1+C2)N(b1)+(1+C1)N(b2)+B(y1,y2)
  = c N(b1+u) + (H/c)N(b2).
```

Deterministic exact tests at q-lengths 3,4,5 in `results/invlim2_fixeda_completion.json` found zero adjoint failures and zero completion failures; exhaustive q-length-2 fixed-`a` equivalence and representative q-length-3 probes also pass. Thus the remaining proof may reduce to a unit-scaled xor-five norm convolution theorem, together with the degenerate case in which both `1+C_i` are nonunits. That reduction is a proof lead, not yet a theorem.

## 6. Proved xor-five distribution half

Independently of the unproved identity, Theorem X5 in `INVLIM2_XOR5_NORM_LAW.md` now proves that an xor of five independent norm draws has exactly the required valuation/critical-bit law:

```text
P(v_q(S)=v, [q^(v+1)]S=cb)
  = 2^-(v+2)(1+(-1)^cb 2^-4(v+1)).
```

Hence

```text
P(v_q(S)=v)=2^-(v+1),
P(critical bit 1 | v_q(S)=v)=1/2-2^-(4v+5).
```

Therefore the unit-ladder problem reduces to one finite identity, now proved:

```text
law(W | H=h) = law(X1+...+X5)   for every unit h,
```

with cylinder compatibility. No separate base-case or factor-16 recurrence proof is needed; the identity is proved in `INVLIM2_UNIT_STRATUM_THEOREM.md`.

## 7. Boundary

This note now supports a proved unit ladder through the fixed-H identity. It still says nothing complete about nonunit `H`; those strata remain open.
