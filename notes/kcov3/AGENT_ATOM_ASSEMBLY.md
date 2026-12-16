# Agent atom assembly, precision 4

Date: 2026-12-16. Machine-readable companion: `results/agent_atom_assembly.json`.

Scope: exact transition `L=3 -> L=4` for the rank-one xor-digit model. No general-precision or inverse-limit theorem is claimed here.

## Verdict

- All requested controls reproduce exactly: measure mass `2^56`, independent rebuild identical, correct annihilator orbit sum `2^47`, 64 backbone coefficients each `+2^41`, and the two deviating states have death probability exactly `439/880 = 1/2 - 1/880`.
- The sign/zero law of the cylinder digit bias is now derived from the piecewise orbit coefficients plus annihilator phase bookkeeping. It is not merely a measured table.
- The derived law matches the measured v1 rule on fiber-active states: nonzero requires `A=0,D=0`, and the sign is `-(-1)^(B/2)`, independent of `H` inside the v1 strip.
- A raw-cylinder refinement is necessary: the inverse orbit also has nonzero coefficients at `(A,D)=(2,4)`, `B` even. Those positions have empty precision-3 fibers at v1, so they are outside the mortality state population. Thus they do not contradict the measured active-state rule.
- Death-boundary alignment for the two deviating states is proved by exact carryless polynomial algebra: at precision 4 every lift evaluates to `F = q^3 d`, hence a child survives iff the new D digit is `d=0`. Death is exactly the single-digit boundary `d=1`.
- The correction atom assembles without needing the cylinder-mass normalizer: each aligned cylinder contributes `-S/2 = -2^36` exact mass relative to the uniform-count prediction. Two identical contributions give `-2^37` mass, absolute fraction `-2^-19`, conditional stratum loss `-2^-17`.
- The finite precision-4 chain is closed end-to-end when the already validated finite exact laws are admitted as lemmas. A cross-validated zero-mode interference law also derives the cylinder normalizer `T=55*2^40`, hence the denominator `880`, at this precision. The remaining gaps are general-precision induction, a symbolic mixed-character support theorem, and a complete symbolic alignment classification; they are listed precisely in the final section.

## 1. Controls reproduced

### Measure cache and reconstruction

Cache: `work/dist4_measure.pkl`

```text
SHA-256      cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256
entries      16384
nonzero      14336
total mass   72057594037927936 = 2^56
minimum      0
maximum      25701084299264
```

An independent in-memory rebuild through the same xor-convolution `initial ⊛ inc ⊛ inc` matched the cache at all 16384 positions, zero mismatches. No cache file was rewritten.

Packed positions remain:

```text
H: 0..3    A: 4..6    B: 7..9    D: 10..13
```

The unnormalized Walsh convention is

```text
W(chi) = sum_x (-1)^popcount(chi & x) mass[x].
```

### Correct orbit and backbone

The cylinder direction subspace for transition 3->4 is

```text
U = span{e3,e6,e9,e13},      dim U = 4,
```

so `dim U-perp = 10`, and the free annihilator positions are

```text
F* = {0,1,2,4,5,7,8,10,11,12}.
```

Exact controls over the 1024 characters `e13 + eta`, `eta in U-perp`:

```text
piecewise-rule mismatches: 0 / 1024
orbit sum:                 140737488355328 = +2^47
backbone size:             64
each backbone coefficient: +2199023255552 = +2^41
backbone sum:              64 * 2^41 = 2^47
```

The backbone constraints are exactly

```text
b1=1, h1=1, h2=0, d2=h0,
```

with `h0,d0,d1,a0,a1,b0` free.

### Deviating-state controls

For both states `(2,0,2,0)` and `(6,0,2,0)`:

```text
precision-3 fiber: {(0,0),(0,2),(2,0),(2,2)}
cylinder mass T:   60473139527680 = 55*2^40 = 440*2^37
signed digit sum:  S = M(d=0)-M(d=1) = 137438953472 = +2^37
M(d=0):            30305289240576 = 441*2^36
M(d=1):            30167850287104 = 439*2^36
exact dead mass:   30167850287104 = M(d=1)
death probability: 439/880
deviation:         -1/880
```

Exact child-fiber histogram for each state:

```text
8 children with d=0: fiber length 16, alive
8 children with d=1: fiber length 0, dead
```

The single-character support control also reproduces exactly: 31 fiber-active even states tested at v1/v2, zero exceptions; every nontrivial digit Walsh coefficient is at the d-digit character and has magnitude `2^37`.

## 2. Cylinder inversion with phases

Let `c=(H,A,B,D)` be a precision-3 base state embedded in the low positions. Its digit bits are written

```text
H=(H0,H1,H2), A=(A0,A1), B=(B0,B1), D=(D0,D1,D2).
```

For a digit character `kappa` supported in `U`, define the unnormalized cylinder moment

```text
M_kappa(c) = sum_{u in U} (-1)^(kappa.u) mass(c+u).
```

Annihilator inversion gives exactly

```text
M_kappa(c)
  = 2^-10 sum_{eta in U-perp} (-1)^(eta.c) W(kappa+eta).
```

For the new-D-digit moment, `kappa=e13`. Write the ten coordinates of `eta` as

```text
(h0,h1,h2,a0,a1,b0,b1,d0,d1,d2)
```

corresponding to the free positions in `F*`. The precision-4 finite coefficient law from the orbit assembly is

```text
W(e13+eta) = (-1)^(h0 xor d2) 2^(15+2e)
```

when nonzero, with

```text
h2=1                              => e=11, unconditional
h2=0,h1=1,b1=1                    => e=13 iff d2=h0
h2=0,h1=1,b1=0                    => e=12, unconditional
h2=0,h1=0,b1=1                    => e=12, unconditional
h2=0,h1=0,b1=0                    => e=13 iff h0=a1.
```

This is the pointwise measure consequence of the initial/inc piece laws: the initial factor contributes `(-1)^(h0 xor d2) 2^15`; if `abs(W_inc)=2^e`, the squared inc factor contributes `2^(2e)`; the inc sign cancels in the square. These finite rules are the measure-level distillation of the exact inner inverse-Hankel sign law and the sign-weighted restricted quadratic sums in `AGENT_SIGN_LAW.md` and `AGENT_SIGN_WEIGHTED.md`; the present assembly starts at that already validated finite layer rather than re-deriving it.

## 3. Symbolic sign/zero inversion

The coefficient law is independent of the four eta coordinates

```text
a0,b0,d0,d1.
```

Therefore orthogonality immediately gives

```text
M_d(c)=0 unless A0=B0=D0=D1=0.
```

When those four base bits vanish, their four sums contribute `2^4`; after the outer `2^-10`, the remaining six-variable transform carries normalization `2^-6`.

Apply the one-variable orthogonality identity

```text
sum_{x in F2} (-1)^(x r) = 2 if r=0, otherwise 0
```

branch by branch. The normalized inverse contributions are:

```text
orbit branch                         inverse contribution
h2=1                                 2^36 (-1)^H2
                                      1[H0=1,H1=0,A1=0,B1=0,D2=1]

h2=0,h1=1,b1=1,d2=h0 (backbone)      2^37 (-1)^(H1 xor B1)
                                      1[A1=0,D2=H0]

h2=0,h1=1,b1=0                       2^36 (-1)^H1
                                      1[H0=1,A1=0,D2=1]

h2=0,h1=0,b1=1                       2^36 (-1)^B1
                                      1[H0=1,A1=0,D2=1]

h2=0,h1=0,b1=0,h0=a1                 2^37
                                      1[A1 xor H0=1,D2=1]
```

Summing these five exact contributions gives the inverse-orbit law:

```text
M_d(c) =
    2^36 (-1)^H2          1[H0=1, H1=0, A1=0, B1=0, D2=1]
  + 2^36 (-1)^H1          1[H0=1, A1=0, D2=1]
  + 2^36 (-1)^B1          1[H0=1, A1=0, D2=1]
  + 2^37                  1[A1 xor H0 = 1, D2=1]
  + 2^37 (-1)^(H1 xor B1) 1[A1=0, D2=H0]
```

if `A0=B0=D0=D1=0`, and `M_d(c)=0` otherwise.

This closed form was compared against direct mass-domain signed cylinder sums for all `8*4*4*8=1024` precision-3 base positions: zero mismatches. It is a symbolic consequence of the piecewise orbit law, not a fit to the 1024 rows.

### Backbone term

The last line is the backbone contribution:

```text
M_d(backbone) =
  2^37 (-1)^(H1 xor B1) 1[A1=0, D2=H0].
```

The fourth line is a secondary survivor of the phased transform. It comes from the `h2=h1=b1=0, h0=a1` branch. In the unphased orbit that branch cancels over `d2`; after insertion of the cylinder phase it no longer always cancels. This is exactly why the phase-weighted law cannot be read off from the unphased backbone alone.

## 4. Restriction to the v1 valuation strip

At precision 3, v1 means

```text
H0=0, H1=1, H2 arbitrary.
```

Thus the first three branches in the general inverse law vanish, because they all require `H0=1`. Only the backbone branch and the secondary survivor remain.

For even `B` (`B0=0`, required already in the all-even mortality scope), the exact raw-cylinder v1 law is:

```text
if A=0,D=0:
    M_d = -(-1)^B1 2^37
          = -(-1)^(B/2) 2^37

if A=2,D=4:
    M_d = +2^37

otherwise:
    M_d = 0
```

In particular:

- the backbone class is independent of `H2`, hence independent of `H` within the v1 strip;
- `B=0` gives `-2^37`;
- `B=2` gives `+2^37`;
- the deviating death states have `B=2`, hence positive signed coefficient.

### What the backbone alone implies

If every non-backbone orbit character is discarded, the same orthogonality computation gives exactly

```text
M_d(backbone-only) =
  2^37 (-1)^(H1 xor B1) 1[A1=0,D2=H0]
```

after the hidden-coordinate condition `A0=B0=D0=D1=0`. On the v1 strip this is precisely

```text
A=0,D=0,B even:  -(-1)^(B/2) 2^37,
everything else: 0.
```

Thus the measured sign/zero rule is exactly the backbone projection. The full orbit law adds only the secondary `(A,D)=(2,4)` survivor within the v1 strip; that survivor is fiber-inactive and therefore invisible to the mortality census.

### Fiber-active refinement

The `(A,D)=(2,4)` raw-cylinder class is not part of the precision-3 mortality population at v1. Direct exact fiber evaluation gives empty fibers for

```text
(H,A,D)=(2 or 6, 2, 4), B in {0,2}.
```

Consequently, on fiber-active v1 states the derived law reduces exactly to the measured rule:

```text
nonzero digit bias requires A=0,D=0;
sign = -(-1)^(B/2);
no H dependence.
```

If the measured rule is interpreted as a statement about every raw cylinder position, it is incomplete because of the inactive `(2,4)` class. Interpreted on the dynamically relevant fiber-active states, it is exact.

## 5. Exact death-boundary alignment

Let `q` denote the carryless place variable, so numeric `2,4,8` are `q,q^2,q^3`. Work in `F2[q]/(q^4)`. For the two deviating states,

```text
H in {q, q+q^2},    A=0,    B=q,    D=0
```

and the exact precision-3 fiber is `{0,q}^2`.

Any precision-4 witness reducing to one of those four parent witnesses can be written as

```text
x = q alpha + q^2 xi,
y = q beta  + q^2 eta,
alpha,beta,xi,eta in F2.
```

Write the extended state digits as

```text
H' = q(1+epsilon q) + q^3 h,
A' = q^2 a,
B' = q + q^2 b,
D' = q^3 d.
```

Reduction compatibility is exact: reducing the equation modulo `q^3` and the witness digits modulo `q^2` gives a precision-3 solution, so no witness outside these lifts needs consideration.

The norm part is

```text
N(x,y) = x^2 + qxy + qy^2
       = q^2 alpha + q^3 (beta + alpha beta)   (mod q^4).
```

The high witness digits `xi,eta` vanish from this congruence because `x,y` already have positive q-valuation. Therefore

```text
H' N(x,y) = q^3 alpha                        (mod q^4).
```

For the polar term,

```text
A'y xor B'x = q^2 alpha + O(q^3),
q(A'y xor B'x) = q^3 alpha                   (mod q^4).
```

The two `q^3 alpha` terms cancel in characteristic two. Hence every lift of every parent witness satisfies the exact scalar congruence

```text
F(H',A',B',D',x,y)
  = D' xor H'N(x,y) xor q(A'y xor B'x)
  = q^3 d                                    (mod q^4).
```

Acceptance requires zero modulo `q^4`, so a child is alive iff `d=0`. Equivalently:

```text
death boundary: d = 1,
```

independently of the other new digit bits `h,a,b` and independently of the choice of parent witness. This is the exact alignment link.

The same computation also explains why the biased `B=0` states do not contribute. There `A'` and `B'` are both divisible by `q^2`, so the outer polar term vanishes modulo `q^4` on these positive-valuation parent fibers. Since the `H'N` term remains `q^3 alpha`, the lift equation becomes `F=q^3(d xor alpha)`. For either value of `d`, choosing a parent witness with `alpha=d` gives a surviving lift. Thus the `(H,0,0,0)` biased states are immortal at this transition, exactly as measured. This congruence was also checked exhaustively on all 256 lift/state-digit cases for each of `H=2,6`, with zero exceptions.

## 6. Chain census and exact death probabilities

The eight death-positive v1 chain states and their exact boundary normals are:

```text
state          T/2^37  chi_d/2^37  boundary normal (h,a,b,d)  death prob
(2,0,0,4)      456      0           (0,1,0,1), rhs 1           1/2
(2,0,2,0)      440     +1           (0,0,0,1), rhs 1           439/880
(2,2,0,6)      576      0           (1,1,1,1), rhs 1           1/2
(2,2,2,6)      576      0           (1,0,1,1), rhs 1           1/2
(6,0,0,4)      456      0           (0,1,0,1), rhs 0           1/2
(6,0,2,0)      440     +1           (0,0,0,1), rhs 1           439/880
(6,2,0,2)      576      0           (1,1,1,1), rhs 1           1/2
(6,2,2,2)      576      0           (1,0,1,1), rhs 1           1/2
```

The exact finite support law says that the conditional digit distribution has no mixed-character coefficients. Therefore every mixed-normal boundary above has exact half mass. For the two aligned states, only the d coefficient is nonzero. Explicitly, if a death boundary is the affine hyperplane `n.z=r` and `Z_n` is the corresponding signed digit moment, then its two sides have masses `(T+Z_n)/2` and `(T-Z_n)/2` up to interchange. Thus a half-count boundary has exact half mass whenever `Z_n=0`; a nonzero correction requires simultaneous nonzero bias and boundary alignment.

Aggregate controls:

```text
chain cylinder mass: 4096*2^37 = 2^49 = total measure / 128
uniform dead mass:   2048*2^37 = 2^48 = total measure / 256
exact dead mass:     2047*2^37
absolute deviation:  -2^37 / 2^56 = -2^-19
compressed enumerator check: exact dead fraction 2047/524288
```

## 7. Zero-mode mass normalizer, cross-validated

The atom magnitude calculation in the next section bypasses the cylinder total. Nevertheless, the probabilistic denominator `880` can now also be mechanized at this finite precision through the zero-character orbit.

A concurrent enhancement analysis (`AGENT_ENHANCEMENT.md`) decomposes the trivial-character orbit into two interference backbone families. Its central finite laws were independently revalidated here directly against `dist4_measure.pkl`:

1. In the all-even parent scope `H in {0,2,4,6}`, `A,B in {0,2}`, the exact cylinder-ratio law

   ```text
   R(H,A,B,D)
     = 1
       + I[d0=0]      (-1)^(h1 xor d1)       / 8
       + I[d0=0,d1=0] (-1)^(h1 xor a1 xor d2) / 64
   ```

   matches direct mass-domain cylinder sums at all 128/128 positions, zero mismatches. Here the ratio is relative to the uniform cylinder mass `2^46 = 2^56/1024`.

2. The two zero-mode backbone families are exact residual carriers. The shared family has 4 characters, each `+2^51`; the asymmetry family has 16 characters, each `+2^46`. After center phases, their sum equals the full nontrivial zero-mode orbit sum for all 128/128 even-scope centers, zero residual mismatches. This was independently recomputed, not merely copied.

For a deviating v1 cylinder,

```text
H in {2,6}, A=0, D=0
=> h1=1, a1=0, d0=d1=d2=0.
```

Therefore

```text
R = 1 - 1/8 - 1/64 = 55/64,
T = (55/64) 2^46 = 55*2^40 = 440*2^37.
```

This closes the finite precision-4 trivial-orbit normalization link. What remains open is the general-precision carrier theorem behind those zero-mode backbones, not the finite value at transition 3->4.

## 8. Atom assembly

For one deviating cylinder write

```text
T = M(d=0)+M(d=1),
S = M(d=0)-M(d=1) = +2^37.
```

Because death is exactly `d=1`, exact dead mass is

```text
M(d=1) = (T-S)/2.
```

The uniform-count prediction for a half-digit boundary is `T/2`. Hence the signed correction is

```text
Delta = M(d=1) - T/2
      = -S/2
      = -2^36 exact mass units.
```

The cylinder total `T` cancels. This is important: the atom magnitude does not depend on the unresolved symbolic derivation of the chain-mass normalizer.

There are two identical deviating cylinders, so

```text
Delta_total = 2(-2^36) = -2^37.
```

Dividing by total measure `2^56` gives the absolute atom

```text
Delta_absolute = -2^37 / 2^56 = -2^-19.
```

At `v=1`, conversion to conditional within-stratum scale multiplies by `2^(v+1)=4`:

```text
Delta_conditional = 4(-2^-19) = -2^-17.
```

At `L=3,v=1`,

```text
5L+v+1 = 15+1+1 = 17,
```

so this is exactly `-2^-(5L+v+1)`.

### Probabilistic form

If the exact finite cylinder mass is inserted,

```text
T = 440*2^37,
```

then

```text
P(death) = (T-S)/(2T)
         = 439/880
         = 1/2 - 1/880.
```

The individual digit masses are

```text
M(d=0)=441*2^36,
M(d=1)=439*2^36.
```

Using the exact single-character support law, each of the 8 digit patterns in a fixed d class has the same mass:

```text
d=0 pattern mass: 441*2^33, conditional fraction 441/7040
d=1 pattern mass: 439*2^33, conditional fraction 439/7040.
```

## 9. Proof-chain closure assessment

### Closed exactly at this finite transition

The following chain is now exact end-to-end for the two v1 correction carriers:

```text
precision-4 measure factorization
  -> finite initial/inc piece coefficient rules
  -> measure coefficients W(e13+eta)
  -> annihilator inversion with phases (-1)^(eta.c)
  -> exact sign/zero law for the digit bias
  -> positive coefficient +2^37 at (H,0,2,0), H in {2,6}
  -> carryless lift identity F=q^3 d
  -> death exactly on d=1
  -> correction per cylinder -S/2=-2^36
  -> two-cylinder absolute atom -2^-19
  -> conditional atom -2^-17.

Parallel probabilistic normalization, also finite-exact after cross-validation:
zero-mode interference carrier families
  -> even-scope ratio law R(H,A,B,D)
  -> R=55/64 on the two deviating cylinders
  -> T=440*2^37
  -> death probability (T-S)/(2T)=439/880
  -> deviation -1/880.
```

No floating point, sampling, or approximation occurs anywhere in this chain.

### Precise missing links for a fully symbolic mechanism

1. **General-precision zero-mode carrier theorem.** At transition 3->4 this link is now finite-exact: the zero-mode ratio law gives `T=(55/64)2^46=55*2^40`, independently revalidated at 128/128 even-scope centers. Equivalently the full phased orbit is `55*2^50`; after subtracting the uniform zero character, the nontrivial enhancement orbit is `-9*2^50`. What remains unproved is the general-`(v,L)` theorem behind the two interference carrier families. The finite denominator `880` is therefore no longer a missing precision-4 value, although the atom magnitude never depended on it because `M1-T/2=-S/2` exactly.

2. **Symbolic proof of single-character support.** The finite exact law (31/31 even fiber-active states, zero exceptions) rules out mixed digit characters and therefore explains why the six clean chain states have exact half mass. The present assembly uses that validated finite law as a lemma; it does not derive the mixed-character orbit coefficients symbolically.

3. **Complete symbolic alignment classification.** The aligned `B=2` boundary and the immortal biased `B=0` class are now proved algebraically. The remaining clean boundary normals `(a+d)`, `(h+a+b+d)`, and `(h+b+d)` are exact finite fiber/rank certificates, not yet a general symbolic classification of death boundaries by state class.

4. **General-precision extension.** All coefficient piece rules, support laws, fiber certificates, and alignment congruences used here are exact at transition 3->4. They are not yet inductively mechanized for general `(v,L)`. Consequently this note closes the first finite atom instance, not the inverse-limit correction family.

## Negative knowledge

- The unphased backbone alone does not determine state-dependent signs. Inserting `(-1)^(eta.c)` changes cancellations; in particular, a non-backbone branch produces the raw `(A,D)=(2,4)` survivor.
- The `(2,4)` survivor is outside the v1 mortality population because its parent fiber is empty. Quoting the sign rule without saying whether raw cylinders or fiber-active states are meant is ambiguous.
- The atom cannot be obtained by dividing the unphased orbit sum alone by orbit size unless phase bookkeeping is included. The unphased sum is the `c=0` special case, not the general cylinder law.
- The cylinder-mass denominator is not a power of two (`T=55*2^40`), so expecting the full mass normalizer to follow the same pure power-of-two backbone pattern is false.
- No conclusion at other valuations, other precisions, or in the inverse limit follows without the missing general-`(v,L)` links above.
