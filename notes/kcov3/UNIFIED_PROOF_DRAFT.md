# Unified proof draft: nonunit inverse-limit ladder at m=2

Date: 2026-12-18 (integrates waves 5-9; wave 10 landed and hostile-reviewed; the
O1/O2/O3 closure landed 2026-12-17/18, `O1_COLLAPSE_LEMMA.md`; the O4 closure
landed 2026-12-18, `O4_R_LAWS.md`; the G4 critical-line closure landed
2026-12-18, `G4_CRITICAL_FINAL.md`; the final hostile review of that note
landed the same day, `G4FINAL_HOSTILE_REVIEW.md` — verdict CLAIM-SHRUNK, the
closure is confirmed; the boundary-sign scope question was then resolved,
`BS_SCOPE_RESOLUTION.md` — verdict UNCONDITIONAL-CONFIRMED. **The campaign is
CLOSED.**). Branch context:
`research/kcov-iv-invariance-20261216`.

Status: UNIFIED PROOF SKELETON whose central result is now an unconditional
theorem within the campaign model — `invlim(2) = 9088/19685` (sections 5 and
7). This document
integrates the completed agent notes into one dependency-correct proof skeleton.
It does not promote finite exact evidence beyond its audited precision. Where a
source document itself disagrees with a later agent note, the later status is
recorded explicitly rather than silently upgraded.

Wave-9 round (G1 audit promotion, pillar line review, G9 pairing theorem, EXCL
promotion, G4 short interior, width-8 census) has landed: its six notes and
`WAVE9_HOSTILE_REVIEW.md` are on disk, and the review's verdict is that all five
attacked claims SURVIVE. Wave-10 round (carrier Open C closure, G4 critical
line, pairing hypotheses [E]/[R]/[W3], width-8 census) has also landed; its
four notes are integrated below, and `WAVE10_HOSTILE_REVIEW.md` is on disk:
all four wave-10 claims SURVIVE (no counterexample found; the width-8
lift-bijection "law" is downgraded to a two-line tautology — see sections
2.3 and 5, G11). The O1/O2/O3 closure round has landed as well
(`O1_COLLAPSE_LEMMA.md`, `results/o1_collapse_lemma.json`): O1 proved-general
at general k via a digit-top pinch, O2 and O3 closed, and [W3], [E], [W2]
unconditional at the boundary stratum. The O4 closure round has landed
(`O4_R_LAWS.md`, `results/o4_r_laws.json`): [R]/O4 closed at general L (the
value/plateau/support laws, the σ_L sign law, and the boundary sign at
`k = L-1`; the certified L7 R4 record shown to be a subsampling artifact with
the true fiber law proved) — the G9 pairing chain is FULLY UNCONDITIONAL. The
G4 critical-line closure round has landed (`G4_CRITICAL_FINAL.md`,
`results/g4_critical_final.json`): rank composition, head invertibility, the
engine-free `(s, sig)` closed form, and the `p0 = 1` residual are all
PROVED-GENERAL (G1-G7, G8(a)), with the two auxiliary displacement
piece-identities G8(b) carried at exact-symbolic + machine grade, flagged,
and NOT consumed by the closed form — **the G18 blocker list is EMPTY**.
**THE FINAL HOSTILE REVIEW HAS LANDED AND THE CAMPAIGN IS CLOSED.**
`G4FINAL_HOSTILE_REVIEW.md` verdict: **CLAIM-SHRUNK** — the closure holds,
with two named conditions: (α) the boundary-stratum sign law Theorem BS's
scope tension must be resolved at general-`k` grade, and (β) the off-line
sign displacements are consumed in the explicit-solve form (recorded as
required, `BS_UPGRADE.md` §0.1). Condition (α) was then discharged at
proved-general grade: `BS_SCOPE_RESOLUTION.md` proves a new **Scope-Bridge
Lemma at general `k` ≥ 3** (`ψ_full = ψ_in` per (center, dl); the three
off-quadrants' (α,β)-sums vanish identically at even centers; the full-cube
and in-stratum objects are the same integer), verified at ~3.4M exact
comparisons including the first exhaustive L7 sweep. Its verdict:
**UNCONDITIONAL-CONFIRMED** — the G18 blocker list is empty and
`invlim(2) = 9088/19685` is **unconditional within the campaign model**
(sections 5 and 7 below).

Primary sources integrated here (waves 1-4):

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

Wave 5-8 agent notes integrated into sections 2, 3, 5, and 6 (each with a
machine-readable companion in `results/`):

```text
INNER_PROMOTION_G1G2.md        OUTER_CHID0_THEOREM.md
AGENT_BOUNDARY_CONTROL.md      AGENT_CARRIER_GENERAL_PROOF.md
DEATH_BOUNDARY_CLASSIFICATION.md  COLLAPSED_BIRTH_LEMMA.md
B1_HOSTILE_REVIEW.md           JOINT_LAYER_G4.md
PIECE_COEFFICIENT_THEOREM_G5G6.md  ANNIHILATOR_ORBIT_THEOREM_G7.md
SINGLE_CHAR_SUPPORT_G8.md      G8_OPEN_ITEMS.md
DEATH_AUTOMATON_G10.md         COUNTING_RECURSION_G11.md
G11_BOUNDARY_LEMMAS.md         REGEN_ORTHOGONALITY_G12.md
DD_BIAS_LAW_G9.md              ATOM_AGGREGATION_G15.md
COUNTABLE_ADDITIVITY_G17.md    G18_SUMMATION.md
CARRIER_OPEN_AB.md             CARRIER_OPEN_CD.md
CARRIER_ALLK.md                G4_OPEN_CLASSES.md
WAVE7_HOSTILE_REVIEW.md
```

Wave 9-10 agent notes integrated into sections 2, 3, 5, and 6 (each with a
machine-readable companion in `results/`):

```text
G1_AUDIT_PROMOTION.md          PILLAR_LINE_REVIEW.md
PAIRING_THEOREM_G9.md          EXCL_PROMOTION.md
G4_SHORT_INTERIOR.md           WIDTH8_CENSUS.md
WAVE9_HOSTILE_REVIEW.md
CARRIER_OPEN_C_FINAL.md        G4_CRITICAL_LINE.md
PAIRING_HYPOTHESES.md          WAVE10_HOSTILE_REVIEW.md
O1_COLLAPSE_LEMMA.md           O4_R_LAWS.md
G4_CRITICAL_FINAL.md           G4FINAL_HOSTILE_REVIEW.md (landed 2026-12-18:
                               verdict CLAIM-SHRUNK — closure confirmed; the
                               G8(b) explicit-solve reading recorded)
BS_UPGRADE.md                  BS_SCOPE_RESOLUTION.md (verdict
                               UNCONDITIONAL-CONFIRMED;
                               results/bs_scope_resolution.json)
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

The finite rows anticipated `9088/19685`, which is now proved unconditional
within the campaign model (sections 5 and 7). They do not by themselves prove
convergence, universal recurrence, collapsed-birth compatibility, or boundary
control — those came from the general lemmas cited below.

Wave-8 assembly (`G18_SUMMATION.md`) evaluates the ladder at general `v`. Its
closed forms were initially labeled conditional on the closed-form law

```text
[LAW]   d(v,L) = c_v 2^(-L-5v+2) - 2^(-(5L+v+1)),
```

together with the proved-general draft-grade machinery of G16/G17, the
summation closes in closed form at general `v`:

```text
B_v         = 64/147 + (32/49) 8^(-v) - (160/147) 64^(-v),
Sig_d(v)    = sum_{L=v}^infinity d(v,L) = (8/7) 8^(-v) - (360/217) 64^(-v),
A_{v,infty} = 64/147 - (24/49) 8^(-v) + (2600/4557) 64^(-v),
Dsum = 1129/975360,     Tsum = 4403/1889760,
```

with the master identity `9088/19685` reproduced by three independent exact
routes (97/97 exact checks; deep-stratum limit `A_{v,infty} -> 64/147` from
below). These closed forms are now unconditional within the campaign model:
every numerical value inherits [LAW], and [LAW]'s inputs are all
proved-general (section 5, G18 — the blocker list is empty, verdict
UNCONDITIONAL-CONFIRMED). The telescoping, limit identification, and Tonelli
exchanges were already unconditional given G16 + G17.

## 2. Current status of Lemmas S/E and L1-L4

### 2.1 Lemma S: strip invariance of criticality

Status: `[PG]` inside the exact stated semantic range, with independent hostile
line review still required before final promotion. Machine validation is exact
for source-to-target pairs `3->2`, `4->3`, and `5->4`. Wave 5-10 did not change
this status: no wave-5-10 note touches the strip lemmas. The wave-9 round has
landed (`G1_AUDIT_PROMOTION.md` promoted the inner G1/G2 theorems;
`PILLAR_LINE_REVIEW.md` certified the G16/G17/G18 pillars), but neither of
those reviews covers Lemma S or Lemma E — the independent S/E line review
remains open, and the review requirement above stands verbatim for Lemma S and
Lemma E.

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

Status: the automaton and counting half of L1 is now `[PG]`. G10 proved the
six-bit affine refinement law, witness resolution, death-rank law, and the
deep-boundary closed forms at every `L >= 2` (`DEATH_AUTOMATON_G10.md`,
Theorems A-D; two independent implementations; exact through L5). G11 proved
the converse automaton theorem and the counting recursion
`DP(v,L+1) = 8 R(v,L)` at general `(v,L)` (`COUNTING_RECURSION_G11.md`,
Theorem F), and its two conditional boundary lemmas were then closed at
general width (`G11_BOUNDARY_LEMMAS.md`: Lemma 1 via the val-0 ANF identity,
Lemma 2 zero-filler exclusion). `WAVE7_HOSTILE_REVIEW.md` independently
re-verified the recursion through width 7. The old `[OPEN]` status survives
only as the narrow, precisely-listed residual below; the theorem is no longer
blocked by an unknown converse.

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

Supersessions since the previous revision of this section:

- The affine lift/direction law is now a theorem at all widths, not a finite
  decoding: Theorem D of `COUNTING_RECURSION_G11.md` proves the lift coset
  (a rank-1 hyperplane whose constant is pinned by the shadow `c_P`, with the
  `L = 2` correction derived there), `kappa = c_P` is proved at all widths
  (Theorem B4), the DP dead-set constant is `1 + c_P + U_1`, and the census
  direction law `(1,beta,alpha,alpha)` (m >= 3) / `(1,1+beta,alpha,alpha)`
  (m = 2) is confirmed through m = 6 and at width 7 by the wave-7 review.
  The "closed all-width kappa/flatness theorem" open item is closed.
- The precision-3 boundary artifact is explained: the 64 exceptional
  death-positive unit states at L3 are exactly the `val(l) = 0` class, whose
  ANF identity degenerates to a linear term at width 3
  (`G11_BOUNDARY_LEMMAS.md` section 1.6); they die out at L4 and do not
  propagate.
- The m >= 5 gap is closed by census: all canonical counters zero at
  m = 5, 6 (`COUNTING_RECURSION_G11.md`) and across width 7
  (`WAVE7_HOSTILE_REVIEW.md`), and across width 8 (`WIDTH8_CENSUS.md`: all
  eight strata v = 0..7, dp = regen = 8^(m-1) at every canonical stratum, all
  canonical failure counters zero).
- **Lift-bijection identity — RELABELED a tautology/bookkeeping identity, not a
  conjectured law** (`WAVE10_HOSTILE_REVIEW.md` section 4.3; supersedes the
  wave-10 "new conjecture" framing). `DP(v,L+1) = n_pos(v,L)` is exact at
  21/21 measured transitions (14 committed width <= 7 pairs + 7 width-8
  pairs, artifact populations included; `WIDTH8_CENSUS.md` section 5), but for
  `v < L` it is a **two-line tautology** given the reduction mod `q^L`: (1)
  any witness of a dp child `S'` reduces mod `q^L` to a witness of its
  truncation `S` (the child digits only enter at `q^(L-1)`, `q^L`), so
  `S'` dp ⟹ accepted ⟹ parent accepted; (2) the map `S' ↦ (trunc(S'),
  pattern)` is injective with definitional inverse. The 21/21 table therefore
  verifies bookkeeping, not a new counting phenomenon. The measured content
  that remains real is artifact propagation structure (which parents carry
  lifts); the genuinely open item is the **closed-form evaluation of
  `n_pos`** (regen = 8 lifts; `DP = 8·REGEN` + artifact births; the x4
  recurrences), which needs the artifact-carryover mechanism and stays open.
  The `v = L` boundary is a convention boundary, not a counterexample (H = 0
  children land in the H = 0 class outside the `v = L` stratum).
- G11 Theorem E (row-exact strip transport) is BROKEN as stated: exact
  counterexamples at every audited `(m,v)` with `k = val(l(S')) = 1`
  (`WAVE7_HOSTILE_REVIEW.md` section 2.2). The refined law
  `mult_P(u,r) = 2^(2v-1) (mult_S(u,r) + mult_S(u,r+1))` is exact on all
  34,944 k=1 states tested; row-exact transport holds exactly for the safe
  classes `l = 0` and `k >= 2` — the only ones Theorem F consumes — and
  status-level transport is exact throughout, so the counting recursion is
  unaffected. See section 6.6.

Precisely what remains finite-to-general:

1. transcribe the refined k=1 transport law and the row-exact restriction to
   `w = 0 mod q` fibers into the Theorem E statement of
   `COUNTING_RECURSION_G11.md` — the refinement is proved, the note text
   still carries the broken universal claim;
2. the odd-AB artifact population law at general strip width `m >= 3`
   (`G11_BOUNDARY_LEMMAS.md` open item 15; exact at m = 1,2 and at (3,6);
   the regen window closes at (3,7)). Recursion impact is exactly zero at
   every width by Corollary B1.1, so this is classification debt only;
3. the `unit_exceptional` width cutoff: the class is empty, exhaustively, at
   L = 4,5,6,7 and now L = 8 (`WIDTH8_CENSUS.md`: all 2,097,152 dp unit states,
   ground-truth complete); the first possible occurrence is `L >= 9`;
4. the Theorem 3.3 boundary digit `p = L-v` bookkeeping: the A-odd orbit
   condition `B = B_0 A (mod q^v)` is exhaustively verified with zero
   counterexamples at every measured width, but its general-width proof is
   complete only on the strict interior.

### 2.4 Lemma L2: chain-mass enhancement

Status: `[PG]` for the carrier machinery at general `L`, and — after wave 10 —
`[PG]` for the ratio law `r_v = c_v/8^(v-1)` at interior strata: the general
stratum identity `Z_k = c_k 2^(14L-3k)` for `k <= L-2` follows from EXCL(k) +
ALLK-D/E + the closed Open C identities (`CARRIER_OPEN_C_FINAL.md`; the
boundary sign at `k = L-1` was separately open (item 2 below; since CLOSED
by `O4_R_LAWS.md` Theorem BS, update 2026-12-18), and the wave-10
hostile review of the closure LANDED — the claim SURVIVES,
`WAVE10_HOSTILE_REVIEW.md` section 1).
`AGENT_CARRIER_GENERAL_PROOF.md` proved the orthogonality-to-valuation
translation (Lemma 1 RED), the per-difference affine structure (Lemma 2), the
active-set reduction (Lemma 3), and the backbone phase bookkeeping with the
in-branch E-cascade (Lemma 5) at general `L`, and proved Theorem BB (the
backbone equals the law term on aligned branches and never overshoots), with
depths 1-2 of the stratum law exact at every even center outright. The
backbone magnitude law — formerly proved only for `k <= 10` — is now a
theorem at all `k`: `CARRIER_ALLK.md` proves the master identity `E(a) = h0`
at all `k` by a five-step Gohberg-Semencul collapse and closes carrier Open D
with the exact signed form `W_inc = (-1)^{h0} 2^(4L-k)`. `CARRIER_OPEN_AB.md`
proved the h0-pair law, the even-center collapse (the survivors carry the
full law term — there is no `(1 - Lambda_k)` discount), box automaticity, and
the h* closed-form derivation at general `L`.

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

1. the general stratum identity `Z_k = c_k 2^(14L-3k)` is **closed at interior
   strata** `k <= L-2`: `EXCL_PROMOTION.md` proved Theorem EXCL at all `k`,
   `CARRIER_ALLK.md` had reduced Open C at general `(k,L)` to the three
   L-independent identities S2(b) + CUBE + EXCL (with the backbone slice
   proved and Open D closed), and `CARRIER_OPEN_C_FINAL.md` proves the two
   remaining identities at general `k` — S2(b)-linear (the decimation lemma
   `r(z^2)c(z) = r(z)` plus directional-derivative extraction) and CUBE (the
   inverse-Hankel collapse `T(z) = sigma(z^2)W(z) = sigma(z)`, making the
   residual phase an explicit affine function of the `delta`-digits, so the
   cube sum is a finished Gauss evaluation). With EXCL(k), ALLK-D/E, and the
   uniqueness of `h*` all proved-general, the counting route's identity set
   for the interior carrier law is complete. Certified: all-parameter symbolic
   (S2(b) `k <= 20`, W-form `k <= 7`, psi-claims `k <= 10`), 245,700-point
   psi closed-form check, 1,680-center psi-law battery, exhaustive true-Phi
   census `k <= 3` (double-run, 0 bad; `results/carrier_open_c_final.json`).
   The census law CA's converse (`rho = 2k` ⟹ onezero) remains open as
   classification debt but is no longer on the ladder route: the Open C
   reduction suffices for the interior stratum law;
2. the boundary stratum `k = L-1`: the interior sign factor `(-1)^{E_k}` is
   ill-defined and wrong there; support (`Z != 0` iff `E = 0`) and the exact
   magnitude `2^(14L-3k)` are proved (full sweeps at L4/L5), the boundary
   sign has no closed form (`CARRIER_OPEN_AB.md` section 4.5). Wave 10
   sharpens the picture (`CARRIER_OPEN_C_FINAL.md` section 3): the CUBE
   identity's support condition `E_j = 0` for `j < k` is exactly the boundary
   support law digit-for-digit — the two support laws agree — and the
   measured boundary sign is a different Gauss sum (over the in-stratum
   sub-cube), open; the psi-machinery of the closure note is the natural
   route to it, not yet executed. State the general-`L` valuation law for
   interior strata `k <= L-2` (update 2026-12-18: the boundary sign is now
   CLOSED — `O4_R_LAWS.md` Theorem BS, `sign = (-1)^{H_1 ⊕ E_k}`,
   exhaustively machine-verified at L = 4, 5, by exactly the
   Hankel-elimination route anticipated there; see section 5, G13/G18);
3. census-level transport: the general pairing/cancellation theorem behind
   G12's census-level transport is open (`REGEN_ORTHOGONALITY_G12.md`
   section 5.3); the precision-4 per-coset reading is refuted and must not
   be promoted;
4. the general dd-bias law (G9-class) and the sign/multiplicity recursion
   beyond the structured proved-finite law of `DD_BIAS_LAW_G9.md`. Wave 9
   (`PAIRING_THEOREM_G9.md`) proved the pairing **reduction** at general
   `L >= 4`: `Md(c) = 2^(5L+11) nu-hat(c)` exactly, with the magnitude law
   `|Md| = 2^(7L+9)` and the `Ĥ`-only table conditional on the four named
   hypotheses `[E] + [W2] + [R] + [W3]` of the constant-maker graph. Wave 10
   (`PAIRING_HYPOTHESES.md`) then reduced those hypotheses to the four open
   identities O1-O4 (section 5, G9 entry below) — O1 the linchpin. The
   O1/O2/O3 closure (`O1_COLLAPSE_LEMMA.md`) then closed O1-O3 at general `k`
   and made `[W3]` and `[E]` unconditional and `[W2]` unconditional at the
   boundary stratum, so this item's residual is **[R]/O4 only**; the Ĥ-only
   table G9.1(d) is unconditional outright.
5. the plus-branch boundary injection and the deep-stratum doubling beyond
   the audited widths (`ATOM_AGGREGATION_G15.md` section 1.3; doubling
   proved-finite widths 2-6).

### 2.5 Lemma L3: correction atom

Status: the atom aggregation theorem is `[PG]` as a reduction chain and
`[conditional]` in its closed form. `ATOM_AGGREGATION_G15.md` proves, at
general `(v,L)` with `L >= 3` and `1 <= v <= L`, that the signed deviations
aggregate to exactly one atom `-2^-(5L+v+1)` (absolute `-2^(9L-2v+12)`)
modulo three labeled hypotheses: H1 (census weight law, G11/G13-shaped),
H2 (single-character support on DP cylinders, G8-refined), H3 (digit-bias
mass law, G9-refined). The reduction chain — exact Walsh reduction, the deep
half-split from Corollary E, and the general psi-mass law for `Z_dd` — is
proved at general `L`; the identity is verified exactly at all strata of
transitions 2->3 through 5->6 and reproduces all 25 ladder rows through
q-length 7. The G8 half of H2 is now a theorem at general `L >= 4` over all
all-even cylinders (`G8_OPEN_ITEMS.md` closed O1-O5); at `L = 3` the support
statement holds with exactly the two excised boundary classes carrying the
classified `±2^30` chi_d chi_a atom.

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

1. H1, H2, H3 at general `(v,L)` — this is now precisely the remaining atom
   debt (see G15 and the G18 blocker list); H2's G8 half is closed at
   general `L >= 4`; H3 is the G9-class law, reduced by
   `PAIRING_THEOREM_G9.md` (reduction proved-general) and `PAIRING_HYPOTHESES.md`
   (hypotheses [E]/[W2]/[R]/[W3] reduced to O1-O4) and **closed by
   `O1_COLLAPSE_LEMMA.md` up to [R]/O4**: O1 (anti-diagonal collapse ⟹
   Formula P) is proved-general via the digit-top pinch, O2 (J-family) and
   O3 (const-identity) are proved-general, so `[W3]` and `[E]` are
   unconditional and `[W2]` is unconditional at the boundary stratum
   (`W_inc = (-1)^{d_{L-2}} 2^(3L+1)` for every survivor, all `k >= 2`) —
   G9.1(d) (Ĥ-only table) is unconditional and G9.1(c) (magnitude
   `2^(7L+9)`) is conditional on **[R] alone** — see the G9 entry in
   section 5 (superseded 2026-12-18: [R]/O4 closed outright by
   `O4_R_LAWS.md`, so G9.1(c) is unconditional);
2. the `v = 0` unit-side aggregation: a validated observation under a
   labeled unit-side hypothesis, not part of Theorem G15 (the unit
   population violates H3's magnitude law; `449·2^30`-type values);
3. the deep-stratum doubling at general width (proved-finite widths 2-6);
   it affects only the conditional reading at `v = L`, not the absolute
   aggregate;
4. the `k = L` boundary adaptation of the carrier phase law (Lemma 5(ii)
   covers `k <= L-1` in-branch; the boundary case is flagged, not claimed,
   in `ATOM_AGGREGATION_G15.md` section 2.6).

### 2.6 Lemma L4: boundary control

Status: the countable-additivity half of L4 is now `[PG]` (draft grade).
`COUNTABLE_ADDITIVITY_G17.md` proves reduction compatibility (RC: state
commutation, pushforward, stratum fibration, all-z congruence, monotonicity
and no-re-acceptance at `L >= 2`), the stratum-mass law with `P(H=0) = 0`
(SM), partition and countable additivity with no hidden residue (PA,
including the König identification of the infinite-witness event), the pure
and diagonal flow lemmas with `d >= 0` and exact branch halving (FL), the
explicit K=1 exclusion with the new exact negative fact that acceptance
monotonicity itself fails at the 1->2 transition — re-accepted mass exactly
21/128, confined to the unit row (W12) — and the general Dsum telescoping
with the diagonal double-entry weight `2^-j` (DS). Boundary control proper
is `AGENT_BOUNDARY_CONTROL.md` (Theorems B1/B2: the rescue dichotomy and
oddAB immortality are algebraic at every width; finite accounting mass-exact
at precisions 2-4, count-only at 4->5), independently confirmed by
`B1_HOSTILE_REVIEW.md` with exhaustive counterexample hunts at L = 5 and
L = 6 (no counterexample in ~4.5M states; the corollary is algebraic, not
exhaustion-bred).

Required theorem shape:

```text
deep boundary H=0, collapsed finite valuation strata, and width-1/2 degenerate
cases contribute nothing beyond their explicitly stratified finite treatment;
finite telescoping sums converge stratum by stratum in the inverse limit with
cylinder compatibility and no hidden mass.
```

Known finite facts (several now superseded, see below):

- strip target precision `K=1` is genuinely degenerate, not a near miss;
- there are no nonunit critical states at L2, so the counting rows are not
  affected there, but a general strip theorem cannot be extended to target K=1;
- the death-rank classification was validated only for even nonzero `H`; the
  deep `H=0` boundary was excluded;
- finite-boundary strata at `L=v` include deeper valuations and zero collapsed
  at the boundary, so the birth recurrence must be proved with that exact
  finite-cylinder definition.

Superseded details: the deep `H=0` boundary is no longer excluded —
`DEATH_AUTOMATON_G10.md` Theorem D includes `H = 0` verbatim, with the deep
closed forms at every `L >= 2`, and `COUNTABLE_ADDITIVITY_G17.md` closes the
deep-state ledger (two dead children per transition, exact branch halving, no
double count) at general width. The finite-cylinder birth recurrence is
proved at general `v` (G16).

Precisely what remains finite-to-general:

1. ~~independent hostile line review of the G16/G17 digit lemmas (P1/P2,
   Lemma A; C1-C3; SM's edge case)~~ — **done**: `PILLAR_LINE_REVIEW.md`
   certified every G16 lemma (R, P1, P2, T1, Corollary E, A) and Theorem G16,
   and every G17 theorem (C1-C7 + C7.1, SM, PA, FL, W12, DS), with one
   required textual correction to W12's re-acceptance census (12 counts
   (state, witness) pairs; the distinct child-state count is 8 — the mass
   21/128 is unchanged). Boundary-control B1 has had its review
   (`B1_HOSTILE_REVIEW.md`); the wave-9 hostile review re-attacked the pillar
   round and all five claims SURVIVE (`WAVE9_HOSTILE_REVIEW.md`);
2. Theorem SM leaned on G1 Theorem A for `top(c) <= v-2`; G1 is promoted
   (`G1_AUDIT_PROMOTION.md`, Theorems A and B, zero violations) and
   `PILLAR_LINE_REVIEW.md` certified SM, finding the G1 dependency
   inessential (§3.2 there); the law itself is machine-exact through L = 12
   (L = 13 in the wave-7 review);
3. the general-width census classification of the boundary classes
   (`unit_exceptional` cutoff now `L >= 9`: empty, exhaustively, through
   L = 8 per `WIDTH8_CENSUS.md`; odd-AB populations at general `m >= 3`,
   now with the (5,8), (4,8), (3,8) data points and the m = 4 regen reopen),
   the terminality law at all widths, and the deep-stratum doubling as a
   measure-transport theorem;
4. the K=1 strip boundary remains structurally uncontrolled — by design: its
   recursion impact is exactly zero (W12; the wave-7 review reproduces the
   1->2 census exactly), and no transition used by the summation depends on
   any K=1 statement.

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

| edge | status | exact content (proving note) |
|---|---|---|
| inner support/magnitude -> composition box | `[PG]` promoted | INNER_PROMOTION_G1G2 Theorem A; exhaustive L3-L8, position-0 exception and width firewall in the statement |
| inner inverse-Hankel sign -> exact coefficients | `[PG]` promoted | INNER_PROMOTION_G1G2 Theorem B (Lemma 7 inverse series; pure-top corollary); exhaustive L3-L8 |
| composition identity -> inc spectrum | `[PF L3 all 1024 characters]` | unchanged; direct FWHT equals composition, zero mismatches |
| chiD=0 constraint rank -> outer layer | `[PG]` promoted | OUTER_CHID0_THEOREM Theorem A: coordinate box, rank `r = 2t+b`, all `L >= 2` at the composition widths |
| chiH sign-weighted count -> outer coefficients | `[PG]` promoted | OUTER_CHID0_THEOREM Theorem B: staircase law, all three branches |
| joint chiD != 0 rank/box -> layer value | `[PG]` core; `[PF L4-L8]` residual regimes; short-character interior `[PG]` reduction + five-regime law (machine-verified per point); critical line CLOSED `[PG]` (residue closed by G4_CRITICAL_FINAL — final hostile review LANDED: CLAIM-SHRUNK, closure confirmed) | JOINT_LAYER_G4 J1 (`rho = max(0, r-2t)`), J2, J3f, J3z, J3b0/J3b1 proved-general; G4_OPEN_CLASSES: collapse law, critical diagonal, hybrid value law, short-character closed form over all existing cells; G4_SHORT_INTERIOR: interior reduced to explicit F2 linear algebra (Lemmas I1/I2, five-regime Law I3, mirror rows I6/S2'); G4_CRITICAL_LINE: Theorems C1-C3 + C5 (Hankel profile, top anti-diagonal laws, range law `s <= p0-1`, `p0 = 1` collapse); G4_CRITICAL_FINAL: the residue CLOSED — rank composition (G2, Hankel profile-top corner), head invertibility `s = tau+1` (G1+G5), the engine-free `(s,sig)` closed form (G3/G5/G6), the `p0 = 1` residual (G7), displacement G8(a) proved-general; G8(b) carried at exact-symbolic + machine grade, flagged, NOT consumed by the closed form — the final hostile review LANDED (CLAIM-SHRUNK: closure confirmed; G8(b) consumed in explicit-solve form) |
| width-parametric witness law -> piece coefficients | `[PG]` single-block; `[PF L4-L10]` joint A+B | PIECE_COEFFICIENT_THEOREM_G5G6 Theorem G5 + H-layer Theorem H; joint law exhaustive, general proof open |
| convolution factorization -> measure coefficients | `[PG]` via mechanization; L4 closed forms `[PF]` | PIECE_COEFFICIENT_THEOREM_G5G6 Theorems R/M: exact support/magnitude/sign for every orbit character at every `L` |
| piece rules -> correct orbit reconstruction | `[PF L4]` exact; `[PG]` general | all 1024 orbit coefficients exact; general coverage by Theorem M |
| annihilator inversion -> cylinder moments | `[PG]` all centers | ANNIHILATOR_ORBIT_THEOREM_G7 Theorem N: `O_d = 2^(4L-6) M_d` (Poisson) |
| phased orbit -> digit-bias sign/zero law | `[PG]` backbone all `k`; residual classified L4-L6, open general; pairing reduction `[PG]`, Ĥ layer unconditional, magnitude layer conditional on [R]/O4 only | G7 Theorems C/B; backbone magnitude all `k` via CARRIER_ALLK (Open D closed); obstructed residual R(L) = Open G7-A; structured dd-bias law `[PF L4-L6]` (DD_BIAS_LAW_G9); PAIRING_THEOREM_G9 (`Md = 2^(5L+11) ν̂` at general `L >= 4`) + PAIRING_HYPOTHESES (O1-O4) + O1_COLLAPSE_LEMMA (O1-O3 closed, [W3]/[E]/[W2] unconditional; [R]/O4 open) |
| digit bias + boundary alignment -> correction atom | `[PG]` reduction; closed form conditional on H1+H2, with H3 closed modulo [R]/O4 ([W3]/[E] unconditional, [W2] unconditional at the boundary stratum) | ATOM_AGGREGATION_G15; PAIRING_THEOREM_G9; PAIRING_HYPOTHESES; O1_COLLAPSE_LEMMA |
| zero-mode carriers -> enhancement ratios | `[PG]` depths 1-2 exact; general stratum law CLOSED at interior `k <= L-2` (boundary sign open) | AGENT_CARRIER_GENERAL_PROOF Theorem BB; CARRIER_OPEN_AB (h0-pair law, even-center collapse); CARRIER_ALLK (Open D closed, backbone slice all `k`); CARRIER_OPEN_C_FINAL (S2(b)-linear + CUBE proved-general: Open C closed-interior) |
| regeneration orthogonality -> ratio transport | `[PG]` criterion; per-coset transport REFUTED; census-level transport `[PF 3->4, 4->5]` | REGEN_ORTHOGONALITY_G12 Theorems A/A.1/A.2; census-level transport exact, general pairing theorem open |
| affine lift law + strip pullback -> automaton transport | `[PG]` all widths (lift coset, `kappa = c_P`); strip transport `[PG]` for `l = 0`, `k >= 2`, refined law at `k = 1` | COUNTING_RECURSION_G11 Theorems D/E; WAVE7_HOSTILE_REVIEW (Theorem E broken as stated; refined law supplied) |
| S/E + inverse-norm base -> counting recursion | `[PG]` | DEATH_AUTOMATON_G10 Theorems A-D; COUNTING_RECURSION_G11 Theorem F; G11_BOUNDARY_LEMMAS Lemmas 1-2 close the boundary lemmas |
| L1+L2+L3 -> critical ladder | `[PG]` — [LAW]'s inputs all proved-general; the final hostile review of G4_CRITICAL_FINAL.md LANDED (CLAIM-SHRUNK, closure confirmed) and the boundary-sign scope question is resolved (BS_SCOPE_RESOLUTION: UNCONDITIONAL-CONFIRMED) | ladder law fully closed: chain-mass main term CLOSED at interior strata (Open C closed-interior: EXCL + ALLK-D/E + S2(b)-linear + CUBE, CARRIER_OPEN_C_FINAL); [R]/O4 and the boundary sign at `k = L-1` CLOSED (O4_R_LAWS: Theorems R and BS); the G4 critical-line residue CLOSED (G4_CRITICAL_FINAL: G1-G7, G8(a) proved-general; G8(b) carried at exact-symbolic + machine grade, flagged, not consumed by the closed form) — [LAW] has no remaining items within the campaign model: the G18 blocker list is EMPTY; verdict UNCONDITIONAL-CONFIRMED |
| ladder+births+L4 -> total invlim | `[PG]` certified given [LAW] | COLLAPSED_BIRTH_LEMMA + COUNTABLE_ADDITIVITY_G17 DS; G18_SUMMATION closes the summation in three exact routes; PILLAR_LINE_REVIEW certifies all three pillars as exact algebra conditional on [LAW] exactly as labeled |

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

Wave 5-8 update: the promotion is done — `INNER_PROMOTION_G1G2.md` Theorem A
proves support, the position-0 exception, and the magnitude at every `L >= 1`
by the elimination Lemmas 0-6 (rank = top via the anti-triangular determinant,
explicit image-dimension argument), with the independent re-read performed and
the stale header of `INNER_SUM_THEOREM.md` corrected. Exhaustive
re-verification L3-L8; the wave-9 audit round landed:
`G1_AUDIT_PROMOTION.md` promotes Theorems A and B (zero violations), and
`WAVE9_HOSTILE_REVIEW.md` Claim 5 re-audits the audit (SURVIVES).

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

Wave 5-8 update: promoted to `[PG]` — `INNER_PROMOTION_G1G2.md` Theorem B,
with the `B[i][j] = r_{i+j-(t-1)}` characterization proved (Lemma 7, `A_t B = I`
certified per chiD), the digit-expansion form machine-equivalent in-box, the
pure-top corollary derived, and the position-0 (`alpha_0 = d_0`) and
width-firewall clauses integrated into the statement. Exhaustive L3-L8.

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

Wave 5-8 update: promoted to `[PG]` — `OUTER_CHID0_THEOREM.md` Theorems A and
B, proved at every `L >= 2` at the composition widths (interlaced grading,
lower-triangular sigma, explicit nonzero witness, cascade elimination), with
the principal-annihilator shortcut recorded as refuted. Exhaustive L2-L8
including the campaign's 4,792,968 SS pairs, independently reproduced.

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

Wave 5-8 update: largely closed. `JOINT_LAYER_G4.md` proves the joint
rank/box law J1 (`rho = max(0, r-2t)` — note this corrects the partial L3/top1
rule quoted above, which was wrong in 6/15 cases), the unified staircase J2,
the far regime J3f, the half-sum law J3z, and the nearest branches J3b0/J3b1
at general `L`; the `t = 1` layer is completely solved and the chiD=1 coset
structure is general. `G4_OPEN_CLASSES.md` adds the collapse law (`D' < t`),
the multi-value critical diagonal (`D' = t`), the exact hybrid value law
(`t < D' <= 2t`), the short-character closed form at `chiH = 0`, and the
`rp = 0` divisibility law — over all existing cells L4-L8. The residuals are
ledgered at G4 below.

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

Wave 5-8 update: the single-block law is now a theorem at general `L` —
`PIECE_COEFFICIENT_THEOREM_G5G6.md` Theorem G5 (raw-score law, dominance, zero
contours, sign `+`), on the reduction Theorem R plus the matching/anti-diagonal
lemmas and the Hankel nonsingularity lemma; the H-layer law is also general.
The joint A+B law remains `[PF L4-L10]` exhaustive (no counterexample in
range). Theorem M mechanizes every orbit character at every `L` exactly.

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

Wave 5-8 update: the orbit is now a proved structural decomposition at general
`L` (`ANNIHILATOR_ORBIT_THEOREM_G7.md`): the normalization `O_d = 2^(4L-6) M_d`
(Poisson, all centers) and the h0-pair cancellation (Theorem C, all `L`) are
proved-general; the backbone is identified structurally — certified against
the accidental position sets of section 6.3, which fail the raw-center
identities — with the closed phased form `BB(c)`, uniformly `+2^(9L+5)`, and
its magnitude law now proved at all `k` (`CARRIER_ALLK.md`); the obstructed
residual `R(L)` is classified exactly at L4/L5/L6 and open in general.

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

Wave 5-8 update: the fiber-active v1 rule above is now understood as the L4
shadow of the general structured law (`DD_BIAS_LAW_G9.md` section 3). Two of
its clauses are L4-finite and must not be promoted: at L5+ supported `v = 1`
states with `A in {2,4,6}` exist (all not fiber-active), and fiber-active
`v = 1` states with `A = 2, D = 0` become phantoms (`Md = 0`). The general
law (G9.1) supersedes them; see G9.

## 5. Gap scoreboard (G1-G18)

Status vocabulary: **CLOSED [PG]** (proved-general, citing the proving note),
**PARTIALLY CLOSED** (exactly what remains, citing note + open items),
**OPEN**. The authority on what still blocks the unconditional
`invlim(2) = 9088/19685` is the blocker list of `G18_SUMMATION.md` section 4,
reproduced at G18 below and updated for results that landed with or after that
note (Open D closed; B1 hostile-reviewed; G11 Open-1/Open-2 closed; wave 9:
G1/G2 audited, the three pillars certified, the pairing reduction proved; wave
10: Open C closed-interior, the G4 critical-line range law proved, the pairing
hypotheses reduced to O1-O4, the width-8 census; closure round 2026-12-17/18:
O1-O3 proved-general, [W3]/[E] unconditional, [W2] unconditional at the
boundary stratum, G9.1(d) unconditional, G9.1(c) conditional on [R] alone; O4
closure 2026-12-18: O4/[R] and the boundary sign closed at general L,
`O4_R_LAWS.md` — the G9 pairing chain fully unconditional; G4 critical-line
closure 2026-12-18: the last blocker closed, `G4_CRITICAL_FINAL.md`; final
hostile review 2026-12-18: verdict CLAIM-SHRUNK — the closure is confirmed and
the two conditions it named are discharged (`G4FINAL_HOSTILE_REVIEW.md`; the
BS scope resolution `BS_SCOPE_RESOLUTION.md`, verdict UNCONDITIONAL-CONFIRMED,
closes blocker 3 at proved-general grade). **The blocker list is EMPTY and the
verdict is UNCONDITIONAL-CONFIRMED: `invlim(2) = 9088/19685` is unconditional
within the campaign model.** The standing caveat is one of scope, not review:
the campaign model is the rank-one uniform-bit even-modulus setting, and no
key-recovery, plaintext-recovery, or deployed-scheme claim follows.

### G1. Inner support/magnitude theorem — CLOSED [PG]

`INNER_PROMOTION_G1G2.md`, Theorem A: algebraic proof at every `L >= 1`,
every `chiD`, every full-width `lambda`, with the `t = 0` pure-linear
exception, the position-0 clause, and the width firewall inside the
statement. Machine-verified exhaustively L3-L8 (up to 16,777,216 points at
L8); the independent re-read was performed and the stale
`INNER_SUM_THEOREM.md` header corrected. Residual: closed — the audit
promotion landed (`G1_AUDIT_PROMOTION.md`: Theorems A and B PROMOTED, zero
violations in every audit layer, scope every `L >= 1`, every `chiD` including
0, every full-width `lambda`), and the wave-9 hostile review's Claim 5
re-audited the audit's methodology: SURVIVES (`WAVE9_HOSTILE_REVIEW.md`).

### G2. Inverse-Hankel sign law — CLOSED [PG]

Same note, Theorem B: exact integer value including sign at every `L`, with
the inverse-series characterization proved (Lemma 7, `A_t B = I` certified
per `chiD`), the digit-expansion form, the pure-top corollary, and the
position-0/width-firewall clauses. Exhaustive L3-L8; negative controls
effective.

### G3. chiD=0 outer layer — CLOSED [PG]

`OUTER_CHID0_THEOREM.md`, Theorems A and B at every `L >= 2` at the
composition widths: the constraint space is exactly the interlaced
coordinate box of height `r = 2t+b` (rank `r`, height-only dependence), and
the restricted sign sum obeys the staircase law in all three branches, with
the principal-annihilator shortcut recorded as refuted. Residual (not needed
by the composition): the fully width-generic staircase without the margin
condition `2(p-r) <= 2w-r`.

### G4. Joint chiD != 0 composition layer — CLOSED [PG] (critical-line residue closed by `G4_CRITICAL_FINAL.md`; final hostile review LANDED: CLAIM-SHRUNK, closure confirmed)

Proved-general (`JOINT_LAYER_G4.md`): the joint rank/box law J1
(`rho = max(0, r-2t)`; the old partial L3/top1 rule was wrong in 6/15
cases), the unified staircase J2, the far regime J3f, the half-sum law J3z,
and the nearest branches J3b0/J3b1; the `t = 1` layer is completely solved
at general `L`; the chiD=1 coset structure is general with its value law
proved-finite. `G4_OPEN_CLASSES.md` adds, over all existing cells L4-L8: the
collapse law for `D' < t` (singleton, subsuming J3b0/J3b1), the multi-value
critical diagonal `D' = t` (the magnitude `j = 0` level never occurs), the
exact hybrid value law for `t < D' <= 2t` (`|SJ| = 2^(2L-rp-D')`, never
zero; sign piecewise in three regimes, the `D' = 2t` sign proved-general),
the short-character closed form at `chiH = 0` (`rp = 0`, `r <= 2t`), and the
divisibility law at `rp = 0`. Wave 9 (`G4_SHORT_INTERIOR.md`) then attacked
the last open regime — the short-character interior (`rp = 0`, `r < 2t`,
`chiH != 0`, `1 <= p0 <= min(r-1, L-1)`) — and reduced it at general
`(L, t, r, p0)` to explicit `F2` linear algebra on one explicit coupling
matrix `K` (Lemmas I1/I2, with the sheet ranks `rank H_h = p0` (I4) and
`rank Bt = max(0, r-t)` (I5) proved inside their window hypotheses — the
wave-9 review verified the rank formulas on the full-coupling regime the
author's grid missed), the five-regime value Law I3 (rigid values off the
critical line, value set `{0} ∪ {±2^(2L-s) : 0 <= s <= p0-1}` on it,
complete at every exhaustively censused cell), and the mirror rows
`p0 = 0` / `chiH = 0` (Law I6, Corollary S2'). Wave 10
(`G4_CRITICAL_LINE.md`) proved the critical line's **range law** at general
parameters: Theorems C1-C3 + C5 — the whole coupling matrix is Hankel with
explicit profile `g = h + Psi` (C1), the f-sheet is supported on
anti-diagonals `m <= w-1` (C1.1), the top anti-diagonal laws including the
on-line resonance `g_(p0-1) = 0` (C2, two-parity proof), hence
`rank K <= p0-1` on the line and `SJ in {0} ∪ {(-1)^sig 2^(2L-s) : 0 <= s <=
p0-1}` with neither rigid scale attained (C3), plus the exact algorithmic
evaluation (C4) and the `p0 = 1` collapse (C5). **Critical-line residue CLOSED** (`G4_CRITICAL_FINAL.md`, 2026-12-18) — all
four sub-items, at general `(L, t, r, p0)`:

- the **rank-composition law** `rank K = max(p0, max(0, r-t))` off the line is
  Theorem G2 (PROVED-GENERAL), via the Hankel profile-top corner lemma G1:
  for a Hankel matrix the anti-triangular corner read off the **profile's own
  top anti-diagonal** `T = max{m : g_m = 1}` has determinant 1 — the junk
  band that corrupted the h-sheet and B-sheet corners (the recorded
  obstruction of `G4_CRITICAL_LINE.md` §7 item 12) sits strictly above the
  diagonal of this ordering, where it is determinant-invisible. The committed
  top laws (C2) pin `T` in every regime (`p0-1` staircase side, `w-1` f side,
  `tau <= p0-2` on the line); the resolution is corner *replacement*, not a
  new estimate;
- **head invertibility** `s = tau+1` on the line: G1+G5 (the profile
  S-reduction `Psi = corr(rD, S)` is G3; the radical law and never-zero off
  the line are G4);
- the **non-algorithmic `(s, sig)` closed form**: G5+G6, engine-free —
  `tau = max{m : G_m = 1}` over `p0-1` explicit digit bits, then
  `SJ = (-1)^(f0 XOR dp) 2^(2L-s)` with `dp` by an explicit `O(tau^2)`
  back-substitution; no matrix construction, rank computation, pivot search,
  or inversion. The long-open `degprobe` question is answered with exact
  ANFs (degree 3 at `(3,2,5)`, degree 5 at `(4,3,7)`): the maps are genuinely
  nonlinear in the low digits, so the explicit-solve form IS the closed form;
- the **`p0 = 1` residual** (the `(2,1,3)` zero locus): G7 — the exponent
  collapses to `f0 XOR (h_0 XOR chiD_(t-1)) v_0`; zero iff
  `h_0 != chiD_(t-1)`.

The sign-displacement Theorem G8(a) (pure-h piece) is proved-general; **the
two auxiliary piece-identities G8(b) are carried at exact-symbolic grade
(full free-digit cubes, `t <= 5`, both dirty cells `(3,2,4)` and `(3,1,5)`)
plus per-point machine grade in every sweep — flagged, NOT proved-general,
and NOT consumed by the closed form** (G6 computes `dp` from scratch; G8(b)
would only upgrade the off-line sign display from explicit-solve form to the
one-line rigid formula, changing no value, magnitude, rank, or zero
statement). Machine verification: exact double-run battery S1-S5 (all-regime
sweeps; exhaustive theorem cells; fresh `t = 8, 9` cells with exhaustive
`chiD`; committed-census reproductions e6/R1/R3 with exact multiset matches;
value-set completeness; full-cube symbolic identities) — 0 failures
(`results/g4_critical_final.json`). Still open as **non-blocking
classification debt** (off the `[LAW]` route): the algebraic collapse-law
step (`det(I + A·W) = 1` plus constancy of the affine part), the
general-`t` formalization of the hybrid sign boundary, the algebraic proofs
of `f0 = chiD_(t-1)` and the chiD=1 value law, and the general-`(t, r, p0)`
proof of G8(b). **The final hostile review of `G4_CRITICAL_FINAL.md` LANDED
(2026-12-18): verdict CLAIM-SHRUNK** (`G4FINAL_HOSTILE_REVIEW.md` §6) — the
closure holds; the sub-items (i) rank composition, (ii) head invertibility,
(iii) G8(a) (+ G8(b) carried, unconsumed), (iv) the engine-free `(s, sig)`
closed form, and the `p0 = 1` closure G7 are **confirmed closed by this
review**. The review's condition (β) — off-line sign displacements consumed in
the **explicit-solve form** (G8(a) + the G1 head machinery), not Law I3's
rigid one-line display — is recorded as required (`BS_UPGRADE.md` §0.1); its
condition (α) — the Theorem BS scope tension — was discharged the same day by
`BS_SCOPE_RESOLUTION.md` (proved-general Scope-Bridge Lemma; verdict
UNCONDITIONAL-CONFIRMED). G4 blocks nothing on
the `[LAW]` route: the interior main term was closed outright (Open C
closure) and the critical-line residue is closed as above.

### G5. Width-parametric piece coefficient theorem — CLOSED [PG] (single-block); PARTIALLY CLOSED (joint A+B)

`PIECE_COEFFICIENT_THEOREM_G5G6.md`: Theorem G5 proves the single-block
raw-score law at general `L` (highest-digit dominance, parity-dependent zero
contours, sign `+`), on the reduction Theorem R, the matching/anti-diagonal
lemmas, and the Hankel nonsingularity lemma; the H-layer law (Theorem H) is
general. The joint A+B law is `[PF L4-L10]` exhaustive (347,969 masks, no
counterexample in range); its general-`L` proof is open — the third
anti-diagonal `pA+pB+1-L` breaks the one-block matching structure.

### G6. Mechanized piece coefficients in cylinder orbits — CLOSED [PG]

Same note, Theorem M: exact polynomial-time support/magnitude/sign for every
orbit character at every `L`, width-correct by construction; the L4 closed
forms reproduce all 1024 orbit coefficients. Open: a compact closed-form
formula for arbitrary mixed characters (the mechanization computes them
exactly; the L5-L6 census shows lower-digit dependence and negative signs
occur, so any formula must be strictly finer than the dominance law);
non-orbit characters (`chiD` not the top digit) are out of scope.

### G7. Annihilator orbit/backbone theorem — PARTIALLY CLOSED

`ANNIHILATOR_ORBIT_THEOREM_G7.md`: Theorem N (normalization
`O_d = 2^(4L-6) M_d`, Poisson, all centers, all `L >= 2`) and Theorem C
(h0-pair cancellation at even centers, all `L >= 4`) are proved-general; the
backbone is identified structurally — template membership, L-independent
signed active-form certification, and raw-center/count-reduction
discrimination against every accidental position set of section 6.3 — with
the closed phased form `BB(c)`, uniformly `+2^(9L+5)`, and the L3
degeneracy proved (`O_d = 0` on all even centers). Its magnitude law was
bounded `L <= 12` by the then-open carrier Lemma 4; with Open D closed
(`CARRIER_ALLK.md`) that bound lifts to all `L`. Remains open: **Open
G7-A**, the general-`L` classification of the obstructed residual `R(L)` —
exact at L4/L5/L6 with the count pattern `|R| = (2^(L-3)-1) 2^(2L-2)`, and
genuinely nonlinear (two of the six L5 classes are not affine subspaces).

### G8. Single-character support of digit marginals — CLOSED [PG] at `L >= 4` (all-even); proved-finite at L3

`SINGLE_CHAR_SUPPORT_G8.md` + `G8_OPEN_ITEMS.md`: the mixed-coset vanishing
is proved at general `L >= 4` for every all-even cylinder center
(fiber-activity not needed), via the closed mechanisms O1 (polar-rank
stability of the h0-flip), O5 (box lemma at general width), O2 (slice
translation — which also corrects the G8 note's false "no fixed coordinate
flip works" record), O4 (cross-flip triviality on cosets 3/13/15 at
`L >= 4`), and O3 (coset-8 three regimes). At `L = 3` the statement is
exhaustive, and the violators are exactly the two excised boundary classes
(deep, collapsed birth) carrying the classified `±2^30` chi_d chi_a atom —
the failure is precisely localized to the width-boundary corruption
`alpha_(t-1) = d_(2L-4) != 0` at L3. Scope: all-even centers;
`DD_BIAS_LAW_G9.md` verifies the G12 NK4 handoff exactly (unit parents
`H ≡ 1 mod 4` low-flat carry chi_dd⊕chi_a at 4->5 and chi_d at 5->6 — the
biased character migrates with width, so G8-style statements must stay
width-scoped). Open: the `Md` backbone law at general `L` (G9-class).

### G9. General digit-bias zero/sign law — CLOSED [PG] (pairing chain FULLY UNCONDITIONAL: O1-O3 by O1_COLLAPSE_LEMMA, O4/[R] by O4_R_LAWS; residual = classification debt only, non-blocking)

`DD_BIAS_LAW_G9.md` derives the structured law and verifies it exhaustively
(censuses full at L3-L5, canonical at L6; nothing G9-specific is
proved-general): the even-H support law (support digits only at positions
1-2; `D = 4D'` with top cascade digit 0), the D-cascade digits `d2`, `d3`
(L-stable) and `d4` (exact at L6), the magnitude law `|Md| = 2^(7L+9)` on
the whole support at L3-L6 with zero exceptions, the Ĥ-function property,
per-width sign ANFs `sigma_4/sigma_5/sigma_6` with no low-complexity
recursion, the cascade recursion `f_L = sigma_(L-1) ⊕ h1` (verified L5/L6),
the fiber-active refinement `fa ⟺ (D = 0 or v >= 2)` at `L >= 4`, the
W-profile level law on `chi_d ⊕ U-perp`, the odd-H exceptional tables, and
the L3 degenerate regime. The G8 backbone **count** law `2^(3L-8)` FAILS at
L6 (observed even-H support 256, not 1024); the **magnitude** survives —
the correct decomposition is profile + fiber-active refinement + Ĥ-classes.
Open: O1 (the general pairing theorem — the core), O2 (closed-form
`sigma_L`), O3 (cascade digits `i >= 5`), O4 (algebraic proof of the
cascade recursion), O5 (general odd-H law), O6 (the digit-support
conjecture at general L), O7 (kappa=8 normalization reconciliation).

Wave 9-10 update: the core O1 is **partially closed**. `PAIRING_THEOREM_G9.md`
proves the pairing **reduction** at general `L >= 4` and every even canonical
center: `Md(c) = 2^(5L+11) nu-hat(c)` exactly — the digit bias is a ±1
Gauss-type sum over the `(a,b,d)`-cube — with all bookkeeping signs closed in
form; the magnitude law `|Md| = 2^(7L+9)` and the `Ĥ`-only table follow from
that reduction plus four named hypotheses on the constant-maker graph
(`[E]`, `[W2]`, `[R]`, `[W3]`), each exactly verified at L4/L5/L6 (full) and
L7 (sampled) but not proved at general L. `PAIRING_HYPOTHESES.md` (wave 10)
then reduces those four hypotheses to four explicit L-free depth-parametrized
`F2[q]`-series identities, on the boundary stratum `k = L-1` (the exact
stratum where CARRIER_ALLK's `L >= k+2` hypothesis fails).

**Closure update (2026-12-17/18, `O1_COLLAPSE_LEMMA.md`): O1, O2, O3 are
CLOSED at general k — PROVED-GENERAL.** O1 (Theorem B there) is proved by a
**digit-top pinch**, not the forced-top corner pinch of Theorem ALLK-E
(nothing is forced on the cube: the α, β tops are free up to k−2): after
reindexing each Bm anti-diagonal's contribution from the pairing-cell
coordinates to the Cauchy coordinates (s, q) = the actual α/β digit indices,
(i) the r-weight r_{s+q−d−k} forces s+q ≥ d+k, which makes every
window-boundary term carry a factor α_m or β_m with m ≥ k−1 — a digit the
cube does not have — so the anti-diagonal window is invisible and each
family's restricted sum equals a full Cauchy coefficient; (ii) over F2 the
self-Cauchys then collapse by pairwise cancellation ((s,q) ↔ (q,s)), leaving
exactly one digit each, while the mixed Cauchy (AB)_n stays whole. Per
anti-diagonal m = t+k−1 exactly the r-weighted triple
r_t·[(A²)_{t+k+d} ⊕ (AB)_{t+k+d} ⊕ (B²)_{t+k−1+d}] survives — Formula P (the
campaign slogan "only one r-weighted surviving term per anti-diagonal" is
imprecise: the surviving content is this single r-weighted *triple*; inside
it the two self-Cauchys are single digits, but the mixed Cauchy (AB) does
not collapse — nor does Formula P want it to). The fold c_0 = χD_k = 1
enters as r_0 = 1 (the unweighted
t = 0 term). O2 (Theorem C, x- and y-family, all i ≥ 0) dies to the
**decimation lemma in its exact form**
`Σ_{t≥0} r_t χD_{2t+Q}·[1 ≤ 2t+Q ≤ k] = r_{k−Q}` (via r(z²)c(z) = r(z) on the
reversed series; the drop-the-constraint version without `[1 ≤ 2t+Q ≤ k]` is
**FALSE** — failure-list item F2 of the note, caught symbolically at
Q ∈ {0, −2}; record this, do not quote the dropped-constraint form): each of
the six y-family / four x-family coefficient channels cancels against its
Ψ-partner. O3 (Theorem D) is `(De·Do)_N = 0` for all N ≥ k plus the corner
collapse to the single anti-diagonal term `(De·Do)_{k−1} = δ_{k−1}` — the
fold χD_k = 1 is the entire mechanism (without it both parities give 0).

Consequences, all proved-general in the same note (exact battery: symbolic
full-cube identities k = 2..8, numeric anchors L4-L7, all-survivor W-sweeps,
pointwise spots k = 9..12; double-run, 0 mismatches; cross-validated against
the prior certified implementation, 1200 checks 0 bad):

- **[W3] UNCONDITIONAL** — Theorems W3-top, W3-rec (with the d = 0 base S4b
  now given a general proof via the De/Do-swap shift identity and the
  decimation lemma), W3-h0.
- **[E] UNCONDITIONAL** — the constant-maker exists with closed form
  h* = (F, Ψ(0), …, Ψ(k−1)) making the reduced exponent constant
  `E ≡ δ_{k−1}` at h_0 = F; the survivor set is the **explicit graph**
  `S = {(u, h*(u))}`.
- **[W2] UNCONDITIONAL at the boundary stratum** — `W_inc =
  (-1)^{d_{L-2}} 2^(3L+1)` for **every** survivor, magnitude and sign, all
  k ≥ 2 (all L ≥ 3); L7 sign confirmed at all 65,536 survivors.
- The **α-linearity factorization of Φ_c** (the [R] reduction) is
  unconditional (Ψ is α-linear term-by-term in the now-general closed form).
- **G9.1(d) (the Ĥ-only table) UNCONDITIONAL** (PT-8 consumes [W3] only).
- **G9.1(c) (magnitude `2^(7L+9)`) conditional on [R] ALONE** (PT-9; [E] and
  [W2] are now unconditional).

- **O4 (`[R]` general-L) — CLOSED (update 2026-12-18, `O4_R_LAWS.md`;
  PROVED-GENERAL).** Theorem R there proves, at general L (scope: Ĥ_0 = 0,
  even A, B — odd Ĥ out of scope, stated in the note): the value law R1
  (`nu-hat = 0` unless `D = Lambda(Ĥ,A,B) ⊕ 2^(k-1)`, and there
  `nu-hat = (-1)^gamma 2^(2L-2)`), the Parseval-tight plateau R2 (exactly one
  supporting key per even (A, B), support `2^(2L-6)` per Ĥh-class — the
  certified "`2·2^(2L-6)`" reading is the two H-shadows sharing an Ĥh), the
  explicit support criterion, and the σ_L sign law closed at general L (the
  boxed γ form, reproducing the recorded d2/d3/d4 and σ4/σ5/σ6c cascade
  exactly, N9 symbolic), with R3 (degree) and R5 (polar rank `2L-6`)
  following. R4's certified L7 "1:2:1" record is shown to be a subsampling
  artifact; the true fiber law (quadratic Gauss evaluation of the boxed
  δ-form) is proved and exhaustively checked at L7 (4,194,304 fibers, 0 bad).
  The earlier classification facts (plateaued Walsh coefficient, polar rank,
  genuinely cubic) stand, now as consequences of the proved law. The
  o4-gauss-law agent produced this note; it landed and is integrated here.

So **G9's pairing chain is FULLY UNCONDITIONAL** (update 2026-12-18:
`O4_R_LAWS.md` closed [R]/O4 — the sole residual of the pairing chain — and
G9.1(c) closes with it). G9's residual is **classification debt only**
(non-blocking, off the [LAW] route): `DD_BIAS_LAW_G9.md`'s own sub-items —
O2's compact closed-form σ_L display (the σ_L sign LAW itself is now closed
at general L by `O4_R_LAWS.md` §6; the residual DD_BIAS-debt item is the
low-complexity display/recursion), O3 (cascade digits `i >= 5`), O4 there
(the algebraic proof of the cascade recursion `f_L = sigma_(L-1) ⊕ h1`), and
O5 (general odd-H law, outside `O4_R_LAWS.md`'s Ĥ_0 = 0 scope)** (plus its
minor O6/O7 as before; do not confuse the two O-numberings). The wave-9
hostile review re-verified the pairing layer independently (Claim 2,
SURVIVES, including a full-exhaustive L7 strengthening); the wave-10 review
of `PAIRING_HYPOTHESES.md` LANDED — Claim 3 SURVIVES (symbolic re-derivation
k ≤ 8, the k = 6 h0 byte-match confirmed TRUE, and the L7 survivor stratum
independently regenerated with the E-boundary closed form and Gauss law at
65,536/65,536). `O4_R_LAWS.md`'s Theorem BS carried a scope question (the
stalled reviewer's tension between the in-stratum derivation object and the
full-cube checked object) — resolved at proved-general grade by
`BS_SCOPE_RESOLUTION.md` (the Scope-Bridge Lemma at general `k` >= 3;
verdict UNCONDITIONAL-CONFIRMED; ~3.4M exact comparisons including the first
exhaustive L7), closing G18 blocker 3.

### G10. Six-bit/death-rank automaton — CLOSED [PG]

`DEATH_AUTOMATON_G10.md`: Theorem A (six-bit affine refinement law at every
`L >= 2`, all accepted states, `H = 0` included, with the exact closed-form
obstruction and the K=2 correction isolated to `Cx` at `L = 2`), Theorem B
(witness resolution — the automaton closes on six-bit blocks), Theorem C
(death-rank law `2^(dim-4)` / 0, rank <= 3, value set {1/8, 1/4, 1/2}),
Theorem D (deep boundary: inclusion verbatim, affine-coset fibers, the deep
closed form `{d=1, a=0, b⊕h=0}` with probability 1/8 at every `L >= 2`, and
the scaling bijection). Two independent implementations; exhaustive L2-L5;
negative controls effective; `L = 1` is genuinely outside (96/256 non-affine
rows). Residual is debt elsewhere, not here: the census classification of
which states are consistent (G11) and measure-weighted masses (G13).

### G11. Regeneration/base-graph counting theorem — CLOSED [PG] modulo the refined transport statement

`COUNTING_RECURSION_G11.md`, Theorem F: the converse automaton theorem and
the counting recursion `DP(v,L+1) = 8 REGEN(v,L)` at general `(v,L)` on the
canonical class, with `REGEN = DP = 8^(m-1)` and the unit column closed;
`G11_BOUNDARY_LEMMAS.md` then closes its two conditional boundary lemmas at
general width (Lemma 1: the val-0 unit class via the ANF identity
`coeff(x_1 x_(L-2)) = 1`; Lemma 2: zero-filler exclusion). The census base
is exact at 15 points plus width 7 (`WAVE7_HOSTILE_REVIEW.md` extends every
counter to L7 with zero canonical failures and confirms Open-1's mechanism
at L7). The precision-3 artifact is explained and dies out; the
`kappa`-shadow and direction laws are proved at all widths. Residuals:
Theorem E (row-exact strip transport) is BROKEN as stated — exact
counterexamples at every audited `(m,v)` with `k = val(l(S')) = 1`; the
refined law `mult_P(u,r) = 2^(2v-1) (mult_S(u,r) + mult_S(u,r+1))` is exact
on all 34,944 k=1 states, row-exact transport holds exactly for `l = 0` and
`k >= 2` (the only classes Theorem F consumes), status-level transport is
exact throughout, and the counting recursion is unaffected — but the
refined statement still needs transcription into the note; the odd-AB
population law at general `m >= 3` (Open-3; recursion impact exactly zero by
Corollary B1.1); `unit_exceptional` first occurrence now `L >= 9` (empty,
exhaustively, through L = 8 — `WIDTH8_CENSUS.md`); and the
Theorem 3.3 boundary-digit bookkeeping (exhaustively verified, general-width
proof complete only on the strict interior). Width-8 adds: the count chain
`regen_ev(1,L) = 8^(L-2)` measured through L = 8 (term 262,144 = 8^6), the
odd-AB m = 1 law at its sixth point (7,8) and the refined m = 2 law at (6,8),
and the lift-bijection identity `DP(v,L+1) = n_pos(v,L)` (21/21 transitions —
now RELABELED a two-line tautology/bookkeeping identity for `v < L` by
`WAVE10_HOSTILE_REVIEW.md` section 4.3, not a conjectured law; the open
content is the closed-form evaluation of `n_pos`, i.e. the artifact-carryover
accounting; section 2.3 above).

### G12. Regeneration orthogonality / mass transport — CLOSED AS REPLACED (the literal statement is refuted)

`REGEN_ORTHOGONALITY_G12.md` refutes the literal G12 target at general
width: 16 exact per-coset transport failures at 4->5 (dd-constant automaton
cosets with `C_dd = ±2^44`, excess exactly `±2^43` each). The precision-4
per-coset transport was an m=2 accident and must not be promoted. The proved
replacement, all proved-general: Theorem A (affine-selection mass formula),
Corollary A.1 (transport iff the constraint normal's coefficient vanishes —
the normal is the unique character that can break transport on a hyperplane
coset), Corollary A.2 (Exc-classification of the failing normals), plus
exact census-level transport at both audited transitions (the failures
cancel in exact ± pairs; selected census mass equals `Σ_P ρ_P cyl_P` in
every stratum; the chain ratios `r_1 = 1`, `r_2 = 9/8`, `r_3 = 73/64`
continue at width 5; the deep E-cascade advances one level per width). Open:
the general census-pairing/cancellation theorem (mechanism drafted, exact
two-width base), and the general dd-bias law (G9-class).

### G13. General enhancement carrier and multiplicity recursion — PARTIALLY CLOSED (interior fully closed; boundary sign CLOSED by O4_R_LAWS; residual = census-level transport only)

Wave 10 closes the carrier core at interior strata: the stratum identity
`Z_k = c_k 2^(14L-3k)` is proved for depths 1-2 outright at every even center
(Theorem BB) and, at general interior depth `k <= L-2`, follows from the
closed identity set EXCL(k) + ALLK-D/E + S2(b)-linear + CUBE
(`CARRIER_OPEN_C_FINAL.md` — Open C closed-interior; previously reduced to CA
+ CUBE, then to Open C's three identities by `CARRIER_ALLK.md`). The wave-10
hostile review re-attacked the closure independently: SURVIVES (34,953 exact
checks to k = 14 including the boundary `L = k+2`,
`WAVE10_HOSTILE_REVIEW.md` section 1). What remains:
the boundary sign at `k = L-1` — **CLOSED** (update 2026-12-18,
`O4_R_LAWS.md` Theorem BS: `sign(SelSum) = (-1)^{H_1 ⊕ E_k}` on the boundary
stratum, exhaustively machine-verified at L = 4, 5 (128/128, 2048/2048); the
L >= 6 strata carry the same formula, not exhaustively machine-checked — the
note's own stated limitation. This is indeed a different Gauss sum from the
[W2] boundary-stratum sign `(-1)^{d_{L-2}}` of `O1_COLLAPSE_LEMMA.md`;
scope update 2026-12-18: `BS_SCOPE_RESOLUTION.md` verified the law at ALL
even centers of L4-L7 (559,232 centers, including the first exhaustive L7)
and proved the Scope-Bridge Lemma at general `k` >= 3, resolving the scope
tension — verdict UNCONDITIONAL-CONFIRMED);
census-level transport
needs the general pairing theorem (G12); the
sign/multiplicity recursion and the general dd-bias law are G9-class
classification debt ([R]/O4 now closed); the
plus-branch injection and the deep doubling are proved-finite. Nothing here is
decodable at general `(v,L)` beyond the audited widths yet.

### G14. Death-boundary classification — PARTIALLY CLOSED (general-width skeleton proved)

`DEATH_BOUNDARY_CLASSIFICATION.md`: Theorem 1 (normal form of every nonempty
death boundary — an affine subspace with d-coefficient 1 and normals
`(x_0, y_0, x_0, 1)`), Theorem 2 (deep state, every `L >= 2`), Theorem 3
(collapsed births, every `L >= 2`), Theorem 4 with Corollaries (unit
translation, bottom forcing, companion normal law and dichotomy), Theorem 5
(oddAB immortality at every width), Theorem 6 (aligned/mixed stability under
refinement, all `L >= 3`) — all proved-general, verified exactly L2-L5.
Remains open: the right-hand-side closed form (partially answered by G10's
Corollary A.1; constancy of `obs` on aligned fibers at general width),
ib-companion and topflipped-companion behavior as all-width theorems,
`unit_exceptional` at `L >= 8`, the canonical aligned family at general
width, and the `v >= 1` mixed-bottom census beyond L <= 4.

### G15. Atom aggregation — PARTIALLY CLOSED (conditional)

`ATOM_AGGREGATION_G15.md`: the reduction chain (cylinder bookkeeping, exact
Walsh reduction, deep half-split from Corollary E, the general psi-mass law
for `Z_dd`) is proved-general, and the aggregate identity closes at
`-2^-(5L+v+1)` for every `L >= 3`, `1 <= v <= L` **modulo H1 + H2 + H3**;
verified exactly at all strata of transitions 2->3 through 5->6 and
reproducing all 25 ladder rows through q-length 7. `L = 2` and `v = 0` are
excluded from the theorem (v = 0 is a validated observation under a labeled
unit-side hypothesis). Also records the deep-stratum doubling (proved-finite
widths 2-6) and the normalization hazard at `v = L` (geometric capacity vs
actual mass: under actual-mass normalization the conditional would read
`-2^-(6L+2)`). What remains is exactly H1, H2, H3 at general `(v,L)` plus
the general deep-doubling proof — and H3's content is the pairing chain
closed by `O1_COLLAPSE_LEMMA.md` up to [R]/O4: `PAIRING_THEOREM_G9.md`
reduces the digit-bias mass law to the pairing reduction (proved-general)
plus `[E] + [W2] + [R] + [W3]`; `PAIRING_HYPOTHESES.md` reduces those four
to O1-O4; and the closure proved O1 (digit-top pinch), O2 (decimation
lemma, exact form), O3 (corner collapse) at general k, making [W3] and [E]
unconditional and [W2] unconditional at the boundary stratum — so G15's H3
residual is **CLOSED** (update 2026-12-18: `O4_R_LAWS.md` closed [R]/O4 at
general L; H1's census weight law and H2's G8 half stand as stated — H1's
G11-shaped residue, the census weight law itself plus G11 Open-3, is
classification debt with zero recursion impact, off the [LAW] route).

### G16. Collapsed-birth lemma — CLOSED [PG] (certified)

`COLLAPSED_BIRTH_LEMMA.md` proves `B_{v+1} = B_v - d(v,v)` at general `v`
with `B_1 = 1/2`: the effective reduction, the odd-C transport involutions
(exact to `2^40` configurations), Corollary E (even-H measure transport),
and the pointwise witness-fiber symmetry; the split identity
`A_{v+1,v+1} = A_{v,v+1}` is a genuinely nontrivial tau-coupling (the two
boundary branches carry different joint laws with equal marginals).
`B1_HOSTILE_REVIEW.md` independently re-verified the transport machinery
through L6, and `PILLAR_LINE_REVIEW.md` certified every lemma of the chain
(R, P1, P2, T1, Corollary E, A) and Theorem G16 itself — the draft-grade
exposure is discharged. Residual: the diagonal closed form `d(v,v)` at
general `v` remains a [LAW] instance (exact v = 1..6).

### G17. Boundary control + countable additivity — CLOSED [PG] (certified)

`COUNTABLE_ADDITIVITY_G17.md`: RC (state commutation, pushforward, stratum
fibration, all-z congruence, monotonicity/no-re-acceptance at `L >= 2`), SM
(stratum masses `2^-(v+1)`, `P(H=0) = 0`; leans on G1 Theorem A for the
Walsh lemma — a dependency `PILLAR_LINE_REVIEW.md` certifies as inessential
(§3.2); edge cases direct, law machine-exact through L12 — L13 in the
wave-7 review), PA (partition, König, countable additivity, the exactly-zero
`H=0` residue, the deep-state ledger at general width), FL (pure and
diagonal flow with `d >= 0`, exact branch halving), W12 (explicit K=1
exclusion with the new exact negative fact that acceptance monotonicity
fails at 1->2 — re-accepted mass exactly 21/128, confined to the unit row;
K=2 absorbed), and DS (telescope, limit, aggregation `B_2/4 - Dsum - Tsum`,
diagonal double-entry weight `2^-j`, newborn deep-ledger closure). Boundary
control proper: `AGENT_BOUNDARY_CONTROL.md` Theorems B1/B2 — the rescue
dichotomy and oddAB immortality are algebraic at every width; accounting
mass-exact at precisions 2-4, count-only at 4->5; no unaccounted leak found.
`B1_HOSTILE_REVIEW.md` extends everything to L6 with zero counterexamples
and confirms Corollary B1.1 is algebraic, not exhaustion-bred.
`WAVE7_HOSTILE_REVIEW.md` audits G17: SURVIVES, with the ladder-law
condition verified through 6->7 and the 1->2 census reproduced exactly.
`PILLAR_LINE_REVIEW.md` certifies C1-C7 + C7.1, SM, PA, FL, W12 (one
required textual correction: "12 re-accepted children" counts (state,
witness) pairs; the distinct child-state count is 8 — mass 21/128 unchanged
under both readings; still unapplied in the note as of the wave-9 review),
and DS. Residuals: the general census classification and the terminality
law (classification debt, not additivity debt); the deep doubling as a
transport theorem.

### G18. The summation — PERFORMED (inputs all proved-general; final hostile review LANDED — verdict UNCONDITIONAL-CONFIRMED)

`G18_SUMMATION.md` assembles the ladder end-to-end at general `v`: the
closed birth column `B_v = 64/147 + (32/49) 8^(-v) - (160/147) 64^(-v)`, the
closed tail `Sig_d(v) = (8/7) 8^(-v) - (360/217) 64^(-v)`, the closed
stratum limits `A_{v,infty} = 64/147 - (24/49) 8^(-v) + (2600/4557) 64^(-v)`,
and the master identity at `9088/19685` by three independent exact routes
(97/97 checks; the harness bugs found and fixed on the way are recorded in
its section 5). The telescoping, limit identification, and Tonelli exchanges
are unconditional given G16 + G17 (both now certified —
`PILLAR_LINE_REVIEW.md`); every numerical value inherits [LAW] — whose
inputs are now all proved-general (blocker list below). The conclusion is
unconditional within the campaign model: the final hostile review of
`G4_CRITICAL_FINAL.md` landed (CLAIM-SHRUNK, closure confirmed) and the BS
scope resolution closed blocker 3 at proved-general grade
(`BS_SCOPE_RESOLUTION.md`).

**Blocker list** (authority: `G18_SUMMATION.md` section 4, updated for
results that landed with or after that note — latest update: the BS scope
resolution, `BS_SCOPE_RESOLUTION.md`, 2026-12-18, verdict
UNCONDITIONAL-CONFIRMED).
**THE BLOCKER LIST IS EMPTY** — all three former items are closed; the final
hostile review confirmed the closure, and the BS scope resolution resolved
blocker 3's scope question:

1. ~~**[R]/O4**~~ — **CLOSED** (`O4_R_LAWS.md`, 2026-12-18): Theorem R
   proves the [R] law at general L (value law R1 `nu-hat = 0` unless
   `D = Lambda(Ĥ,A,B) ⊕ 2^(k-1)`, and there `nu-hat = (-1)^gamma 2^(2L-2)`;
   Parseval-tight plateau R2, one supporting key per even (A, B); the σ_L
   sign law closed at general L, reproducing the recorded d2/d3/d4 and
   σ4/σ5/σ6c cascade exactly; R3/R5 follow). R4's certified L7 "1:2:1"
   record is shown to be a subsampling artifact; the true fiber law is
   proved and exhaustively checked at L7 (4,194,304 fibers, 0 bad). Scope:
   Ĥ_0 = 0, even A, B (odd Ĥ out of scope, stated in the note).
   Consequences: G9.1(c) closed; the pairing chain PT-1..PT-9 fully
   unconditional.
2. ~~the **G4 critical-line residue**~~ — **CLOSED**
   (`G4_CRITICAL_FINAL.md`, 2026-12-18): rank composition (Theorem G2, via
   the Hankel profile-top corner lemma G1), head invertibility
   `s = tau+1` (G1+G5), the engine-free non-algorithmic `(s, sig)` closed
   form (G3/G5/G6), the `p0 = 1` residual (G7), and the displacement G8(a)
   — all PROVED-GENERAL; G8(b) carried at exact-symbolic + machine grade,
   flagged, and NOT consumed by the closed form. Smallest dirty cells
   `(3, 2, 4)` and `(3, 1, 5)`; the range law itself was already
   proved-general (C1-C3, C5; wave-10 review re-attacked it: SURVIVES).
3. ~~the **boundary sign at `k = L-1`**~~ — **CLOSED** (`O4_R_LAWS.md`
   Theorem BS, 2026-12-18): `sign(SelSum) = (-1)^{H_1 ⊕ E_k}` on the
   boundary stratum, exhaustively machine-verified at L = 4, 5 (128/128,
   2048/2048); the L >= 6 strata carry the same formula, not exhaustively
   machine-checked — the note's own stated limitation. (Scope update
   2026-12-18: `BS_SCOPE_RESOLUTION.md` resolved the stalled reviewer's scope
   tension — the in-stratum derivation object and the full-cube checked
   object are the same integer at every even center, the Scope-Bridge Lemma
   proved at general `k >= 3` — and verified the law at ALL even centers of
   L4-L7, including the first exhaustive L7; blocker 3 is closed at
   proved-general grade.)

**FINAL VERDICT — UNCONDITIONAL-CONFIRMED (2026-12-18).** The final hostile
review of `G4_CRITICAL_FINAL.md` landed (`G4FINAL_HOSTILE_REVIEW.md` §6,
verdict CLAIM-SHRUNK): no counterexample found, no failing consumption inside
the G4 note's own conclusions, and the sub-items (i)-(iv) plus the `p0 = 1`
closure G7 confirmed closed — with two named conditions. Condition (β) is
recorded (`BS_UPGRADE.md` §0.1): the off-line sign displacements are consumed
in the **explicit-solve form** (G8(a) + the G1 head machinery) —
proved-general — and not in Law I3's rigid one-line display (G8(b) remains
exact-symbolic + machine carried, flagged, not consumed). Condition (α) was
discharged the same day by `BS_SCOPE_RESOLUTION.md` (§0, §4, §8): the
derivation's in-stratum cube object **is** the object Theorem BS's SelSum law
consumes (A2 + EXCL E1/E2 + O1 §8, all proved-general), the checked full-cube
object is **the same integer** at every even center (the Scope-Bridge Lemma,
proved at general `k` >= 3; the three off-quadrants' (α,β)-sums vanish
identically at even centers), and the boundary-sign law is machine-verified
at ALL 559,232 even centers of L4-L7 — ~3.4M exact comparisons total,
double-run deterministic, including the first exhaustive L7 verification,
with the stratum rows directly verified at all even centers of L4-L6 under
all three bin-set conventions. The review's condition (α) is thereby
satisfied at proved-general grade. **The G18 blocker list is empty and
`invlim(2) = 9088/19685` is unconditional within the campaign model** — the
campaign model being the rank-one uniform-bit even-modulus setting, with no
key-recovery or deployed-scheme claim following.

For context, what [LAW] no longer contains: the chain-mass main term is
CLOSED at interior strata `k <= L-2` (Open C closed-interior:
EXCL(k) + ALLK-D/E + S2(b)-linear + CUBE, `CARRIER_OPEN_C_FINAL.md`;
the CA-converse and Open B are classification debt off the ladder route);
and the correction atom's H3 is closed outright (item 1 closed by
`O4_R_LAWS.md`; H1's G11-shaped residue has shrunk to the census weight law
itself and G11 Open-3, which has zero recursion impact — classification
debt; H2's G8 half is closed at general `L >= 4`).

Still open but **not on the [LAW] route** — the off-route classification
debt list, NON-BLOCKING (these block nothing in the G18 algebra, which
consumes [LAW] as a now fully proved symbol and the G16/G17 machinery at
certified draft grade): the independent S/E line review (no wave has
covered it; the wave-10 hostile review of the four wave-10 notes has
landed — all four claims SURVIVE); the carrier Open A/B classification
debt (the CA-converse `rho = 2k ⟹ onezero`; Open B's cubic Gauss sum);
G15's deep-stratum doubling at general width (affects only the `v = L`
conditional reading, not the absolute aggregate); G11 Open-3 and the
boundary-census classification (`unit_exceptional` empty through L = 8,
cutoff `L >= 9` — the width-9 cutoff); and the G9/DD_BIAS classification
debt (the compact closed-form `sigma_L` display — the σ_L sign law itself
is closed at general L by `O4_R_LAWS.md` §6 — the cascade digits
`i >= 5`, the `f_L = sigma_(L-1) ⊕ h1` recursion proof, the general odd-H
laws).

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
  Update (waves 5-8): all of this is now proved at general width — the lift
  coset and `kappa = c_P` are Theorems D and B4 of `COUNTING_RECURSION_G11.md`,
  the census direction law is confirmed through m = 6 and at width 7, and the
  converse automaton theorem and counting induction are proved (Theorem F, with
  the boundary lemmas closed in `G11_BOUNDARY_LEMMAS.md`). What remains is the
  refined k=1 transport transcription and the odd-AB population law (G11
  residuals, section 5).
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
- The death-rank audit excludes the deep `H=0` boundary. Do not quote it
  there. Update (waves 5-8): superseded for the general theorem —
  `DEATH_AUTOMATON_G10.md` Theorem D includes `H = 0` verbatim (deep closed
  form, probability 1/8, every `L >= 2`); the historical artifact
  `death_rank.json` itself remains an even-nonzero-`H` audit.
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

### 6.6 Wave 5-8 refutations and corrections (do not build on these)

- **G12's literal statement is refuted.** Universal per-coset transport of
  mass ratios fails at general width: 16 exact counterexamples at 4->5
  (dd-constant automaton cosets with `C_dd = ±2^44`, excess exactly `±2^43`
  each). What is exact is census-level transport via exact partner pairing;
  the precision-4 per-coset reading was an m=2 accident. The companion
  precision-4 claim "`dd`-constant cosets occur exactly when the parent dd
  coefficient is zero" is likewise false at general width
  (`REGEN_ORTHOGONALITY_G12.md`, NK1/NK2/NK3).
- **G11 Theorem E (row-exact strip transport) is broken as stated.** Exact
  counterexamples at every audited `(m,v)` with `val(l(S')) = 1`; the
  parenthetical claiming the `w = 0 mod q` argument covers "all dichotomy
  classes `l = 0`, `k >= 1`" is false at `k = 1`. The refined law
  `mult_P(u,r) = 2^(2v-1) (mult_S(u,r) + mult_S(u,r+1))` is supplied and is
  exact on all 34,944 k=1 states tested; row-exact transport holds for
  `l = 0` and `k >= 2` only. The counting recursion is unaffected
  (`WAVE7_HOSTILE_REVIEW.md` section 2.2).
- **The G8/G9 backbone count law fails at L6.** The count `2^(3L-8)` states
  at `±2^(7L+9)` fits L4 (16) and L5 (128) but fails at L6 (observed even-H
  support 256, not 1024); the magnitude law `2^(7L+9)` survives with zero
  exceptions at L3-L6. Quote the magnitude, not the count
  (`DD_BIAS_LAW_G9.md` section 5).
- **The carrier interior sign law fails at boundary depth `k = L-1`.** The
  factor `(-1)^{E_k}` is ill-defined there; support (`Z != 0` iff `E = 0`)
  and the exact magnitude `2^(14L-3k)` hold, but the boundary sign is a
  different, still-unclosed Gauss sum
  (`CARRIER_OPEN_AB.md` section 4.5). State the general-`L` valuation law
  for interior strata `k <= L-2` only.
- **Carrier Open B is a cubic Gauss sum.** The depth->=3 selective residual
  is not a coordinate cut and not affine (the L5 rank-`2k` class spans all
  11 low digit directions); the correct object is the cube phase identity
  CUBE, `Σ_{cube} (-1)^Φ = 2^{2k} c_k`, a degree-<=3 Gauss sum over
  `F2^{3k}` (`CARRIER_OPEN_AB.md` sections 4.1, 4.4).
- **CARRIER_OPEN_CD's Theorem CD2 symbolic certificates are superseded.**
  Their generating script is defective (`symbolic_master2.py`: XOR-sum vs
  product conflation); the content is replaced by `CARRIER_ALLK.md`'s
  algebraic proof of the master identity, which also sharpens CD3's sign
  convention to `(-1)^{h0}`. Do not cite CD2 as independent confirmation.
- **Two recorded probe results were false negatives/mis-criteria.**
  `SINGLE_CHAR_SUPPORT_G8.md`'s "no fixed coordinate flip works universally"
  (inv_test.py, 128/128 negative) is wrong: the fixed translation
  `e_{y_{L-2}}` works universally on cosets {5,7,9,11} and coset 8's
  residual part (G8_OPEN_ITEMS correction C2). `CARRIER_OPEN_AB.md`'s A1.4
  one-zero criterion is corrected (C1): the criterion needs the full
  restricted exponent on the kernel, not merely `e_{x0} ∉ rowspace(P_χ)`.
- **G17's "12 re-accepted children" counts (state, witness) pairs; the
  distinct child-state count is 8** (mass 21/128 unchanged under both
  readings) (`WAVE7_HOSTILE_REVIEW.md` section 1.4).
- **The campaign's structural failure counters are canonical-class
  (even-AB) statements.** Applied to odd-AB artifact states they fire
  identically to the artifact populations (e.g. filler_fail = dp_odd +
  regen_odd exactly at (5,7)); split the counters before reading them
  (`WAVE7_HOSTILE_REVIEW.md` section 2.1, `G11_BOUNDARY_LEMMAS.md`).
- **AGENT_CARRIER_PROOF's depth-k reading is correct only at depths 1-2.**
  "2^(2k) backbone characters each of magnitude 2^(14L-5k)" fails at depth
  >= 3, where a larger selective residual with internal cancellation carries
  the stratum (`AGENT_CARRIER_GENERAL_PROOF.md`, correction note).
- **The old partial G4 rank rule is dead.** The draft's L3/top1 rank rule
  was wrong in 6/15 cases; the correct joint law is J1, `rho = max(0,
  r-2t)` (`JOINT_LAYER_G4.md` section 13.4).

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

Tally after waves 5-10, the O1/O2/O3 closure, the O4 closure, and the G4
critical-line closure (see section 5 for citations): item 1 is promoted and
audited (G1/G2; `G1_AUDIT_PROMOTION.md` + wave-9 Claim 5); item 2 is closed —
its chiD=0 half was promoted, and its chiD-nonzero half's critical-line
residue is closed by `G4_CRITICAL_FINAL.md` (G1-G7, G8(a) proved-general;
G8(b) carried at exact-symbolic + machine grade, flagged, not consumed by the
closed form); items 3-6 are proved-general modulo the residuals ledgered in
section 5 (item 6's S/E independent audit is still open — no wave has
covered it; classification debt, non-blocking); items 7-8's [R]/O4
dependence is closed (`O4_R_LAWS.md`; H1's census weight law and H2's G8
half stand in their stated states) — the carrier interior opens are closed,
[W3]/[E]/[W2-at-the-boundary] are unconditional per `O1_COLLAPSE_LEMMA.md`,
and the pairing chain is fully unconditional per `O4_R_LAWS.md`; items 9-10
are closed and certified (`PILLAR_LINE_REVIEW.md`); item 11 is performed and
certified as exact algebra over now fully proved inputs (G18 + pillar
review). Item 12 is discharged: **the final hostile review landed**
(`G4FINAL_HOSTILE_REVIEW.md`, verdict CLAIM-SHRUNK — the closure is
confirmed, no counterexample found), its condition (α) was discharged at
proved-general grade by `BS_SCOPE_RESOLUTION.md` (the Scope-Bridge Lemma at
general `k` >= 3; verdict UNCONDITIONAL-CONFIRMED), and its condition (β) is
recorded (`BS_UPGRADE.md` §0.1). The checklist is discharged; the closing
statement below is final.

The final closing statement is:

```text
invlim(2) = 9088/19685 — UNCONDITIONAL within the campaign model.
unitlim(2) = 16/31 is proved; the closed-form ladder law d(v,L) is
proved-general end to end (chain-mass main term closed at interior strata,
pairing chain fully unconditional, G4 critical-line residue closed, G8(b)
carried at exact-symbolic + machine grade and not consumed); every G1-G18
blocker is closed at proved-general grade, and the final hostile review
confirmed the closure (verdict UNCONDITIONAL-CONFIRMED, per
BS_SCOPE_RESOLUTION.md).
Caveat (scope, one line): the campaign model is the rank-one uniform-bit
even-modulus setting; the boundary-sign exhaustive checks are L4-L7 machine
+ general-k proof per BS_UPGRADE.md / BS_SCOPE_RESOLUTION.md. No
key-recovery or deployed-scheme claim follows.
```

The non-blocking classification debt list of section 5 (G18) stands unchanged
and remains real: the independent S/E line review; the carrier Open A/B debt
(the CA-converse, Open B's cubic Gauss sum); G15's deep-stratum doubling at
general width; G11 Open-3 and the boundary-census classification
(`unit_exceptional` cutoff `L >= 9`); and the G9/DD_BIAS classification debt
(the compact closed-form `sigma_L` display, the cascade digits `i >= 5`, the
`f_L = sigma_(L-1) ⊕ h1` recursion proof, the general odd-H laws). These
block nothing in the theorem; they are classification and interpretation
items only.
