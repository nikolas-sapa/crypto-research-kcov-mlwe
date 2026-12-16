# Weighted refinement counting audit

Date: 2026-12-16.
Machine-readable companion: `results/agent_weighted_count.json`.

Status: exact finite precision-3/4 audit. The counting-weighting bookkeeping closes with zero residual in every directly measured row, and the mechanism is now explicit at finite precision. This is not yet a general-`L` theorem: the general carrier valuation law, regeneration orthogonality, and precision-5 transport remain open proof obligations.

## Verdict

1. The precision-4 cache projects exactly to precision 3. The projected measure is `2^14` times the independently constructed precision-3 measure at every one of the 1024 positions.
2. Every measured chain mass is exactly `count x uniform x enhancement`:

```text
L3,v1:  8/1024  x 1     = 1/128       measured 1/128
L3,v2:  2/1024  x 9/8   = 9/4096      measured 9/4096
L4,v1: 64/16384 x 1     = 1/256       measured 1/256
L4,v2:  8/16384 x 9/8   = 9/16384     measured 9/16384
L4,v3:  2/16384 x 73/64 = 73/524288   measured 73/524288
```

All residuals are exactly zero.

3. Mass is **not** uniform within chains. The exact mechanism is aggregate cancellation of signed carrier coefficients. At v1 the mean coefficient is zero at every visible carrier depth; at v2 the depth-1 coefficient survives and deeper coefficients cancel; at the v3 birth pair the depth-1 and depth-2 coefficients survive and depth-3 cancels.
4. Regeneration/refinement cosets partition mass in exactly their count proportion: `1/2` of each interior regenerating parent cylinder, `1/4` of each boundary-birth parent cylinder, and `1/8` of the `H=0` boundary-injection cylinder. This is exact mass spectral neutrality, not an assumption of pointwise uniformity.
5. The geometric partial sums have a precise residual-valuation explanation at the birth pair, conditional on the carrier valuation law. This is the strongest forward-consistency mechanism found here.
6. Precision 4 directly validates the v3 **boundary birth masses**, but not the precision-5 masses of the eight v3 interior states. The deepest fully refined chain whose mass refinement can be checked inside this cache is v2/L4.

## Input and conventions

Cache: `work/dist4_measure.pkl`, SHA-256

```text
cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256
```

Precision-4 packing: H bits 0-3, A bits 4-6, B bits 7-9, D bits 10-13. Total mass is exactly `2^56`. The precision-3 natural measure has total `2^42`; cache projection gives exactly `2^14` times it.

State-space size at precision `L` is `2^(4L-2)`. Thus one uniform state has mass fraction `2^-(4L-2)`.

The death-positive population is the accepted **all-even** population with positive death system rank. Odd `A/B` fiber-test positives are artifacts and are excluded throughout.

Digit tuples are written `(dd,a,b,h)`, the new high digits of D,A,B,H. No integer bit indexing is needed in this note; the JSON stores the tuples explicitly.

## 1. Exact weighted count by strip level

Here `strip depth` is the valuation `v`: all coefficients are divided by `q^v`. The terminal unit width is `k=L-v`. The base graph cardinality is `2^(3k-3)`.

| L | v | terminal k | count | base graph cardinality | count relation | uniform-count fraction | enhancement | mass integer | measured mass | closure |
|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|
| 3 | 1 | 2 | 8 | 8 | equal | `1/128` | `1` | `34359738368` | `1/128` | exact |
| 3 | 2 | 1 | 2 | 1 | width-one birth doubling | `1/512` | `9/8` | `9663676416` | `9/4096` | exact |
| 4 | 1 | 3 | 64 | 64 | equal | `1/256` | `1` | `281474976710656` | `1/256` | exact |
| 4 | 2 | 2 | 8 | 8 | equal | `1/2048` | `9/8` | `39582418599936` | `9/16384` | exact |
| 4 | 3 | 1 | 2 | 1 | width-one birth doubling | `1/8192` | `73/64` | `10033043603456` | `73/524288` | exact |

Here the inverse-norm base graph is `D=H^-1 N(A,B)`, equivalently the corrected graph `D=H N(A,B) xor corr_H(A,B)`. At terminal width `k>=2`, every death-positive strip image is the **top-flipped companion** of that graph: `64/64` at `(v,L)=(1,4)`, `8/8` at `(2,4)`, and `8/8` at `(1,3)`. None is the exact inverse-norm base state. This is the correct companion/base bookkeeping:

```text
zero-death REGEN parents     -> exact inverse-norm graph
death-positive chain states  -> inverse-norm graph xor q^(k-1)
```

At width `k=1` the strip images split one exact/one top-flipped state. This is the degenerate width-one boundary, consistent with the fiber-reduction boundary warning.

### Carrier-depth decomposition of the enhancement

The following is an additive spectral/geometric decomposition, not a partition of disjoint states. Write the uniform-count mass as `U`. The measured mass decomposes as `U` plus carrier-depth contributions:

| chain | baseline `U` | depth 1 | depth 2 | depth 3 | total |
|---|---:|---:|---:|---:|---:|
| L3,v1 | `1/128` | `0` | `0` | - | `1/128` |
| L3,v2 | `1/512` | `+1/4096` | `0` | - | `9/4096` |
| L4,v1 | `1/256` | `0` | `0` | `0` | `1/256` |
| L4,v2 | `1/2048` | `+1/16384` | `0` | `0` | `9/16384` |
| L4,v3 | `1/8192` | `+1/65536` | `+1/524288` | `0` | `73/524288` |

These are exactly the geometric shells in

```text
r_v = sum_(j=0)^(v-1) 8^-j = c_v/8^(v-1),   c_v=(8^v-1)/7.
```

## 2. Residual valuation controls the per-state masses

For a state `(H,A,B,D)` at precision `L`, define in the carryless ring `R_L`

```text
E = (1+H)D + N(A,B),     r = v_q(E),     sigma = (-1)^(h1).
```

In every death-positive row measured here, the ratio `rho` of the exact state mass to uniform state mass is the finite sign-run

```text
rho = 1 + sum_(k=1)^(L-1) c_k/8^k,
c_k =  sigma   for k < r,
c_r = -sigma   when r <= L-1,
c_k = 0        for k > r.
```

This was checked against the cache/projection on every death-positive state with zero exceptions. It is consistent with the wider finite carrier-valuation evidence in `AGENT_CARRIER_PROOF.md`; here it is used only as an exact precision-3/4 audit identity, not as a proved general theorem.

### Carrier coefficient histograms

| chain | coefficient tuples `(c1,c2,...)` with multiplicities | mean coefficients |
|---|---|---|
| L3,v1 | `(+1,0)x4`, `(-1,+1)x2`, `(-1,-1)x2` | `(0,0)` |
| L3,v2 | `(+1,+1)x1`, `(+1,-1)x1` | `(+1,0)` |
| L4,v1 | `(+1,0,0)x32`, `(-1,+1,0)x16`, `(-1,-1,+1)x8`, `(-1,-1,-1)x8` | `(0,0,0)` |
| L4,v2 | `(+1,-1,0)x4`, `(+1,+1,-1)x2`, `(+1,+1,+1)x2` | `(+1,0,0)` |
| L4,v3 | `(+1,+1,+1)x1`, `(+1,+1,-1)x1` | `(+1,+1,0)` |

This table is the exact answer to “uniform or concentrated?”: the mass is spread over every chain state, but it is not uniform. No chain state has zero or negligible mass; instead signed low-level coefficients cancel only after summing over the complete chain.

## 3. Exact per-state masses

Mass fractions below are normalized by total input measure. The ratio is relative to one uniform state at the same precision.

### Precision 3, v1 chain

Uniform state mass: `1/1024`.

| state | death prob. | mass fraction | ratio |
|---|---:|---:|---:|
| `(2,0,0,4)` | `1/2` | `57/65536` | `57/64` |
| `(2,0,2,0)` | `1/2` | `55/65536` | `55/64` |
| `(2,2,0,6)` | `1/2` | `9/8192` | `9/8` |
| `(2,2,2,6)` | `1/2` | `9/8192` | `9/8` |
| `(6,0,0,4)` | `1/2` | `57/65536` | `57/64` |
| `(6,0,2,0)` | `1/2` | `55/65536` | `55/64` |
| `(6,2,0,2)` | `1/2` | `9/8192` | `9/8` |
| `(6,2,2,2)` | `1/2` | `9/8192` | `9/8` |

Exact cancellation:

```text
2*(55/64) + 2*(57/64) + 4*(9/8) = 8.
```

### Precision 3, v2 birth chain

| state | death prob. | mass fraction | ratio |
|---|---:|---:|---:|
| `(4,0,0,0)` | `1/4` | `73/65536` | `73/64` |
| `(4,0,0,4)` | `1/4` | `71/65536` | `71/64` |

Mean ratio: `(73/64+71/64)/2 = 9/8`.

### Precision 4, v1 chain

Uniform state mass: `1/16384`. The ratio depends only on the stripped unit witnesses `(alpha,beta)=(A/2,B/2)`, not on the stripped odd unit `H/2`. For each entry there are four unit-`H` copies. The raw state is obtained by doubling the top-flipped inverse-norm terminal state, so this matrix is an exact compressed per-state table.

| `alpha\beta` | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 0 | `441/512` | `57/64` | `441/512` | `57/64` |
| 1 | `9/8` | `9/8` | `9/8` | `9/8` |
| 2 | `439/512` | `57/64` | `439/512` | `57/64` |
| 3 | `9/8` | `9/8` | `9/8` | `9/8` |

Equivalently the signed geometric expansions are

```text
441/512 = 1 - 1/8 - 1/64 + 1/512
439/512 = 1 - 1/8 - 1/64 - 1/512
 57/64  = 1 - 1/8 + 1/64
   9/8  = 1 + 1/8.
```

Exact cancellation over the 64 states:

```text
8*(441/512) + 8*(439/512) + 16*(57/64) + 32*(9/8) = 64.
```

The full 64-row expansion, including raw integer masses and residual valuations, is in the JSON.

### Precision 4, v2 chain

| state | death prob. | mass fraction | ratio | carrier tuple |
|---|---:|---:|---:|---|
| `(4,0,0,8)` | `1/2` | `583/8388608` | `583/512` | `(+1,+1,-1)` |
| `(4,0,4,0)` | `1/2` | `585/8388608` | `585/512` | `(+1,+1,+1)` |
| `(4,4,0,12)` | `1/2` | `71/1048576` | `71/64` | `(+1,-1,0)` |
| `(4,4,4,12)` | `1/2` | `71/1048576` | `71/64` | `(+1,-1,0)` |
| `(12,0,0,8)` | `1/2` | `583/8388608` | `583/512` | `(+1,+1,-1)` |
| `(12,0,4,0)` | `1/2` | `585/8388608` | `585/512` | `(+1,+1,+1)` |
| `(12,4,0,4)` | `1/2` | `71/1048576` | `71/64` | `(+1,-1,0)` |
| `(12,4,4,4)` | `1/2` | `71/1048576` | `71/64` | `(+1,-1,0)` |

The mean ratio is exactly `9/8`: depth-1 coefficients are all `+1`, while depth-2 and depth-3 coefficients cancel.

### Precision 4, v3 birth pair

| state | death prob. | mass fraction | ratio |
|---|---:|---:|---:|
| `(8,0,0,0)` | `1/4` | `585/8388608` | `585/512` |
| `(8,0,0,8)` | `1/4` | `583/8388608` | `583/512` |

Thus the pair is centered on `r3=73/64` with half-difference `1/512=8^-3`.

## 4. Regeneration cosets partition mass exactly

### Summary table

`R` is the parent cylinder mass ratio to a uniform 16-lift cylinder. “Bias” is the nonzero digit-marginal character in conceptual `(dd,a,b,h)` indexing.

| transition / role | parent class | multiplicity | selected density | `R` | digit bias | exact selected/cylinder mass |
|---|---|---:|---:|---:|---|---:|
| 2->3, v1 birth | `(2,0,0,0)` | 1 | `1/4` | `7/8` | char 3, `-2^30` | `1/4` |
| 2->3, v1 birth | `(2,0,0,2)` | 1 | `1/4` | `9/8` | none | `1/4` |
| 3->4, v1 REGEN | `(2/6,0,0,0)` | 2 | `1/2` | `55/64` | char 1, `-2^37` | `1/2` |
| 3->4, v1 REGEN | `(2/6,0,2,4)` | 2 | `1/2` | `57/64` | none | `1/2` |
| 3->4, v1 REGEN | `(2,2,0,2)`, `(6,2,0,6)`, `(2,2,2,2)`, `(6,2,2,6)` | 4 | `1/2` | `9/8` | none | `1/2` |
| 3->4, v2 birth | `(4,0,0,0)` | 1 | `1/4` | `73/64` | char 1, `+2^37` | `1/4` |
| 3->4, v2 birth | `(4,0,0,4)` | 1 | `1/4` | `71/64` | none | `1/4` |
| 3->4, v3 injection | `(0,0,0,0)` | 1 | `1/8` | `73/64` | char 1, `+2^37` | `1/8` |

For every nonzero digit-marginal character, the signed character sum over the selected coset is exactly zero. Therefore the nonuniform point masses average out exactly over the selected coset. This is the finite spectral-neutrality mechanism.

### Exact affine constraints

In coordinate order `(dd,a,b,h)`:

```text
v1 REGEN parents:
  (2/6,0,0,0):  dd xor a = 1
  (2,0,2,4):    dd = 1
  (6,0,2,4):    dd = 0
  (2,2,0,2):    dd xor a xor b xor h = 1
  (6,2,0,6):    dd xor a xor b xor h = 0
  (2,2,2,2):    dd xor b xor h = 1
  (6,2,2,6):    dd xor b xor h = 0

birth refinement, both measured widths:
  D0 parent:    a = 0,  dd xor b = 1
  top parent:   a = 1,  dd xor h = 1

H=0 boundary injection:
  a = 0, b = 0, h = 1       (dd free)
```

The birth `D0` equation above is independently extracted from the actual death-positive child set. It differs from the auxiliary `dd xor h` string in `results/agent_enhancement.json`; the selected states, mass partition, and neutrality conclusion are unchanged. This is an artifact-equation discrepancy to correct, not a mass failure.

### Aggregate mass flow

```text
2->3 v1 birth refinement:
  parent cylinders: 1/32
  selected chain:   1/128       (= 1/4 of cylinder mass)
  unselected:       3/128

3->4 v1 REGEN:
  parent cylinders: 1/128
  selected chain:   1/256       (= 1/2 of cylinder mass)
  unselected:       1/256

3->4 v2 birth refinement:
  parent cylinders: 9/4096
  selected chain:   9/16384     (= 1/4 of cylinder mass)
  unselected:       27/16384

3->4 H=0 -> v3 birth injection:
  parent cylinder:  73/65536
  selected pair:    73/524288   (= 1/8 of cylinder mass)
```

In each row the selected ratio to the uniform mass of the selected number of states equals the parent cylinder ratio exactly. Hence ratio transport is exact while individual child masses remain nonuniform.

## 5. Strip refinement across depth 1 -> depth 2

The v1/L3 and v2/L4 chains strip to the same eight width-2 unit keys. Write the unit key as `(u,alpha,beta)`, with `u in {1,3}` and `alpha,beta in F2`. The exact ratios depend only on `(alpha,beta)`:

| `(alpha,beta)` | v1/L3 ratio | v2/L4 ratio | difference | multiplicity over `u` |
|---|---:|---:|---:|---:|
| `(0,0)` | `57/64` | `583/512` | `+127/512` | 2 |
| `(0,1)` | `55/64` | `585/512` | `+145/512` | 2 |
| `(1,0)` | `9/8` | `71/64` | `-1/64` | 2 |
| `(1,1)` | `9/8` | `71/64` | `-1/64` | 2 |

The keyed differences are not uniform and not even all positive. Nevertheless their sum over the eight keys is exactly `1`, so the mean increment is exactly `1/8`. This is the precise sense in which the enhancement is a chain-level interference shell, not a pointwise mass-refinement law.

The exact width-2 shell law measured here is

```text
rho_v(alpha,beta)
  = sum_(j=0)^(v-1) 8^-j
    + (-1)^(v+1) [ sigma(alpha0)/8^v
                   + I(alpha0=0) tau(beta0)/8^(v+1) ],

sigma(x)=(-1)^(1+x),    tau(x)=(-1)^x.
```

It is exact for `v=1` at L3 and `v=2` at L4. Its chain mean is `r_v`, because `sigma` is balanced in `alpha0` and the conditional `tau` term is balanced in `beta0`.

## 6. Birth-pair valuation algebra and forward consistency

For a boundary birth pair at `L=v+1`,

```text
S0 = (q^v,0,0,0),     S1 = (q^v,0,0,q^v).
```

In `R_(v+1)` the residual valuation inputs are exact:

```text
E(S0) = 0,
E(S1) = (1+q^v)q^v = q^v      because 2v >= v+1.
```

Hence `r(S0)=v+1` (the zero-residual cap) and `r(S1)=v`. Under the carrier valuation sign-run:

- `S0` carries the base sign at every visible depth `1..v`;
- `S1` carries the same sign through depth `v-1` and the opposite boundary sign at depth `v`;
- the depth-`v` coefficients cancel in the pair mean;
- for `v>=2` the base sign is positive, giving mean `1+1/8+...+8^-(v-1)=r_v`;
- at `v=1` the base sign is negative but there is no surviving lower shell, so the mean is exactly `1`.

The measured birth rows match this exactly. The `v=1,L=2` row is an independent exact convolution control included only to expose the recurrence; the precision-3/4 rows are the cache/projection rows central to this audit.

| v | L | branch ratios | pair mean |
|---:|---:|---|---:|
| 1 | 2 | `7/8 = 1-1/8`, `9/8 = 1+1/8` | `1` |
| 2 | 3 | `73/64 = 1+1/8+1/64`, `71/64 = 1+1/8-1/64` | `9/8` |
| 3 | 4 | `585/512 = 1+1/8+1/64+1/512`, `583/512 = 1+1/8+1/64-1/512` | `73/64` |

This is the cleanest mechanism for the geometric partial sums. It is exact finite algebra conditional on the carrier valuation law; it is not yet an independent general theorem.

### v3 forward prediction

Count-only automaton refinement was checked without using a precision-5 measure: each v3/L4 birth parent has exactly four death-positive lifts, all with death probability `1/2`, hence the expected v3/L5 interior count is `8`.

The weighted prediction is therefore

```text
count                         8
precision-5 state space       2^18
uniform-count fraction        8/2^18 = 1/32768
enhancement                   73/64
predicted v3/L5 chain mass    73/2097152.
```

If the width-2 shifted shell law persists, the stronger per-state prediction is

```text
rho_3(alpha,beta)
  = 73/64 + sigma(alpha0)/512 + I(alpha0=0) tau(beta0)/4096,
```

whose complete-chain mean is exactly `73/64`.

### What precision 4 does and does not validate

Validated directly here:

- exact v3/L4 boundary birth masses;
- exact `H=0` boundary-injection mass partition;
- count-only existence of four positive lifts per v3 birth parent;
- the width-2 shifted shell law at v1/L3 and v2/L4;
- exact closure of `count x uniform x enhancement` at v1, v2, and the v3 birth pair.

Not validated here:

- precision-5 masses of the eight v3/L5 interior states;
- spectral neutrality of the v3 birth refinement cosets;
- the strong per-state shifted-shell prediction at v3/L5;
- v2 zero-parent regeneration masses at `L4->L5`;
- any death loss requiring precision-5 input measure.

Thus the honest statement is: precision 4 validates the v3 boundary injection and makes a sharp forward prediction; it does not validate v3 interior-chain refinement.

## 7. Negative knowledge and boundaries

1. Complete-chain cancellation is not pointwise uniformity. Individual ratios range at v1/L4 from `439/512` to `9/8`.
2. Mass ratio is not a function only of the terminal strip key across depths. The keyed v2-minus-v1 differences are nonzero; only their aggregate is the geometric increment.
3. The eight-lift affine law is for zero-death regenerating parents. Boundary birth positive parents have four death-positive lifts. These modes must remain separate.
4. Death-positive strip images are top-flipped companions of the inverse-norm graph at width `k>=2`; regenerating zero parents strip to the exact inverse-norm graph. Conflating the two classes is incorrect.
5. Width `k=1` is exceptional: the graph cardinality is one but the birth chain has two states.
6. Unfiltered odd-state fiber death tests overestimate death. The all-even mortality scope is essential.
7. Constant product propagation remains exactly refuted. The mechanism is additive carrier-depth accumulation followed by neutrally transported ratios.
8. The general proof burden is unchanged: prove the carrier valuation law symbolically, prove regeneration orthogonality at general width, and prove the sign/multiplicity recursion. The finite bookkeeping no longer has a numerical gap at precision 3/4.

## Artifact map

- Full exact rows, integer masses, residual valuations, lift-level coset tables, character-neutrality sums, negative knowledge: `results/agent_weighted_count.json`
- Input cache: `work/dist4_measure.pkl`
- Related carrier mechanism: `notes/kcov3/AGENT_CARRIER_PROOF.md`
- Prior enhancement investigation: `notes/kcov3/AGENT_ENHANCEMENT.md`
- Strip algebra: `notes/kcov3/AGENT_FIBER_REDUCTION.md`
