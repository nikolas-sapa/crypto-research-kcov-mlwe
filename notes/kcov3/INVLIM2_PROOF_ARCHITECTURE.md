# invlim(2): consolidated proof architecture

Status: architecture document assembling all machine-validated finite components
into the proof plan for the nonunit ladder and total invlim(2). This is a plan
with exact finite evidence per component, NOT a completed proof.

## Proved components (theorem-grade)

1. **Unit stratum**: unitlim(2) = 16/31. Full proof chain in
   INVLIM2_UNIT_STRATUM_THEOREM.md, hostile-verified.
2. **Nonunit scaled magnitude spectrum** (2ec839f) and **signed spectrum** (e5901eb).
3. **Lemmas S/E**: stripping exactness for all even states; evenness of nonunit
   critical states. Machine-validated through precision 5; proof-grade text in
   INVLIM2_CRITICAL_STRIPPING.md. Needs independent line review.
4. **Six-bit affine refinement law**: refinement digits (e0,e1,h,a,b,d), top-bit
   affine obstruction equation, lower digits inherited. Artifact sixbit_refinement.json.
5. **Death-rank classification**: death probability = 2^(dim-4) when obstruction
   system consistent else 0. Artifact death_rank.json, zero mismatches, effective
   negative control.

## Machine-validated finite mechanism (evidence, not yet theorem)

6. **Birth class**: death-positive states at boundary v=L-1 are exactly
   H=q^(L-1), A=B=0, D in {0,q^(L-1)}, death probability 1/4. Exact at L2..L5.
7. **Chain masses**: death-positive chain total masses are exact dyadics carrying
   c_v=(8^v-1)/7 coefficients; chain mass x death prob reproduces ladder main
   terms exactly at transitions 3->4 and 4->5. Cancellation mechanism unproved.
8. **Regeneration law**: death-positivity regenerates on ONE affine linear
   constraint in lift digits (h,a,b,d); direction w=(A[v],1^B[v],A[v],1) exact
   at v1/L3 and v2/L4. Regenerating states are strip-preimages: exactly one REGEN
   D-value in eligible strip fibers; at v2 only 8/32 fibers eligible — eligibility
   itself recursively striped (negative knowledge: naive one-per-fiber law fails).
9. **Input-measure Walsh spectrum**: all coefficients signed exact powers of two;
   single-block laws validated; digit marginals 1/2 minus geometric deficits.
10. **Correction atom**: exact ladder loss = main term - 2^-(5L+v+1) conditional.
    Evidence through precision 7; mechanism unproved.

## Proof assembly plan

### Theorem T1 (strip-tree counting).
Define classes of states by iterated strip images in the unit stratum. Prove:
(a) death-positive states at (v,L) are exactly the v-fold strip preimages of the
    unit birth-critical class, with explicit digit constraints at each level;
(b) the count recursion N(v,L) = 8 N(v-1,L-1) + birth(v,L) matching c_v growth;
(c) regeneration direction law from the six-bit affine algebra (not just observation).
Evidence base: items 4-8. Gap: the eligibility recursion at depth >=2 observed
but not yet classified; the affine constant bookkeeping open.

### Theorem T2 (chain-mass cancellation).
Sum of input-measure masses over complete death-positive chains is exactly dyadic:
low-height Walsh contributions cancel in chain sums. Proof route: the chain digit
constraints form cosets whose character sums kill all nonuniform quantized Walsh
coefficients (input_spectrum.json laws). This is the weighting core.

### Theorem T3 (correction atom).
The conditional within-stratum correction is exactly 2^-(5L+v+1): single surviving
low-height character contribution per stratum-transition. Depends on T2 machinery.

### Theorem T4 (summation).
T1+T2+T3 give d(v,L) exactly; geometric summation over L reproduces the ladder
law; collapsed births plus the unit base give total invlim(2) = 9088/19685.
Mechanical once T1-T3 stand.


## Refinement: exact localization of the correction atom

Measured exactly:
- stratum masses are exactly 2^-(v+1) even at finite precision (L3, zero deviation);
- CORRECTED: chain masses are uniform-count ONLY at v1. Deeper strata are enhanced:
  at L4 the exact ratios chain-mass/uniform-count are
    v1: 1 = c1/1    v2: 9/8 = c2/8    v3: 73/64 = c3/64    ratio(v) = c_v/8^(v-1)
  The ladder coefficients c_v therefore live in the MASS ENHANCEMENT of deep-chain
  digit cylinders — the input measure is genuinely nonuniform on deep-chain
  cylinders, and the enhancement factor carries exactly the (8^v-1)/7 structure.
  T2 must therefore compute these enhancements via the quantized Walsh spectrum,
  not prove total cancellation. The cancellation is total only at v1.
- the correction atom -2^-(5L+v+1) is the residual after enhancement: per-state
  death-probability deviations summing to one atom per stratum-transition.

T2 (chain mass cancellation) is therefore simpler than expected — total cancellation,
exact uniformity — while T3 is precisely: sum of per-state death deviations equals
-2^-(5L+v+1) conditional. Both are statements about the quantized Walsh coefficients
restricted to explicit digit cylinders, now with exact target values.


## T2 proof route: convolution factorization of the input-measure spectrum

Key algebraic fact: the input measure is a xor-convolution of structured pieces,
mu = nu_E (x) inc (x) inc, so its Walsh spectrum factors POINTWISE as products of
the piece spectra. The exact quantization of all coefficients (signed powers of
two) is therefore inherited from the pieces, and multi-block coefficients are
products of per-piece coefficients. The piece `inc` is the joint distribution of
(N(a), y0, y1, N(b)) over uniform independent (a,b) — a joint Fourier transform
of norm-type, the same family whose height-only quantization is already proved
for the completed scalar. T2 therefore reduces to: (1) classify the piece spectra
(extension of the proved scalar spectrum to the joint witness blocks), (2) track
which products survive on chain digit-cylinder cosets, (3) sum the surviving
contributions into the enhancement c_v/8^(v-1) and the correction atom.


## Piece-spectrum quantization confirmed exactly

Exact Walsh spectrum of the `inc` piece (joint distribution of N(a),y0,y1,N(b))
at precision 3, dimension 10:

```text
nonzero coefficients: 913 of 1024; non-power-of-two coefficients: 0
magnitude histogram: 2^8 x512, 2^9 x256, 2^10 x128, 2^11 x16, 2^12 x1 (zero char)
total mass 2^12; consistency: input total 2^42 = 2^12 x 2^12 x 2^18 (norm-triple)
```

The piece spectrum inherits the exact quantization, with even the multiplicity
histogram rigidly dyadic. The remaining classification: magnitude as a function
of character block/height structure within pieces — same program as the proved
scalar spectrum, now in the joint witness variables.


## inc piece spectrum: partial classification with exact positive and negative knowledge

Exact at precision 3 (913 nonzero coefficients, all signed powers of two):

POSITIVE:
- single-block magnitude laws exact, arithmetic progressions in top height:
  H: dec=h (h>=1, h0 forbidden)   A: dec=2h+1   B: dec=2h+2   D: dec=h (h0 forbidden)
- magnitude depends only on block top heights, not lower digits (126/129 signatures
  consistent; 3 inconsistencies unclassified);
- H+D joint characters: decrements ADD exactly (samples: H1+D1 -> 2, H1+D2 -> 3,
  H2+D2 -> 4);
- 111 vanishing characters in 24 signature classes, including pos0-of-H/D rules.

NEGATIVE:
- naive max-of-decrements law fails for 332/912 nonzero characters;
- A/B-involving multi-block characters show interference (decrement smaller than
  any single-block prediction) — unclassified;
- full multi-block classification remains open. This is the precise obstruction
  to computing chain-mass enhancements by Fourier inversion.


## Algebraic reading of the interference structure

The inc Walsh coefficient is the exponential sum over uniform independent (a,b):

```text
W(chi) = sum_{a,b} (-1)^{ chiH.N(a) + chiD.N(b) + chiA.y0(a,b) + chiB.y1(a,b) }
```

H=N(a) and D=N(b) depend on single inputs — their joint characters factor, which
is exactly why H+D decrements add. The A,B blocks y0,y1 are bilinear in (a,b)
through the scrambling multiplication — hence interference exactly there. The
classification problem is therefore a QUADRATIC/BILINEAR exponential sum in the
xor-digit algebra, the same family as the proved norm spectrum but in coupled
variables. This is the correct algebraic framing for the T2 piece classification;
enumeration alone will not close it.

## Boundary bookkeeping still open
- H=0 deep boundary excluded throughout; must be bounded separately (measure zero
  or absorbed into v>=L strata).
- Width-1 degenerate strip base case.
- Independent line review of Lemmas S/E and the six-bit law general-L proofs.

## Integrity statement
No component of the nonunit ladder is yet a theorem. Total invlim(2) is open.
Candidate 9088/19685 is sharp finite evidence only. Unit stratum 16/31 proved.
No deployed-scheme implications in any case: the model is rank-one uniform-bit
consistency in a research cryptanalysis framework.

## Lemma L3 mechanism measured exactly (2026-12-16, transition 3->4, v1)

Exact input measure at precision 4 constructed in pure Python as the xor-convolution
initial ⊛ inc ⊛ inc (total mass exactly 2^56, matching the compiled enumerator).
Exact per-state death probabilities of the eight death-positive v1/L3 states:

```text
six states:  death probability EXACTLY 1/2 — zero deviation
two states:  (2,0,2,0) and (6,0,2,0) — exact death probability 439/880 = 1/2 - 1/880
```

Chain-level accounting:

```text
chain cylinder mass fraction of total measure: exactly 1/128 (uniform, as expected at v1)
exact absolute dead mass: 2047/524288
uniform-predicted dead mass: 1/256 = 2048/524288
absolute deviation: -2^-19
converted to conditional within-stratum loss (x2^(v+1)=x4): EXACTLY -2^-17 = -2^-(5L+v+1)
```

The correction atom is therefore exactly accounted for: death-probability deviations
are concentrated in the two chain states with (A,B)=(0,2), each deviating by -1/880,
and the chain-aggregate deviation converted to conditional loss is precisely the atom.
Remaining proof content of L3: explain the concentration on (A,B)=(0,2) and the
deviation magnitude 1/880 = 1/(16.55) in terms of the quantized Walsh coefficients
of the digit marginal, then generalize to all (v,L).

## Correction atom is a digit-bias alignment effect (measured exactly, v1/L3->L4)

Digit marginals of death-positive states conditional on their cylinders:

```text
deviating states (A,B)=(0,2): dead iff digit d=1 (single-digit death boundary);
  ALL 8 alive patterns mass exactly 441/7040, ALL 8 dead patterns exactly 439/7040
  — the digit marginal is exactly two-valued, biased only in digit d.
clean states: digit marginal EXACTLY uniform (1/16 each); death boundary
  d^a=1 (independent of b,h) — even if digits were biased, non-aligned
  boundaries average the bias out.
```

Mechanism: the correction atom arises exactly when the death boundary in digit
space aligns with a biased digit character of the conditional input measure.
The digit bias P(d=0)-P(d=1) = 1/440 within the deviating cylinders is a single
Walsh coefficient of the input measure at the new-digit character — and since the
input measure is the xor-convolution initial ⊛ inc ⊛ inc, that coefficient factors
as a pointwise product of piece coefficients, each exactly quantized (proved piece
laws). Lemma L3 therefore reduces to: (1) digit-marginal Walsh coefficients of the
conditional measure in closed form; (2) death-boundary alignment classification
per state class. Both are finite algebraic targets.

## Exact measure cross-validation and the evenness-of-mortality law (2026-12-16)

Independent pure-Python construction of the input measure at precision 4
(xor-convolution initial ⊛ inc ⊛ inc, total mass exactly 2^56) reproduces the
compiled compressed enumerator EXACTLY:

```text
v1 absolute dead mass: 2047/524288 — exact match
v2 absolute dead mass: 1151/2097152 — exact match
```

New exact structural law, machine-measured with zero exceptions at transition 3->4:

**EVENNESS OF MORTALITY.** Death is confined to all-even states: all 48 accepted
odd-parity states at v2/L3 have exactly zero death mass. Odd states always rescue
through witness-extension digits.

Scope clarification (recorded as methodological correction): the fiber death test
(death-rank law brute force) is valid only on all-even states — exactly the
population of the death_rank.json audit (H,A,B even). On odd states it overestimates
death: witness extensions rescue 4 of 8 test-dead patterns in the worst case.
The original chain census (2 states at v2/L3 etc.) is correct as stated; an
out-of-scope enumeration appearing to show 26 death-positive states at v2/L3 was
a fiber-test artifact and is recorded here as negative knowledge.

## Exact v2 accounting detail (artifacted in death_measure_exact.json)

```text
(4,0,0,0): cyl 73/65536  death prob 583/2336 (=1/4-1/2336)   dead 583/2097152
(4,0,0,4): cyl 71/65536  death prob exactly 1/4              dead 568/2097152
other 5 even states: zero death; all 48 odd states: zero death exactly
total dead 1151/2097152 = compressed enumerator exact — independent Python match
uniform prediction: chain mass (73+71)/65536 x 1/4 = 1152/2097152
deviation -1/2097152 absolute, x2^(v+1)=x8 conditional = -2^-18 = atom EXACT
chain mass enhancement at birth: 144/65536 vs uniform-count 128/65536 = 9/8 = c2/8
mass asymmetry 73 vs 71 within the birth pair — the enhancement carrier
```

L2/L3 are therefore both reduced to the same finite algebraic target: the
digit-marginal Walsh coefficients of the conditional input measure in closed
form, which factor through the quantized piece spectra.

## Single-character support law (artifacted, M5 in death_measure_exact.json)

Every even-state conditional digit marginal at transition 3->4 has Walsh support
EXACTLY on the trivial character plus at most the d-digit character:

```text
nonzero coefficients: chi_0 always, chi_d in {0, +2^37, -2^37} — nothing else
clean chain states: chi_d = 0 (uniform marginal, exact death prob = uniform)
deviating states: chi_d = +2^37 aligned with a digit-d death boundary
(4,0,2,0) example: chi_d = -2^37 yet zero death — bias without boundary alignment
```

Lemma L3 sharpened to its final finite form: prove (a) the digit marginal of any
even-state cylinder is supported on {0, chi_d}; (b) the coefficient is the
quantized value determined by the piece spectra; (c) the zero/sign pattern per
state class. Item (a) is a statement about the input measure restricted to
cyinders — equivalently about the vanishing of all mixed digit characters,
which should factor through the xor-convolution piece structure.

## Digit-bias zero/sign pattern — partial classification (exact observations, v1/v2 at L3)

Nonzero chi_d coefficients occur only at specific states:

```text
v1: nonzero only when A=0 AND D=0; sign independent of H:
    B=0 -> -2^37, B=2 -> +2^37    (sign = -(-1)^(B[1]) with B/2 the digit)
v2: nonzero positions correlated with D=2A (width-2 digits):
    (A=0,D=0): B=0 -> +, B=2 -> -;  (A=2,D=4): + for both B
    zeros elsewhere
```

The v2 pattern is plausibly the strip-pullback of a unit-scale bias rule through
the canonical-witness constraint D=H.N(A,B) modulo low-bit corrections — consistent
with the v2 nonzero positions sitting exactly on the corrected-norm-graph base
class. Decoding the unit-scale rule is the remaining finite classification for L3.

## Measure-level Walsh coefficients at the digit characters (exact, precision 4)

Full-measure FWHT coefficients at characters involving the D top digit (bit 3 of D):

```text
chi(D-top) alone: exactly +2^41 — exact power of two
chi(D-top + D-pos0/1): +2^41, chi(D-top + D-pos2): -2^41
chi(D-top + H-pos j): +2^(41-2j) — arithmetic progression, H-pos0 vanishes
   (consistent with the forbidden-height law)
cylinder-restricted chi_d coefficient in deviating states: 2^37 = 2^41/16
```

All coefficients exact powers of two with arithmetic-progression scaling — the
digit-bias factorization through the piece spectra is a finite exact computation,
not an asymptotic one. The cylinder-restriction orbit sum (which characters agree
on cylinder digits) is the remaining bookkeeping linking 2^41 to the observed 2^37.

## Orbit-sum bookkeeping closed exactly (precision 4, deviating v1 cylinder)

The cylinder-restricted digit-bias coefficient equals the annihilator orbit sum
exactly:

```text
2^-10 . sum_{psi supported on the 10 fixed digit positions} spec(chi_d . psi)
  = 2^-10 . 2^47 = 2^37  = measured restricted coefficient EXACTLY
```

The chain from measure spectrum to death-probability deviation is therefore
finite exact arithmetic end-to-end:

```text
piece spectra (quantized, partial laws known)
  -> pointwise product (xor-convolution factorization)
  -> measure spectrum coefficients (exact powers of two, arithmetic progressions)
  -> orbit sum over cylinder annihilator (2^10 characters, normalization exact)
  -> digit marginal bias (single-character support law)
  -> death deviation when boundary aligns (alignment classification)
  -> correction atom 2^-(5L+v+1)
```

Every link is now machine-verified exact at precision 4. What remains for L2/L3
as proof: the closed form of the piece spectra coefficients — the bilinear
exponential-sum classification — plus general-L extension of each finite link.
