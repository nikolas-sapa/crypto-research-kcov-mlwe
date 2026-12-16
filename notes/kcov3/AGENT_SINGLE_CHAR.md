# Agent single-character support, precision 4

Date: 2026-12-16. Machine-readable companion: `results/agent_single_char.json`.

Scope: exact transition `L=3 -> L=4` in the rank-one xor-digit model. This isolates the missing mixed-character link in `AGENT_ATOM_ASSEMBLY.md`; it does not claim a general-precision or inverse-limit theorem.

## Verdict

- The M5 control reproduces exactly: 31/31 fiber-active even states at v1/v2 have nontrivial digit-marginal Walsh support only on the new-`D` character, with coefficient `+-2^37` whenever nonzero. There are 8 nonzero-bias states and 23 zero-only states.
- The orbit-cancellation hypothesis is confirmed, but in a sharper form than the naive `h0` pairing. The initial factor makes `h0` a universal sign-reversing anchor. Most mixed digit characters are already magnitude-invariant under flipping `h0`; three exceptional mixed characters require a cross pairing `h0+b0` or `h0+a0`.
- Exact finite theorem at this precision: for every raw precision-3 cylinder center satisfying `H0=A0=B0=0`, every mixed digit moment vanishes. All 128/128 such centers have support contained in `{0,chi_d}`, and every nonzero `chi_d` coefficient is exactly `+-2^37`.
- The v1/v2 mortality scope is a corollary, not the mechanism: positive-valuation v1/v2 states have `H0=0`, and the all-even mortality scope has `A0=B0=0`.
- Single-character support is not chain-specific. It holds also for non-death-positive, inactive, v2, and `H=0` centers inside the same low-bit scope. It is not universal outside that scope: odd-`H` fiber-active even-`A/B` states include exact mixed-character counterexamples, including one state with all 15 nontrivial digit characters nonzero.
- Machine control over all 31 M5 states: phased annihilator inversion agrees with direct digit FWHT in 496/496 character rows; all 434/434 mixed-character phased orbit sums are exactly zero; all 434/434 canonical pair residuals are exactly zero.

## 1. Controls reproduced

Measure cache: `work/dist4_measure.pkl`, SHA-256

```text
cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256
entries      16384
nonzero      14336
total mass   72057594037927936 = 2^56
rebuild mismatches: 0
```

Packing and digit-index conventions are unchanged:

```text
H positions 0..3, A positions 4..6, B positions 7..9, D positions 10..13
U = span{e3,e6,e9,e13}
  h = new H bit at packed position 3
  a = new A bit at packed position 6
  b = new B bit at packed position 9
  d = new D bit at packed position 13
```

The 16-point digit FWHT index has bit order `(d,a,b,h)` as bits `(0,1,2,3)`. Thus index 1 is `chi_d`, index 2 is `chi_a`, index 3 is `chi_d chi_a`, and index 15 is the full mixed digit character.

For the two deviating v1 states `(2,0,2,0)` and `(6,0,2,0)` the control coefficient is exactly

```text
M_d = +137438953472 = +2^37.
```

For `(2,0,0,0)` and `(6,0,0,0)` it is `-2^37`. At v2 the nonzero rows are `(4,0,0,0)`, `(4,0,2,0)`, `(4,2,0,4)`, and `(4,2,2,4)`. Full exact rows are in the JSON companion.

## 2. Exact inversion and factor anatomy

For a precision-3 center `c` embedded in the low positions and a digit character `kappa` supported in `U`, write

```text
M_kappa(c) = sum_{u in U} (-1)^(kappa.u) mass(c+u).
```

The annihilator coordinates are exactly

```text
eta=(h0,h1,h2,a0,a1,b0,b1,d0,d1,d2)
```

at packed positions

```text
(0,1,2,4,5,7,8,10,11,12).
```

Coset inversion gives

```text
M_kappa(c) = 2^-10 sum_eta (-1)^(eta.c) W(kappa+eta).       (1)
```

The measure coefficients factor pointwise as

```text
W(chi) = W_initial(chi) W_inc(chi)^2.                        (2)
```

This was revalidated at all 16384 characters with zero mismatches.

### Initial factor: the h0 sign anchor

The initial state has `H=1`, so the lowest H character coordinate contributes a fixed sign. If `r=chi_D` and `t=top(r)`, the exact precision-4 rule is

```text
W_initial = (-1)^h0 Nhat(r)^3

Nhat(0) = 2^8
Nhat(r) = (-1)^(r_(t-1)) 2^(8-t)    for t>=1
Nhat(1) = 0.
```

Equivalently, for `t>=1`,

```text
W_initial = (-1)^(h0 xor r_(t-1)) 2^(24-3t).
```

This rule was revalidated at all 16384 characters with zero mismatches. The important structural consequence is independent of the D details:

```text
flipping h0 reverses the sign of W_initial and never changes its magnitude.
```

Neither `a0` nor `b0` occurs in the initial factor.

### Increment factor: exact quadratic-radical magnitude law

The one-increment Fourier coefficient is an affine-quadratic exponential sum in the 16 input bits of the two increment inputs. Let `P_chi` be its polar matrix and `R_chi` the polar radical. The exact finite calculation used here is

```text
W_inc(chi)=0  unless the full exponent vanishes identically on R_chi;
if nonzero, |W_inc(chi)| = 2^(16-rank(P_chi)/2).                  (3)
```

The polar matrix was constructed digitwise from the exact norm ANF and the explicit `sigma` substitution in the multiplication term. Law (3) reproduces `abs(W_inc)` at all 16384 characters with zero mismatches. Since the measure contains `W_inc^2`, the inc sign is irrelevant; only its zero/nonzero status and magnitude matter.

Explicitly, interlace the first increment input `a=(x,y)` and the second `b=(u,v)` as

```text
z_(2i)=x_i, z_(2i+1)=y_i,
w_(2i)=u_i, w_(2i+1)=v_i          (0<=i<4).
```

The norm contribution in either interlaced vector `v` is

```text
<r,N> = sum_{n=0}^3 r_n v_n
      + sum_{n=0}^3 r_n sum_{i<j, i+j=2n-1} v_i v_j.
```

Write `y_(-1)=0`. Since `sigma_x` has digits `x_i+y_(i-1)` and `sigma_y` has digits `y_i`, the multiplication contribution for output digit `n=0,1,2` is exactly

```text
s0_n [ sum_{i+j=n}   (x_i+y_(i-1)) u_j
     + sum_{i+j=n-1} y_i v_j ]

+ s1_n [ sum_{i+j=n}   (x_i+y_(i-1)) v_j
       + sum_{i+j=n}   y_i u_j
       + sum_{i+j=n-1} y_i v_j ].
```

Every monomial here is either linear or a cross product of two input variables. Its coefficients give the linear vector and polar matrix used in (3); no numeric fitting is involved.

### Why `h0` is the correct first anchor inside the increment

The lowest norm digit is the linear input digit `z0=x0`. Consequently the `h0` character digit does not enter the polar matrix at all. Flipping `h0` cannot change the polar rank; it can only change whether the exponent vanishes on the radical. If the coordinate functional of `z0` lies in the polar rowspace, the flip is absorbed by a translation of the input variables and cannot change even the zero/nonzero status.

Exact rowspace evaluation over each annihilator orbit gives a sharp split:

```text
x0 in polar rowspace for 1024/1024 orbit characters:
  mixed indices except 3,13,15

x0 in polar rowspace for only 768/1024 orbit characters:
  indices 1 (pure d), 3, 13, 15
```

The 256 obstructed entries are exactly 128 unordered `h0` pairs. Their affine conditions on the annihilator coordinates `eta` are exact:

```text
index 1:   h2=0 and h1=b1
index 3:   h2=1 and d2=h1
index 13:  d2=h2 and h1 xor h2 xor a1 xor b1 xor d1 = 0
index 15:  d2=h2 and h1 xor h2 xor a1 xor d1 = 0
```

This is the algebraic origin of the pairing table below. Ordinary mixed directions are h0-pairable; indices 3, 13, and 15 need the cross repair; pure d remains unrepaired.

Rank/nonzero census over all 16384 characters:

```text
rank  characters  nonzero  zero
0     4           1        3
2     28          16       12
4     224         128      96
6     1792        1024     768
8     2048        2048     0
10    4096        4096     0
12    8192        8192     0
```

## 3. Pairing law for mixed digit characters

Let `tau` be a nonzero xor direction in

```text
span{h0,a0,b0}
```

and require `h0 in tau`. If

```text
|W_inc(chi+tau)| = |W_inc(chi)|,                                  (4)
```

then exactly

```text
W(chi+tau) = -W(chi).                                             (5)
```

Reason: the initial magnitude is unchanged, the inc magnitude is unchanged by (4), the inc sign disappears in the square, and flipping `h0` reverses the initial sign.

If the center satisfies

```text
H0=A0=B0=0,                                                        (6)
```

then `tau.c=0`, hence the cylinder phase is also invariant:

```text
(-1)^((eta+tau).c) = (-1)^(eta.c).                                (7)
```

Therefore the two phased orbit terms cancel exactly. The scope (6) is what makes the cancellation uniform in all the other center bits.

### Exact finite precision-4 invariance certificate

Applying the radical law (3) over the correct annihilator orbit gives the following exact finite classification.

1. For mixed digit indices

   ```text
   {2,4,5,6,7,9,11,12,14},
   ```

   `|W_inc|` is constant over the orbit: `2^11` for index 2 and `2^10` for the other eight. Hence `tau=h0` works trivially.

2. For indices `{8,10}`, `|W_inc|` is nonconstant but exactly invariant under flipping `h0`.

3. The exceptional mixed characters need cross pairings:

   ```text
   index 3   chi_d chi_a         use tau=h0+b0
   index 13  chi_d chi_b chi_h   use tau=h0+a0
   index 15  chi_d chi_a chi_b chi_h
                                 use tau=h0+a0
   ```

   These are canonical choices, not uniqueness claims; some composite directions also work. The cross direction is not a typo. It is consistent with the transposed A/B polar coupling in the multiplication term: the `d+a` obstruction is repaired through `b0`, while the `d+b+h` obstruction is repaired through `a0`.

4. For the pure `d` character, none of the four h0-containing candidates

   ```text
   h0, h0+a0, h0+b0, h0+a0+b0
   ```

   is magnitude-invariant. Each has exactly 128 magnitude-mismatched unordered orbit pairs out of 512, and every mismatch is a zero/nonzero pair rather than a magnitude change.

The resulting canonical pairing table is exact:

| digit index | character | pairing `tau` | nonzero opposite pairs | both-zero pairs |
|---:|---|---|---:|---:|
| 2 | `a` | `h0` | 448 | 64 |
| 3 | `d+a` | `h0+b0` | 448 | 64 |
| 4 | `b` | `h0` | 448 | 64 |
| 5 | `d+b` | `h0` | 512 | 0 |
| 6 | `a+b` | `h0` | 448 | 64 |
| 7 | `d+a+b` | `h0` | 512 | 0 |
| 8 | `h` | `h0` | 400 | 112 |
| 9 | `d+h` | `h0` | 512 | 0 |
| 10 | `a+h` | `h0` | 384 | 128 |
| 11 | `d+a+h` | `h0` | 512 | 0 |
| 12 | `b+h` | `h0` | 448 | 64 |
| 13 | `d+b+h` | `h0+a0` | 448 | 64 |
| 14 | `a+b+h` | `h0` | 448 | 64 |
| 15 | `d+a+b+h` | `h0+a0` | 448 | 64 |

For every row, each of the 512 unordered orbit pairs is either both-zero or an exact opposite pair; there are no one-zero pairs and no magnitude mismatches. Consequently, under scope (6), every mixed phased orbit sum in (1) is exactly zero.

A stronger unphased certificate also holds: for each mixed index 2..15, summing the eight coefficients over the `(h0,a0,b0)` subcube gives zero for every fixed choice of the other seven annihilator coordinates (128/128 subcubes per character). The phase-scoped pairing above is the part needed for the cylinder theorem.

## 4. Why `chi_d` is the unique nontrivial survivor

The pure-`d` orbit is exceptional because its inc zero/nonzero pattern depends selectively on `h0`. For the h0 flip, the 128 one-zero unordered pairs split exactly as

```text
64 backbone pairs:   h2=0,h1=1,b1=1, nonzero iff d2=h0
64 secondary pairs:  h2=0,h1=0,b1=0, nonzero iff h0=a1.
```

These are exactly the two h0-selective branches already isolated in the orbit assembly. In each branch precisely one side of an h0 pair survives, so the universal anti-pair cancellation fails. Adding `a0` and/or `b0` to the flip does not restore global magnitude invariance for pure `d`: each of the four candidate directions still has 128/512 mismatched unordered pairs.

This obstruction does not by itself prove the nonzero value of `M_d`; it removes the cancellation mechanism. The nonzero sign and magnitude are supplied by the already derived pure-`d` piecewise orbit law and its phased inversion in `AGENT_ATOM_ASSEMBLY.md`, reproduced here by the M5 control: nonzero `M_d` is always exactly `+-2^37` in the validated scope.

Thus the finite support mechanism is:

```text
initial H=1 anchor
  -> h0 flips the sign of every measure coefficient
  -> quadratic-radical magnitude certificate chooses a low-bit tau for every mixed kappa
  -> H0=A0=B0=0 makes the cylinder phase tau-invariant
  -> mixed orbit contributions cancel in exact pairs
  -> chi_d alone evades this cancellation through selective h0 zero/nonzero branches
  -> digit Walsh support is contained in {0,chi_d}.
```

## 5. Exact phased orbit samples

The following rows are direct phased orbit computations, not just digit FWHT readouts. `raw sum` is the unnormalized sum in (1), equal to `1024 M_kappa`.

| center | character | raw phased orbit sum | pair behavior |
|---|---|---:|---|
| `(2,0,2,0)` | `d+a` (index 3) | `0` | 448 opposite nonzero pairs, 64 zero pairs |
| `(2,0,2,0)` | `d+b` (index 5) | `0` | 512 opposite nonzero pairs |
| `(2,0,2,0)` | `a+h` (index 10) | `0` | 384 opposite nonzero pairs, 128 zero pairs |
| `(2,0,2,0)` | full index 15 | `0` | 448 opposite nonzero pairs, 64 zero pairs |
| `(4,0,0,0)` | `d+a` | `0` | 448 opposite nonzero pairs, 64 zero pairs |
| `(2,2,2,6)` | `d+b` | `0` | 512 opposite nonzero pairs |
| `(0,0,1,2)` | `d+a` | `140737488355328 = 2^47` | 448 same-phase reinforcement pairs |
| `(0,1,0,1)` | `d+b+h` | `140737488355328 = 2^47` | 448 same-phase reinforcement pairs |
| `(1,0,0,4)` | `a` | `9007199254740992 = 2^53` | 448 same-phase reinforcement pairs |
| `(1,0,0,4)` | `d+b` | `35184372088832 = 2^45` | 512 same-phase reinforcement pairs |
| `(1,0,0,4)` | `d+b+h` | `492581209243648 = 7*2^46` | 448 same-phase reinforcement pairs |

The last five rows are outside the phase-neutrality scope. They show exactly why the center bits matter: the coefficient anti-pairing still holds, but the cylinder phase flips across `tau`, converting cancellation into reinforcement.

## 6. Generality and negative knowledge

### Raw-center census

Exhaustive scan of all 1024 raw precision-3 centers, stratified by `(H0,A0,B0)`:

| `(H0,A0,B0)` | centers | mixed-character violations | any nontrivial support |
|---|---:|---:|---:|
| `(0,0,0)` | 128 | 0 | 16 |
| `(0,0,1)` | 128 | 16 | 16 |
| `(0,1,0)` | 128 | 16 | 16 |
| `(0,1,1)` | 128 | 16 | 16 |
| `(1,0,0)` | 128 | 46 | 48 |
| `(1,0,1)` | 128 | 16 | 16 |
| `(1,1,0)` | 128 | 0 | 0 |
| `(1,1,1)` | 128 | 0 | 0 |

Hence `(0,0,0)` is a sufficient exact scope, not a necessary one; some outside rows are accidentally zero or pure-`d`.

### Non-chain even states

Interpreting “even” as the mortality parity condition `A,B` even:

| fiber-active even-`A/B` class | states | mixed violations |
|---|---:|---:|
| odd H, qv code 0, `H in {1,3,5,7}` | 80 | 30 |
| v1, `H in {2,6}` | 24 | 0 |
| v2, `H=4` | 7 | 0 |
| `H=0` (qv code 3 in the audit convention) | 7 | 0 |

Thus:

- within v1/v2, all 21 zero-death states also pass the support law, so support is not death-chain-specific;
- raw inactive centers inside `H0=A0=B0=0` also pass, so fiber activity is not the mechanism;
- outside v1/v2 there are still clean positive results when `H0=0` (for example `H=0`);
- however the property is not universal for non-chain even states: 30 of the 80 odd-`H` fiber-active even-`A/B` states have mixed-character support.

A sharp counterexample is the fiber-active even state `(1,0,0,4)`: every one of the 15 nontrivial digit characters is nonzero. Its coefficients are exactly

```text
indices 1,3,13,15:    481036337152 = 7*2^36
indices 2,10:         8796093022208 = 2^43
indices 4,6,12,14:    2199023255552 = 2^41
indices 5,7,9,11:     34359738368 = 2^35
index 8:              52776558133248 = 3*2^44
```

Other exact counterexamples:

```text
(3,0,0,0): only index 3, coefficient +2^37
(5,0,0,0): indices 8,10,13,15 nonzero
(0,0,1,2): only index 3, coefficient +2^37 (outside even-B scope)
```

These are negative knowledge: the original M5 statement cannot be broadened to all even-`A/B` states without a positive-valuation/low-bit hypothesis.

## 7. Proof-chain section added by this investigation

At finite precision 4, the missing support lemma can now be written as:

```text
pointwise measure factorization
  -> exact initial norm factor with mandatory (-1)^h0 sign
  -> exact quadratic polar-radical magnitude law for inc
  -> finite low-bit magnitude-invariance certificate for every mixed digit character
  -> exact anti-pairing W(chi+tau)=-W(chi)
  -> phase invariance on centers with H0=A0=B0=0
  -> pairwise vanishing of every phased mixed-character orbit sum
  -> annihilator inversion gives M_kappa(c)=0 for every mixed kappa
  -> pure-d selective h0 zero/nonzero branches prevent the same cancellation
  -> support subset {0,chi_d}; nonzero chi_d coefficient +-2^37.
```

The two-valued digit marginal is then immediate Fourier inversion. If `T=M_0` and `S=M_d`, the mass at a digit pattern `(d,a,b,h)` is

```text
(T + (-1)^d S)/16,
```

independent of `(a,b,h)`. For the deviating v1 states `T=440*2^37` and `S=+2^37`, giving the already observed exact pattern masses

```text
d=0: 441*2^33    conditional fraction 441/7040
d=1: 439*2^33    conditional fraction 439/7040.
```

## 8. Exactly what remains precision-4-specific

The structural pairing argument is portable, but the following inputs are finite precision-4 certificates here:

1. the evaluated radical/invariance table, especially the constant-rank mixed classes and the three cross repairs `(3,13,15)`;
2. the exact absence of a magnitude-preserving low-bit pairing for pure `d`, and its 64+64 branch split;
3. the surviving coefficient magnitude `2^37`;
4. fiber activity, death positivity, and all v1/v2 census statements;
5. the raw-center generality census over 1024 precision-3 centers.

The general-precision missing theorem is therefore precise: prove the analogous low-bit quadratic-radical invariance/cross-pairing classification at transition `L -> L+1`, or prove a higher-level input-shear symmetry implying it. Until then this note closes the symbolic mixed-character gap only at the finite precision-4 atom.

## Artifact map

- Machine-readable derivation data, complete M5 rows, pairing tables, radical histogram, census, counterexamples, and phased orbit samples: `results/agent_single_char.json`
- Prior orbit law used for the pure-`d` survivor: `notes/kcov3/AGENT_ORBIT_ASSEMBLY.md`
- Atom chain into which this lemma inserts: `notes/kcov3/AGENT_ATOM_ASSEMBLY.md`
