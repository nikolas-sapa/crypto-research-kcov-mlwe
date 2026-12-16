# Agent enhancement, precision 4

Date: 2026-12-16. Machine-readable companion: `results/agent_enhancement.json`.

Status: exact finite algebra at precision 4. This isolates the enhancement mechanism and its missing general-precision links. It is not yet a proof of Lemma L2.

## Verdict

- Controls reproduce exactly: total mass `2^56`, transition `3->4` dead masses `2047/524288` at v1 and `1151/2097152` at v2.
- The birth-pair digit marginals are rigid: the `(4,0,0,0)` cylinder has only the zero mode and the new-`D`-digit mode; the `(4,0,0,4)` cylinder has only the zero mode.
- Birth-pair mass enhancement is an interference-orbit phenomenon, but it is not the same orbit as the death digit bias. The mass enhancement uses the base character `0`; the death/new-`D` digit bias uses base character packed bit 13.
- The exact mass ratios decompose as

```text
(4,0,0,0): 73/64 = 1 + 1/8 + 1/64
(4,0,0,4): 71/64 = 1 + 1/8 - 1/64
pair mean:   9/8  = 1 + 1/8.
```

- The shared `1/8` enhancement is carried by low-height interference characters in the `B` digit-position-0 sector. The asymmetric `+-1/64` term is carried by the `A` digit-position-1 plus `D` digit-position-2 sector and changes sign with the cylinder center.
- The regeneration automaton transports these ratios without multiplying them: every measured selected affine lift coset is spectrally neutral for the biased digit marginal of its parent cylinder. A constant per-precision multiplicative cascade is exactly refuted.
- At precision 4 the chain ratios are the partial geometric sums

```text
r1 = 1
r2 = 9/8  = 1 + 1/8
r3 = 73/64 = 1 + 1/8 + 1/64,
```

exactly `c_v/8^(v-1)` for `c_v=(8^v-1)/7`. The missing theorem is the general-`L` spectral/neutrality/sign-multiplicity recursion, not another finite numerical fit.

## Input and controls

Cache: `work/dist4_measure.pkl`, SHA-256

```text
cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256
```

Packing: H bits 0-3, A bits 4-6, B bits 7-9, D bits 10-13. Total mass exactly

```text
72057594037927936 = 2^56.
```

Independent in-memory enumeration of the transition `3->4` cylinders gives:

| valuation | dead integer mass | dead fraction | target | pass |
|---|---:|---:|---:|---|
| v1 | `281337537757184` | `2047/524288` | `2047/524288` | yes |
| v2 | `39548058861568` | `1151/2097152` | `1151/2097152` | yes |

Birth-pair controls:

| parent state | cylinder integer mass | cylinder fraction | ratio to uniform cylinder | dead integer mass | dead fraction |
|---|---:|---:|---:|---:|---:|
| `(4,0,0,0)` | `80264348827648` | `73/65536` | `73/64` | `20031727468544` | `583/2097152` |
| `(4,0,0,4)` | `78065325572096` | `71/65536` | `71/64` | `19516331393024` | `71/262144` |

Thus the cylinder ratios are `73` and `71` in units of `1/64`, sum `144` against uniform prediction `128`, and pair ratio exactly `144/128=9/8`. The occasionally abbreviated `71/262144` figure is the second state's dead mass, not its full cylinder mass; the full cylinder is `71/65536`.

At the transition-cylinder level the complete-chain ratios are also exact: v1 has eight cylinders of total mass `1/128` against uniform prediction `8/1024=1/128` (ratio `1`), while the v2 birth pair has total mass `9/4096` against uniform prediction `2/1024=1/512` (ratio `9/8`).

## Exact digit-marginal Walsh coefficients

Digit-marginal index order is

```text
bit0 = dd (new D bit3, packed bit13)
bit1 = a  (new A bit2, packed bit6)
bit2 = b  (new B bit2, packed bit9)
bit3 = h  (new H bit3, packed bit3).
```

The unnormalized 16-point FWHT coefficients of the two birth cylinders are exactly:

| parent state | nonzero digit-marginal coefficients |
|---|---|
| `(4,0,0,0)` | index 0: `80264348827648 = 73*2^40`; index 1: `+137438953472 = +2^37` |
| `(4,0,0,4)` | index 0: `78065325572096 = 71*2^40` |

All other digit-marginal coefficients are exactly zero. Consequences:

- the mass enhancement is the zero-mode excess over uniform;
- the death-relevant digit bias is the separate index-1 (`dd`) coefficient;
- in the `(4,0,0,0)` cylinder every `dd=0` child has point-mass ratio `585/512` to uniform and every `dd=1` child has ratio `583/512`;
- in the `(4,0,0,4)` cylinder all sixteen children have point-mass ratio `71/64`.

The first point-ratio split follows exactly by inverse FWHT:

```text
(73*2^40 + 2^37)/16 / 2^42 = 73/64 + 1/512 = 585/512
(73*2^40 - 2^37)/16 / 2^42 = 73/64 - 1/512 = 583/512.
```

## Fixed-precision chain ratios

Exact death-positive chain masses in the precision-4 input measure, restricted to the validated even-`A`, even-`B`, nonzero-even-`H` scope:

| valuation | count | death probability | chain mass integer | chain mass fraction | uniform-count fraction | ratio |
|---|---:|---:|---:|---:|---:|---:|
| v1 | 64 | `1/2` | `281474976710656` | `1/256` | `1/256` | `1` |
| v2 | 8 | `1/2` | `39582418599936` | `9/16384` | `1/2048` | `9/8` |
| v3 | 2 | `1/4` | `10033043603456` | `73/524288` | `1/8192` | `73/64` |

Point-mass ratio histograms:

```text
v1: 439/512 x8, 441/512 x8, 57/64 x16, 9/8 x32
v2: 583/512 x2, 585/512 x2, 71/64 x4
v3: 583/512 x1, 585/512 x1
```

The ratios are exactly

```text
r_v = c_v/8^(v-1),  c_v=(8^v-1)/7,
```

and equally exactly

```text
r_v = sum_(j=0)^(v-1) 8^-j
```

for `v=1,2,3` in this measure. Increments are rigid:

```text
r2-r1 = 1/8
r3-r2 = 1/64.
```

Multiplicative increments are `r2/r1=9/8` and `r3/r2=73/72`, hence not a constant or naturally geometric per-precision factor. A constant product cascade fails exactly: `(9/8)^2=81/64`, while the measured `r3` is `73/64`, discrepancy `1/8`. By contrast the additive increments are exactly successive powers `1/8` and `1/64`, matching the strip-cancellation structure of `c_v`. A varying-product factorization is not independently constrained by one precision.

## Annihilator geometry for the birth cylinders

The transition cylinder varies the four new high digit positions

```text
U = span{e3,e6,e9,e13}
```

corresponding to H3, A2, B2, D3. Its annihilator has free positions

```text
F* = {0,1,2,4,5,7,8,10,11,12},
```

size `1024=2^10`. The two cylinder centers and their phase laws are:

| cylinder | packed center | phase on annihilator character eta |
|---|---:|---|
| `(4,0,0,0)` | `4` (H position 2) | `(-1)^h2` |
| `(4,0,0,4)` | `4100` (H position 2 + D position 2) | `(-1)^(h2 xor d2)` |

Here `h0,h1,h2`, `a0,a1`, `b0,b1`, `d0,d1,d2` denote character digits at H positions 0-2, A positions 0-1, B positions 0-1, and D positions 0-2.

For any digit character zeta on the varied bits,

```text
M_c(zeta) = 2^-10 sum_(eta in span F*) (-1)^(eta.c) W(zeta+eta),
```

with the unnormalized full-measure Walsh coefficients `W`.

## Mass-enhancement orbit: exact decomposition

For total cylinder mass use base character `zeta=0`. Subtracting the uniform zero-character contribution `W(0)=2^56` leaves the exact enhancement orbit sums

```text
D0 center:  10133099161583616 = 9*2^50
D4 center:   7881299347898368 = 7*2^50
pair sum:   18014398509481984 = 2^54
difference:  2251799813685248 = 2^51.
```

After division by the annihilator normalization `2^10`, these are exactly the measured mass excesses `9*2^40` and `7*2^40` over the uniform cylinder mass `2^46`.

### Carrier sectors

After aggregating the H/D annihilator variables, all exact nonzero enhancement contributions are:

| character sector | D0 aggregate | D4 aggregate | interpretation |
|---|---:|---:|---|
| `a1=0,b0=1,b1=0,d2=0`, `a0` free | `+2^52` per `a0` leaf | `+2^52` per `a0` leaf | shared enhancement |
| `a1=1,b1=0,d2=1`, `a0,b0` free | `+2^48` per `(a0,b0)` leaf | `-2^48` per `(a0,b0)` leaf | center-dependent asymmetry |
| all other sectors | `0` | `0` | exact cancellation |

There are two shared leaves and four asymmetry leaves, hence

```text
shared per center:     2 * 2^52 = 2^53
asymmetry in D0:       4 * 2^48 = +2^50
asymmetry in D4:      -4 * 2^48 = -2^50.
```

Normalizing by `2^10` and comparing with uniform cylinder mass `2^46` gives exactly

```text
shared contribution:     +2^43 / 2^46 = +1/8
asymmetry contribution: +-2^40 / 2^46 = +-1/64.
```

Therefore

```text
D0 ratio = 1 + 1/8 + 1/64 = 73/64
D4 ratio = 1 + 1/8 - 1/64 = 71/64.
```

Pure H/D characters contribute net zero. Interference characters carry the entire enhancement.

### Restricted finite coefficient rules

In the shared-carrier sector

```text
a1=0, b0=1, b1=0, d2=0, h1=1, h2=0      (a0 free),
```

the exact precision-4 rule, validated on all 64 rows with zero mismatches, is

```text
W = (-1)^h0 2^52   if d1=0 and d0=0
W = +2^51          if d1=1 and h0=d0
W = 0              otherwise.
```

The first family cancels in the `h0` pair. The second is a positive, zero-conditioned backbone. Its factor rows are exact:

```text
d0=0,d1=0:        init = (-1)^h0 2^24, inc = +2^14, W = (-1)^h0 2^52
d1=1,h0=d0:       init = +2^21,          inc = +-2^15, W = +2^51.
```

In the asymmetry-carrier sector

```text
a1=1, b1=0, d2=1, h1=1, h2=0           (a0,b0 free),
```

the exact rule, validated on all 128 rows with zero mismatches, is

```text
W = +2^46   iff d1=h0,
W = 0       otherwise.
```

Its nonzero factor rows have `init=+2^18` and `inc=+-2^14`. Since the D4 center phase contains `(-1)^d2` and this sector has `d2=1`, every asymmetry backbone coefficient changes sign between the two birth cylinders.

This is direct evidence that the enhancement is an interference-orbit assembly: not a single character, but cancellation plus zero-conditioned survival inside the annihilator orbit.

### Even-scope cylinder mass law decoded from the backbones

The two backbone phase laws combine into a simple exact cylinder-ratio law in the validated all-even parent scope `H in {0,2,4,6}`, `A,B in {0,2}`. Write center/state bits as `h1`, `a1`, and `d0,d1,d2`. Then, for every one of the 128 such parent cylinders, zero exceptions,

```text
R(H,A,B,D)
  = 1
    + I[d0=0]        (-1)^(h1 xor d1)       / 8
    + I[d0=0,d1=0]   (-1)^(h1 xor a1 xor d2) / 64.
```

In this scope the ratio is independent of `h0,h2,a0,b0,b1`.

This formula is not a fitted digit law; it is exactly what the two interference backbones produce after center phases are imposed:

- **Shared `1/8` term.** The positive shared backbone has character digits `chi_h1=chi_d1=1` and matched pairs `chi_h0=chi_d0`. In the all-even scope `center h0=a0=b0=0`. If center `d0=1`, the two matched branches acquire opposite phases and cancel; if `d0=0`, they survive with common sign `(-1)^(h1+d1)`. Its normalized magnitude is exactly `1/8`.
- **Asymmetric `1/64` term.** The asymmetry backbone has fixed character digits `chi_h1=chi_a1=chi_d2=1`. The free `chi_d0` character cancels the sum when center `d0=1`; the matched `chi_h0=chi_d1` pair cancels it when center `d1=1`. When active, its sign is exactly `(-1)^(h1+a1+d2)` and its normalized magnitude is `1/64`.

Thus the enhancement is not merely located in interference characters abstractly: its sign rules are the center phases of explicit zero-conditioned interference backbones. A direct residual test strengthens this: for all 128 even-scope centers, the two filtered positive backbone families alone reproduce the full phased enhancement orbit sum exactly, with zero residual mismatches. All other orbit coefficients cancel.

Immediate substitutions:

```text
v2 birth, H=4,A=B=0:
  h1=a1=d0=d1=0
  R = 1 + 1/8 + (-1)^d2/64
  d2=0 -> 73/64,  d2=1 -> 71/64.

v1 regenerating parents, H=2 or 6:
  h1=1
  D divisible by 4 -> R = 1 - 1/8 - (-1)^(a1 xor d2)/64
  D with d1=1      -> R = 1 + 1/8.
```

The second line is exactly the `55/64`, `57/64`, `9/8` parent-class split used by the v1 cancellation below.

## Death digit-bias orbit: related but distinct

For the `dd` digit marginal, the base character is packed bit 13. Exact orbit sums are:

| phase | raw orbit sum | normalized digit coefficient |
|---|---:|---:|
| unphased | `+140737488355328 = +2^47` | `+2^37` |
| `(4,0,0,0)` center | `+2^47` | `+2^37` |
| `(4,0,0,4)` center | `0` | `0` |

The established 64-character backbone is

```text
b1=1, h1=1, h2=0, d2=h0,
```

with `h0,d0,d1,a0,a1,b0` unconstrained. Every backbone coefficient is `+2^41` before center phase.

For the D0 center, `h2=0` on the whole backbone, so the phase is uniformly positive and the backbone sums to

```text
64 * 2^41 = 2^47.
```

For the D4 center the extra phase is `(-1)^d2`; since the backbone obeys `d2=h0` and `h0` is free, it splits exactly into 32 positive and 32 negative coefficients and cancels to zero. This is the exact orbit reason why only the `(4,0,0,0)` birth cylinder carries the `+2^37` digit bias.

Important distinction: the death digit-bias backbone requires `b1=1`; the shared mass-enhancement carrier aggregates through the `b0=1,b1=0` sector. The enhancement and the correction atom share the same orbit machinery but are different characters and different backbones.

## Regeneration transport and cascade

The exact automaton mass-flow rows are in `results/agent_enhancement.json`. The finite transport law is:

```text
selected-chain mass ratio = parent-cylinder mass ratio
```

for every measured parent. The reason is spectral neutrality of the selected affine lift coset: whenever the parent cylinder has a nonzero `dd` marginal coefficient, the selected coset has equal numbers of `dd=0` and `dd=1` lifts, so that character sums to zero. Some selected cosets are `dd`-constant, but exactly those parents have zero `dd` coefficient. Thus equal-`dd` counting is not itself the law; orthogonality to the nonzero digit-marginal characters is.

Exact parent-ratio classes:

| role | parent count/type | cylinder ratio | selector density | selected ratio |
|---|---|---:|---:|---:|
| v1 regenerating | two `(2/6,0,0,0)` parents | `55/64` | `1/2` | `55/64` |
| v1 regenerating | two `(2/6,0,2,4)` parents | `57/64` | `1/2` | `57/64` |
| v1 regenerating | `(2,2,0,2)`, `(2,2,2,2)`, `(6,2,0,6)`, `(6,2,2,6)` | `9/8` | `1/2` | `9/8` |
| v2 birth vertical | `(4,0,0,0)` | `73/64` | `1/4` | `73/64` |
| v2 birth vertical | `(4,0,0,4)` | `71/64` | `1/4` | `71/64` |
| v3 boundary injection | `(0,0,0,0)` cylinder, selected `h=1,a=b=0` | `73/64` | `1/8` | `73/64` |

The resulting chain means are exact:

```text
v1: [2*(55/64)+2*(57/64)+4*(9/8)]/8 = 1
v2: [(73/64)+(71/64)]/2 = 9/8
v3 boundary injection: 73/64.
```

Write

```text
E = 1/8,  delta = 1/64 = E^2.
```

The same classes have the exact signed geometric form

```text
73/64 = 1+E+delta
71/64 = 1+E-delta
55/64 = 1-E-delta
57/64 = 1-E+delta
 9/8  = 1+E.
```

Hence the v1 cancellation is exactly

```text
2*(-E-delta) + 2*(-E+delta) + 4*(+E) = 0.
```

This is the clearest finite mechanism found: the automaton does not create a product of enhancement factors. It transports parent ratios through neutral affine cosets, while signed parent classes cancel one geometric term at a time down the stripping/valuation cascade.

A second exact finite pattern is visible at birth:

```text
v2 cylinder ratios: mean 9/8,  half-difference 1/64 = E^2
v3 birth point ratios: mean 73/64, half-difference 1/512 = E^3.
```

Equivalently the observed branch form is `r_v +- E^v` at v2 and v3. This pattern is exact at precision 4 but is not yet proved as a general-`v` law.

## Negative knowledge

- Constant per-precision product propagation is dead: `(9/8)^2=81/64 != 73/64`.
- The mass-enhancement orbit (`zeta=0`) and the death digit-bias orbit (`zeta=e13`) are distinct. The shared enhancement carrier is a `b0` sector; the digit-bias backbone is a `b1` sector.
- Pure H/D characters have zero net enhancement. Interference is the entire mechanism.
- Literal equal-`dd` selection is not universal. The correct finite condition is annihilation of the parent's nonzero digit-marginal characters.
- Numerical orbit-sum matching alone is not structural identification. The free positions used here are fixed by the actual cylinder direction subspace.
- The geometric sum and `r_v +- 8^-v` branch pattern are exact finite observations only; they are not yet induction hypotheses proved at general precision.

## Missing links for Lemma L2

1. **General-precision carrier theorem.** Prove the convolution-piece spectral rules that imply the two restricted mass-carrier laws at every precision.
2. **General regeneration orthogonality.** Prove that every automaton-selected affine lift coset annihilates all biased digit-marginal characters of its parent cylinder.
3. **Sign and multiplicity recursion.** Prove the exact signed weights of parent ratio classes that delete one geometric term per stripping/valuation descent.
4. **Boundary injection.** Prove why the new boundary birth class follows the plus branch (`1+E+E^2` at precision 4) rather than the paired average.
5. **Automaton closure.** The valuation-position direction law is already known to fail at v1/L4 (`results/regeneration_law.json`), so the transport statements here are exact finite precision-4 facts, not a closed general automaton proof.

## Artifact map

- Full machine-readable audit: `results/agent_enhancement.json`
- Input cache: `work/dist4_measure.pkl`
- Prior orbit machinery: `notes/kcov3/AGENT_ORBIT_ASSEMBLY.md`
- Conditional proof target: `notes/kcov3/INVLIM2_CONDITIONAL_PROOF.md`
