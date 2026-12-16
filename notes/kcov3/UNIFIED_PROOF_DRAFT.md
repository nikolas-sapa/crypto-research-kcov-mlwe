# Unified proof draft: nonunit inverse-limit ladder at m=2

Date: 2026-12-16. Branch context: `research/kcov-iv-invariance-20261216`.

Status: UNIFIED PROOF ARCHITECTURE, not an unconditional theorem. This document
integrates the completed agent notes into one dependency-correct proof skeleton.
It does not promote finite exact evidence beyond its audited precision. Where a
source document itself disagrees with a later agent note, the later status is
recorded explicitly rather than silently upgraded.

Primary sources integrated here:

```text
INVLIM2_CONDITIONAL_PROOF.md
AGENT_ATOM_ASSEMBLY.md
AGENT_ENHANCEMENT.md
AGENT_FIBER_REDUCTION.md
AGENT_SIGN_WEIGHTED.md
AGENT_SIGN_LAW.md
AGENT_WIDTH_ANCHOR.md
AGENT_ORBIT_ASSEMBLY.md
AGENT_REGEN_ORTHOGONALITY.md
INNER_SUM_THEOREM.md
INNER_SUM_HOSTILE_REVIEW.md
```

Supplementary campaign context used for boundary and indexing accuracy:
`INVLIM2_CRITICAL_LADDER.md`, `INVLIM2_PROOF_ARCHITECTURE.md`,
`INVLIM2_SIXBIT_REFINEMENT.md`, `INVLIM2_AUTOMATON_HOSTILE_VERIFICATION.md`,
`AGENT_CORR_LAW.md`, `OUTER_SUM_THEOREM.md`, and the unit/nonunit spectrum notes.

## 0. Evidence labels used in this draft

```text
[PG]       proof written for general width/precision in the stated range.
           Audit status is still stated separately.
[PG-draft] general derivation or proof skeleton written, but hostile line
           review or transcription is incomplete.
[PF range] exact finite machine-validated statement over the stated range.
           This is never a general theorem by itself.
[OPEN]     no general proof currently exists.
```

The distinction matters. Several components are exact at every audited precision
and have uniform algebraic derivations, but have not passed the campaign's full
hostile-review promotion gate. They are not cited here as finished general
theorems.

## 1. Target theorem and exact integrity boundary

Work in the uniform-bit rank-one independent-covariance xor-digit model. Use
carryless binary-polynomial arithmetic in `R_L = F2[q]/(q^L)`. At precision `L`,
`H,D` have width `L`, while `A,B` and the witness components have width `L-1`.
Let `A_{v,L}` denote acceptance conditional on the finite valuation stratum
indexed by `v`, using the exact hybrid partition of the ladder artifact: for
`v<L` this is the pure stratum `v_q(H)=v`; at the boundary `v=L` it is the
collapsed tail cylinder `H = 0 mod q^L`, equivalently `v_q(H)>=L` in finite
precision. Put `B_v = A_{v,v}`. Consequently `B_v` is not a pure fixed-valuation
birth probability. This indexing convention is part of the theorem, not a
notational detail.

The unit row is already proved separately:

```text
unitlim(2) = A_{0,infty} = 16/31.
```

### 1.1 Target nonunit ladder theorem

The nonunit theorem to be proved is:

```text
c_v = (8^v - 1)/7,

d(v,L) := A_{v,L} - A_{v,L+1}
        = [c_v 2^(4L-4v+3) - 1] / 2^(5L+v+1)

for every relevant nonunit valuation v >= 1 and precision L >= v,
with the finite-boundary convention made explicit.
```

Equivalently,

```text
d(v,L) = c_v 2^(-L-5v+2) - 2^(-(5L+v+1)).
```

The first term is the chain-mass/main-term contribution. The second term is the
single correction atom. The collapsed-birth half of the theorem is:

```text
B_1 = 1/2,
B_{v+1} = B_v - d(v,v)     for every v >= 1.
```

Once those finite statements hold universally and cylinder compatibility is
established, the fixed-valuation inverse-limit acceptance is

```text
A_{v,infty} = B_v - sum_{L=v}^infinity d(v,L).
```

The first strata are then exactly

```text
B_1 = 1/2          A_1 = 95/248
B_2 = 57/128       A_2 = 6791/15872
B_3 = 3577/8192    A_3 = 441287/1015808
B_4 = 228345/524288 A_4 = 28296647/65011712.
```

### 1.2 Total inverse limit

The valuation masses are geometric:

```text
P(v_q(H)=v) = 2^-(v+1)       for every finite v >= 0,
```

with `H=0` and the infinite-valuation residue carrying no inverse-limit mass.
This measure statement is elementary in the model, but its finite-boundary and
countable-additivity bookkeeping is still part of Lemma L4, not something to be
assumed silently.

The target total theorem is

```text
invlim(2) = sum_{v>=0} 2^-(v+1) A_{v,infty}
          = 9088/19685
          = 0.4616713233426467...
```

The compressed display in `INVLIM2_CONDITIONAL_PROOF.md` is

```text
invlim(2) = (1/2)(16/31) + (1/4)(95/248) + (57/128)/4 - Dsum - Tsum
          = 9088/19685.
```

That source does not define `Dsum` and `Tsum`. For this unified draft the
natural diagonal/tail series required by the proof skeleton are fixed as
follows. The diagonal loss `d(j,j)` at the collapsed birth boundary reduces
the births of all deeper
strata `v >= j+1`, whose total valuation mass is `2^-(j+1)`. Hence define

```text
Dsum = sum_{j=2}^infinity 2^-(j+1) d(j,j)
     = 1129/975360,

Tsum = sum_{v=2}^infinity 2^-(v+1) sum_{L=v}^infinity d(v,L)
     = 4403/1889760.
```

Then indeed

```text
(1/2)(16/31) + (1/4)(95/248) + (57/128)/4
  - 1129/975360 - 4403/1889760
= 9088/19685
```

exactly. This is a notation repair, not new evidence. If `Dsum/Tsum` were
intended differently in the older note, the formulas above are the meanings
required by the displayed arithmetic.

### 1.3 Exact finite evidence for the target

`results/invlim2_critical_ladder.json` is exact finite evidence, not a theorem:

- exact compressed acceptance rows through q-length 7;
- 25 exact transition checks, all matching the displayed critical law;
- valuations 4,5,6 matched at q-length 7, so the law was not merely fitted to
  the discovery strata;
- 5 collapsed-birth checks, all passing;
- a negative control replacing `(8^v-1)/7` by `8^(v-1)` fails as required.

The finite rows therefore make `9088/19685` a sharp conditional candidate. They
do not prove convergence, universal recurrence, collapsed-birth compatibility,
or boundary control.

## 2. Current status of Lemmas S/E and L1-L4

### 2.1 Lemma S: strip invariance of criticality

Status: `[PG]` inside the exact stated semantic range, with independent hostile
line review still required before final promotion. Machine validation is exact
for source-to-target pairs `3->2`, `4->3`, and `5->4`.

Proved content:

```text
if S=qT is all-even, then for source precision L >= 3,
Critical_L^lit(S) iff Critical_(L-1)^lit(T).
```

For the implemented coefficient-test semantics, the proved range is source
`L >= 4`, equivalently stripped target precision at least 3. At target `K=2`
the old shortcut needs the correction

```text
C_x = H_0(1+y_0) + B_0,
C_y = H_0 x_0 + A_0.
```

With the literal four-extension test, or with that corrected coefficient, the
`3->2` boundary is exact. At source `L=2` / target `K=1` the theorem is false:
fiber independence fails and the lift obstruction is nonlinear.

Dependencies: Lemma D lift linearization, Lemma F fourfold fiber reduction, and
exact carryless digit arithmetic. Lemma S is a witness-fiber theorem only. It
does not measure input-distribution mass and does not imply weighted death mass.

### 2.2 Lemma E: nonunit critical states are all-even

Status: `[PG]` within the same criticality semantics and range, subject to the
same independent-review requirement. The proof shows that if `v_q(H)>=1` and
`L>=3`, criticality forces

```text
H_0=A_0=B_0=D_0=0.
```

Consequently, in the proved range,

```text
Crit_v(L) -> Crit_(v-1)(L-1),       S -> S/q,
count(v,L)=count(v-1,L-1),
|W_L(S)| = 4 |W_(L-1)(S/q)|.
```

This covers every `v>=1`, including the finite convention `v_q(0)=L`, but it
does not cover weighted mass, enhancement, the correction atom, or the automaton
meaning of death. Lemma E is existential per witness and must not be conflated
with automaton death.

### 2.3 Lemma L1: regeneration/counting recursion

Status: `[OPEN]` as a general theorem. Strong finite-exact mechanistic cores now
exist, and the old statement that the correction class had no closed form is
obsolete. The correct residual gap is the general-width automaton converse and
counting induction.

Required theorem shape:

```text
death-positive states at (v,L) are exactly the iterated strip-preimages of
the completion-zero inverse-norm unit base class;
every regenerating parent has exactly 8 death-positive lifts;
the lifts form one explicit affine coset in (h,a,b,d);
N(v,L+1)=8 R(v,L),
```

Here `N(v,L+1)` is the number of death-positive states at `(v,L+1)` and
`R(v,L)` is the number of regenerating zero-death parents at `(v,L)`. The base
graph is

```text
D_base(H,A,B;L) = H^{-1} N(A,B)       in R_L,
corr_H(A,B;L)   = (H^{-1} xor H) N(A,B).
```

What is now established:

- `[PG-draft]` the inverse-norm graph is completion-zero, `W=H D_base xor
  N(A,B)=0`, and admits the canonical inverse witness `(H^{-1}A,H^{-1}B)`.
- `[PF L3-L7]` exhaustive inverse-graph structural audits: minimal bottom-aligned
  fiber size `2^(L-2)`, balanced nonconstant obstruction, exact canonical
  witness, zero failures.
- `[PF L3-L7]` inverse-companion lift constraint has exactly 8 solutions:
  64/64, 512/512, 4096/4096, 32768/32768, 262144/262144 states.
- `[PF L3-L6]` flipping the top `D` digit gives the death-positive companion
  with constant obstruction.
- `[PF L2-L5]` the boundary birth class has the exact form
  `H=q^(L-1), A=B=0, D in {0,q^(L-1)}` and death probability `1/4`. An earlier
  hostile review flagged L5 as unvalidated; the later consolidated architecture
  records the L5 birth candidates as confirmed, so the finite range is stated
  as L2-L5 but the general theorem remains open.
- `[PF v1 forward L4-L5]` the forward count chain `8 -> 64 -> 512` holds: 64
  regenerating parents at L4 each yield 8 death-positive lifts at L5; selected
  v2 regeneration audits match the same affine-coset structure.
- `[PF v1 strip censuses L3-L5]` regenerating classes strip elementwise onto
  unit base classes: 8 states at v1/L3 mapping to unit L2, 64 at v1/L4 mapping
  to unit L3, 512 at v1/L5 mapping to unit L4, one `D` per `(H,A,B)` key,
  matching census `2^(3m-3)` at unit width `m`. Direct unit-stratum censuses
  independently reproduce the same counts, and the extracted L3/L4 graphs match
  the inverse-norm formula with zero mismatches at every key.

Dependencies: Lemmas S/E, the six-bit affine refinement law, death-rank
classification, the inverse-norm correction graph, and the affine regeneration
automaton.

Precisely what remains finite-to-general:

1. prove at general width that every regenerating unit state is completion-zero,
   not merely that every inverse-norm state has the validated regeneration
   structure. This converse is the central residual automaton gap;
2. promote the affine lift law to a general-width proof. The finite decoding is
   now substantially complete and the strip transport is finite-exact:

   ```text
   strip pullback: the full affine lift hyperplane (normal AND constant) of a
   stratum-v parent equals the positive-lift hyperplane of its stripped unit
   shadow S at width m=L-v: 664/664 row instances (24 at m=2, 128 at m=3,
   512 at m=4), zero mismatches;

   canonical direction at unit width m>=3, physical digit order (dd,a,b,h):
   (1,beta,alpha,alpha), alpha=X0, beta=Y0, derived algebraically in
   AGENT_CORR_LAW as A0 h ^ B0 a ^ A0 b ^ d = 1 ^ c_P and confirmed at m=3,4;

   width-2 boundary law: dd ^ (1+beta) a ^ alpha b ^ alpha h
   = 1 ^ u(alpha ^ beta ^ alpha beta), proved exactly by Boolean elimination
   on the boundary base class (the a-coefficient 1+beta is a genuine boundary
   obstruction coefficient, not an indexing error);

   constants: exact formulas at m=2,3,4. m=2 proved by elimination and checked
   on all 512 Boolean assignments, m=3 exact on all 64 unit states, m=4 exact
   on all 512 unit states; a closed all-width kappa/flatness theorem remains
   open; m>=5 direction unmeasured.
   ```

   The older observational confusion, `(A[v],1 xor B[v],A[v],1)` exact at
   v1/L3 and v2/L4 but failing at v1/L4, is resolved: those are the width-2
   boundary rows, while v1/L4 is the first canonical width-3 case. It is
   retained as negative knowledge only;
3. prove the strip-tree counting recursion and exact birth injection at every
   precision;
4. handle the precision-3 boundary artifact: at unit L3 exactly 64 of the 128
   death-positive states are inverse-graph top companions (death probability
   1/2) and 64 are exceptional boundary states (death probability 1/4, nonminimal
   fibers). At L4 the population is clean: all 512 death-positive unit states
   are inverse companions. The general theorem must explain the width cutoff.

### 2.4 Lemma L2: chain-mass enhancement

Status: `[PF precision 4]` as an exact mechanism, `[OPEN]` as the required
general theorem.

Required theorem shape:

```text
mass of a complete death-positive chain at valuation v
= uniform-count mass * c_v / 8^(v-1),
c_v=(8^v-1)/7,
```

with the correct birth, stripping, and boundary-injection bookkeeping.

Exact precision-4 facts:

```text
r1 = 1
r2 = 9/8  = 1 + 1/8
r3 = 73/64 = 1 + 1/8 + 1/64.
```

The v2 birth pair has exact cylinder ratios

```text
(4,0,0,0): 73/64 = 1 + 1/8 + 1/64,
(4,0,0,4): 71/64 = 1 + 1/8 - 1/64,
pair mean: 9/8.
```

The enhancement is carried by interference characters, not pure H/D characters.
After aggregation of the H/D annihilator variables, the carrier sectors are:

- shared `1/8`: sector `a1=0,b0=1,b1=0,d2=0`, with `a0` free;
- asymmetric `+-1/64`: sector `a1=1,b1=0,d2=1`, with `a0,b0` free;
- center phase `(-1)^d2` flips the asymmetric family between the two birth
  cylinders.

The restricted nonzero coefficient rules used to decode those carriers impose
`h1=1,h2=0` as well; the displayed sector table is the post-aggregation form
recorded in `AGENT_ENHANCEMENT.md`.

For all 128 all-even parent cylinders in the audited scope, zero exceptions,

```text
R(H,A,B,D)
  = 1
    + I[d0=0]      (-1)^(h1 xor d1)       / 8
    + I[d0=0,d1=0] (-1)^(h1 xor a1 xor d2) / 64.
```

The two filtered positive backbone families reproduce the full phased
enhancement orbit sum at all 128/128 centers, zero residual mismatch.

Regeneration transport is also finite-exact: selected affine lift cosets are
spectrally neutral for every biased digit marginal of the parent cylinder, so
the selected-chain ratio equals the parent-cylinder ratio in the measured rows.
The exact transport mechanism at precision 4 is sharper than the earlier
annihilation guess:

```text
every biased digit marginal in the transport rows is the singleton dd
character of magnitude +-2^37;
the correct neutrality condition is transversality, zero intersection of the
character support with the selected constraint rowspace, not literal kernel
membership; dd-constant cosets occur exactly when the parent dd coefficient
is zero;
all 11 distinct parent rows transport exactly, zero exceptions.
```

The precision-4 chain control table is exact:

```text
v1: count 64, death prob 1/2, ratio 1     = 1
v2: count 8,  death prob 1/2, ratio 9/8   = 1+E
v3: count 2,  death prob 1/4, ratio 73/64 = 1+E+E^2,   E=1/8.
```

The geometric deletion recursion is now explicit at point-mass level. Writing
coefficients of `(E,E^2,E^3)` per class:

```text
E^3 is the dd digit-bias carrier: it appears only as a half-difference inside
dd-biased cylinders (dd=0 vs dd=1 classes, e.g. 585/512 vs 583/512) and is
killed by equal dd multiplicity plus spectral transversality;
E^2 is the center-dependent zero-mode asymmetry carrier: the v2 birth pair has
one d2=0 plus center and one d2=1 minus center at equal multiplicity, so the
+-E^2 terms cancel;
E is the shared zero-mode carrier: at v1 the stripped width-2 norm graph has
Z0=x0, Z1=y0, giving class ratios 1-E-E^2 (two copies), 1-E+E^2 (two copies),
1+E (four copies) and the exact cancellation
2(-E-E^2) + 2(-E+E^2) + 4(+E) = 0.
```

Weighted point-mass sums: v3 `(2,2,0)` over 2 points gives mean `1+E+E^2`;
v2 `(8,0,0)` over 8 points gives `1+E`; v1 `(0,0,0)` over 64 points gives `1`.
The geometric sum is therefore not produced by multiplication but by transport
of a plus-injected boundary class with one carrier level deleted per valuation
descent through exact sign/multiplicity balance.

The plus-branch boundary injection is also explained at precision 4: the v3
boundary birth states `(8,0,0,0)` and `(8,0,0,8)` truncate to the zero center,
where all phase bits controlling the zero-mode carriers vanish, forcing both
signs plus. The alternative `D4` center is not a boundary parent at this
transition because the only nonzero birth `D` digit is the new top digit.

Dependencies: input-measure convolution factorization, piece spectra, zero-mode
annihilator orbit, center phases, regeneration orthogonality, sign multiplicity,
and boundary injection.

Precisely what remains finite-to-general:

1. a general-`(v,L)` carrier theorem for the two zero-mode interference
   backbone families;
2. general regeneration orthogonality: the precision-4 theorem is a
   one-character support theorem only; the general multi-character annihilator
   statement and general-width transversality are unproved;
3. the sign/multiplicity recursion is decoded at point-mass level at precision
   4 but not proved at general `(v,L)`: the norm-graph low-digit split, the
   birth-pair center cancellation, and the dd-bias killing must be shown to
   recur at every width and valuation;
4. the plus-branch injection argument is precision-4-specific; a general
   boundary-center theorem is missing;
5. general automaton closure. The finite transport facts do not supply it.

### 2.5 Lemma L3: correction atom

Status: `[PF transition 3->4]` as an end-to-end mechanism, `[PF through
q-length 7]` as a numerical ladder phenomenon, `[OPEN]` as a general theorem.

Required theorem shape:

```text
exact conditional loss d(v,L)
= chain-mass main term - 2^-(5L+v+1)
```

for every `(v,L)`.

The precision-4 v1 mechanism is now exact end-to-end. For the two deviating
states `(2,0,2,0)` and `(6,0,2,0)`:

```text
cylinder mass T = 55*2^40 = 440*2^37,
signed digit sum S = M(d=0)-M(d=1) = +2^37,
M(d=0)=441*2^36,
M(d=1)=439*2^36,
death probability = 439/880 = 1/2 - 1/880.
```

Exact carryless algebra gives, for every lift,

```text
F = q^3 d  (mod q^4),
```

so death is exactly the single-digit boundary `d=1`. Therefore the correction
per cylinder is

```text
M(d=1) - T/2 = -S/2 = -2^36.
```

The cylinder total cancels, so the atom magnitude does not depend on the
mass normalizer. Two identical cylinders give absolute correction `-2^37` out
of total measure `2^56`, hence `-2^-19` absolute and `-2^-17` conditional at
`(v,L)=(1,3)`, exactly `-2^-(5L+v+1)`.

The parallel normalizer is also finite-exact: the zero-mode enhancement ratio
is `55/64`, giving `T=55*2^40` and the denominator 880. This closes the
precision-4 probabilistic denominator, but not its general-`(v,L)` theorem.

At v2 in the same transition the exact accounting is:

```text
(4,0,0,0): death probability 583/2336 = 1/4 - 1/2336,
(4,0,0,4): death probability exactly 1/4,
total dead mass 1151/2097152,
uniform prediction 1152/2097152,
conditional deviation -2^-18,
```

again exactly the atom.

Dependencies: the digit-bias orbit, single-character support law, sign/zero
law, boundary-alignment classification, and chain census.

Precisely what remains finite-to-general:

1. symbolic single-character support: all mixed digit characters vanish on the
   relevant even fiber-active cylinders. Current evidence is 31/31 tested
   fiber-active even states at v1/v2, zero exceptions;
2. a general zero/sign rule for the `chi_d` coefficient. At precision 4 the
   fiber-active v1 rule is exact:

   ```text
   nonzero requires A=0,D=0;
   coefficient sign = -(-1)^(B/2);
   no H dependence inside the v1 strip.
   ```

   The raw cylinder law also has a positive `(A,D)=(2,4)` survivor, but those
   positions have empty v1 parent fibers and are outside the mortality
   population;
3. a complete symbolic classification of death-boundary normals. The aligned
   `B=2` boundary and the immortal biased `B=0` class are proved algebraically
   at precision 4. The remaining clean normals `(a+d)`, `(h+a+b+d)`, and
   `(h+b+d)` are finite fiber/rank certificates, not a general classification;
4. proof that the signed deviations aggregate to exactly one atom at every
   `(v,L)`.

### 2.6 Lemma L4: boundary control

Status: `[OPEN]`.

Required theorem shape:

```text
deep boundary H=0, collapsed finite valuation strata, and width-1/2 degenerate
cases contribute nothing beyond their explicitly stratified finite treatment;
finite telescoping sums converge stratum by stratum in the inverse limit with
cylinder compatibility and no hidden mass.
```

Known finite facts:

- strip target precision `K=1` is genuinely degenerate, not a near miss;
- there are no nonunit critical states at L2, so the counting rows are not
  affected there, but a general strip theorem cannot be extended to target K=1;
- the death-rank classification was validated only for even nonzero `H`; the
  deep `H=0` boundary was excluded;
- finite-boundary strata at `L=v` include deeper valuations and zero collapsed
  at the boundary, so the birth recurrence must be proved with that exact
  finite-cylinder definition.

No general boundary theorem currently exists.

## 3. Proof dependency graph

High-level organization:

```text
inner exponential sum
  -> outer composition and constraint layers
    -> inc-piece spectra
      -> measure spectra by pointwise convolution products
        -> annihilator orbit assembly
          -> digit biases and zero-mode mass enhancement
            -> correction atom and chain-mass law
              -> regeneration/counting + strip lemmas
                -> nonunit ladder
                  -> collapsed births + boundary control
                    -> total invlim(2)
```

The actual edge status is not uniformly closed:

| edge | status | exact content |
|---|---|---|
| inner support/magnitude -> composition box | `[PG, audit promotion pending]` | full-width support box, magnitude `2^(2L-top)`, position-0 exception |
| inner inverse-Hankel sign -> exact coefficients | `[PG-draft]`, `[PF L3-L5]` | exact integer sign law validated exhaustively through L5 |
| composition identity -> inc spectrum | `[PF L3 all 1024 characters]` | direct FWHT equals composition, zero mismatches |
| chiD=0 constraint rank -> outer layer | `[PF L3-L8]`, `[PG-draft]` | interlaced height cutoff, rank law `r=2t+b` |
| chiH sign-weighted count -> outer coefficients | `[PF L3-L8]`, `[PG-draft]` | exact staircase law below |
| joint chiD nonzero rank/sign -> general piece spectra | `[OPEN]` | only partial finite decoding |
| width-parametric witness law -> piece coefficients | `[PF L3-L7 direct]` | A/B single and joint digit variations |
| convolution factorization -> measure coefficients | `[PG]` as Fourier algebra; coefficient values `[PF L4]` | `W_measure = W_initial W_inc^2` pointwise |
| piece rules -> correct orbit reconstruction | `[PF L4]` | all 1024 correct-orbit coefficients exact |
| annihilator inversion -> cylinder moments | `[PG]` finite Fourier inversion; orbit values `[PF L4]` | normalization exactly `2^-10` at transition 3->4 |
| phased orbit -> digit-bias sign/zero law | `[PF L4]` | symbolic inversion from finite coefficient law |
| digit bias + boundary alignment -> correction atom | `[PF L4 v1]`, v2 accounting `[PF L4]` | general classification open |
| zero-mode carriers -> enhancement ratios | `[PF L4]` | ratio law exact at 128/128 even centers |
| regeneration orthogonality -> ratio transport | `[PF L4]` | singleton `dd` marginal `+-2^37`; transversality exact in all rows; 11/11 parent rows transport |
| affine lift law + strip pullback -> automaton transport | `[PF widths m=2,3,4]` | full hyperplane pullback exact at 664/664 rows; direction decoded; all-width proof open |
| S/E + inverse-norm base -> counting recursion | mixed | S/E `[PG]`; corr/regeneration `[PG-draft/PF]`; counting `[OPEN]` |
| L1+L2+L3 -> critical ladder | `[OPEN]` | this is the conditional proof core |
| ladder+births+L4 -> total invlim | mechanical once inputs stand | countable additivity and boundary control still open |

## 4. Algebraic core, exact current state

### 4.1 Inner sum support and magnitude

For

```text
S(chiD,lambda) = sum_{b in R_L^2} (-1)^(chiD.N(b) + lambda.b),
```

let `top` be the highest digit position at least 1 in `chiD`, with `top=0`
when no such position occurs. The `top=0` case therefore includes both the zero
character and characters supported only at position 0. The support/magnitude
theorem is:

```text
top >= 1:  S != 0 iff lambda vanishes on positions >= top in each component;
           nonzero |S| = 2^(2L-top).

top = 0:   the character is purely linear; S != 0 exactly at the cancelling
           lambda, with magnitude 2^(2L).
```

The position-0 digit is absorbed into the linear shift and does not alter the
support box for `top>=1`. The proof uses the anti-diagonal bilinear pairing,
rank exactly `top`, kernel exactly the high-position space, and triangular
absorption.

Hostile review status: kernel exactness survived exhaustive attacks at
precisions 3,4,5 (242 checks, zero violations), and image consistency survived
an exhaustive in-box attack at L4 (84 checks, zero violations). The three
required repairs were explicit: pure linear edge case, image-dimension argument,
and width firewall. Those repairs
are visible in the current theorem text, but no second independent re-read is
recorded. Therefore this draft treats the result as `[PG]` mathematically with
audit promotion still pending. If the strict gate requires a post-fix re-review,
it remains `[PG-draft]` administratively.

Firewall: the inner theorem is about the full-width sum over `b in R_L^2`. In
the inc-piece composition the witness components are truncated to width `L-1`.
That truncation acts only at the outer level by determining which `lambda`
arise. Mixing these widths is a previously repeated source of false laws.

### 4.2 Inner sign law

The exact sign is not generally one product digit plus linear terms. The general
inverse-Hankel derivation gives, on the nonzero support,

```text
f = (lx + alpha)^T B (ly + beta)       over F2,
S = (-1)^f 2^(2L-top),
```

where `d_s` is digit `s` of `chiD`, `alpha_i=d_(2i)`, `beta_i=d_(2i+1)` with
missing digits read as zero, and `B` is the inverse of the principal size-`t`
anti-triangular Hankel block. Its entries are coefficients of the inverse series
`r(z)` of

```text
c(z) = 1 + d_(t-1) z + d_(t-2) z^2 + ... + d_1 z^(t-1)   (mod z^t),
```

and expansion gives the quadratic block

```text
xor_{h=0}^{t-1} r_h q<t-1+h>
```

plus linear and constant terms. Here `q<n>` is the full untruncated carryless
convolution digit of `lx,ly`.

Exact-value validation is exhaustive:

```text
L3: 112 characters, 73 nonzero lambdas, 0 mismatches;
L4: 960 characters, 585 nonzero lambdas, 0 mismatches;
L5: 7936 characters, 4681 nonzero lambdas, 0 mismatches.
```

The pure-top parity alternation is exact:

```text
t=2m:   f = q<2m-1> xor ly<m-1>,
t=2m+1: f = q<2m>   xor lx<m>.
```

Status: `[PG-draft]`. The derivation is written and exact through L5, but it has
not had the same hostile line-review closure as the support/magnitude skeleton.
The sign is not needed for support/magnitude alone, but signed orbit assembly
cannot ignore it unless cancellations are proved independently.

### 4.3 chiD=0 composition layer

At `chiD=0`, `S(0,lambda)` is nonzero only when `lambda=0`, so

```text
W(chi) = 2^(2L) sum_{a : lambda(a)=0} (-1)^(chiH.N(a)).
```

For an outer witness variable `a=(x,y)`, interlace its digits as

```text
v_(2i)=x_i,   v_(2i+1)=y_i.
```

For a nonzero constraint character `(chiA,chiB)`, define its interlaced height by

```text
r = 1 + max({2i: chiA has digit i} union {2i+1: chiB has digit i}).
```

This is the artifacted rank law `r=2t+b`. The stronger coordinate law is

```text
lambda(a)=0  iff  v_0 = v_1 = ... = v_(r-1) = 0.
```

Thus the solution space has cardinality `N=2^(2L-r)` and depends only on the
interlaced maximum, not on lower witness digits.

For `p=top(chiH)` the decoded restricted sign law is

```text
SS(chiH) = +2^(2L-r)                  if chiH=0 or p < r,
SS(chiH) = 0                          if p = r,
SS(chiH) = (-1)^(chiH_(p-1)) 2^(2L-p) if p > r.
```

The staircase mechanism is exact algebraically, and the finite validation is
large:

```text
L3-L8 exhaustive, 4,792,968 constraint/character pairs,
0 law mismatches, 0 coordinate-space exceptions.
```

Status: `[PF L3-L8]` plus `[PG-draft]`. The triangular rank proof and staircase
cascade are written, but theorem promotion still requires line-by-line
transcription and hostile review.

### 4.4 General chiD != 0 layer

This is the first hard open algebraic layer. The inner support law reduces the
outer sum to

```text
lambda(a) in Box(top(chiD)),
```

but the joint rank of those constraints depends simultaneously on `chiD` and
`(chiA,chiB)`, and the remaining sum carries both the `chiH.N(a)` sign and the
inner inverse-Hankel sign.

Current exact partial knowledge:

- at L3/top1, rank is 2 if any position-1 digit occurs in `(chiA,chiB)`, else
  1 if chiB position 0 occurs, else 0;
- at L3/top2 the witness width makes the box vacuous and measured rank is 0;
- the general-top closed form, sign interaction, and multiplicity law are not
  written.

This layer is load-bearing for orbit assembly. It is not optional bookkeeping.

### 4.5 Width-parametric piece law

For the inc piece, `wl=L-1`, `d=(wl-1)-p`, and base exponent `3L+1`, all direct
A/B rows at L3-L7 match

```text
raw_B(wl,d) = wl - 2d,
raw_A(wl,d) = wl - 2d - 1,

raw > 0: coefficient = +2^(base_exponent - raw),
raw = 0: coefficient = 0,
raw < 0: coefficient = +2^base_exponent.
```

The zero contour is parity-dependent:

```text
B vanishes for odd L at p=(L-3)/2;
A vanishes for even L at p=(L-2)/2.
```

Within one witness block, joint digit variations exhibit exact highest-digit
dominance. At L5 all 16 A masks and 16 B masks were measured; across L3-L7 there
were 248 block-mask checks with zero mismatches. Symbolic rank/obstruction
probes match through L12, but direct exact state enumeration ends at L7.

Status: `[PF L3-L7]`, algebraic mechanism `[PG-draft]`. No general theorem yet.

### 4.6 Orbit assembly at precision 4

At transition `3->4`, the cylinder direction is

```text
U = span{e3,e6,e9,e13},       dim U = 4,
```

and the free annihilator positions are

```text
F* = {0,1,2,4,5,7,8,10,11,12},      size 2^10.
```

For the new-D digit character `e13`, exact controls are:

```text
raw orbit sum = 64 * 2^41 = +2^47,
normalized by 2^10 gives +2^37,
backbone constraints b1=1,h1=1,h2=0,d2=h0,
64 backbone characters, each +2^41.
```

The other 960 orbit characters cancel exactly, including 832 nonzero
coefficients. Pure H/D characters contribute net zero; interference characters
carry the entire net sum. The exact finite piece rules are:

```text
W_initial = (-1)^(h0 xor d2) 2^15,

abs(W_inc):
h2=1                              -> 2^11 always,
h2=0,h1=1,b1=1                    -> 2^13 iff d2=h0,
h2=0,h1=1,b1=0                    -> 2^12 always,
h2=0,h1=0,b1=1                    -> 2^12 always,
h2=0,h1=0,b1=0                    -> 2^13 iff h0=a1.
```

Since the measure contains two inc factors,

```text
W_measure = (-1)^(h0 xor d2) 2^(15+2e)
```

when `abs(W_inc)=2^e`, and zero otherwise. This reproduces all 1024 correct-orbit
coefficients exactly. Status: `[PF L4]`, not a general-precision theorem.

### 4.7 Phased inversion and digit bias

Annihilator inversion with center phases is

```text
M_kappa(c) = 2^-10 sum_{eta in U-perp} (-1)^(eta.c) W(kappa+eta).
```

For the precision-4 v1 strip and even `B`, the exact raw-cylinder law is

```text
A=0,D=0:       M_d = -(-1)^(B/2) 2^37,
A=2,D=4:       M_d = +2^37,
otherwise:     M_d = 0.
```

The `(2,4)` class has empty precision-3 v1 parent fibers. Therefore, on
fiber-active mortality states, the exact rule is the backbone projection:

```text
nonzero requires A=0,D=0,
sign = -(-1)^(B/2),
no H dependence.
```

The full finite chain is closed at precision 4:

```text
measure factorization
  -> finite initial/inc coefficient rules
  -> W(e13+eta)
  -> annihilator inversion with phases
  -> sign/zero law
  -> +2^37 bias at (H,0,2,0), H in {2,6}
  -> exact lift identity F=q^3 d
  -> death iff d=1
  -> correction -S/2 per cylinder
  -> conditional atom -2^-17.
```

No floating point or sampling occurs. This closes the atom instance at
transition 3->4 only; it closes no additional valuation, precision, or
inverse-limit case by itself.

## 5. Gap analysis in dependency order

The following is the complete proof debt in the order in which it must be
closed. "Finite statement needed" means the statement whose general-`L` or
general-`(v,L)` quantification is currently missing.

### G1. Promote the inner support/magnitude theorem

Needed statement: for every `L`, every `chiD`, and every full-width `lambda`,
the support box, pure-linear exception, and magnitude `2^(2L-top)` hold exactly,
with the width firewall stated.

Current evidence: exhaustive L3, sampled L4, kernel attacks exhaustive at
L3-L5, and the image-consistency attack exhaustive at L4. The structural proof
survives hostile review after visible fixes. Remaining debt is
formal promotion: post-fix independent re-read and correction of any stale
status header.

### G2. Promote the inverse-Hankel sign law

Needed statement: for every `L` and `chiD`, the exact integer value of
`S(chiD,lambda)`, including sign, is the inverse-Hankel formula.

Current evidence: exact integer equality exhaustively at L3,L4,L5. Derivation
written. Missing: hostile line review and integration with the position-0 and
width-firewall statements.

### G3. Close the chiD=0 outer layer as a theorem

Needed statement: for every `L` and nonzero `(chiA,chiB)`, the constraint space
is exactly the initial coordinate box determined by interlaced height `r`, and
for every `chiH` the restricted sum obeys the constant/zero/signed geometric
law.

Current evidence: exhaustive L3-L8, 4,792,968 pairs, zero mismatches. The
valuation-triangular argument is written in mechanism form. Missing:
line-by-line rank proof, staircase elimination proof in theorem notation, and
hostile review.

### G4. Solve the joint chiD != 0 composition layer

Needed statement: for every `L`, `chiD`, `(chiA,chiB)`, and `chiH`, determine
exactly:

```text
rank of the linear constraint lambda(a) in Box(top(chiD)),
the restricted quadratic character sum of chiH.N(a),
and the inner inverse-Hankel sign interaction.
```

Current evidence: only partial finite decoding at L3, including the exact top1
rank rule and vacuous top2 consistency check. This is a central open algebraic
gap.

### G5. Prove the width-parametric piece coefficient theorem

Needed statement: for every `L`, witness block, digit mask, and position, the
coefficient is given by the top-anchored raw scores, zero contour, and
highest-digit dominance law.

Current evidence: direct exact enumeration L3-L7, 248 mask checks, zero
mismatches; symbolic probes through L12. Missing: hostile-reviewed general
proof, especially outside single-block masks.

### G6. Mechanize general piece coefficients in cylinder orbits

Needed statement: at arbitrary precision, closed-form support, magnitude, sign,
and zero conditions for the initial and inc piece coefficients on every character
in the relevant cylinder annihilator.

Current evidence: at L4 the finite initial rule and five-case inc magnitude/zero
rule reproduce all 1024 correct-orbit measure coefficients exactly. Missing:
general-`L` theorem and width-correct induction.

### G7. Prove the general annihilator orbit/backbone theorem

Needed statement: for every transition and cylinder center, the phased orbit sum
over the exact annihilator has a closed-form backbone/cancellation decomposition,
with normalization and sign determined explicitly.

Current evidence: at L4 the death-bias orbit has raw sum `2^47`, backbone size
64, each coefficient `2^41`; zero-mode enhancement families reproduce all 128
even-center phased orbit sums. Missing: general orbit theorem. Numerical orbit
matching is not enough, since four different size-10 position sets give the same
raw sum at L4.

### G8. Prove single-character support of digit marginals

Needed statement: for every relevant even fiber-active cylinder, all mixed digit
Walsh coefficients vanish, so the digit marginal is supported only on
`{0,chi_d}`.

Current evidence: 31/31 tested fiber-active even states at v1/v2, zero
exceptions. Missing: symbolic proof from the orbit coefficients. This is needed
both for exact half mass on nonaligned boundaries and for isolating the aligned
correction.

### G9. Prove the general digit-bias zero/sign law

Needed statement: a closed-form rule at every `(v,L)` for whether `chi_d` is
zero, and if nonzero its sign and magnitude, fiber-active refinement included.

Current evidence: precision-4 v1 law derived symbolically from the finite orbit
coefficients; raw `(A,D)=(2,4)` survivor identified and fiber-inactive. Missing:
general strip-pullback/unit-scale rule and all valuations.

### G10. Close the six-bit/death-rank automaton at general precision

Needed statements:

```text
the six-bit affine refinement law holds at every precision L -> L+1;
for mortal even nonzero-H states, death probability is exactly
2^(dim-4) when the obstruction system is consistent and 0 otherwise;
H=0 is either included or separately bounded.
```

Current evidence: exhaustive transition 3->4, all coefficient rows, negative
control effective; death-rank zero mismatches at precisions 3 and 4. Missing:
independent line-reviewed general-`L` proof and deep-boundary extension.

### G11. Prove the regeneration/base-graph counting theorem

Needed statement: for every `(v,L)`, regenerating parents are exactly the
`v`-fold strip-preimages of the completion-zero inverse-norm unit graph, every
parent has exactly eight death-positive lifts on one explicit affine coset, and
the resulting count recursion is closed.

Current evidence: inverse graph derived algebraically; exhaustive structural
validation L3-L7; count chain `8 -> 64 -> 512` at v1 through L5; strip-preimage
censuses exact at tested precisions; full affine strip-pullback of the lift
hyperplane exact at 664/664 rows; direction law decoded into the width-2
boundary case (proved by elimination) and the canonical `m>=3` case (derived,
confirmed at widths 3,4); lift constants exact at m=2,3,4. Missing: converse
automaton theorem, all-width proof including a closed `kappa`/flatness law,
m>=5 measurement, the precision-3 boundary-artifact explanation, and the
counting induction.

### G12. Prove general regeneration orthogonality and mass transport

Needed statement: at general width, every automaton-selected affine lift coset
is transverse to all biased digit-marginal characters of its parent cylinder:
the character support has zero intersection with the selected constraint
rowspace. Then parent mass ratios transport exactly.

Current evidence: at precision 4 every biased digit marginal in the transport
rows is the singleton `dd` character of magnitude `+-2^37`; transversality holds
in all rows; all 11 distinct parent rows transport exactly. This is a
one-character support theorem at one precision. Missing: general multi-character
annihilator statement, general-width transversality proof. Literal
kernel-membership selection is refuted: a character constant on the coset would
not cancel, and `dd`-constant cosets occur exactly when the parent `dd`
coefficient is zero. Literal equal-`dd` selection is likewise not universal.

### G13. Prove the general enhancement carrier and multiplicity recursion

Needed statement: at every `(v,L)`, zero-mode interference carriers produce
chain-mass ratio

```text
r_v = c_v/8^(v-1) = sum_{j=0}^{v-1} 8^-j,
```

with the correct signed class multiplicities and boundary injection branch.

Current evidence: exact precision-4 carrier sectors, center phases, ratio law at
128/128 even centers, finite class cancellation, the explicit point-mass
deletion table `(E,E^2,E^3)` over all chain classes, and the zero-center
plus-injection argument. Missing: all five links listed in Section 2.4 at
general `(v,L)`; the deletion mechanism is decoded, not proved to recur.

### G14. Classify death boundaries symbolically

Needed statement: for every death-positive state class, the exact affine normal
and right-hand side of its death boundary in `(h,a,b,d)` are known, including
which boundaries are aligned with `chi_d` and which are mixed.

Current evidence: precision-4 algebraic proof for the two aligned `B=2` states
and the immortal biased `B=0` class; finite rank certificates for the remaining
normals. Missing: general classification.

### G15. Prove the atom aggregation theorem

Needed statement: for every `(v,L)`, the sum of all digit-bias/boundary
alignment deviations equals exactly

```text
-2^-(5L+v+1)
```

in conditional within-stratum normalization.

Current evidence: end-to-end exact mechanism at transition 3->4 for v1 and exact
v2 accounting; the main-minus-atom arithmetic reproduces the exact ladder rows
through precision 7. All mass-ratio and Fourier facts are precision-4 cache
facts only; the width-5 data are automaton statements, not measure statements.
Missing: general proof. The finite normalizer `T=55*2^40` is not the essential
atom magnitude, since the correction is `-S/2`, but a general probabilistic form
still needs the corresponding mass law.

### G16. Prove the collapsed-birth lemma

Needed statement: for every `v`, under the exact finite-cylinder definition of
`B_v=A_{v,v}`,

```text
B_{v+1}=B_v-d(v,v),
```

including the fact that the source stratum at `L=v` contains deeper valuations
collapsed at the boundary.

Current evidence: five exact finite checks through q-length 7. Missing: general
proof. This is not a notational triviality.

### G17. Prove boundary control and countable additivity

Needed statement: finite inverse-limit cylinders are reduction-compatible, exact
valuation strata partition all mass except the zero-mass infinite-valuation
boundary, `H=0` contributes no hidden residue, and width-1/2 degeneracies do not
alter any positive-precision transition used in the summation.

Current evidence: finite localization only. Strip `K=1` fails structurally, so
it must be excluded or repaired explicitly rather than smoothed over.

### G18. Perform the summation only after G1-G17

Once L1-L4 stand universally, the summation is mechanical:

```text
d(v,L) = c_v 2^(-L-5v+2) - 2^(-(5L+v+1)),
B_{v+1}=B_v-d(v,v),
A_{v,infty}=B_v-sum_{L=v}^infinity d(v,L),
invlim(2)=sum_v 2^-(v+1)A_{v,infty}=9088/19685.
```

No part of this final algebra substitutes for the missing finite automaton and
spectrum theorems.

## 6. Negative-knowledge register

These are integrity constraints. Reintroducing any of them invalidates the proof
route.

### 6.1 Width dependence and finite-width artifacts

- No absolute-position decrement law exists for witness blocks A/B. Examples:
  B pos1 is decrement 1 at L4, vanishes at L5, unchanged at L6/L7; A pos2 is
  decrement 2 at L4, decrement 1 at L5, vanishes at L6, unchanged at L7.
- No strictly width-independent numerical law survives even after top anchoring:
  the top-row intercept is `wl` for B and `wl-1` for A.
- The L4 triangular reading of B was coincidence. L5 refutes it exactly.
- Vanishing is width- and parity-dependent: B has a zero only at odd L, A only
  at even L in the measured law.
- A width-independent vanishing classification is false. In the chiD=0 layer,
  `pnorm` vanishes on the constraint space exactly when `r>=L`; characters that
  vanish at one width can become nonzero when new digits enter.
- `(2,0)` is not intrinsically norm-killing. Its L3 vanishing is the finite-width
  case `r>=L`; at L4 it has balanced sign sums for high chiH.
- The inner-sum width firewall is mandatory: full-width inner sums and truncated
  outer witness width must not be mixed.

### 6.2 Refuted algebraic laws

- Top-position-only classification using q-position alone is dead. The correct
  witness constraint invariant is interlaced height `r=2t+b`.
- Additive digitwise decrement accumulation is dead. Highest-digit dominance is
  exact within one witness block; lower digits do not rescue a zero.
- Total-parity or weight-of-`chiH` sign laws are dead. In the restricted chiD=0
  staircase, the nondegenerate sign is exactly `(-1)^(chiH_(p-1))`.
- The narrow inner-sign hypothesis `one qmul digit xor linear terms` is dead.
  Affine constants are forced for chiD=3,6,7, and chiD=6,7 require the two-digit
  block `q1 xor q2`; even affine single-digit fits have minimum 4/16 mismatches.
- Naive extrapolation of the L3 pure-top linear term is dead. At L4/chiD=8,
  `q2 xor lx1` is exact while `q2 xor ly0` has 32/64 mismatches.
- The interference obstruction is exactly non-additivity of maxima. Any proof
  that sums independent lower-digit contributions repeats the refuted mistake.
- The inner support/magnitude box law has a mandatory exception: pure position-0
  characters (including the zero character) are nonzero on their exact cancelling
  class, not on the generic box support. Applying the generic box to them is
  false; this was a hostile-review catch, not a cosmetic edge case.
- The chiD=0 constraint space is homogeneous in the witness variables.
  Affine-translate explanations of the staircase law are unnecessary and
  misleading; lower witness digits do not perturb the constraint.

### 6.3 Orbit and measure negative knowledge

- Raw orbit-sum uniqueness fails: four size-10 free-position sets sum to `2^47`
  at precision 4. Numerical matching does not identify the annihilator.
- Pure H/D characters contribute net zero to both the death-bias orbit and the
  enhancement orbit. Interference characters are the mechanism.
- A-only characters net zero in the death-bias orbit; nonzero net enters through
  B-only and mixed A/B characters.
- The mass-enhancement orbit (`zeta=0`) and death digit-bias orbit (`zeta=e13`)
  are distinct. The shared enhancement carrier is a b0 sector; the digit-bias
  backbone is a b1 sector.
- The unphased backbone does not determine state-dependent signs. Center phases
  change cancellations and create the raw `(A,D)=(2,4)` survivor.
- The `(2,4)` survivor is fiber-inactive at v1. Quoting the sign rule without
  specifying raw cylinders versus fiber-active states is ambiguous.
- The cylinder denominator is not a pure power of two: `T=55*2^40`. A universal
  power-of-two normalizer pattern is false.
- Constant per-precision product propagation is dead: `(9/8)^2=81/64`, while the
  measured precision-4 ratio is `73/64`.
- Literal equal-`dd` selection is not universal, and literal kernel/annihilator
  membership of selected cosets is refuted: a character constant on the coset
  would survive, not cancel. The correct condition is transversality, zero
  intersection of the biased-character support with the selected constraint
  rowspace. `dd`-constant cosets occur precisely when the parent `dd`
  coefficient is zero.

### 6.4 Automaton and strip negative knowledge

- Vertical inheritance of death-positivity within fixed strata is refuted.
  Death-positivity is regenerated, while stripping preserves it along the
  diagonal `(v,L)->(v-1,L-1)`.
- The early fixed regeneration direction/constant laws do not generalize across
  width. The observational law `(A[v],1 xor B[v],A[v],1)` is exact at v1/L3 and
  v2/L4 but fails at v1/L4. This is now resolved structurally: the direction is
  genuinely width-dependent. At unit width `m=2` the `a`-coefficient is the
  complemented boundary obstruction `1+beta` (proved by Boolean elimination);
  at `m>=3` the canonical uncomplemented direction `(1,beta,alpha,alpha)` in
  physical `(dd,a,b,h)` order holds, derived algebraically and confirmed at
  widths 3,4. The lift constant carries further width dependence through shadow
  digits, with exact formulas at m=2,3,4 but no closed all-width `kappa` law.
  What remains unproved is the converse automaton theorem, the all-width
  derivation, and the counting induction. `m>=5` is unmeasured.
- One-regenerating-state-per-strip-fiber fails at v2: only 8 of 32 strip fibers
  are eligible. Eligibility is recursive down the strip tree.
- The statement "units `H=1 mod 4` have zero correction" is false generally.
  It is only a small-width truncation artifact; `H=5,A=1,B=0` has correction 16
  at L5.
- The naive scaled correction `(H^3 xor H)N(A,B)` is not the regeneration
  correction. The inverse-series correction `(H^{-1} xor H)N(A,B)` is required;
  the precision-7 negative control distinguishes them exactly.
- The old coefficient shortcut fails at stripped target K=2 by omitting
  `U_0 e_x`. The corrected coefficient repairs every tested cell.
- Target K=1 is genuinely degenerate: witness width zero, nonlinear obstruction,
  and non-product fibers. It is not a near miss.
- Stateless criticality is not certain automaton death. Some critical states
  have death probability exactly 1/2.
- Cross-precision marginal inconsistency was a false alarm. State marginals are
  cylinder-consistent; the factor `2^(v+1)` was conditional stratum
  normalization.
- The death-rank audit excludes the deep `H=0` boundary. Do not quote it there.
- Precision 3 has exceptional death-positive unit states outside the
  inverse-graph companion population: exactly 64 of the 128 death-positive unit
  states at L3 are boundary artifacts with death probability 1/4 and nonminimal
  fibers; the other 64 are inverse companions with death probability 1/2. At L4
  the population is clean (512/512 inverse companions). Width-3 rows therefore
  cannot be quoted as pure instances of the inverse-norm counting law.
- The width-2 regeneration `a`-coefficient `1+beta` is a genuine boundary
  obstruction coefficient, not an indexing mistake. Do not "correct" it to the
  canonical `m>=3` form.
- The packing convention matters: `verify_regeneration_law.py` packs its census
  pattern with bit1=`b`, bit2=`a`, while the physical digit order is
  `(dd,a,b,h)`. Integer normals quoted without the permutation are unreliable;
  only the textual equations are.

### 6.5 Scope negative knowledge

- `9088/19685` is not `9/20`. The exact separation from the large-`m`
  relaxation floor is `9088/19685 - 9/20 = 919/78740 > 0`, so the proved ladder
  would imply fixed `m=2` strictly exceeds the floor. The earlier fixed-`m=2`
  candidate `9/20` is retired by the exact ladder evidence. The proved `9/20`
  large-`m` floor is a different theorem (joint Fourier mixing as
  `m -> infinity`) and is not contradicted.
- Exact finite precision, even precision-4-exact end-to-end mechanism or
  precision-7 ladder agreement, is not an inverse-limit theorem.
- The entire result is inside the uniform-bit rank-one independent-covariance
  xor-digit model. No key recovery, plaintext recovery, deployed-scheme attack,
  standardized-scheme implication, or contradiction of standard lattice
  assumptions follows.

## 7. Exact checklist for theorem promotion

The conditional proof becomes unconditional only when every item below is true.
This checklist is deliberately strict.

1. **Inner core promoted.** Independent post-fix line review accepts the inner
   support/magnitude theorem, including the position-0 exception and width
   firewall. The inverse-Hankel sign law is either hostile-reviewed or bypassed
   by a proved cancellation theorem.
2. **Outer composition closed.** The chiD=0 coordinate cutoff and chiH
   sign-weighted law are proved line by line for general `L`; the joint
   chiD-nonzero rank/sign theorem is proved in closed form.
3. **Piece spectra closed.** The width-parametric A/B coefficient law, highest
   digit dominance, H/D controls, and initial/inc orbit coefficient rules are
   proved at general precision.
4. **Orbit bookkeeping closed.** Correct annihilator structure, normalization,
   backbone/cancellation decomposition, center phases, zero-mode carriers, and
   digit-bias orbit are proved for general `(v,L)`, not only transition 3->4.
5. **Digit marginals closed.** Single-character support, coefficient magnitude,
   zero/sign rule, and fiber-active restriction are proved symbolically.
6. **Automaton closed.** General-`L` six-bit refinement, death-rank classification,
   birth class, regeneration cosets, inverse-norm base-graph converse, and
   strip-tree counting recursion are proved and independently reviewed; the
   Lemmas S/E independent audit is explicitly recorded as done.
7. **Enhancement closed.** Chain-mass ratio `c_v/8^(v-1)`, spectral-neutrality
   transport, sign/multiplicity recursion, and boundary injection are proved at
   every `(v,L)`.
8. **Atom closed.** Death-boundary classification and signed deviation aggregate
   are proved to give exactly `-2^-(5L+v+1)` conditional at every `(v,L)`.
9. **Collapsed births closed.** The finite-cylinder equivalence and recurrence
   `B_{v+1}=B_v-d(v,v)` are proved for every valuation.
10. **Boundary closed.** H=0/infinite valuation, finite collapsed strata, target
    precision K=1/K=2 exceptions, the width-2 regeneration boundary law, the
    precision-3 exceptional death-positive artifact, cylinder compatibility,
    valuation weights, and countable additivity are written explicitly.
11. **Summation checked.** With the above universal inputs, the geometric series
    and collapsed-birth telescoping are recomputed independently and produce
    `A_1=95/248`, `A_2=6791/15872`, deep limits, and total `9088/19685`.
12. **Hostile end-to-end review.** A reviewer must attack the final assembled
    proof line by line, including negative controls. Only after that review may
    the words "conditional candidate" be removed.

Until every item is complete, the correct statement remains:

```text
unitlim(2)=16/31 is proved;
the nonunit ladder is open;
invlim(2)=9088/19685 is sharp finite evidence conditioned on L1-L4,
not a theorem.
```
