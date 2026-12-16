# invlim(2): q-stripping recurrence of critical states

Status: exact finite evidence for the recurrence engine; not yet a proof of the
critical-ladder law.

## Discovery

For stateless truncated witness states `(H,A,B,D)` at q-precision `L` (witness width
`L-1`), define criticality as: the state is accepted at precision `L` but no witness
lifts to precision `L+1` for any choice of the two new witness high digits (the
digit-extension degeneracy test used in `results/critical_witness_fibers.json`).

Exact enumeration shows, for the pair `L=4 -> L-1=3`:

1. every nonunit (`v_q(H)=v>=1`) critical state has **even coefficients**
   `(H,A,B,D)` — i.e. all are divisible by `q`;
2. the stripped state
   ```text
   (H/q, A/q, B/q, D/q)  at precision L-1
   ```
   is again critical, now at valuation `v-1`;
3. the map is injective: the 21 nonunit critical states at precision 4 are in exact
   bijection with all 21 critical states at precision 3 (20 unit + 1 valuation-1);
4. witness fibers reduce exactly: reducing each witness of the precision-`L` fiber
   modulo the lower witness width yields exactly the fiber of the stripped state.

Artifact: `results/critical_stripping.json` (passes; scrambled-cross-term negative
control fails as required).

## Algebraic plausibility

If `H=qU`, `A=qA'`, `B=qB'`, `D=qD'`, the witness equation

```text
D + H N(z) + q(A z1 + B z0) = 0   (mod q^L)
```

divides exactly by `q`:

```text
D' + U N(z) + q(A' z1 + B' z0) = 0  (mod q^(L-1)),
```

because the polar term acquires one extra factor of `q` from `A,B`, matching the shift
lost in the modulus. The same division applies to the obstruction bit at position `L`,
which maps to the obstruction bit at position `L-1` of the stripped system. Hence
criticality is preserved exactly, and the recurrence

```text
critical(L,v)  <->  critical(L-1,v-1)
```

iterates down to the unit stratum at precision `L-v`. This is the same valuation-
stripping phenomenon as the `m=1` proof, now observed for the coupled `m=2` witness
system.

## Boundary

The `L=3 -> 2` pair does **not** satisfy the recurrence: at width-1 witness precision
the digit-extension degeneracy test is degenerate. The recurrence is therefore only
claimed (as evidence) for stripped target precision `>= 3`. The unit base case at low
precision must be analyzed with the unit-stratum norm-image criterion, not the
stateless witness-lifting test.

## Sharpened criticality characterization (exact at precision 4)

Exhaustive check over all 2911 accepted `v>=1` states at q-precision 4 gives zero
mismatches for:

```text
critical  <=>  A0 = B0 = 0  AND  obs(z) = 1 for every witness z,
```

where `obs(z)` is the precision-`L+1` obstruction bit of the witness equation.

Proof skeleton for the evenness/stripping chain:

1. `H` even (`v>=1`) makes `H z0, H z1` even, so the lift-compensation coefficients
   reduce to constant bits: `c0 = B0`, `c1 = A0`.
2. If `(c0,c1) != (0,0)`, the two free lift digits `(e0,e1)` range over all four
   values and `(c0 e1) ^ (c1 e0)` attains both 0 and 1, so some lift always cancels
   the obstruction bit: no criticality. Hence critical implies `A0 = B0 = 0`.
3. With `H,A,B` all even, the witness equation modulo `q^L` forces `D` even,
   since every non-`D` term is even. Acceptance itself therefore implies even `D`.
4. All-even states strip exactly: exhaustive check over all 1024 even states at
   precision 4 shows acceptance status and witness-fiber reduction match the stripped
   precision-3 system in every case. This step is purely algebraic (exact division
   of the witness equation by `q`) and should be directly provable.
5. Iterating the strip descends `(L,v) -> (L-1,v-1) -> ... -> (L-v,0)`, the unit
   stratum, where criticality is governed by the proved norm-image obstruction.

What this does not yet prove: the degeneracy direction of step 2 (the four-digit
lift test is currently a finite enumeration; the algebra is trivial but must be
written for all widths), the width-reduction bookkeeping in step 4, and — the main
remaining difficulty — the weighted refinement counting that turns the residue-level
recurrence into the critical-loss law `d(v,L)` with coefficient `(8^v-1)/7`.

## Precision-5 hostile validation

Compiled exhaustive audit (`experiments/critical_stripping_l5.c`, 1.3 s):

```text
L5 critical by valuation: v0=1856, v1=208, v2=20, v3=1   (total 2085)
L4 critical by valuation: v0=208,  v1=20,  v2=1          (total 229)
```

- all 229 nonunit critical states at precision 5 are even, strip to critical states
  at precision 4, injectively cover all 229 critical states at precision 4, and their
  witness fibers reduce exactly: zero failures of every kind;
- sharpened characterization re-verified: zero mismatches across all 49,503 accepted
  nonunit states at precision 5;
- count recursions now visible exactly:

```text
nonunit-critical-count(L) = total-critical-count(L-1)
count(v,L) = count(v-1,L-1)   for v >= 1
unit critical counts: 20 (L3), 208 (L4), 1856 (L5)
```

The residue-level recurrence is therefore machine-validated through precision 5.
The remaining mathematical content of the ladder is entirely in (a) proving the
recurrence for all widths and (b) lifting it from uniform residue counts to the
weighted Gram-state measure.

## Formal proof of the strip lemma

Setup. Work in the scalar truncated q-adic ring. At precision `L` the witness
equation is

```text
F_L(z) = D + H N(z) + q(A z1 + B z0)  in  O/q^L,
```

with scalar coefficients `H,D` truncated mod `q^L`, `A,B` truncated mod `q^(L-1)`,
and witness `z=(z0,z1)` of width `L-1` (q-digits `0..L-2` per component). Width
`L-1` is exact: in characteristic two squaring is additive, so witness digit at
position `i` first affects the output at position `min(2i+v_q(H), i+1)` — never
below position `i+1` — hence digits at positions `>= L` are invisible mod `q^L`,
and digit `L-1` cannot occur since width is `L-1`; conversely digit `L-2` does
affect output position `L-1` in general (8000/8000 randomized exact tests: zero
low-digit invisibility violations, top digit moves in roughly half the cases).

**Lemma S (exact stripping).** Let `L >= 3` and suppose `H,A,B,D` are all divisible
by `q`, writing `H=qU`, `D=qD'`, `A=qA'`, `B=qB'`. Then:

1. `F_L(z) = q G(z)` exactly, where
   `G(z) = D' + U N(z) + q(A' z1 + B' z0)`;
2. `F_L(z) = 0 (mod q^L)` if and only if `G(z) = 0 (mod q^(L-1))` — exact division,
   no inversion;
3. `G(z) mod q^(L-1)` depends only on `z' = z mod q^(L-2)`: the digits at position
   `L-2` first affect output position `L-1`, invisible mod `q^(L-1)`;
4. therefore the precision-`L` fiber is exactly the free lift of the stripped fiber:
   every stripped witness has precisely four lifts (the two position-`L-2` digits
   free), `fiber_L = { z : z mod q^(L-2) in fiber'_(L-1) }`, and affine fiber
   dimension grows by exactly two per precision step — explaining the floor/ceil
   rectangular tail law `dim = L+v-2`;
5. the obstruction bit at output position `L` of `F` (the lift test to precision
   `L+1`) is bit `L-1` of `G`, the stripped system's own obstruction bit, so the
   digit-extension degeneracy test is exactly preserved: critical states map to
   critical states.

Proof of each part: (1) distribute the factor `q` using `q·q(A z1+B z0)` with
`A=qA'`, `B=qB'` giving `q^2(A'z1+B'z0) = q·[q(A'z1+B'z0)]`; (2) multiplication by
`q` shifts digits, so `qG = 0 mod q^L` iff `G = 0 mod q^(L-1)`; (3) the digit-position
bound above; (4) immediate from (2),(3); (5) the same digit shift.

**Lemma E (evenness of nonunit critical states).** Suppose `v_q(H) >= 1` and the
state is critical at precision `L` (accepted, no witness lift survives the
digit-extension test). Then:

1. since `H` is even, `H z0, H z1` are even, so the compensation coefficients of
   the lift test are `c0 = B0`, `c1 = A0` — constant bits independent of the witness;
2. if `(c0,c1) != (0,0)`, the free lift digits `(e0,e1)` range over all four values
   and `(c0 e1) ^ (c1 e0)` attains both 0 and 1, so every obstruction bit is
   cancelable — contradicting criticality. Hence `A0 = B0 = 0`;
3. acceptance then forces `D` even: in `F_L(z) = 0 mod q^L`, every term except `D`
   is even, so `D` must be even for the constant digit to vanish;
4. hence every nonunit critical state is all-even and Lemma S applies.

Iterating, `critical(L,v)` maps exactly onto `critical(L-v,0)` — the unit stratum —
for `L-v >= 3` within the validated range, with fibers and obstruction bits in
bijection. The characterization `critical <=> (A0=B0=0 and obs(z)=1 for all z)` is
the contrapositive form of steps 1-2 plus the definition of the lift test.

**Remaining gaps in this chain.** (i) The digit-extension lift test itself — the
four-value `(e0,e1)` enumeration — is the finite model of one-step lifting; making
it a formal definition requires the witness-width bookkeeping at precision `L+1`,
which is routine but unwritten. (ii) The base-case junction: at precision `L-v` the
stripped system is unit-valued, and its criticality must be re-expressed through the
norm-image obstruction of the proved unit theorem; the width-1/2 boundary states
must be matched explicitly. (iii) The entire weighting problem — the lemmas above
are pointwise, hence measure-free.

## Weighted-recursion probes (exact data, mixed verdict)

Two exact probes on the weighting problem:

### Negative: naive distributional self-similarity is false

The exact joint input distribution of `(H,A,B,D)` was computed by integer
xor-convolution at precisions 3 and 4 (4398046511104 and 72057594037927936 total
input counts respectively). The conditional distribution of stripped states given
all-even coefficients does **not** equal the unconditional precision-3 distribution:
966 of 1024 support keys mismatch, and the stripped support has 128 extra keys.
However the mismatches are small dyadic perturbations — e.g. key 0 has stripped
mass `585/524288` vs unconditional `73/65536 = 584/524288`, off by exactly one
dyadic unit `2^-19`. This near-miss structure is consistent with correction mass
concentrated on low-height characters, i.e. exactly what the proved signed Fourier
spectrum describes. The correct self-similarity statement, if any, is therefore a
convolution identity with a small correction measure, not raw equality.

### Positive: weighted losses obey the asymptotic stripping ratios

From the exact transition data in `results/invlim2_critical_ladder.json`, the ratios
`d(v,L)/d(v-1,L-1)` converge with L to exactly

```text
(c_v / c_(v-1)) / 64,   c_v = (8^v - 1)/7:
v=1 -> 1/8        (observed 0.12500010 at L6)
v=2 -> 9/64       (observed 0.14062524 at L6)
v=3 -> 73/576     (observed 0.12673649 at L6)
```

and the unit-stratum step ratio `d(0,L)/d(0,L-1) -> 1/4`. These are consequences of
the empirical ladder law rather than independent evidence, but they fix the exact
target: the stripping recurrence must lift to weighted cylinders with factor
`1/64` per step times the coefficient recursion `c_v = 8c_(v-1) + 1`. The factor
64 = 2^6 matches the six new q-digits per precision refinement step (one each for
H,A,B,D and two for the widened witness digits), while numerator growth `2^4` per
step accounts for the four state-coefficient digits. This arithmetic is the finite
refinement skeleton a proof must reproduce.

## Uniform-residue enhancement ratios

Comparing exact weighted losses `d(v,L)` with the uniform-proportion prediction
`count(v,L)/2^(4L-2)` (stateless critical counts 20/1, 208/20/1, 1856/208/20/1):

```text
ratio(v,L) = actual/uniform:
v0: 3.199 (L3), 2.462 (L4), 2.207 (L5)   -> consistent with limit 2
v1: 15.99 (L3), 6.400 (L4), 4.923 (L5)   -> consistent with limit 4
v2:         36.00 (L4), 14.40 (L5)       -> consistent with limit 8
v3:                  73.00 (L5)          -> first term only
```

The ratios plausibly converge to `2^(v+1)`. If exactly true, the weighted critical
mass is asymptotically `2^(v+1) · count(v,L)/2^(4L-2)` and the entire weighting
problem collapses to one conditional-uniformity theorem for high digits inside
critical cylinders plus the low-digit mass of the input distribution. Proving or
refuting that uniformity theorem — with the proved signed Fourier spectrum as the
tool — is now the single sharp remaining question for the nonunit ladder.

## Exact marginal digit law of the input distribution

Exact integer xor-convolution at precision 4 gives marginal bit masses
`P(bit at position k = 1)` of the input distribution:

```text
H: 1/2, 3/8, 15/32, 63/128        deficit at position k: 2^-(2k+1)   (k>=1; k=0 exact 1/2)
A: 3/8, 63/128, 1023/2048         deficit at position k: 2^-(4k+3)
B: 15/32, 255/512, 4095/8192      deficit at position k: 2^-(4k+5)
D: 1/2, 31/64, 1023/2048, 32767/65536   deficit 0 at k=0, then 2^-(5k+1)
```

Every marginal is exactly `1/2 - deficit(k)` with the deficit decaying geometrically
in the digit position — the exact form of the digit-uniformity phenomenon, now with
closed-form corrections. These are marginals, not joint independence; but the
`2^(v+1)` enhancement-ratio conjecture and these marginals together point to a
product-structure theorem for digit cylinders of the input distribution. This is
evidence-grade, computed by exact convolution, not yet artifacted.

## CORRECTION: stateless criticality is not the transition-loss automaton

Exact measurement (precision 3 -> 4, both integer-exact input distributions):
grouping precision-4 accepted mass by reduction to precision-3 states shows that
states critical in the stateless digit-extension sense die with probability exactly
**1/2**, not 1. Reason: the stateless lift test varied only the two new witness
digits `(e0,e1)`, but the actual precision refinement also adds new coefficient
digits of `H,A,B,D`, and the new digits of `A,B,D` all enter the obstruction bit
linearly (`D`'s new digit directly, `A,B`'s through the polar term). For a critical
state (`c0=c1=0`, witness cancellation impossible) the coefficient digits still
rescue exactly half of the extensions.

Additional measurements: most non-critical accepted states have death fraction 0
(395 of the positive-mass states at precision 3); a minority have 1/2 or other
mass-weighted fractions. The transition loss `d(v,L)` is therefore NOT the mass of
the stateless-critical set (verified negative: e.g. v0/L3 critical-set mass
81/4096 vs actual loss 4095/65536, ratio ~3.16); it is the mu-weighted sum of
per-state death probabilities over ALL accepted states.

Consequences:

- The stripping count recurrence (Lemmas S,E, fiber geometry) remains exact
  combinatorics of witness fibers, but its direct link to transition losses is
  broken; the corrected automaton must include coefficient-digit rescue.
- The correct finite object: for each accepted state, the obstruction bit of each
  witness is a LINEAR equation in six new digits `(e0,e1,h,a,b,d)`; death means no
  witness equation is satisfied. This is finite, triangular, and analyzable — the
  proper sharpening of the finite statement.
- The unit-stratum proof is unaffected: there completion is invertible, acceptance
  is norm membership of `W`, and no witness-existence subtlety arises.

Recorded as a correction per methodology; the affected interpretive claims in this
memo (not the count/fiber facts) are superseded.

## What remains for the critical-ladder proof

1. Prove the stripping bijection for all `L,v` (the algebra above is the core; the
   delicate part is the witness-width reduction and the lift degeneracy correspondence).
2. Lift the residue-level recurrence to **weighted** Gram-state cylinders: the critical
   loss `d(v,L)` weights states by the actual input distribution, not uniformly. The
   factor `(8^v-1)/7` in the empirical law must emerge from the refinement counting of
   cylinder digits (three state coefficients plus witness digits gain one q-digit per
   precision step) combined with the unit base case.
3. Handle the boundary precisely: determine at which precision the unit-stratum
   norm-image criticality takes over from the stateless witness test.
4. Connect to the signed Fourier spectrum: the stratum weights of the even-coefficient
   subclass must be computable from the proved `W` distribution law.

## Hostile notes

- The evidence is exact but finite (one precision pair). Larger validation (precision 5,
  sampled or compiled) is a required next stress test.
- The bijection at residue level does not by itself prove any probability statement;
   weighting is the entire remaining difficulty.
