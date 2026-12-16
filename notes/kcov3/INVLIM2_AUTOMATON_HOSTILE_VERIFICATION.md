# Hostile verification: nonunit refinement automaton chain

Scope: the chain of claims leading from the six-bit refinement law to the
chain-mass reproduction of ladder coefficients. Each claim attacked line by line
with computational falsification attempts. Status of each is recorded honestly.

## Claim inventory and attack results

### C1. Six-bit affine refinement law
Claim: refinement adds exactly six bits (e0,e1,h,a,b,d), lower output digits are
inherited, top bit is the affine law of INVLIM2_SIXBIT_REFINEMENT.md.
Attack: exhaustive comparison at precision 3->4 over 534 states x 16 digit
patterns (8544 comparisons), all 2048 coefficient rows, zero mismatches.
Negative control (swapped formula) failed on exactly the 512 genuinely different
rows. VERDICT: machine-validated exact finite law at tested precision; general-L
proof written but not yet independently hostile-reviewed line by line — flagged.

### C2. Death-rank classification
Claim: death probability = 2^(dim-4) when obstruction system consistent else 0.
Attack: zero mismatches across all mortal states at precisions 3 and 4 (479 at L4).
Negative control with dropped constant term fails on 19 states as required.
VERDICT: machine-validated. Note: validated only for H even nonzero (H=0 deep
boundary excluded) — flagged as boundary gap.

### C3. Chain birth/propagation structure
Claim: death-positive states born only at boundary v=L-1 (exactly 2 states,
H=q^(L-1), A=B=0, D in {0,q^(L-1)}), propagate x8 count at prob 1/2.
Attack: exact enumeration at L2,L3,L4 consistent; all 74 death-positive states
at L4 strip to death-positive states at same probability, zero exceptions.
VERDICT: exact small-precision evidence (3 precisions); NOT yet validated at L5 —
flagged as the weakest evidence link. L5 audit requires compiled enumerator.

### C4. Chain-mass cancellation
Claim: complete-chain total masses are exact dyadics despite individual states
deviating from uniform; chain mass x death prob reproduces ladder main terms.
Attack: exact integer distributions at L3 and L4, two independent transitions,
zero discrepancy in main term at both. VERDICT: strong exact evidence at two
precisions; mechanism (why correlations cancel in chain sums) UNPROVED — this is
the core remaining theorem, not a validated fact.

### C5. Correction atom
Claim: exact ladder loss = chain-mass main term minus 2^-(5L+v+1) conditional.
Attack: consistent with ladder artifact through precision 7 and with the signed
2^33 alternating-d correction measured at transition 3->4. VERDICT: evidence,
not theorem. The atom's independence of chain internal structure is unexplained.

## Rejected alternatives (negative knowledge)
- naive stripping self-similarity of input measure: refuted exactly (966/1024 keys);
- stateless-criticality-as-certain-death: refuted (death prob exactly 1/2);
- cross-precision marginal inconsistency: refuted (896/896 cylinders consistent);
- enhancement factor mystery: dissolved as stratum conditioning.

## Integrity boundary
Nothing in this chain is yet an inverse-limit theorem. The unit stratum 16/31
stands proved independently. Total invlim(2) remains open; candidate 9088/19685
is sharp finite evidence only.
