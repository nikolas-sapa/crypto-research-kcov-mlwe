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

## Validation against measured death fractions and the correction-atom discovery

Exact test at precision 3 -> 4 (both integer-exact input distributions):

1. **Immortality confirmed exactly**: every accepted nonunit state with `A0` or `B0`
   nonzero has zero death mass — no violations.
2. Uniform-digit prediction of the affine law matches the mass-weighted measurement
   in 34 of 38 positive-mass mortal states exactly.
3. The four mismatches deviate by exactly one correction atom each
   (`583/4672` vs `584/4672`, `439/880` vs `440/880`, ...).
4. Decomposing state `(H,A,B,D)=(2,0,2,0)` by extension digits `(h,a,b,d)` shows the
   exact structure: acceptance depends only on `d` precisely as the affine law
   predicts (`d=0` patterns all survive, `d=1` all die); the digits `h,a,b` are
   perfectly uniform-independent; the sole nonuniformity is a signed correction
   `+/- 2^33` per pattern alternating in `d` — exactly the low-height Fourier
   correlation of the noise/input measure described by the signed spectrum theorem.

Hence the refinement automaton is exactly the affine law, and the full weighting
problem reduces to the exact joint digit-correlation law of the input measure.
The marginal digit deficits already decay geometrically in position
(`2^-(5k+1)` for `D`), so the corrections are geometrically controlled — the raw
material of the final summation.

## Input-measure Walsh spectrum laws (artifact `results/input_spectrum.json`)

Exact integer convolution plus Walsh-Hadamard transform at precisions 3 and 4:

1. **Quantization**: every Walsh coefficient of the input measure is a signed exact
   power of two — zero exceptions among 796/14524 nonzero coefficients.
2. **Forbidden height**: characters supported only at position 0 of the `H` or `D`
   block vanish exactly — the same forbidden-height phenomenon as the completed
   scalar spectrum.
3. **Single-block height law**: for characters supported in one coefficient block,
   magnitude depends only on the top digit position. At precision 3 the magnitudes
   drop geometrically with height (`H`: `2^40 -> 2^38`; `A`: `2^40 -> 2^36`;
   `B`: `2^38 -> 2^34`; `D`: `2^37 -> 2^32`), with block-dependent sign patterns.

Open: multi-block character magnitudes depend on finer structure than per-block
top-bit signatures. The quantization law already implies that every digit-cylinder
mass of the input measure is a dyadic rational with explicitly bounded denominator —
the exactness required for the ladder summation.

## Cross-precision marginal inconsistency: the 2^(v+1) factor located

End-to-end automaton test at transition 3->4: weighting per-state death fractions
(which are exact within-level measurements) by the precision-3 state marginals gives
stratum death masses whose NUMERATORS agree exactly with the compressed exact losses
(4095, 2047, 1151, 583) but whose values are smaller by exactly `2^(v+1)` for
v = 0,1,2 (and by 8 at the v=3 boundary row):

```text
v0: automaton 4095/131072  vs exact 4095/65536   factor 2
v1: automaton 2047/524288  vs exact 2047/131072  factor 4
v2: automaton 1151/2097152 vs exact 1151/262144  factor 8
v3: automaton 583/4194304  vs exact 583/524288   factor 8 (boundary)
```

Hence the enhancement factor is not noise: the compressed precision-`L+1` measure
effectively re-weights stratum-`v` states by `2^(v+1)` relative to the precision-`L`
marginal. This is a cross-precision cylinder inconsistency of the compressed
witness-width truncation (witness width `L-1` grows with `L`, so reduction of state
digits alone is not the correct marginal), and it is exactly rigid — the same factor
seen in the enhancement-ratio measurement. The final ladder proof must therefore
track witness-width refinement, not just coefficient digits: the correct cross-
precision automaton state includes the witness marginal structure, or equivalently
the loss must be computed within one fixed precision from the six-bit affine law
with the correct input measure at that precision.

## RESOLVED: the 2^(v+1) factor is stratum conditioning, not inconsistency

Two exact facts dissolve the apparent discrepancy:

1. The compressed input measure is perfectly cylinder-consistent across precisions:
   all 896 positive-mass precision-3 states have precision-4 marginal exactly equal
   to their precision-3 measure (ratio 1, zero exceptions).
2. The critical-ladder artifact defines `d(v,L)` as **conditional within-stratum**
   acceptance differences (`accepts/total` inside each valuation stratum). Since
   `P(v_q(H)=v) = 2^-(v+1)`, converting absolute death masses to conditional ones
   multiplies by exactly `2^(v+1)`.

Therefore the six-bit automaton weighted by correct input marginals reproduces the
exact compressed transition losses with NO residual discrepancy: numerators agreed
because both are the same loss events; the factor was purely normalization.
Consequence: the refinement automaton is validated end-to-end, and the remaining
problem is exactly the closed-form asymptotic evaluation of per-state-class death
probabilities and their summation — no hidden measure correction exists. The
correction atoms measured earlier (signed 2^33 alternating in `d`) are genuine
within-level digit correlations of the input measure and still must be tracked in
the closed-form evaluation, but they are the only nonuniformity.

This supersedes the "cross-precision marginal inconsistency" interpretation recorded
earlier in this memo; the witness-width concern is absorbed by exact cylinder
consistency of state marginals.

## BREAKTHROUGH: ladder law = uniform linear algebra minus one correction atom

Uniform-digit death probabilities (the six-bit affine law with `(h,a,b,d)` uniform
independent, `e0,e1` existential), mass-weighted by exact cylinder measures at
precision 4, give conditional stratum losses:

```text
v0: 1/32          exact 65535/2097152 = 1/32   - 1/2^21
v1: 1/128         exact 32767/4194304  = 1/128  - 1/2^22
v2: 9/4096        exact 18431/8388608  = 9/4096 - 1/2^23
v3: 73/131072     exact 9343/16777216  = 73/2^17 - 1/2^24
v4: 585/4194304   exact 4679/33554432  = 585/2^22 - 1/2^25
```

The uniform main terms carry EXACTLY the critical coefficients
`c_v = (8^v-1)/7 = 1, 9, 73, 585` — the mysterious ladder coefficient is the
uniform-digit linear algebra of witness fibers, not a measure anomaly. The exact
loss is the main term minus precisely `1/2^(5L+v+1)`, a single geometric correction
atom per stratum-transition, consistent with the signed low-height digit correlations
of the input measure.

The proof program is therefore reduced to two finite computations and a summation:

1. **Main term**: count/classify mortal states and fiber rank profiles by stratum;
   the stripping recurrence `c_v = 8c_(v-1) + 1` should be the refinement recursion
   of the uniform death counting (8 lifted digit patterns per strip plus one birth).
2. **Correction atom**: prove the correction is exactly `2^-(5L+v+1)` from the
   quantized Walsh coefficients of the input measure.
3. Sum the geometric ladder: collapsed births, tails, total `9088/19685`.

Evidence status: exact numerical agreement through precision 4->5 in this test;
the decomposition is consistent with the ladder law through precision 7 already in
`results/invlim2_critical_ladder.json`. Not yet a theorem.

## Raw death-probability sums: exact geometric factor 8 per stratum

Stateless enumeration at precision 4 of the uniform-digit death probability,
summed WITHOUT measure weights over all accepted states in each stratum:

```text
v0: 256 = 2^8
v1: 32  = 2^5
v2: 4   = 2^2
v3: 1/2 = 2^-1
v4: 1/8 = 2^-3
```

Exact factor 8 per valuation step through v3 — the stripping recursion visible in
pure counting. Combined with the main-term coefficients `c_v = (8^v-1)/7`, this is
the combinatorial skeleton: each stripping step contributes factor 8 (three free
coefficient digit patterns per strip, or the refinement branching), and the geometric
series `(8^v-1)/7 = 1+8+...+8^(v-1)` is the telescoping of stripped contributions.
The measure weighting redistributes this raw counting into the exact conditional
losses; making that redistribution exact is the remaining weighting theorem.

## Theorem-grade finite law: death-rank classification (artifact `results/death_rank.json`)

For mortal states (`H` even nonunit, `A0=B0=0`), the uniform-digit death probability
is exactly computable by `F2` linear algebra. Form the system over witnesses `z`:

```text
w . u(z) = obs(z) ^ 1,   u(z) = (1, z1[0], z0[0], n0(z)),   w = (d,a,b,h) in F2^4
```

Then:

```text
death probability = 2^(dim-4)   if the system is consistent (dim = solution dimension)
                  = 0           if inconsistent
```

Validated with zero mismatches across all mortal states at precisions 3 and 4
(479 states at precision 4). Histogram: 405 inconsistent (death 0), 72 rank-1
consistent (death 1/2), 2 rank-2 consistent (death 1/4). Negative control
(constant term dropped from `u`) fails on 19 states as required.

This reduces the main-term ladder coefficient to a counting problem over
consistency classes of witness-fiber vector systems — finite linear algebra
on affine rectangular tail spaces.

## Death-positive chains: birth at the boundary, geometric propagation

Exact counts of death-positive states (rank-law consistent) by stratum:

```text
L2: (v1, 1/4): 2
L3: (v1, 1/2): 8    (v2, 1/4): 2
L4: (v1, 1/2): 64   (v2, 1/2): 8    (v3, 1/4): 2
```

Rigid structure:
- the boundary stratum `v = L-1` always has exactly 2 death-positive states at
  probability 1/4 — the birth class;
- one precision later the chain has probability 1/2 and count multiplied by 4
  (2 -> 8), thereafter count multiplies by exactly 8 per precision step
  (8 -> 64) at fixed probability 1/2;
- every death-positive state at L4 strips to a death-positive state at L3 with
  THE SAME probability (zero exceptions, 74/74), one-to-one per chain —
  including stripping of v1 states onto death-positive UNIT states, unifying
  the unit and nonunit chains;
- raw death-probability sums per stratum (v1..v4 at L4: 32, 4, 1/2, 1/8) are
  exactly count x probability of these chains.

Interpretation: death-positive states are never created in the interior; they are
born at the width boundary and propagated by the lift automaton. The measure-
weighted loss is the input-measure mass of these explicit chains, and the
`c_v = 8c_(v-1)+1` ladder recursion is the shadow of the x8 chain branching.
Proving the mass of the birth class and the lift-invariance of chain mass is the
remaining weighting theorem.

## Exact chain masses: correlations cancel within complete chains

Exact input-measure masses of death-positive states at precision 3:

```text
individual states deviate from uniform 1/1024 by small dyadic atoms:
  ratios-to-uniform 57/64, 55/64, 9/8 (interior v1 chain)
  ratios-to-uniform 73/64, 71/64 (v2 birth states)
but complete-chain totals are EXACT dyadics:
  v1 interior chain (8 states): total mass exactly 1/128
  v2 birth class (2 states):    total mass exactly 9/4096
```

Consistency check: absolute v1 loss at transition 3->4 = chain mass x death prob
= (1/128)(1/2) = 1/256; conditional (stratum mass 1/4) = 1/64 — matching the exact
main term of `d(1,3)`. The weighting theorem therefore reduces to a cancellation
statement: low-height digit correlations of the input measure cancel exactly when
summed over complete death-positive chains, leaving exact dyadic chain masses.
This is the same quantized-Walsh structure measured in `results/input_spectrum.json`,
now localized to chain sums.

## Chain masses reproduce ladder coefficients exactly at transition 4->5

Exact input-measure masses of death-positive chains at precision 4:

```text
(v1, prob 1/2): 64 states, total mass exactly 1/256      -> absolute loss 1/512
(v2, prob 1/2): 8 states,  total mass exactly 9/16384    -> absolute loss 9/32768
(v3, prob 1/4): 2 states,  total mass exactly 73/524288  -> absolute loss 73/2097152
```

Converting to conditional within-stratum losses (stratum masses 1/4, 1/8, 1/16):

```text
v1: 1/128      v2: 9/4096      v3: 73/131072
```

These are EXACTLY the main terms of the empirical ladder law `d(v,4)`. Combined with
the identical check at transition 3->4, the chain-mass model reproduces the ladder
coefficients `c_v=(8^v-1)/7` at two independent transitions with zero discrepancy
in the main term. Mass evolution: chain count x8 and total mass x1/2 per precision
step at fixed stratum, matching the ladder exponent decay `2^-L`.

Empirical invariant (exact at L3 and L4): absolute loss in stratum v at transition
L->L+1 equals `c_v 2^-(5L+2v+2)` up to the single correction atom `2^-(5L+v+1)`
within-stratum normalization. The remaining theorem is the cancellation mechanism
itself: why digit correlations vanish in complete-chain sums.

## CORRECTION: chains live on the stripping diagonal, not fixed strata

Forward-propagation test at L5 refuted the naive fixed-stratum chain picture:

```text
v1 death-positive states at L4 (64): ZERO death-positive lifts at L5
v2 death-positive states at L4 (8):  ZERO death-positive lifts at L5
v3 birth chain at L4 (2):            exactly 4 death-positive lifts each
                                     -> 8 states at (v3,L5) prob 1/2
birth candidates at (v4,L5): confirmed, prob 1/4, exactly H=16,A=B=0,D in {0,16}
```

Corrected interpretation: stripping reduces valuation, so a death-positive state
at (v,L) strips to (v-1,L-1), descending the diagonal of constant `L-v` toward
the unit stratum. Birth at the boundary (L-1,L) propagates DOWN this diagonal;
the earlier "same-probability stripping, including onto unit states" observation
is exactly this diagonal flow. Death-positive states at fixed (v,L) are generated
by lifting across the diagonal, not by lifting within the stratum. The x8 count
growth at fixed stratum (8 -> 64 for v1) is therefore NOT simple chain branching;
its correct explanation is open and is now the explicit target of the counting
theorem. What survives intact: the death-rank law, the birth-class closed form,
the exact chain masses, and the ladder main-term reproduction — all mass/count
statements at fixed precision, which do not depend on the propagation direction.

## Diagonal flow confirmed: death-positivity regenerated, not vertically inherited

Strip test of all 74 death-positive states at L4: every one strips onto a
death-positive diagonal parent at L3 with the SAME probability (zero exceptions):

```text
(v1, 1/2): 64 states -> death-positive parents at (v0,L3)  [unit stratum]
(v2, 1/2):  8 states -> death-positive parents at (v1,L3)
(v3, 1/4):  2 states -> death-positive parents at (v2,L3)
```

Combined with the refuted vertical lifting (zero death-positive forward lifts
within fixed strata), the coherent picture is: death-positivity at (v,L) is
REGENERATED by vertical lifting of non-death-positive same-valuation states,
while the stripping diagonal (v,L)->(v-1,L-1) preserves it exactly. The
counting problem is therefore precisely the regeneration law: which of the
16 vertical lifts (new digits h,a,b,d) of non-death-positive states become
death-positive, and why the count multiplies by 8 per precision.

## Regeneration law: affine hyperplane of digit lifts

Exact regeneration census (v1 at L3->L4, v2 at L4->L5):

```text
accepted v1 states at L3: 24
  death-positive parents:    8  -> ZERO regenerating lifts (never vertical-inherited)
  zero-parent nonregenerating: 8 -> 0 lifts
  zero-parent regenerating:    8 -> exactly 8 of 16 lifts each
  total death-positive at L4: 8 x 8 = 64  [exact match]
v2 at L4: same pattern — 8 regenerating parents x 8 lifts
```

Structure of the regenerating lift sets: exact affine cosets of 3-dimensional
F2-subspaces of the digit space (h,a,b,d) — xor-closure verified. Equivalently:
death-positivity regenerates precisely on ONE affine linear constraint in the
four lift digits, the constraint coefficients varying with the parent state
(4 distinct direction subspaces observed across the 8 parents).

The counting recursion is now finite and explicit: death-positive count at
(v,L+1) = 8 x (number of regenerating zero-parents at (v,L)), and the x8
growth of death-positive counts reduces to the x8 growth of regenerating
parents — itself a fiber/digit constraint count one level down.

## Regeneration constraint direction law (exact at v1/L3)

All 8 regenerating parents share fiber invariants: fibersize 4, distinct-u count 1,
obs-sum 2 of 4 (half-obstructed, hence inconsistent/death-zero themselves).
Constraint direction w = (wh,wa,wb,wd) on lift digits (h,a,b,d) depends only on
the second digits alpha=A[1], beta=B[1] of the parent:

```text
w = (alpha, 1^beta, alpha, 1)

verified exactly:
 (A,B)=(0,0): (0,1,0,1)   (A,B)=(0,2): (0,0,0,1)
 (A,B)=(2,0): (1,1,1,1)   (A,B)=(2,2): (1,0,1,1)
```

The affine constant depends on H unit part and D (bookkeeping open). H-independence
of direction: states (2,A,B,D) and (6,A,B,D) share directions. Death-positivity
at precision L+1 is therefore a single explicit linear condition on the new digits
whose coefficients are parent digits — the automaton is now closed-form in both
directions: stripping backward, linear regeneration forward.

## Constraint law is valuation-uniform: digits at the valuation position

Validation at v2/L4->L5: all 8 regenerating parents match the SAME direction law
when alpha,beta are read at the valuation position v (not fixed position 1):

```text
w = (A[v], 1 ^ B[v], A[v], 1)     exact for all 8 v1 parents at L3 (v=1, pos 1)
                                  exact for all 8 v2 parents at L4 (v=2, pos 2)
```

The valuation-position dependence is strong evidence that the regeneration
constraint is the shadow of the stripped unit-stratum problem: stripping divides
by q^v and the digit at position v is precisely the leading digit of the stripped
unit-scale witness equation. Regenerating parents at stratum v have H = q^v.u
with u in {1,3} at tested precisions, plus constraints on (A,B,D) — they are the
birth-like states of their stratum, regenerated every precision.

## Regenerating states are strip-preimages of a unit-stratum class

Classification of all 24 accepted v1 states at L3 by stripped image at L2:
each (H-unit, A/2, B/2) fiber of the strip contains exactly 4 D/2 values with
the rigid trichotomy

```text
exactly ONE D/2 value -> REGEN parent (8 regenerating lifts at next precision)
others                  -> dead / death-positive / unaccepted, one each pattern
```

Regenerating parent count at (v=1,L=3) = 2 H-units x 4 (A/2,B/2) pairs = 8,
matching the census exactly. The regeneration class is therefore the pullback
under stripping of a digit-defined class in the PROVED unit stratum: the entire
nonunit death combinatorics is the strip-preimage of unit-stratum base classes.
The x8 growth of death-positive counts per precision is now rooted in the strip
fiber combinatorics of digit constraints (digits added per precision step),
and the c_v = (8^v-1)/7 ladder coefficients count iterated strip fiber branches
from the boundary birth class down to the unit base. This is the mechanism the
counting theorem must formalize; all finite pieces are machine-validated.

## Negative knowledge: one-REGEN-per-fiber fails at v2

At v1/L3 every strip fiber of accepted states contained exactly one REGEN D-value.
At v2/L4 only 8 of 32 strip fibers contain any REGEN state (one each); 24 fibers
have none. Eligibility is therefore not local to one strip — it is recursively
determined deeper down the strip tree toward the unit base. Total REGEN count 8
still matches the census exactly. The correct counting recursion must be
formulated on the strip TREE (v,L) -> (v-1,L-1) -> ... -> (0,L-v), not fiberwise
at one level. See INVLIM2_PROOF_ARCHITECTURE.md for the assembled plan.

## REGEN classes strip bijectively onto a fixed unit base class

Exact comparison: the strip-1 images of the 8 REGEN states at v2/L4 are EXACTLY
the 8 REGEN states at v1/L3 (elementwise, zero exceptions), and their strip-2
images are a fixed 8-element unit base class at L2:

```text
unit 1: (a,b,D/2) in {(0,0,0),(0,1,2),(1,0,1),(1,1,1)}
unit 3: (a,b,D/2) in {(0,0,0),(0,1,2),(1,0,3),(1,1,3)}
```

Consequences:
- the regeneration/eligibility recursion is not a branching tree but an EXACT
  BIJECTION chain: REGEN(v,L) <-> REGEN(v-1,L-1) <-> ... <-> unit base class;
- all nonunit death combinatorics at every stratum is the iterated strip-pullback
  of ONE fixed finite unit class — the recursion bottoming out in the PROVED
  unit stratum;
- counting death-positive states reduces to counting lifts within strip fibers
  of this base class per precision, which is digit combinatorics;
- the earlier assumption of x8 count growth per precision needs revision:
  with REGEN bijective-constant along the diagonal, death-positive counts at
  fixed stratum may SATURATE rather than grow — the 8->64 growth L3->L4 is a
  small-precision boundary effect. Direct count validation at L5 required
  (flagged as the decisive next measurement).

## Counting skeleton resolved: unit base class is a graph of size 2^(3L-3)

Decisive census at v1/L4: 64 REGEN parents (not 8 — the v2 bijection was a
boundary artifact), predicting 512 death-positive states at v1/L5 (growth x8
continues: 8 -> 64 -> 512). Structure:

```text
REGEN(v,L) strips bijectively onto the UNIT base class at precision L-v
unit base class = graph of a function D = f_H(a,b) over all width-(L-1)
  digit pairs (a,b), for every odd H:
  size = 2^(L-1) odd H values  x  4^(L-1) pairs (a,b)  =  2^(3L-3)
  L2: 2^3 = 8    L3: 2^6 = 64   — growth exactly x8 per precision
```

Verified: strip images of the 64 v1/L4 REGEN states are exactly the 64 unit
states at L3 with H in {1,3,5,7}, all 16 (a,b) combos per unit, exactly one D
each. The entire nonunit counting recursion is therefore the pullback of a
graph-shaped class in the PROVED unit stratum:

```textndeath-positive count(v,L) = 8 x 2^(3(L-1-v)-3)-ish scaling — exact indexing
  to be fixed in the counting theorem writeup
```

The x8-per-precision growth, the strip bijections, and the birth propagation are
now ONE phenomenon: graph-lift combinatorics of the unit base class. Remaining
for T1: identify f_H (norm-like function of the unit stratum), prove the graph
shape, then count mass-weighted lifts for T2.

## Unit base class = norm graph with explicit low-bit corrections

All 64 unit-class states at L3 satisfy D = N(a,b) ^ corr_H(a,b) with zero
exceptions, where corr depends only on the bottom bits of (a,b) and the unit:

```text
unit 1: corr = 0 everywhere — exact norm graph (16/16)
unit 3: corr = 0 (a0=0,b0=0), 4 (a0=0,b0=1), 6 (a0=1)
units 5,7: similar low-bit structure (8/16 and 4/16 exact-norm respectively)
```

The death combinatorics of the entire nonunit ladder is therefore the iterated
strip-pullback of an essentially explicit object — the norm graph with low-bit
corrections — inside the PROVED unit stratum. Identifying corr_H in closed form
(is it a norm of unit-times-witness or completion correction?) is the next
concrete algebraic question.

## Count recursion forward-validated to L5; canonical witness of norm-graph states

Forward regeneration from the 64 REGEN parents at v1/L4 produces EXACTLY 512
death-positive states at v1/L5 (8 lifts each), all with death probability 1/2.
Growth chain 8 -> 64 -> 512 confirmed; probability 1/4 appears exclusive to
birth states, interior chain states always 1/2.

Mechanistic insight into the norm-graph shape: for unit-1 states (1,A,B,N(A,B)),
the point z=(A,B) is ALWAYS a witness, because the cross term vanishes
identically:

```text
F(A,B) = D ^ H.N(A,B) ^ 2(A.B ^ B.A) = N(A,B) ^ N(A,B) ^ 0 = 0
```

The norm-graph class is therefore the class of states admitting this canonical
diagonal witness. The low-bit corrections corr_H for units 3,5,7 presumably encode
the analogous canonical-witness condition for nonunit-part H — partially matches
(H-1)N(a,b) but not exactly; exact algebraic identification open.

## Negative knowledge: direction law does not generalize across width

The regeneration direction law w=(A[v],1^B[v],A[v],1) is exact at v1/L3 and
v2/L4 but FAILS at v1/L4 (64/64 parents); the top-position hypothesis also fails
there (48/64). The direction dependence on parent digits at larger width is
UNCLASSIFIED — the constraint exists (coset structure validates universally)
but its coefficients are not a simple function of single digit positions.
Everything else in the regeneration law validates exactly and is now artifacted
in results/regeneration_law.json: no vertical inheritance (R1), exactly 8 lifts
(R2), affine cosets (R3), count recursion 64/512/64 (R5), probability 1/2 (R6).

## Direction structure refined: (A,B)-only and linear in low digits

Extraction over all 64 regenerating parents at v1/L4:

```text
direction w unique for every parent; stable across ALL (H,D) within each
(A,B) group (16/16 groups); depends only on (A,B):
  w = (wh,wa,wb,wd) = (A[1], B[1], A[1], 1)   exact at v1/L4
compare v1/L3:                        (A[1], 1^B[1], A[1], 1)
```

The wd=1 coefficient is exact (H[1]=1 constant at v1 acts as the affine constant
in the linear fit). The ONLY discrepancy across precisions is the wa complement
at L3 vs L4 — open bookkeeping item, presumably a width-parity effect. Core
structure: direction is a linear function of the LOW digit pair (A[1],B[1])
with no dependence on higher digits, H, or D. Since stripping shifts positions,
this is consistent with the constraint being a finite-width shadow of the
unit-scale obstruction equation.

## Base class closed form nearly complete: canonical-witness graph

All 64 unit base states at L3 satisfy:

```text
D = H . N(A,B)                 exactly, for units H = 1 mod 4 (1,5): 32/32 exact
D = H . N(A,B) ^ q^2 . A[0]    for units H = 3 mod 4 (3,7): correction is
                               exactly q^2 times the bottom bit of A
```

The base class is therefore the graph of the canonical-witness condition
F(A,B) = 0 up to a unit-parity correction concentrated in the bottom witness
digit. The correction term q^2.A[0] for units with the q-bit set is the precise
remaining bookkeeping for Lemma L1; its origin is presumably the cross-term
interaction 2(A z1 ^ B z0) at z=(A,B) no longer vanishing against the unit's
q-part. Evidence exact at precision 3; width-generalization open.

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
