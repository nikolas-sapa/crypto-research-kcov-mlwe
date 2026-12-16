# Attack plan: bilinear exponential sums for Lemmas L2/L3

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Status: attack plan, not a proof. The reduction steps below are exact algebra;
the proof obligations they create are enumerated honestly.

## The target

Piece-spectrum coefficients of the `inc` convolution piece:

```text
W(chi) = sum_{a,b} (-1)^{ chiH.N(a) + chiD.N(b) + chiA.y0 + chiB.y1 }
```

with `y = sigma(a) b` (scrambling multiplication in the xor-digit algebra),
`a,b` independent uniform digit vectors. Everything in Lemmas L2/L3 — chain-mass
enhancement, correction atom, digit bias — reduces to closed forms for `W`
through the machine-verified chain: pointwise products, orbit sums, single-character
support, alignment.

## Reduction step 1: inner sum is a norm-with-linear-term character sum

For fixed `a`, multiplication `b -> sigma(a) b` is an F2-linear digit transformation
(it is convolution against a fixed digit vector — triangular and invertible when
`sigma(a)` is a unit). Hence

```text
W(chi) = sum_a (-1)^{chiH.N(a)} . S(chiD, lambda(a))
S(chiD, lambda) = sum_b (-1)^{ chiD.N(b) + lambda.b },   lambda(a) = M(a)^T (chiA,chiB)
```

where `M(a)` is the digit-matrix of multiplication by `sigma(a)`. The inner sum `S`
is a **norm character with an additive linear digit character** — a first-order
deformation of the proved scalar norm spectrum (NORM_FOURIER_SPECTRUM.md).

## Reduction step 2: triangular digit linear algebra

In the xor algebra, the k-th digit of `N(b)` depends only on digits of `b` at
positions `<= k` (triangularity — the same property behind the six-bit refinement
law and the scalar spectrum proof). The exponent `chiD.N(b) + lambda.b` is an
F2-linear combination of such triangular digit forms. Therefore `S` is a Walsh
coefficient of a distribution defined by finitely many triangular digit
recurrences, and the scalar-proof machinery applies in deformed form:

- valuation stratification of `b`: within stratum `v(b)=j`, high digits of `b`
  are jointly uniform (analogue of Theorem U — already proved for the norm digits);
- conditional digit-flipping kills every stratum where the exponent's leading
  triangular form has a free uniform digit;
- boundary strata cancel or survive in finite combinations.

Proof obligation P1: carry out the stratified cancellation for `S` with the
linear term present. The linear term only ADDS digit positions to the exponent,
so the cancellation analysis is a finite extension of the scalar case — but it
must be written, including the interaction digits where `N(b)`'s quadratic part
and `lambda.b` overlap.

## Reduction step 3: outer sum over `a` — the unit/nonunit split

`lambda(a)` depends on `a` only through the digit matrix `M(a)`. When `sigma(a)`
is a nonunit, multiplication degenerates (kernel directions appear) and `S`
factorizes over the kernel digits. Proof obligation P2: classify `W` by the
valuation of `sigma(a)` and sum the stratified geometric series — the same
valuation-series technique as the ladder summation.

## Cross-precision evidence (exact, machine-computed 2026-12-16)

Top-digit single-block coefficients of the `inc` spectrum scale rigidly:

```text
         L2    L3     per-precision factor
H-top:   2^7   2^10    x8
D-top:   2^7   2^10    x8
A-top:   2^7   2^9     x4
B-top:   2^6   2^8     x4
```

against total mass scaling x16 per precision — relative biases decay geometrically,
consistent with the height-progression laws. This is the scaling a triangular
induction must reproduce.

## Why this is the right finite core

Every object in sight is a finite triangular digit recurrence: no analytic
estimates, no equidistribution heuristics. The scalar norm spectrum fell to
exactly such a finite cancellation; the bilinear case is its first-order
deformation plus one stratified outer sum. If P1/P2 close, then in order:
piece spectra closed forms -> measure coefficients -> orbit sums -> digit biases
-> correction atom AND chain-mass enhancement -> L2/L3 proved -> the conditional
proof becomes a theorem modulo L1/L4.

## Honest risk assessment

- The witness blocks `y0,y1` at width `L-1` truncate one digit of the product —
  boundary bookkeeping at the top position must be handled exactly (the
  width-reduction gap in Lemma S is the same phenomenon).
- The interference structure (A/B-involving characters, 332/912 max-law failures)
  is precisely where `lambda(a)` is nonzero in both blocks — P1 must cover it,
  not just the single-block cases.
- General-L: the stratification is uniform in L so induction is plausible, but
  the width-truncation interaction has been the source of every refuted naive
  law so far. Treat with hostility.

## Inner-sum exact evidence (L3, machine-computed 2026-12-16)

S(chiD, lambda) = sum_b (-1)^{chiD.N(b)+lambda.b_trunc} over all 128 characters:

```text
all nonzero values exact powers of two: 2^4, 2^5, 2^6 only — quantization holds
chiD=0: S=64 iff lambda=0 else 0 — exact linear orthogonality (control passes)
chiD=pos0 only: S=64 exactly at lambda=(bx0), zero elsewhere — EXACTLY because
  N(b)[0] = bx[0] in the xor algebra (bottom digit of the norm is the bottom
  digit of x): the norm character at position 0 is literally a linear character,
  explaining the forbidden-height phenomenon mechanistically
chiD=top only: magnitude exactly 2^4 for ALL 16 lambda values — magnitude
  independent of the linear deformation; signs follow a bilinear pattern in
  (lx,ly) digits consistent with xor-algebra multiplication structure
```

The triangular-linear-algebra prediction is confirmed in its sharpest form:
low norm digits are EXACTLY linear in input digits (hence forbidden/linear
characters), high digits carry uniformly distributed correlation magnitude.
P1 is now a classification exercise over digit positions, not an open-ended
analytic problem.

## STRUCTURAL UNIFICATION: characteristic-2 power series, quantization as radical-rank

Key realization (2026-12-16): the xor-digit algebra IS multiplication of power
series over F2 — qmul is multiplication in F2[[q]] reduced mod q^L, and the
shift `2x` is multiplication by q. In characteristic 2, SQUARING IS LINEAR
(Frobenius): x^2 = sum x_i q^{2i} — digit-spreading with no carries. Hence

```text
N(x,y) = x^2 + q.xy + q.y^2  =  (linear digit-spreadings)  +  q.(x y)
```

and the ONLY genuinely quadratic part of the norm is the single cross term xy.
Every exponential sum in the campaign therefore has the shape

```text
sum over uniform digit vectors of (-1)^{ linear(b) + Q(b) }
```

with Q a quadratic expression over F2. By the classical radical-rank theory of
quadratic/alternating expressions in characteristic 2, such a sum is either ZERO
or plus/minus a power of two — ALWAYS a signed power of two. THE QUANTIZATION
OBSERVED EVERYWHERE (piece spectra, digit marginals, orbit sums) IS THE
RADICAL-RANK THEOREM, not a coincidence. The forbidden-height law is the
linearity of low Frobenius digits; the arithmetic-progression decrement laws
are rank stratification; the bilinear interference in A/B characters is the
cross-term xy doing exactly what a bilinear pairing should.

This reduces P1/P2 to classical finite algebra: compute the alternating-pairing
radical and rank of the exponent per character, as a function of the character's
digit support — finite F2 matrix algebra, uniform in L. No new analytic input
is needed anywhere in L2/L3.

## INNER SUM MAGNITUDE LAW — exact, validated at two precisions (2026-12-16)

```text
|S(chiD, lambda)| is either 0 or exactly 2^(2L - top),
where top = highest position >= 1 in the support of chiD.
Position 0 of chiD is purely linear (Frobenius digit N(b)[0]=bx[0]) and
contributes no rank: characters supported only at position 0 behave as exact
linear characters (magnitude 2^(2L) iff lambda exactly cancels, else 0).
```

Evidence: L3 exhaustive — all 128 characters, predicted magnitude set matches
measured exactly (rank computed from the pairing matrix independently agrees);
L4 sampled — 8/8 nonzero cases exact, the one zero case correctly explained by
the linear-cancellation condition. The pairing matrix is anti-diagonal:
position p of chiD contributes the anti-diagonal i+j=p-1 of the bx-by pairing;
rank of a single position t is exactly t (number of independent anti-diagonal
pairs), and lower positions are linearly subordinate — hence top-position
dominance, the same phenomenon as the height laws throughout the campaign.

Remaining for P1: the consistency conditions on lambda (when is S nonzero) and
the sign — both finite F2 linear algebra, now explicitly reduced to the radical
and image of the anti-diagonal pairing. The width-truncation of lambda (witness
width L-1) interacts here and must be tracked exactly.

## INNER SUM COMPLETE CLASSIFICATION (exact evidence L3 exhaustive, L4 sampled)

```text
S(chiD, lambda) nonzero  <=>  lambda vanishes on digit positions >= top,
                              where top = highest position >= 1 in supp(chiD)
|nonzero S|              = exactly 2^(2L - top)
support size over lambda = 4^top (box: bottom `top` positions of each component)
support and magnitude depend only on top, not on lower chiD digits
```

Mechanism (triangularity): the anti-diagonal pairing of rank top can absorb
linear characters on the bottom `top` digit positions only; linear characters
on higher positions cannot be canceled by the quadratic part because the cross
term never reaches them — the triangular digit structure in its purest form.
Position 0 of chiD is purely linear (Frobenius), contributing no rank and no
quadratic reach.

This completes the empirical classification of the inner sum up to the sign
pattern. The sign is the remaining finite detail; everything else in P1 is now
a matter of writing the proof in the same shape as the evidence.

## REFINEMENT artifacted in results/inner_sum.json: pure-pos0 exception

The exhaustive audit caught two edge cases: the box-support law as originally
stated fails for characters supported only at position 0 — because position 0 is
purely linear, those characters follow exact linear cancellation instead
(nonzero exactly at the cancelling lambda=(bx0-shift), not in a box around 0).
The corrected law, now machine-validated exhaustively at L3 and on a 64-character
sample at L4 with an effective wrong-law control:

```text
characters with quadratic reach (top >= 1): nonzero iff lambda vanishes on
   positions >= top; |S| = 2^(2L-top); support box 4^top centered at 0
   regardless of whether position 0 is also in supp(chiD) — the pairing
   absorbs the pos0 linear digit exactly
pure-pos0 characters: exact linear cancellation law
```

Artifact checks C1-C4 all pass; wrong-lowest-position control fails as required.

## Sign pattern decoded exactly (chiD=top at L3)

sign(S) = (-1)^{ lx0.ly1 ^ lx1.ly0 ^ ly0 } — the bilinear part is exactly
position 1 of the xor-multiplication product lx.ly: the sign law lives in the
same digit algebra recursively. Exact fit, all 16 lambda values. The inner sum
is now completely classified at L3: support, magnitude, and sign — every aspect
finite F2 algebra inside the same power-series structure.

## Reduction step 1 validated exactly; outer-sum execution recipe

Machine-validated (2026-12-16): multiplication b -> sigma(a).b is F2-digit-linear
in b (0/200 mismatches), invertible exactly when sigma(a) is a unit (image 64/64),
degenerate for nonunits (image 16 at sigma=(2,0)) — kernel directions as predicted.

Outer-sum execution recipe for continuation:
1. extract M(a): columns = pmul(sx,sy,unit-vector digits) over the 2L digit unit
   vectors — the exact digit matrix of multiplication;
2. lambda(a) = M(a)^T . (chiA,chiB) with witness-width truncation applied;
3. W(chi) = sum_a (-1)^{chiH.N(a)} S(chiD, lambda(a)) — the inner sum is fully
   classified, so W is a stratified character sum over the digit-linear constraint
   lambda(a) in box(top): count a satisfying the constraint with sign weights;
4. stratify by valuation of sigma(a): nonunit degeneracy factorizes the constraint.
The interference structure in A/B-involving characters is exactly the dependence
of the constraint count on (chiA,chiB) through M(a) — no mystery remaining,
only finite computation.

## COMPOSITION VALIDATED END-TO-END (exact, all 1024 characters at L3)

W(chi) computed two independent ways agree EXACTLY — zero mismatches:
1. direct enumeration of the inc piece distribution + FWHT;
2. outer-sum composition sum_a (-1)^{chiH.N(a)} S(chiD, M(a)^T(chiA,chiB))
   with digit matrices extracted columnwise and full-linear-character inner sums.

All 960 interference characters (chiA/chiB nonzero) match exactly — the
interference structure IS the composition structure, machine-confirmed. The piece
spectrum is therefore reduced completely to: inner-sum classification (done,
artifacted) + outer character sum over a with digit-linear constraints. The outer
sum is the only remaining object in the piece-spectrum classification.

## H/D factorization exact: additivity mechanized

For chiA=chiB=0 (pure H/D characters): W(chi) = S(chiD,0).Nsum(chiH) EXACTLY,
zero mismatches on all 64 characters at L3. The H+D additivity observed in the
piece spectrum is exact factorization through the composition. The scalar norm
character sum itself obeys the same universal law: top-position magnitudes
2^6/2^5/2^4, pos0 forbidden (exactly zero), signs varying. One law governs
every level: inner sum, outer scalar sum, piece spectrum.

## Outer-sum empirical state (exact observations, L3)

- chiD with maximal top position: ALL a contribute nonzero S trivially — the box
  covers the full witness width; the outer sum is unconstrained there.
- chiD=2 (top 1): all 64 a still contribute — the inner-sum support law was
  derived for TRUNCATED lambda, but the composition induces characters on full
  width-L digits of b. The support law for full-width linear characters is open
  bookkeeping: position bits beyond the witness truncation must be classified
  before the constraint counting is exact. This is the same width-truncation
  phenomenon flagged throughout — handle with hostility, it has killed every
  naive generalization so far.
- contributing a-sets measured are affine subspaces (closure verified) — the
  digit-linear constraint structure is confirmed wherever the box bites.

## RESOLVED: support law uniform on full width (exact, L3)

The inner-sum support law extends to full-width linear characters with NO
truncation subtlety: nonzero iff lambda vanishes on digit positions >= top
within each component over the full width L. chiD=2: nonzero lambda exactly
{0,1,8,9} (position-0 box); chiD=4: exactly the 16 values on positions 0-1.
The width-truncated support law observed earlier was the shadow of this uniform
law. The outer-sum constraint is therefore exactly digit-linear with no hidden
width bookkeeping at this level.

## PIECE SPECTRUM MECHANIZED: constraint counting exact including interference

chiD=0 layer (exact, L3): W = 64 x #{a : lambda(a)=0} — verified with zero
mismatches on single-block and mixed interference characters:

```text
(chiA,chiB)  constraint-count  W
(1,0)        32                2048
(2,0)        8                 512
(0,1)        16                1024
(0,2)        4                 256
(1,1) mixed  16                1024   — interference = exact constraint counting
```

The A/B decrement laws and their interference are the rank stratification of the
digit-linear constraint system lambda(a)=0 — same finite algebra everywhere.
Combined with: inner-sum complete classification, composition validation (1024/1024),
H/D factorization, uniform support law — every layer of the piece spectrum is now
machine-mechanized exact at L3. What remains for a theorem: write the proofs in
the shape of the evidence, extend to general L by triangular induction, handle
width-truncation at the boundary with care.

## Constraint-rank table (exact, chiD=0 layer at L3) — interference is rank interaction

Rank of the digit-linear system lambda(a)=0 over a's six digit variables:

```text
chiA\chiB   0    1    2    3
0           -    2    4    4
1           1    2    4    4
2           3    3    4    4
3           3    3    4    4
```

Constraint count = 2^(6-rank); W = 64 x count — matches every measured value
exactly (spot-verified exhaustively in the chiD=0 layer). Single-block ranks
are position-progressive (chiA pos0 -> 1, pos1 -> 3; chiB pos0 -> 2, pos1 -> 4)
but joint characters are NON-additive — (1,1) has rank 2, not 3 — the rank
interaction IS the interference, exactly quantified. Decoding the rank law in
closed form is finite F2 matrix algebra on the multiplication digit-matrices.

## RANK LAW DECODED EXACTLY (zero mismatches, all 15 nonzero characters)

```text
rank(chiA,chiB) = 2t + b
  t = highest digit position present in (chiA,chiB)
  b = 1 if only y0 has a digit at position t,  2 if y1 does
  lower positions are completely irrelevant
```

Single-digit ranks form the position-dominant ordering y0-p0(1) < y1-p0(2) <
y0-p1(3) < y1-p1(4), and joint characters take the MAXIMUM — the same
top-position dominance as every other layer of the campaign. The interference
is exactly the non-additivity of max. At general width the same form holds:
machine-validated at L4 with ZERO mismatches across all 63 nonzero (chiA,chiB)
characters (width 3 witness components, 8-digit a-space).
