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
