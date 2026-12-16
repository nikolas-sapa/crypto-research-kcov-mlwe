# Zero-mode carrier proof: valuation form of the cylinder mass law

Date: 2026-12-16. Machine-readable companion: `results/agent_carrier_proof.json`.

Status: exact finite algebra and a precise general-precision conjecture. The cylinder ratio law is now decoded in a width-parametric digit-valuation form and verified exhaustively in the all-even scope at widths `L=4,5,6,7`. The spectral factorization, annihilator inversion, and initial-piece height law are proved or theorem-grade inputs. The general symbolic derivation of the inc-piece carrier/backbone rules and of the positional orthogonality cascade remains open; every such step is marked below.

## Verdict

The precision-4 law is not a two-term accident and it is not an absolute-position copy-and-paste law. At width `L`, with parent width `w=L-1`, the full visible cascade is controlled by the valuation of one carryless-polynomial residual:

```text
E(H,A,B,D) = (1+H)D + N(A,B)        in R_w = F2[q]/(q^w),
```

where addition is xor and

```text
N(A,B)=A^2+qAB+qB^2.
```

If `r=v_q(E)` (capped at `w` when `E=0`) and `sigma=(-1)^(h1)`, the exact finite coefficient tuple is a single sign-run:

```text
c_k = sigma    for 1 <= k < r,
c_r = -sigma   when r <= w-1,
c_k = 0        for k > r,
```

and

```text
R_L(H,A,B,D) = 1 + sum_(k=1)^(w-1) c_k/8^k.
```

Equivalently,

```text
R_L = 1
      + sigma sum_(k=1)^min(r,w-1) 8^-k
      - 2 sigma 8^-r I[1 <= r <= w-1].
```

This one statement reproduces the original precision-4 law, the width-dependent `1/512` correction at L5, the `1/4096` correction at L6, and the `1/32768` correction visible at L7. It was exact on:

```text
L4:   128 / 128 even-scope parent cylinders
L5:  2048 / 2048
L6: 32768 / 32768
L7: 524288 / 524288 zero-mode orbit rows
```

No exceptions.

## 1. Notation

At target width `L`, the cylinder varies exactly the four new high digit positions

```text
H_(L-1), A_(L-2), B_(L-2), D_(L-1).
```

The fixed parent center therefore has widths

```text
H,D in R_w,       w=L-1,
A,B in R_(w-1),   embedded in R_w by a zero top digit.
```

Write digits as `h_i,a_i,b_i,d_i`. The validated scope is the same all-even parent scope as the precision-4 note:

```text
h0=a0=b0=0;      d0 is unrestricted.
```

All products are carryless convolution products in `R_w`. Since `h0=0`, `1+H` is a unit of `R_w`.

The norm digits have the explicit interlaced form already audited in `AGENT_SIGN_WEIGHTED.md`:

```text
N_(2s)(A,B)   = a_s xor XOR_(i+j=2s-1) a_i b_j,
N_(2s+1)(A,B) = b_s xor XOR_(i+j=2s)   a_i b_j,
```

with out-of-range digits read as zero. Consequently the digitwise compatibility equations in the ratio cascade are simply

```text
E_n = d_n xor XOR_(i+j=n) h_i d_j xor N_n(A,B) = 0.
```

The first decoded position laws are exactly this equation:

```text
E0=0  <=>  d0=0,
E1=0  <=>  d1=0          (inside the even/activated scope),
E2=0  <=>  d2 = a1,
E3=0  <=>  d3 = b1 xor a1 b1 xor a1 h1,
E4=0  <=>  d4 = a2 xor h1 d3 xor h2 a1 xor a1 b2 xor a2 b1,
E5=0  <=>  d5 = b2 xor h1 d4 xor h2 d3 xor h3 a1
                 xor a1 b3 xor a2 b2 xor a3 b1.
```

The apparently nonlinear multiplexer corrections found by direct decoding are therefore not an ad hoc sign table. They are successive digits of one linear carryless equation `(1+H)D=N(A,B)` in characteristic two.

## 2. General-precision conjecture, stated exactly

**Conjecture CVL (cylinder valuation law).** For every width `L>=4` and every all-even parent center `(H,A,B,D)` as above, let

```text
E=(1+H)D+N(A,B) in R_w,
r = min{ n : E_n=1 }, or r=w if E=0,
sigma = (-1)^(h1).
```

Then the ratio of the 16-point high-digit cylinder mass to the uniform cylinder mass is

```text
R_L(H,A,B,D)
  = 1 + sum_(k=1)^(w-1) c_k/8^k,
```

where

```text
c_k = sigma    if k < r,
c_k = -sigma   if k = r,
c_k = 0        if k > r.
```

Equivalently the coefficients form a single sign-run. If the residual first fails at digit `r`, all earlier visible coefficients have the base sign, the boundary coefficient has the opposite sign, and no deeper coefficient survives. If `E=0` in the parent window, every visible coefficient is `sigma`.

### Closed equivalent form

For clarity in later algebraic manipulation:

```text
R_L = 1
      + sigma sum_(k=1)^min(r,w-1) 8^-k
      - 2 sigma 8^-r I[1 <= r <= w-1].
```

The first form is the coefficient definition used in the machine tests.

### Reduction to the precision-4 finite law

At `L=4`, `w=3`. Expanding the valuation cases gives exactly

```text
R = 1
  + I[d0=0]       (-1)^(h1 xor d1)/8
  + I[d0=0,d1=0]  (-1)^(h1 xor a1 xor d2)/64,
```

the original 128-row law of `AGENT_ENHANCEMENT.md`. For example:

- `d0=1` gives `E0=1`, hence `r=0` and `R=1`;
- `d0=0,d1=1` gives `r=1` and only the boundary term `-(-1)^h1/8`;
- `d0=d1=0` gives `r>=2`; the sign of the second coefficient is opposite the first exactly when `E2=1`, i.e. `a1 xor d2=1`.

## 3. Exact enumeration and the failed naive L5 prediction

A C++ exact harness was built in scratch, adapting the optimized enumerator at

```text
/Users/nikolassapalidis/scratch/agent_width_anchor/inc_width.cpp
```

to construct the whole `initial ⊛ inc ⊛ inc` measure in frequency space. Scratch harnesses used here:

```text
/Users/nikolassapalidis/scratch/agent_carrier_proof/carrier_width.cpp
/Users/nikolassapalidis/scratch/agent_carrier_proof/carrier_orbit_width.cpp
```

Controls:

```text
L4 mass table: exact match to work/dist4_measure.pkl at all 16384 entries
L4 total mass: 2^56
L5 total mass: 2^70
L6 total mass: 2^84
all tested measure Walsh coefficients at L4,L5,L6: signed powers of two or zero
negative masses: zero
integrality failures after inverse FWHT: zero
```

The naive absolute-position extrapolation copied the L4 two-term formula unchanged to L5. It failed exactly `256/2048` even-scope rows. The failure table is exact:

| actual ratio | naive prediction | delta | rows |
|---:|---:|---:|---:|
| `439/512` | `55/64` | `-1/512` | 64 |
| `441/512` | `55/64` | `+1/512` | 64 |
| `583/512` | `73/64` | `-1/512` | 64 |
| `585/512` | `73/64` | `+1/512` | 64 |

Thus the width-dependent correction at L5 is exactly a third carrier of magnitude `1/512=8^-3`, not noise or a product-cascade defect.

The explicit piecewise positional decoding through depth four, before the residual valuation compression, was:

```text
s1 = I[d0=0]       (-1)^(h1 xor d1),
s2 = I[d0=d1=0]    (-1)^(h1 xor a1 xor d2),

s3 = I[d0=d1=0,a1=0,d2=0] (-1)^(h1 xor b1 xor d3)
   + I[d0=d1=0,a1=1,d2=1] (-1)^d3,

s4 = I[d0=d1=0,a1=0,d2=0,b1=d3]
       (-1)^(((h1 xor a2)(1 xor b1)) xor d4)
   + I[d0=d1=0,a1=1,d2=1,h1=d3]
       (-1)^(h2 xor (a2(1 xor b1)) xor b2 xor d4).
```

This piecewise form was exact at L4, L5, and L6. The residual valuation law above is its compression and generalization; the piecewise display is retained because it shows exactly how the width-dependent branch corrections arise before algebraic simplification.

## 4. Exact finite validation of the valuation law

The residual law was tested coefficient-by-coefficient, not only on aggregate masses.

| width | rows tested | valuation-law mismatches | observable depth |
|---:|---:|---:|---:|
| 4 | 128 | 0 | 2 |
| 5 | 2,048 | 0 | 3 |
| 6 | 32,768 | 0 | 4 |
| 7 | 524,288 | 0 | 5 |

Exact residual-valuation histograms:

```text
L4: r=0:64, r=1:32, r=2:16, r>=3/zero residual:16
L5: r=0:1024, r=1:512, r=2:256, r=3:128, r>=4/zero residual:128
L6: r=0:16384, r=1:8192, r=2:4096, r=3:2048, r=4:1024, r>=5/zero residual:1024
L7: r=0:262144, r=1:131072, r=2:65536, r=3:32768,
    r=4:16384, r=5:8192, r>=6/zero residual:8192
```

At L7 the exact coefficient-tuple histogram was:

```text
(0,0,0,0,0):             262144
(±1,0,0,0,0):             65536 each sign
(±1,∓1,0,0,0):            32768 each initial sign
(±1,±1,∓1,0,0):           16384 each initial sign
(±1,±1,±1,∓1,0):           8192 each initial sign
(±1,±1,±1,±1,∓1):          4096 each initial sign
(±1,±1,±1,±1,±1):          4096 each initial sign
```

Here upper/lower signs are linked: the nonzero coefficients always form one initial run of the base sign followed by at most one opposite boundary coefficient. No other sign pattern occurs.

## 5. chiD-height stratification of the carrier terms

Let `U` be the four-dimensional high-digit cylinder direction and let `U-perp` be its annihilator in character space. Annihilator inversion is exact linear algebra:

```text
T(c)/T_uniform(c)
  = 1 + W(0)^-1 sum_(chi in U-perp, chi != 0) (-1)^(chi.c) W(chi).
```

For `k>=1`, define the exact `chiD`-height stratum

```text
Z_k(c) = sum_(chi in U-perp, top(chiD)=k) (-1)^(chi.c) W(chi).
```

The finite machine-checked stratification theorem is:

```text
Z_k(c)/W(0) = c_k/8^k      for 1 <= k <= L-2,
```

with zero contribution centerwise from the `chiD=0` and height-0 remainder in the tested even scope. The validation used a full FWHT over the compact annihilator/center group, not a sampling fit:

```text
L4: all 128 even rows, full orbit and every top stratum exact
L5: all 2048 even rows, full orbit and every top stratum exact
L6: all 32768 even rows, full orbit and every top stratum exact
L7: all 524288 even rows evaluated from the exact orbit-frequency construction
```

This is the precise sense in which the mass law is a sum of carrier terms. The `k`-th geometric term is the entire exact `chiD`-height-`k` stratum after cancellation; lower-order witness/D characters cancel centerwise.

## 6. Piece-coefficient mechanism and proof skeleton

### 6.1 Proved or theorem-grade inputs

1. **Pointwise convolution factorization.**

   ```text
   W_measure(chi) = W_initial(chi) W_inc(chi)^2.
   ```

   This is exact by construction of `initial ⊛ inc ⊛ inc`; it was also checked pointwise at precision 4 in the earlier orbit work.

2. **Initial-piece height law.** Theorem FS (`NORM_FOURIER_SPECTRUM.md`) gives, for a nonzero `chiD` of exact highest digit `k>=1`,

   ```text
   W_norm(chiD) = (-1)^(chiD_(k-1)) 2^(2L-k).
   ```

   The initial state is the xor-cube of the norm law and is placed at `H=1`, hence on the zero-mode annihilator orbit

   ```text
   W_initial(chi)
     = (-1)^(chi_h0 xor chiD_(k-1)) 2^(6L-3k).
   ```

   This supplies the radical `8^-k=2^-3k` scaling.

3. **Inner inverse-Hankel law.** `AGENT_SIGN_LAW.md` gives the exact support/magnitude/sign form of the inner sum `S(chiD,lambda)`, machine-checked exhaustively through L5.

4. **Constraint-rank cutoff.** `AGENT_SIGN_WEIGHTED.md` gives the interlaced witness rank `r=2t+b`, the coordinate constraint space, and the shifted norm-staircase sign sums, machine-checked through L8.

### 6.2 Exact finite backbone arithmetic

For depth `k`, write `m=ceil(k/2)`. The primary positive carrier backbone found in the exact spectra has character constraints

```text
chi_h1 = 1,
chi_hj = 0                         for j>=2,
chi_dk = 1,
chi_d(k-1) = chi_h0,
chi_dj = 0                         for j>k,
```

together with the rank-selecting witness sector

```text
k=2m-1:  chi_a,m = 0, chi_b,(m-1)=1, no higher witness support;
k=2m:    chi_a,m = 1, chi_b,m=0,    no higher witness support.
```

Lower unconstrained witness digits are free. There are exactly

```text
2^(2k)
```

such characters. At L4-L6 every one of these primary backbone coefficients is positive and has exact magnitude

```text
W = +2^(14L-5k).
```

The factor explanation is exact and simple:

```text
initial exponent:  6L-3k
inc exponent:      4L-k              (machine-checked finite maximum/backbone exponent)
measure exponent:  6L-3k + 2(4L-k) = 14L-5k.
```

The initial sign is positive because `chi_d(k-1)=chi_h0`; the inc sign disappears because the measure contains the inc factor squared. Therefore the total possible backbone mass is

```text
2^(2k) * 2^(14L-5k) = 2^(14L-3k) = W(0)/8^k.
```

This is exactly the magnitude of the `k`-th carrier term. In particular the geometric weights are not fitted: they are the interaction of

```text
initial height decay 2^(-3k),
inc-piece decay      2^(-2k) after squaring,
backbone multiplicity 2^(2k).
```

### 6.3 Rank-shell interpretation

The witness selector alternates exactly with the interlaced rank `r=k+1`:

| depth `k` | fixed witness selector | interlaced rank shell |
|---:|---|---:|
| 1 | `a1=0,b0=1` | 2 |
| 2 | `a1=1,b1=0` | 3 |
| 3 | `a2=0,b1=1` | 4 |
| 4 | `a2=1,b2=0` | 5 |
| 5 | `a3=0,b2=1` (predicted by the alternating shell) | 6 |

Rows through depth 4 are directly spectrum-checked at L4-L6; depth 5 is the precise next-shell prediction. This is precisely the `rank=2t+b` structure of the constraint layer. It explains why the width-dependent corrections alternate A/B positions rather than following absolute one-block decrement laws.

### 6.4 What remains unproved in the spectral derivation

The following statements are exact machine-checked finite facts but not yet symbolic general-`L` proofs:

1. the backbone inc magnitude `|W_inc|=2^(4L-k)` on the rank-`k+1` carrier;
2. the exact zero/positive conditioning of all `2^(2k)` primary backbone characters;
3. cancellation of every non-backbone character inside the exact `chiD`-height stratum;
4. the secondary carrier families needed at depth `k>=3` on branches where the primary backbone itself sums to zero;
5. the translation of annihilator orthogonality into the digits of `(1+H)D+N(A,B)`.

The last point is important negative knowledge. For depths 1 and 2, the primary backbone alone reproduces the full term exactly at every tested center. At depth 3 and above it does not. Example at L5:

```text
center (H,A,B,D)=(0,2,0,4)
expected depth-3 contribution: +2^61
primary-backbone contribution: 0
```

The full exact-height stratum nevertheless gives exactly `+2^61`. Thus secondary max/cancelling characters are essential. A proof that discards them or claims the primary backbone is the whole mechanism is false.

## 7. Hostile review and falsification record

1. **Wrong residual control.** Replacing `(1+H)D` by `HD` (equivalently omitting the unit channel) fails massively:

   ```text
   L4: 112/128 mismatches
   L5: 1856/2048 mismatches
   L6: 29952/32768 mismatches
   ```

   Therefore the valuation equation is not a post hoc loose correlation; the leading unit digit is load-bearing.

2. **Naive width-independent law.** Copying the L4 absolute-position formula to L5 fails exactly `256/2048` rows, with only `±1/512` deviations as tabled above. Width dependence is real but is exactly captured by recomputing the residual at parent width `w=L-1`.

3. **chiD-height partition test.** The height-stratum decomposition was tested against independent mass-domain cylinder ratios at L4-L6 through full annihilator FWHT, zero mismatches. At L7 the same construction was evaluated for all even centers. This is stronger than testing only aggregate ratios.

4. **Sign-run falsification.** At L7 all 524288 coefficient tuples are one of the 13 exact sign-run/zero patterns listed above. No mixed alternating pattern occurs.

5. **Power-of-two control.** Every measure Walsh coefficient constructed at L4-L6 is a signed power of two or zero; any non-power coefficient would have made the harness fail. No negative mass or nonintegral inverse-transform entry occurred.

6. **Independent precision-4 cache.** The independent C++ L4 mass table matches `work/dist4_measure.pkl` at all 16384 positions, zero mismatches.

7. **Backbone overclaim refuted.** The primary positive backbone is exactly sufficient at depths 1-2 but insufficient at depth 3+ on the `a1=d2=1`-type branches. This is retained as a required correction to any future proof, not smoothed over.

## 8. Proved / machine-checked / open ledger

### Proved within existing campaign machinery

- finite measure construction and pointwise xor-convolution factorization;
- annihilator/coset Fourier inversion for the high-digit cylinder;
- initial norm-cube height law and its `2^(6L-3k)` magnitude/sign, conditional on Theorem FS;
- inner inverse-Hankel sign/magnitude law at the inner sum level (as documented in `AGENT_SIGN_LAW.md`);
- interlaced constraint-rank coordinate law and norm-staircase sign sums at the `chiD=0` composition layer (finite exhaustions through L8 in `AGENT_SIGN_WEIGHTED.md`).

### Machine-checked finite exact here

- valuation form of the ratio law at L4-L7;
- chiD-height decomposition at L4-L6 by full annihilator FWHT, and at L7 by exact orbit construction;
- backbone exponent/multiplicity arithmetic at L4-L6;
- width-dependent failure/correction tables.

### Open

- general-`L` symbolic proof of the inc-piece backbone exponent `4L-k`;
- general proof of the zero/positive backbone support rule;
- identification and cancellation proof for secondary carrier families at depth `k>=3`;
- symbolic derivation that annihilator orthogonality is exactly digitwise vanishing/valuation of `(1+H)D+N(A,B)`;
- extension outside the all-even parent scope;
- any consequence for regeneration transport, death-probability atoms, or inverse-limit correction masses.

## 9. Bottom line

The correct general object is not a width-independent two-carrier formula. It is the valuation of the parent residual

```text
(1+H)D + N(A,B)
```

in the width-`w` carryless digit algebra. Its first nonzero digit terminates a base-sign geometric run whose `k`-th term has magnitude `8^-k` and is carried spectrally by the exact `chiD`-height-`k` interference stratum. This statement is exact on more than half a million even-scope width-7 rows and on every smaller tested width, but the general inc/backbone-to-valuation proof remains the open theorem.
