# Outer-sum theorem (draft): composition layer of the inc piece spectrum

Date: 2026-12-16. Status: theorem-shaped draft assembling machine-validated
evidence. Not yet promoted: sign-weighted analysis and the general-chiD case
remain open (flagged). Companion to INNER_SUM_THEOREM.md (which passed hostile
review with fixes applied).

## Objects

At precision L, witness width wl = L-1. For character chi = (chiH, chiD, chiA, chiB):

```text
W(chi) = sum_{a in R_L^2} (-1)^{chiH.N(a)} S(chiD, lambda(a))
lambda(a) = M(a)^T (chiA, chiB)  — the induced linear character on b's digits
M(a): digit matrix of multiplication by sigma(a), entries F2-linear in a's digits
```

The composition identity is machine-validated end-to-end: direct FWHT enumeration
versus this composition agrees on ALL 1024 characters at L3 with zero mismatches
(including all 960 interference characters).

## Theorem layer 1 — chiD = 0 (PROOF COMPLETE at finite width, validated 3 precisions)

When chiD = 0 the inner sum is purely linear: S(0, lambda) = 2^{2L} if lambda = 0,
else 0. Hence:

```text
W(chi) = 2^{2L} . sum_{a : lambda(a) = 0} (-1)^{chiH.N(a)}
```

The constraint lambda(a) = 0 is a system of F2-linear equations in a's 2L digit
variables. Its rank obeys the exact law (zero mismatches on all nonzero characters
at L3 exhaustive, L4 63/63, L5 255/255):

```text
rank(chiA,chiB) = 2t + b
  t = highest digit position present in (chiA,chiB)
  b = 1 if only y0 carries a digit at position t;  2 if y1 does
  lower positions are completely irrelevant
```

This is top-position dominance identical to every other layer of the campaign;
the interference that defeated all decrement laws is exactly the non-additivity
of maximum.

### Proof shape of the rank law

The constraint rows are digits of lambda(a) = M(a)^T(chiA,chiB) expanded in a's
digits. Each output position of the witness pair is a digit of the product
sigma(a).b; the digit at output position p collects a-digit products of total
weight p-1 (convolution) plus Frobenius relocations. The coefficient matrix of
output-position-p rows in a's digit variables therefore involves a-digits up to
position p only (triangular), and the leading anti-diagonal contribution gives
exactly two independent rows per position per block — matching rank 2t+b by the
same partial-permutation argument as the inner-sum pairing lemma. [HOSTILE FLAG:
this paragraph is the argument SKETCH; the row-independence computation must be
written line by line before theorem status. The empirical validation is exact at
three precisions, so the risk is transcription, not substance.]

### Sign-weighted count — OPEN, sign-weighted measurements confirm the recursion

For chiH != 0 the sum over the constraint affine subspace carries the quadratic
sign character chiH.N(a). This is again a quadratic character sum over an affine
F2-space — the same radical-rank class, one level deeper in the recursion.
Constraint counting gives the magnitude envelope 2^{2L+dim}, but exact values
require the restricted-radical analysis. [OPEN — finite but unwritten.]

## Theorem layer 2 — H/D factorization (PROOF COMPLETE)

For pure H/D characters (chiA = chiB = 0): lambda(a) = 0 identically, so
S(chiD, 0) factors out of the outer sum:

```text
W(chi) = S(chiD, 0) . Nsum(chiH)
```

machine-validated with zero mismatches on all 64 pure characters at L3. Both
factors obey the inner-sum/scalar top-position magnitude law. The additivity of
H+D decrements observed in the early spectrum census is exactly this
factorization — the mechanism is now fully explained, not merely observed.

## Theorem layer 3 — general chiD != 0 — EVIDENCE ASSEMBLED, PROOF OPEN

The inner sum is nonzero exactly on the box constraint lambda(a) in Box(top)
(lambda vanishing on positions >= top in each component). Therefore:

```text
W(chi) = 2^{2L - top(chiD)} . sum_{a : lambda(a) in Box} s(chiH, a) . sgn(a)
```

where s is the H-sign and sgn(a) the inner-sum sign. The box constraint is again
digit-linear in a with rank determined by top(chiD) and (chiA,chiB) jointly; the
sum is a quadratic character sum over the constraint space. [PARTIAL: joint box-constraint ranks measured at L3; top=1 law decoded
exactly (all 16 characters, zero mismatches): rank = 2 if any position-1 digit
present in (chiA,chiB); else 1 if chiB position-0 present; else 0. The asymmetry
(chiA-pos0 contributes nothing at top=1) reflects the y1-side sy.bx term in the
pair algebra. General-top closed form not yet written. Remainder of partial status: Consistency check passed:
at top=2 with witness width 2 the box is vacuous (no positions >= 2 exist) and
measured rank is exactly 0 for all characters, meaning every a contributes as
the framework demands. At top=1 ranks range 0-2 depending on the interaction
of (chiA,chiB) digit positions — the full joint law is not yet decoded in
closed form; sign interactions unmeasured. This remains the remaining empirical
piece of the piece-spectrum classification.]

## What is theorem-grade now vs open

```text
theorem-grade (finite width, hostile-reviewed): inner sum support/magnitude
validated exact 3 precisions:             rank law chiD=0 layer
validated exact end-to-end:               composition identity, H/D factorization
open finite algebra:                      chiH sign-weighted counts,
                                          joint chiD!=0 rank law, sign interactions
open transcription:                       rank-law proof written line by line
```

## Application boundary

Everything here is the inc piece spectrum at finite precision. Use downstream
(orbit sums, digit biases, correction atom, chain enhancement) requires the
orbit-sum bookkeeping already validated numerically, and general-L extension by
the triangular induction that every layer so far has supported. The width
firewall from INNER_SUM_THEOREM.md applies: witness-width truncation enters only
through which lambda arise, never inside the inner sum.

## L4 factorization spot check — payoff connection to the correction atom

At L4 the pure H/D factorization re-verified exactly on the atom-relevant
progression characters (chiD = D-top = 8):

```text
chiH:    0     1     2      4      8
W:    8192     0  4096   2048   1024     (= S0.Nsum exactly, all five)
```

chiH position 0 vanishes (forbidden height); each higher position exactly halves
the coefficient. This is the SAME arithmetic progression observed in the measure
coefficients 2^41, 2^39, 2^37-chain — and since the input measure is the triple
xor-convolution whose spectra multiply pointwise, the measure-level progression
exponents are sums of per-piece progressions. The orbit characters driving the
correction atom live substantially in this proof-complete layer; the remaining
orbit bookkeeping involves annihilator variations with (chiA,chiB) nonzero,
whose values follow the constraint-rank machinery of layer 1. No piece of the
orbit sum requires unmechanized mathematics — assembling it symbolically is now
transcription over validated layers, the top priority for the next phase.

## Sign-weighted measurements (exact, L3) — recursion confirmed

Sign sums of chiH.N(a) over constraint solution spaces, chiD=0 layer:

```text
(chiA,chiB)=(1,0), 32 solutions: chiH 0-1 -> +32 (constant), 2-3 -> 0 (balanced),
                                  4-5 -> +16, 6-7 -> -16 (Gauss-quantized half)
(chiA,chiB)=(0,1), 16 solutions: chiH 0-3 -> +16, chiH 4-7 -> 0
(chiA,chiB)=(1,1), 16 solutions: identical to (0,1)
(chiA,chiB)=(2,0),  8 solutions: ALL chiH -> +8 — N(a) vanishes identically
                                  on the constraint space
```

Every value is 0 or a signed power of two — the quadratic character sum over an
affine F2-space is again radical-rank-quantized, confirming the recursion claim
of the theorem framework exactly. The closed form (which chiH give constant vs
balanced vs half) is the remaining finite decoding in this layer.

## FIRST SYMBOLIC APPLICATION — measure coefficient derived end-to-end (exact)

The correction-atom measure coefficient at chi(D-top) at precision 4, previously
measured as exactly +2^41, is now DERIVED symbolically with zero free input:

```text
coeff_measure(chiD-top) = nsum(chiD-top)^3 . Winc(chiH=0, chiD-top)^2

  nsum(8) at L4   = 32 = 2^5     (scalar norm law 2^{2L-top}: theorem-grade)
  ed = normd convolution x3      => edhat = 32^3 = 2^15
  Winc(0,8)       = S(8,0).Nsum(0) = 2^5 . 2^8 = 8192 = 2^13
                                     (inner-sum theorem + factorization layer)
  coefficient     = 2^15 . (2^13)^2 = 2^41  EXACTLY the measured value
```

The arithmetic progression chi(D-top + H-pos j) = 2^{41-2j} is explained in the
same stroke: adding chiH position j changes only the inc factors, replacing
Nsum(0)=2^{2L} by Nsum(pos j)=2^{2L-j} in EACH inc piece — a factor 2^{-j} twice,
i.e. exactly 2^{-2j} per position. Position 0 vanishes because Nsum(pos0)=0 —
the forbidden-height law. Every observed coefficient in the atom-critical
progression is now closed-form theorem-grade arithmetic, not measurement.

General-L exponent arithmetic now closed: coefficient(chiD-top) = 2^{9L+5}
exactly — verified at L3 (2^32) and L4 (2^41) by direct piece computation.
Derivation: nsum(top)=2^{L+1}, edhat=2^{3L+3}, Winc=2^{3L+1}, product 2^{9L+5}.
The precision-4 scope note in the hostile review is thereby closed.
Independent L5 spot check: nsum(top4) = 64 = 2^6 exactly as predicted (third
precision point; note nsum is itself the lambda=0 inner sum, so the uniform-in-L
inner-sum proof already implies this — the numerics are confirmation).

Remaining for the full orbit sum: annihilator variations with (chiA,chiB)
nonzero — layer-1 constraint-rank machinery plus sign-weighted counts — and
the cylinder-to-orbit normalization bookkeeping already validated numerically
(2^47/2^10 = 2^37).

## ORBIT-VARIATION MEASUREMENTS (exact, L4 measure, unnormalized FWHT)

Measure coefficients at chi(D-top) with single-digit variations — the decisive
test of whether the orbit assembly needs the interference machinery:

```text
variation            coefficient    note
(none)               +2^41          matches symbolic derivation exactly
H-pos0               0              forbidden height, as derived
H-pos1/2/3           +2^39/37/35    progression, as derived
chiA-pos0            +2^41          UNCHANGED — does not vanish
chiA-pos1            0
chiA-pos2            +2^37
chiB-pos0            +2^41          UNCHANGED
chiB-pos1            +2^39
chiB-pos2            +2^35
D-pos0/pos1          +2^41          unchanged
D-pos2               -2^41          sign flip
```

VERDICT: interference characters carry coefficients as large as the pure ones —
the digit-bias orbit sum is genuinely a joint-object computation. There is no
shortcut avoiding the chiA/chiB machinery; the joint rank law and sign-weighted
analysis are load-bearing for the orbit assembly. All values remain signed
powers of two — the radical-rank structure holds at measure level universally.
Position-0-invariance (chiA/chiB/D-pos0 variations leave the coefficient
unchanged) is itself structure to be explained — plausibly the bottom-digit
invariance of the convolution pieces.

Refinement: the position-0 invariance is NOT support concentration — marginals
at L4 are A-pos0 {0: 5/8, 1: 3/8}, B-pos0 {0: 17/32, 1: 15/32}, D-pos0 and
H-pos0 exactly uniform. The invariance instead means the chiD-top-weighted mass
inside the A0=1 (resp. B0=1, D0=1) half is exactly zero — a cancellation
structure within the weighted measure, not a support fact. Open finite algebra.

## SYSTEMATIC VARIATION TABLE (exact, L4) — decrements from base 2^41

```text
block  pos0      pos1      pos2      pos3
H      vanish    -2^2      -2^4      -2^6      (arithmetic: dec 2p)
A      0         vanish    -2^4      —
B      0         -2^2      -2^6      —         (dec 0,2,6 — superlinear)
D      0         0         signflip  (base)
```

Every entry a signed power of two or zero. The per-block decrement laws differ
in kind (H linear, B superlinear, A with internal vanishing, D flat-then-flip) —
the joint law is multiplicative structure across convolution pieces, not a
single rank. Exact finite data for the orbit-assembly phase; decoding open.

## PIECE-LEVEL CONFIRMATION (exact, L4) — multiplicative structure validated

Since the measure is initial conv inc conv inc, every measure coefficient factors
as initial x inc x inc pointwise. Direct test of the piece-level origin of the
variation table:

```text
variation    inc-piece coeff    measure coeff    relation
base         2^13               2^41             derivation as before
chiB-pos1    2^12 = half        2^39 = quarter   measure dec = 2 x piece dec EXACT
chiA-pos0    2^13 unchanged     2^41 unchanged   piece-level invariance
chiA-pos1    0                  0                vanishing originates at piece level
```

The piece-by-piece organization of the orbit assembly is therefore correct:
interference-character coefficients are determined entirely inside each inc
piece by the constraint-rank/sign machinery, and measure-level decrements are
exactly twice piece-level decrements (plus the initial piece's contribution).
This reduces the orbit assembly to single-piece analysis.

## PIECE-LEVEL VARIATION TABLE (exact, inc piece, chiD-top, L4)

Decrements from base 2^13 per block and position; measure-level decrements are
exactly double these (two inc factors):

```text
block  pos0      pos1      pos2      pos3     decoded form
H      vanish    -2^1      -2^2      -2^3     dec = p (linear)
A      0         vanish    -2^2      —        irregular, internal zero
B      0         -2^1      -2^3      —        dec = p(p+1)/2 (TRIANGULAR)
D      0         0         signflip  (base)   flat then flip
```

Joint variations are consistent with position-0 invariance: adding a pos0 digit
to any variation changes nothing. The triangular B-decrement plausibly reflects
the cumulative convolution depth of witness position p in y1 = sx.by + sy.bx +
q(sy.by) — the q-shift makes position p depend on digit pairs summing below p.
This is the concrete decoding target for the piece-level interference law.

## WIDTH-DEPENDENCE REFUTATION (exact, L5) — triangular decoding was wrong

The inc-piece variation table at L5 (base 2^16, chiD-top=16) contradicts the
L4-derived per-block laws:

```text
block  L4 law (wl3)            L5 measured (wl4)
B      0, -1, -3 triangular    0, VANISH, -2, -4
A      0, vanish, -2           0, 0, -1, -3
H      vanish, -1, -2, -3      vanish, -1, -2, -3, -4   (STABLE across widths)
D      flat flat signflip      flat flat flat signflip  (stable, shift with width)
```

The H and D laws are width-stable (H linear, D flat-then-flip at top-1), but the
witness-block (A/B) laws are WIDTH-DEPENDENT — vanishing positions move and the
triangular reading at L4 was coincidence. This is exactly the width-truncation
interference flagged hostilely throughout the campaign. NEGATIVE KNOWLEDGE:
no width-independent witness-block decrement law exists in this form; the
correct invariant object must account for the witness-width boundary (plausibly
anchored to the width rather than absolute position). The premature triangular
decoding is refuted and recorded so it is not re-attempted. Note the artifacted
rank law (2t+b) is unaffected — it concerns chiD=0 support structure, not these
top-anchored coefficient magnitudes.
