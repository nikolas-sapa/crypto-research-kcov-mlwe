# Exact closed form for the unit-base correction corr_H

Date: 2026-12-16.
Status: exact finite investigation. The closed form is algebraically forced once the unit base class is identified with the completion-zero fiber. It matches the directly extracted unit REGEN graphs exhaustively at precision 3 and precision 4 with zero mismatches, and the strip reconstruction reproduces the same graph through unit precision 4. Higher-width evidence is exact structural/algebraic validation plus precision-7 automaton spot checks. The automaton-side converse (every regenerating unit state is completion-zero at general width) should still be hostile line-reviewed before being cited as a general theorem.

Machine-readable artifact: `results/agent_corr.json`.

## Verdict

Work in the truncated carryless digit ring `R_L = F2[t]/(t^L)`, encoded by the campaign's `qmul`; addition is xor and `q=t` is integer 2. For odd `H`, let `H^{-1}` denote the unique unit inverse in this ring. The unit base graph at precision `L` is exactly

```text
D_base(H,A,B;L) = H^{-1} N(A,B)        (mod q^L),
N(x,y) = x^2 ^ qxy ^ qy^2.
```

Therefore the correction relative to the naïve canonical norm graph is

```text
corr_H(A,B;L)
  = D_base ^ H N(A,B)
  = (H^{-1} ^ H) N(A,B)
  = q^2 H^{-1} K^2 N(A,B),
  where H = 1 ^ qK.
```

The factored form follows in characteristic two from `H^{-1} ^ H = H^{-1}(1 ^ H^2) = H^{-1}(1 ^ H)^2 = q^2 H^{-1}K^2`.

Equivalently, the completed scalar of the proved unit stratum vanishes exactly at the base graph:

```text
W = H D_base ^ N(A,B) = 0       in R_L.
```

This is the width-truncation shadow mechanism: the inverse `H^{-1}` is generally a nonterminating digit series, and each finite width exposes one more digit of it. The correction is not merely the finite polynomial `(H^3 ^ H)N(A,B)` coming from the naïve witness `z=H(A,B)`.

## First-principles derivation

Let `r=H^{-1}` in `R_L` and take the implementation witnesses

```text
z0 = r A   (mod q^(L-1)),
z1 = r B   (mod q^(L-1)).
```

The width bookkeeping is exact. Since the cross term is multiplied by an outer factor `q`, errors in `z0,z1` of order `q^(L-1)` are annihilated at precision `L`; the unshifted square `z0^2` is congruent to `r^2 A^2` modulo `q^(2L-2)`, stronger than needed. In particular, at precision `L`,

```text
q(A z1 ^ B z0)
  = q(rAB ^ rBA)
  = 0.
```

Also

```text
N(z0,z1)
  = H^{-2} N(A,B)       (mod q^L).
```

Hence, for `D = H^{-1} N(A,B)`,

```text
F(z)
  = D ^ H N(z) ^ q(A z1 ^ B z0)
  = H^{-1}N(A,B) ^ H·H^{-2}N(A,B) ^ 0
  = 0.
```

So `(z0,z1)` is an exact canonical inverse-scaled witness. Since `H^{-1}` is a unit, its bottom digit is one, and therefore `(z0[0],z1[0])=(A[0],B[0])`, the exact degeneracy alignment required in the unit case of the six-bit refinement law.

The completion identity explains why this is the distinguished finite-width class:

```text
N(Hz+y) ^ W = H F(z),
y=(A,B),  z=(z0,z1),  Hz+y=(H z0 ^ A, H z1 ^ B),
W = H D ^ N(y).
```

At `D=H^{-1}N(y)`, `W=0`; the canonical inverse witness is the corresponding null solution `Hz=y`. Thus the correction is not an extra ad hoc low-bit table. It is precisely the finite truncature of the completion-zero inverse-limit graph.

## Mechanism of regeneration

The investigation found the following exact finite dichotomy on the inverse-norm graph:

1. The base state `D0=H^{-1}N(A,B)` has a minimal bottom-aligned affine rectangular witness fiber of size `2^(L-2)` and its next-precision obstruction vector is balanced nonconstant. Consequently the parent death system is inconsistent: death probability zero.
2. The single top-digit companion
   ```text
   D1 = D0 ^ q^(L-1)
   ```
   has the same minimal bottom-aligned fiber shape but a constant obstruction vector. This is the death-positive companion.
3. At the next precision, the death-positive child of an inverse base state is itself the top-flipped inverse-norm state
   ```text
   D_child = H_child^{-1} N(A_child,B_child) ^ q^L   (mod q^(L+1)).
   ```
   Reducing this equation modulo `q^L` automatically lands on the parent inverse-norm graph because inversion and the norm are reduction-compatible. For each of the eight choices of the new `(h,a,b)` digits there is exactly one compatible new `d` digit; hence exactly eight regenerating lifts. This is the algebraic source of the observed eight-lift regeneration law.

   The top-digit constraint has a fully explicit affine form. Let parent precision be `P`, zero-extend the parent digits, and define the first shadow digit

   ```text
   c_P = [q^P] (H^{-1} N(A,B))       computed in R_{P+1}.
   ```

   Then the regenerating lift digits `(h,a,b,d)` satisfy exactly

   ```text
   A0 h ^ B0 a ^ A0 b ^ d = 1 ^ c_P.
   ```

   Derivation: perturbing the inverse by the new `h` digit contributes `h N0 = h A0` at position `P`; perturbing the norm contributes `a B0 ^ b A0`; all quadratic products of the new digits lie strictly above position `P`. The coefficient vector in order `(h,a,b,d)` is therefore `(A0,B0,A0,1)`. The nontrivial width dependence is isolated in the constant shadow digit `c_P`, explaining why fixed constant/direction laws appeared at small width and then failed.

Exact arithmetic audit: for every inverse base state at precisions L3,L4,L5,L6,L7, the inverse-companion lift constraint has exactly 8 solutions and agrees exactly with the displayed affine equation (64/64, 512/512, 4096/4096, 32768/32768, 262144/262144 states respectively).

## Reconstruction of the original enumeration

The base class was reconstructed directly from the regeneration automaton, using the same `deathinfo` semantics as `experiments/verify_regeneration_law.py`:

```text
v1/L3: accepted 24, death-positive 8, zero-death 16, regenerating 8;
       stripped images at unit precision L2: 8 distinct states
v1/L4: accepted 320, death-positive 64, zero-death 256, regenerating 64;
       stripped images at unit precision L3: 64 distinct states, one D per (H,A,B)
v1/L5: accepted 4608, death-positive 512, zero-death 4096, regenerating 512;
       stripped images at unit precision L4: 512 distinct states, one D per (H,A,B)
```

Direct unit-stratum regeneration censuses independently gave:

```text
unit L3: accepted 320, death-positive 128, zero-death 192, REGEN 64, nonregen 128
unit L4: accepted 4608, death-positive 512, zero-death 4096, REGEN 512, nonregen 3584
```

The extracted L3/L4 graphs match the inverse-norm formula with zero mismatches at every key `(H,A,B)`; an independent scalar recheck reproduced the census counts, the one-`D`-per-key graph, eight lifts per parent, and the zero-mismatch comparison exactly.

### Precision-3 death-positive boundary artifact

Precision 3 has exceptional death-positive states that are not inverse-graph top companions. Exact split of the 128 death-positive unit states:

```text
64 inverse-graph top companions, all death probability 1/2
64 exceptional boundary states, all death probability 1/4
```

Example: `(H,A,B,D)=(1,0,0,1)` at L3 has death probability `1/4`, a size-4 nonminimal fiber, mixed bottom digits, and constant obstruction. It is not the inverse companion for its key; that companion is `D=4` and has death probability `1/2`. At L4 an exhaustive recheck found exactly 512 death-positive unit states, all inverse-graph top companions and all probability `1/2`, with zero extras. Thus L3 death-positive extras are a width-boundary artifact, not counterexamples to the width-compatible inverse law.

## Exact small-width digits

If `H=sum_i h_i q^i` and `R=H^{-1}=sum_i r_i q^i`, the inverse digits are generated exactly by the triangular carryless convolution recurrence

```text
r0 = 1,
r_k = XOR_{i=1..k} h_i r_(k-i)       (k >= 1).
```

The inverse factor `S(H)=H^{-1} ^ H` always has digits 0 and 1 equal to zero. Its first two potentially nonzero digits are both `H[1]`. Since

```text
N(A,B)[0] = A[0],
N(A,B)[1] = B[0] ^ A[0]B[0],
```

the leading correction digits are exactly

```text
corr[0] = 0
corr[1] = 0
corr[2] = H[1] A[0]
corr[3] = H[1] (A[0] OR B[0]).
```

This explains the previously observed `4.A[0]` law at precision 3 and the appearance/disappearance of the `8` digit at precision 4. It also shows that the law is not a terminal two-digit phenomenon: higher digits are convolution digits of `(H^{-1} ^ H)N(A,B)`.

### Full L3 correction tables

Rows are `A=0,1,2,3`; columns are `B=0,1,2,3`.

```text
H=1: all rows [0,0,0,0]
H=3: A even [0,0,0,0]; A odd [4,4,4,4]
H=5: all rows [0,0,0,0]
H=7: A even [0,0,0,0]; A odd [4,4,4,4]
```

### L4 correction tables, residue classes mod 8

At L4 the inverse corrections of `H` and `H+8` coincide. Rows are `A=0..7`, columns `B=0..7`.

For `H in {1,5,9,13}` (`H=1 mod 4`): every correction is 0.

For `H in {3,7,11,15}` (`H=3 mod 4`):

```text
A even: correction alternates by B[0]: 0 for B even, 8 for B odd
A odd:  correction is 12 for every B
```

Equivalently the only nonzero entries are `corr=4` at digit position 2 when `A0=1` and `corr=8` at position 3 when `A0 OR B0=1`, exactly the formula above.

## Width extension and high-digit dependence

The correction is reduction-compatible, not zero-stabilizing. Reducing the precision-`L+1` inverse correction modulo `q^L` gives the precision-`L` correction exactly. But new high digits continue to enter. Examples:

```text
H=3, (A,B)=(1,0):
  L3 corr=4
  L4 corr=12
  L5 corr=28
  L6 corr=60
  L7 corr=124        binary digits 2,3,4,5,6

H=3, (A,B)=(0,1):
  L3 corr=0          (8 is outside precision)
  L4 corr=8
  L5 corr=24
  L6 corr=56
  L7 corr=120        binary digits 3,4,5,6

H=5, (A,B)=(1,0):
  L4 corr=0
  L5 corr=16
  L6 corr=16
  L7 corr=80         binary digits 4 and 6
```

The last example is important negative knowledge for the old small-width statement: `H=5=1 mod 4` does not have zero correction at general width. Zero correction at L3/L4 is truncation-only. The same warning applies to the phrase “corr depends only on low digits”: at fixed small precision only low digits are visible, but at general width digits of `H` enter through the inverse series and digits of `(A,B)` enter through convolution with `N(A,B)`.

Inverse factors at precision 7, for `N=1`, show genuine dependence beyond the residue class mod 8:

```text
H    H^{-1} mod q^7   S=H^{-1} ^ H
1    1                0
3    127              124
5    85               80
7    91               92
9    73               64
11   23               28
13   29               16
15   51               60
```

Thus `H=3` and `H=11` (both 3 mod 8) first diverge at precision 6 (`60` versus `28` after reduction), and are plainly different in the precision-7 table. There is no closed classification solely by `H mod 4` or `H mod 8`; the exact closed form is the inverse series itself.

## Machine validation performed in this investigation

### Structural fiber audit, exhaustive

For every inverse-norm graph state, the witness fiber was checked to have minimal size `2^(L-2)`, affine rectangular form, bottom alignment `(z0[0],z1[0])=(A0,B0)`, and balanced nonconstant obstruction at the next precision:

```text
L3: 64/64 passed,       fiber size 2
L4: 512/512 passed,     fiber size 4
L5: 4096/4096 passed,   fiber size 8
L6: 32768/32768 passed, fiber size 16
L7: 262144/262144 passed, fiber size 32
```

The canonical inverse witness itself was also checked exactly:

```text
F(H,A,B,D_base,H^{-1}A,H^{-1}B)=0 and W=0
```

for every `(H,A,B)` at L3,L4,L5,L6,L7: zero failures.

### Top companion audit, exhaustive L3-L6

For every inverse base state, flipping the top `D` digit gave a same-size bottom-aligned fiber with constant obstruction:

```text
L3: 64/64
L4: 512/512
L5: 4096/4096
L6: 32768/32768
```

This is the exact finite dichotomy separating the zero-death inverse base state from its death-positive companion.

### Direct automaton spot checks at precision 7

Every tested inverse-norm state had parent death probability zero and exactly eight death-positive lifts, each with death probability exactly 1/2. Cases included every unit residue mod 8 at `(A,B)=(1,0)` and higher-digit cases `(H,A,B)=(7,3,5),(11,5,6),(13,2,7)`. For seven diverse precision-7 keys, the full observed eight-element lift cosets matched the affine equation exactly; the exact pattern integers are recorded in `results/agent_corr.json`.

Negative control at precision 7, `(H,A,B)=(3,1,0)`:

```text
naive H-scaled correction (H^3 ^ H)N = 12:
  fiber size 64, parent death probability 0, death-positive lifts 0
canonical-plus-low-shadow correction 28:
  fiber size 64, parent death probability 0, death-positive lifts 0
inverse correction 124:
  fiber size 32, parent death probability 0, death-positive lifts 8, all probability 1/2
```

So the inverse series is not cosmetic; it is exactly what prevents the fiber degeneracy and restores regeneration.

## Negative knowledge and corrected interpretations

1. The old statement “units `H=1 mod 4` have zero correction” is false as a width-independent statement. It is true at L3/L4 only. First counterexample: `H=5,A=1,B=0` has `corr=16` at L5.
2. The correction is not digitwise independent of higher digits of `(A,B,H)`. It only looks that way at width at most four. Finite boolean-table/ANF compressions in a fixed small set of low digits are therefore truncation artifacts, not the general law. The exact digit dependence is convolution with `N(A,B)` after multiplication by the inverse-difference series `H^{-1} ^ H`.
3. The unscaled early table `corr=0,4,6` for unit 3 was an artifact of comparing against `N(A,B)` rather than `H N(A,B)`. Relative to the correct base `H N(A,B)`, the law simplifies to the inverse formula.
4. The naïve scaled witness `z=H(A,B)` gives correction `(H^3 ^ H)N(A,B)`. This is not the regeneration correction at general width. It can still be accepted and even zero-death, but its fiber degenerates and it does not regenerate (precision-7 negative control above).
5. This investigation does not yet prove, in the hostile-review sense, the general-width automaton theorem that every regenerating unit state is completion-zero. It supplies the exact candidate closed form, the first-principles completion mechanism, exhaustive structural validation through L7, and direct automaton validation at small/tested widths. That remaining implication should be the next proof target.

## Consequence for Lemma L1

The unit base class in the counting skeleton should be written as the exact graph

```text
(H,A,B,D) :  D = H^{-1} N(A,B)   in R_L,
```

or, relative to `H N(A,B)`,

```text
corr_H(A,B) = (H^{-1} ^ H) N(A,B).
```

This is reduction-compatible and has exactly one `D` for each odd `H` and each width-`(L-1)` pair `(A,B)`, hence size

```text
2^(L-1) · 2^(L-1) · 2^(L-1) = 2^(3L-3),
```

matching the counting skeleton exactly.
