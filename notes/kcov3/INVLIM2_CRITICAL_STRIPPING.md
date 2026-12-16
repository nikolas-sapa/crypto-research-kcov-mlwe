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
