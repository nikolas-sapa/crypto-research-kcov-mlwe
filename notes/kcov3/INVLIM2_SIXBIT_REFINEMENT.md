# Theorem: six-bit affine refinement law for the m=2 witness automaton

Status: exact machine-validated theorem at the precision pair 3->4; the algebra is
finite digit bookkeeping and the induction to general precision is a write-up task.
This is the correct finite core of the nonunit critical ladder, superseding the
stateless digit-extension test (see correction in INVLIM2_CRITICAL_STRIPPING.md).

## Statement

At precision `L`, let `(H,A,B,D)` be an accepted state with witness `z=(z0,z1)`
(width `L-1`). Refinement to precision `L+1` adds six binary digits:

```text
e0,e1 : new witness digits at position L-1 (existential)
h     : new digit of H at position L
a,b   : new digits of A,B at position L-1
d     : new digit of D at position L
```

Then:

1. **Inheritance.** Output digits `0..L-1` of the refined witness equation coincide
   with those at precision `L` and therefore vanish automatically. Only output digit
   `L` is in play. (8544/8544 exact acceptance comparisons; zero inheritance failures.)

2. **Affine obstruction law.** The top output bit is exactly affine in the six digits:

```text
bit_L(F') = obs(z) ^ d ^ a z1[0] ^ b z0[0] ^ h n0(z)
                 ^ e0 (B0 ^ H0 z1[0]) ^ e1 (A0 ^ H0 z0[0])
```

where `x0=z0`, `y0=z1` low bits, `n0(z) = N(z) mod q`, `H0,A0,B0` coefficient
constant bits, and `obs(z)` is the obstruction bit of the unextended witness.
Validated: 2048/2048 exact coefficient rows with zero failures; negative control
(swapped-component e-coefficients) fails on exactly the 512 rows where the swap
matters. Artifact: `results/sixbit_refinement.json`.

## Structural consequences

Regrouping by witness low bits:

```text
bit_L(F') = obs(z) ^ d ^ z1[0] (a ^ H0 e0) ^ z0[0] (b ^ H0 e1) ^ B0 e0 ^ A0 e1 ^ h n0(z)
```

1. A witness is **non-degenerate** — `(coef e0, coef e1) != (0,0)` — iff the
   equation is solvable for every input pattern `(h,a,b,d)`, so the state cannot die
   through that witness. Death requires every witness degenerate.

2. In the **nonunit** case (`H0=0`): degeneracy conditions are `B0=0` and `A0=0`,
   witness-independent. If either fails, no witness is degenerate and death is
   impossible — this is exactly the evenness dichotomy of Lemma E, now with the
   correct automaton semantics: states with `A0=B0=0` can die, all others are
   immortal at the transition.

3. For `A0=B0=0` nonunit states, survival through witness `z` requires

```text
   T(z) := obs(z) ^ d ^ a z1[0] ^ b z0[0] ^ h n0(z) = 0,
```

   an affine equation in the input digit vector `w=(d,a,b,h)` with coefficient
   vector `u(z) = (1, z1[0], z0[0], n0(z))`. Death is the event that every witness
   has `T(z)=1`. Since critical witness fibers are affine rectangular tail spaces
   (artifact `results/critical_witness_fibers.json`) and `u, obs` are affine
   functions of the tail digits, the death condition is a finite linear system in
   `w`: **death probability is a rational linear-algebraic invariant of the witness
   fiber**, computable exactly from spans and ranks.

4. In the **unit** case (`H0=1`): degeneracy of `z` requires `z1[0]=B0, z0[0]=A0`,
   so at most witnesses sharing those low bits degenerate — matching the invertible-
   completion proof where acceptance is norm membership and the loss is governed by
   the valuation/bit obstruction of `W` alone.

## What remains

1. Write the digit-position induction: the same affine law at general precision
   `L -> L+1` (the audit covers 3->4; the algebra is identical digit bookkeeping).
2. Compute the death-probability invariant of affine witness fibers exactly
   (linear algebra over the tail space) and validate against measured death fractions.
3. Weight by the input digit distribution (the exact marginal digit law already
   recorded) and sum: the nonunit critical ladder.
4. Connect the stripping recurrence to this corrected automaton: even states strip,
   and the six-bit equations at successive precisions are compatible under stripping.

## Non-claims

This is a finite mechanistic theorem inside the uniform-bit rank-one model.
No inverse-limit probability statement follows until the weighting steps 2-3 close.
No deployed-scheme or key-recovery implication.
