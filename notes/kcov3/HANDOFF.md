# Handoff: state of the research line and next missions

> **2026-12-16 theorem update:** the `m=1` inverse-limit reduction is now closed in
> `INVERSE_LIMIT_INVARIANCE_PROOF.md` with constants `4/7`, `3923/8680`, and `1269/2480`.
> The older hostile note `THEOREM_U_HOSTILE_VERIFICATION.md` remains the historical record
> of why the earlier fresh-uniform proof failed. The unconditional refutations and squeeze
> cap remain valid.

## 2026-12-16 inverse-limit invariance status

The fixed-sample `m=1` inverse-limit problem in the rank-one uniform-bit model is now closed by exact algebra and hostile-verified in `INVERSE_LIMIT_INVARIANCE_PROOF.md` and `INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`: unit stratum `4/7`, nonunit stratum `3923/8680`, total `1269/2480`, with `O(2^-L)` error per q-adic digit-pair. This supersedes the prior candidates `9/20` and `143/280`, which are refuted as inverse-limit values (exact differences `17/8680` and `17/17360`) while remaining valid relaxation constants. Theorem U, the unconditional bounds, and the squeeze cap are unchanged. Joint `(n,m)`
asymptotic scaling is now closed by `JOINT_FOURIER_MIXING.md` (limit `9/20` along every
joint path); exact `invlim(2)`, finite-`m` rates, and non-uniform noise models remain open.
Artifact: `results/invariance_proof_verification.json` (`all_pass: true`).

## 2026-12-17 waves 5-9: the nonunit m=2 ladder campaign

Four waves of exact-arithmetic agent results have landed and are committed
(f15c672 = waves 5-6, 2470e71 = waves 7-8; 25 agent notes in `notes/kcov3/`
with machine-readable companions in `results/`). The wave-9 round (G1 audit
promotion, pillar line review, G9 pairing theorem, EXCL promotion, G4 short
interior, width-8 census) has also landed: its six notes and
`WAVE9_HOSTILE_REVIEW.md` are on disk, and the review's verdict is that all
five attacked claims SURVIVE — G1/G2 audit-promoted
(`G1_AUDIT_PROMOTION.md`), the three pillars G16/G17/G18 certified as exact
algebra conditional on `[LAW]` (`PILLAR_LINE_REVIEW.md`), EXCL(k)
proved-general (`EXCL_PROMOTION.md`), the G4 short-character interior
reduced at general `(L, t, r, p0)` (`G4_SHORT_INTERIOR.md`), the G9 pairing
reduction proved-general (`PAIRING_THEOREM_G9.md`), and `unit_exceptional`
empty through width 7 with the width-8 census pushed to width 8. See the
wave-10 section below for what wave 10 added on top.

**Closed proved-general** (each cited to its note; full scoreboard in
`UNIFIED_PROOF_DRAFT.md` section 5):

- Inner sum: support/magnitude and exact sign promoted as theorems at every
  `L` (G1/G2, `INNER_PROMOTION_G1G2.md`).
- chiD=0 outer layer: coordinate-box rank law `r = 2t+b` and staircase law
  (G3, `OUTER_CHID0_THEOREM.md`).
- Joint chiD!=0 layer: rank/box law, staircase, far/half-sum/nearest branches
  at general `L`; `t=1` complete; collapse/hybrid/short-character laws over
  all existing cells L4-L8 (G4, `JOINT_LAYER_G4.md` + `G4_OPEN_CLASSES.md`;
  residuals: collapse-law algebra, hybrid sign boundary, one censused
  sub-case).
- Piece coefficients: single-block theorem at general `L` plus the H-layer
  law, and an exact polynomial-time orbit mechanization at every `L`
  (G5/G6, `PIECE_COEFFICIENT_THEOREM_G5G6.md`).
- Annihilator orbit theorem: normalization + h0-pair cancellation at all `L`,
  closed backbone form (G7, `ANNIHILATOR_ORBIT_THEOREM_G7.md`).
- Single-character support of digit marginals at general `L >= 4`
  (G8, `SINGLE_CHAR_SUPPORT_G8.md` + `G8_OPEN_ITEMS.md`).
- Death automaton: six-bit refinement law, witness resolution, death-rank
  law, deep-boundary closed forms — all `L >= 2`, `H=0` included
  (G10, `DEATH_AUTOMATON_G10.md`).
- Regeneration/counting: converse automaton theorem and recursion
  `DP(v,L+1) = 8 REGEN(v,L)` at general `(v,L)`, boundary lemmas closed,
  hostile-verified through width 7 (G11, `COUNTING_RECURSION_G11.md` +
  `G11_BOUNDARY_LEMMAS.md` + `WAVE7_HOSTILE_REVIEW.md`).
- Boundary control B1/B2, hostile-verified through L6
  (`AGENT_BOUNDARY_CONTROL.md` + `B1_HOSTILE_REVIEW.md`).
- Collapsed-birth lemma `B_{v+1} = B_v − d(v,v)` at general `v`
  (G16, `COLLAPSED_BIRTH_LEMMA.md`).
- Countable additivity, stratum masses, K=1 exclusion, Dsum telescoping
  (G17, `COUNTABLE_ADDITIVITY_G17.md`; wave-7 hostile audit survives).
- Carrier Open D (all-k backbone magnitude, incl. sign) closed
  (`CARRIER_ALLK.md`); Open C closed at general `(k, L)` for interior
  strata, boundary sign separately open (wave 10, `CARRIER_OPEN_C_FINAL.md`;
  see the wave-10 section below).

**Conditioned or refuted** (do not build on the superseded forms — full list
in `UNIFIED_PROOF_DRAFT.md` section 6.6):

- Regeneration orthogonality (G12): the literal per-coset transport statement
  is refuted (16 exact failures at 4→5); census-level transport is exact and
  is the actual mechanism (`REGEN_ORTHOGONALITY_G12.md`).
- G11 Theorem E broken as stated; refined law
  `mult_P(u,r) = 2^(2v−1)(mult_S(u,r)+mult_S(u,r+1))` supplied; counting
  recursion unaffected (`WAVE7_HOSTILE_REVIEW.md`).
- G9's dd-bias law: structured and exhaustive at L4-L6, nothing proved-
  general; the G8 backbone **count** law fails at L6 while the **magnitude**
  `2^(7L+9)` survives (`DD_BIAS_LAW_G9.md`).
- Atom aggregation (G15) conditional on hypotheses H1+H2+H3
  (`ATOM_AGGREGATION_G15.md`).
- The carrier Open B is a cubic Gauss sum (CUBE); the interior carrier sign
  law fails at boundary depth `k = L−1`; `CARRIER_OPEN_CD`'s CD2 symbolic
  certificates are superseded by `CARRIER_ALLK`'s proof.

**Status of `invlim(2)`:** `9088/19685` is a sharp conditional candidate with
the conditioning made exact by `G18_SUMMATION.md`: unconditional given the
closed-form ladder law `[LAW] d(v,L)` plus the G16/G17 machinery (now
certified by `PILLAR_LINE_REVIEW.md`), with closed forms `B_v`, `Sig_d(v)`,
`A_{v,infty}` at general `v` and three independent exact routes to the
total. What still blocks `[LAW]` after waves 9-10: the O1-O4 identity chain
(O1 the linchpin; carries [W3], [E]-existence, [W2] via the boundary), the
G4 critical-line residue, and the boundary sign at `k = L-1` — the
chain-mass main term itself is now closed at interior strata (carrier Open C
closed-interior; see the wave-10 section below). Wave 9 closed the pairing
reduction and the EXCL half of the carrier route; wave 10 closed the rest of
the interior. (Superseded 2026-12-18: O1-O3 of the O1-O4 chain are closed —
the blocker list is down to [R]/O4 + the G4 critical-line residue + the
boundary sign at `k = L-1`; see the 2026-12-18 section below.)

**Integrity boundaries unchanged:** no key recovery, no plaintext recovery,
no complete encryption attack, no BJTW contradiction. The `m=1` constants
`4/7`, `3923/8680`, `1269/2480` and the refutations/squeeze cap are
unaffected by the `m=2` campaign.

## 2026-12-17 wave 10: carrier Open C closed-interior; the conditional core isolated to O1-O4 + two residuals

Four more exact-arithmetic notes landed on the same branch (each with a
machine-readable companion in `results/`; nothing committed at this
revision): `CARRIER_OPEN_C_FINAL.md`, `G4_CRITICAL_LINE.md`,
`PAIRING_HYPOTHESES.md`, `WIDTH8_CENSUS.md`. `WAVE10_HOSTILE_REVIEW.md` was
not yet on disk at this revision — **wave-10 review in flight**; every
status below is author-reported until it lands. (Update 2026-12-18: the
review has landed — **all four wave-10 claims SURVIVE**, and the
lift-bijection "new conjecture" of item 4 is RELABELED a two-line
tautology; see the 2026-12-18 section below.) Full detail and citations:
`UNIFIED_PROOF_DRAFT.md` sections 2, 3, 5.

1. **Carrier Open C CLOSED at general `(k, L)` for interior strata**
   (`CARRIER_OPEN_C_FINAL.md`). The two identities to which Open C had been
   reduced are both proved-general: **S2(b)-linear** (the linear part of the
   reduced form is `F·x_0`) via the decimation lemma
   `r(z^2)c(z) = r(z)` plus directional-derivative extraction; **CUBE**
   (`Σ_cube (−1)^Φ = 2^{2k} c_k`) via the new inverse-Hankel collapse
   `T(z) = σ(z^2)W(z) = σ(z)`, which turns the residual phase into an
   explicit affine function of the `δ`-digits — a finished Gauss evaluation.
   Combined with the proved-general EXCL(k) (`EXCL_PROMOTION.md`),
   ALLK-D/E (`CARRIER_ALLK.md`), and `h*`-uniqueness, **EXCL(k) + ALLK-D +
   Open C = the carrier law's interior is fully general; the counting
   route's identity set is complete.** The boundary stratum `k = L-1` is
   consistent with the closure's support law digit-for-digit but its
   measured sign is a different Gauss sum and remains **separately open**
   (§3 of the note). Certificates: all-parameter symbolic + exhaustive
   true-Φ census `k <= 3` + 245,700-point ψ closed-form battery, double-run
   deterministic, 0 bad.
2. **G4 critical line: the range law `s <= p0-1` is PROVED-GENERAL**
   (`G4_CRITICAL_LINE.md`). Theorems C1-C3 + C5: the coupling matrix is
   Hankel with explicit profile `g = h + Psi` (C1), the top anti-diagonal
   laws including the on-line resonance `g_(p0-1) = 0` (C2), hence
   `rank K <= p0-1` on the line and the value set
   `{0} ∪ {(-1)^sig 2^(2L-s) : 0 <= s <= p0-1}` with neither rigid scale
   attained (C3), plus the `p0 = 1` collapse (C5) and an exact algorithmic
   evaluation (C4). Still open: the **rank composition**
   `rank K = max(p0, max(0, r-t))` off the line, head invertibility on it,
   the sign-displacement proofs, and a non-algorithmic `(s, sig)` closed
   form — smallest dirty cells `(t, p0, r) = (3, 2, 4)` (staircase side)
   and `(3, 1, 5)` (f side); the multi-scale instance `(4, 3, 7)` at
   `L = 5` is exhaustively censused.
3. **The G9 pairing hypotheses reduced to four explicit identities**
   (`PAIRING_HYPOTHESES.md`, on the boundary stratum `k = L-1`):
   `[W3]` **proved-general modulo O1** — the width recursion
   `h_i^L = shift(h_{i-1}^{L-1})` for all `i >= 1` is now a theorem given
   Formula P (previously machine-only at 3 transitions), and the h0 failure
   is exactly characterized as a permanent +1 index misalignment;
   `[E] + [W2]` **reduced to O1 + O2 + O3** — the boundary closed form
   `Q0 ≡ δ_{k-1}` and the sign law `(-1)^{d_{L-2}}` follow from two
   explicit `F2[q]`-series identities, verified exactly at ALL cube points
   L4/L5/L6 and the L7 sign at all 65,536 survivors; `[R]`
   **classified** — a plateaued Walsh coefficient of a fixed function,
   polar rank exactly `2L-6`, genuinely cubic (not a square in disguise),
   α-linearity proved-general modulo O1. **G9's residual is exactly O1-O4,
   with O1 (the anti-diagonal collapse ⟹ Formula P) the linchpin** — it
   carries [W3], [E]-existence, [W2] via the boundary, and the
   α-linearity. (These O-numbers are `PAIRING_HYPOTHESES.md`'s; do not
   confuse them with `DD_BIAS_LAW_G9.md`'s own O1-O7 sub-items.)
4. **Width-8 census** (`WIDTH8_CENSUS.md`): `unit_dp_exceptional` is
   **empty** over all 2,097,152 dp unit states at L = 8 (ground-truth
   complete); the first possible occurrence moves to **`L >= 9`**. The
   count chain at v = 1 extends to `262,144 = 8^6`; all canonical failure
   counters zero at all eight strata; the odd-AB m = 1, 2 laws extend
   exactly. **New conjecture (stated as a conjecture):** the lift-bijection
   law `DP(v,L+1) = n_pos(v,L)` — exact at 21/21 measured transitions,
   artifact populations included; no general proof (it would subsume the
   counting recursion and explain artifact propagation as recursion).
   (Update 2026-12-18: RELABELED — the wave-10 review proves this is a
   two-line tautology for `v < L`, bookkeeping not a new phenomenon; see
   the 2026-12-18 section below.)

**Refreshed blocker list for `invlim(2) = 9088/19685`.** The unconditional
statement now hangs on: **O1** (which carries [W3], [E]-existence, [W2] via
the boundary) **+ O2/O3 + O4** (the [R] general-L residue) **+ the G4
critical-line residue** (rank composition, head invertibility, sign
displacements, the `(s, sig)` closed form; smallest dirty cells (3,2,4) and
(3,1,5)) **+ the boundary sign at `k = L-1`**. The chain-mass main term is
no longer a blocker (Open C closed-interior); H1's census weight law and
H2's G8-closed half stand as stated in `UNIFIED_PROOF_DRAFT.md` section 5's
blocker list; the G16/G17/G18 pillars are certified
(`PILLAR_LINE_REVIEW.md`) and the G1/G2 audit is promoted; the independent
S/E line review remains open. Every conditional framing is unchanged:
`9088/19685` is still conditional on the O1-O4 chain and the residuals —
not a theorem. (Superseded 2026-12-18: the O1/O2/O3 closure shrinks this
blocker list to three items — see the section below.)

## 2026-12-18 O1/O2/O3 closure: the conditional core is down to three items

The closure note landed: `O1_COLLAPSE_LEMMA.md` (+ machine-readable
`results/o1_collapse_lemma.json`; exact battery in `~/scratch/o1_collapse/`,
double-run byte-identical, 0 mismatches: symbolic full-cube identities
k = 2..8, numeric anchors L4-L7, all-survivor W-sweeps, pointwise spots
k = 9..12, cross-validation against the prior certified implementation,
1200 checks 0 bad). It closes three of the four `PAIRING_HYPOTHESES.md`
identities at **general k** — the anti-diagonal collapse, the J-family, and
the const-identity — and thereby strips the hypotheses off [W3], [E] and
[W2] at the boundary stratum. Full integration with citations:
`UNIFIED_PROOF_DRAFT.md` sections 2, 3, 5.

**What closed, and by what mechanism.**

- **O1 (anti-diagonal collapse ⟹ Formula P) — PROVED-GENERAL** (Theorem B
  of the note), at general `k >= 1` (k = 1 degenerate), all cube points, all
  anti-diagonals `d`. The mechanism is a **digit-top pinch**, not the
  forced-top corner pinch of Theorem ALLK-E (nothing is forced on the cube:
  the α, β tops are free up to k−2): reindex each Bm anti-diagonal's
  contribution from the pairing-cell coordinates to the **Cauchy
  coordinates** (s, q) = the actual α/β digit indices; the r-weight
  `r_{s+q−d−k}` forces `s+q >= d+k`, which makes every window-boundary term
  carry a factor α_m or β_m with m ≥ k−1 — a digit the cube does not have —
  so the anti-diagonal window is invisible and each family's restricted sum
  equals a **full Cauchy coefficient**; over F2 the self-Cauchys then
  collapse by **pairwise cancellation** ((s,q) ↔ (q,s)), leaving exactly one
  digit each, while the mixed Cauchy (AB)_n stays whole. Per anti-diagonal
  m = t+k−1 exactly the r-weighted triple
  `r_t·[(A²)_{t+k+d} ⊕ (AB)_{t+k+d} ⊕ (B²)_{t+k−1+d}]` survives — Formula P.
  The fold `c_0 = χD_k = 1` enters as `r_0 = 1` (the unweighted t = 0 term).
- **O2 (J-family, x and y, all i ≥ 0) — PROVED-GENERAL** (Theorem C): the
  **decimation lemma in its exact form**
  `Σ_{t≥0} r_t χD_{2t+Q}·[1 ≤ 2t+Q ≤ k] = r_{k−Q}` (via `r(z²)c(z) = r(z)`
  on the reversed series) makes each of the six y-family / four x-family
  coefficient channels cancel against its Ψ-partner. **The
  drop-the-constraint version of the decimation lemma is FALSE** — failure
  item F2 of the note, caught symbolically at Q ∈ {0, −2}; do not quote the
  dropped-constraint form anywhere.
- **O3 (const-identity) — PROVED-GENERAL** (Theorem D): `(De·Do)_N = 0` for
  all N ≥ k, so the r-weighted sum collapses to its single corner term
  `(De·Do)_{k−1} = δ_{k−1}` — the **fold is the entire mechanism** (without
  χD_k = 1 both parities give 0).

**Consequences (all proved-general in the same note):**

- **[W3] UNCONDITIONAL** — Theorems W3-top, W3-rec (the previously
  machine-only d = 0 base S4b now has a general proof: the depth shift
  swaps the folded De/Do and the decimation lemma finishes it), W3-h0.
- **[E] UNCONDITIONAL** — the constant-maker h* = (F, Ψ(0), …, Ψ(k−1))
  makes the reduced exponent constant, `E ≡ δ_{k−1}`; the survivor set is
  the **explicit graph** `S = {(u, h*(u))}`.
- **[W2] UNCONDITIONAL at the boundary stratum** — magnitude **and** sign:
  `W_inc = (−1)^{d_{L−2}} 2^{3L+1}` for **every** survivor, all `k >= 2`
  (all `L >= 3`); the L7 sign confirmed at all 65,536 survivors.
- The **α-linearity factorization of Φ_c** (the [R] reduction) is
  unconditional (no longer modulo O1).
- **G9.1(d) (the Ĥ-only table) UNCONDITIONAL** (PT-8 consumed only [W3]).
- **G9.1(c) (magnitude `2^{7L+9}`) now conditional on [R] ALONE**
  (PT-9; [E] and [W2] are unconditional).

**Wave-10 hostile review verdicts** (`WAVE10_HOSTILE_REVIEW.md` landed; no
counterexample found): CARRIER_OPEN_C_FINAL **SURVIVES** (34,953 exact
checks to k = 14, boundary `L = k+2` included, double-run identical);
G4_CRITICAL_LINE **SURVIVES** (972 + 3840 + 1152 + 131,072 points including
the exhaustive t = 8 cell and both dirty cells); PAIRING_HYPOTHESES
**SURVIVES** (symbolic re-derivation k ≤ 8, the k = 6 h0 byte-match
confirmed TRUE, the L7 survivor stratum independently regenerated — E-boundary
closed form and Gauss law at 65,536/65,536); WIDTH8_CENSUS **SURVIVES** as
measured, with the novelty downgrade below.

**DP(v,L+1) = n_pos(v,L) RELABELED: tautology/bookkeeping identity, NOT a
conjectured law** (review section 4.3). For `v < L` the identity is a
**two-line tautology** given the reduction mod `q^L`: (1) a witness of a dp
child `S'` reduces mod `q^L` to a witness of its truncation `S` (child
digits only enter at `q^{L−1}`, `q^L`), so `S'` dp ⟹ accepted ⟹ parent
accepted; (2) `S' ↦ (trunc(S'), pattern)` is injective with definitional
inverse. The 21/21 table verifies bookkeeping, not a new counting
phenomenon; the note's Open-11 framing overstated the bijection's
difficulty. The real difficulty — and the open item — is the **closed-form
lift accounting**: evaluating `n_pos` in closed form (regen = 8 lifts;
`DP = 8·REGEN` + artifact births; the x4 recurrences), which needs the
artifact-carryover mechanism and stays open. The `v = L` boundary failure
of the naive bijection is a convention boundary, not a counterexample.

**Blocker list for `invlim(2) = 9088/19685` — now exactly three items**
(rewritten in `UNIFIED_PROOF_DRAFT.md` section 5, G18):

1. **[R]/O4** — the general-`L` value/plateau/support laws of the [R] phase
   and the R4 fiber law at `L >= 7` (the sole residual of the pairing
   chain; G9.1(c) hangs on it alone);
2. the **G4 critical-line residue** — the rank-composition law
   `rank K = max(p0, max(0, r−t))` off the line, head invertibility on it,
   the sign-displacement proofs, and a non-algorithmic `(s, sig)` closed
   form (smallest dirty cells (3,2,4) and (3,1,5));
3. the **boundary sign at `k = L−1`** — the measured stratum law's sign is
   a *different* Gauss sum (over the in-stratum sub-cube) from the [W2]
   boundary-stratum sign the closure proved; support and magnitude are
   proved.

**(Superseded 2026-12-18, later the same day: all three items are closed —
items 1 and 3 by `O4_R_LAWS.md`, item 2 by `G4_CRITICAL_FINAL.md` — the
blocker list is EMPTY, pending the final hostile review of
`G4_CRITICAL_FINAL.md`; see the next section.)**

Still open but **not on the [LAW] route** (classification debt): the
independent S/E line review (no wave has covered it); G15's deep-stratum
doubling; G11 Open-3 / boundary-census classification (`unit_exceptional`
cutoff `L >= 9`); and the DD_BIAS G9 sub-items — `σ_L` closed form, cascade
digits `i >= 5`, the `f_L = σ_{L−1} ⊕ h_1` recursion proof, odd-H laws.
**In flight:** an o4-gauss-law agent is running on [R]/O4 + the boundary
sign; `notes/kcov3/O4_R_LAWS.md` was not yet on disk at this revision —
when it lands, fold it into the G9/[R] scoreboard entries.
(Update 2026-12-18, later the same day: it LANDED — `O4_R_LAWS.md` closes
[R]/O4, the σ_L sign law, and the boundary sign at `k = L-1`; and the G4
critical-line residue closed the same day, `G4_CRITICAL_FINAL.md` — **the
blocker list is now EMPTY, pending the final hostile review of
`G4_CRITICAL_FINAL.md`; see the next section**.)

**Integrity boundaries unchanged:** no key recovery, no plaintext recovery,
no complete encryption attack, no deployed or standardized scheme impact,
no contradiction of BJTW. (Status superseded 2026-12-18, later the same
day: the three items above are all closed and the blocker list is EMPTY —
`9088/19685` is unconditional within the campaign model, pending the final
hostile review of `G4_CRITICAL_FINAL.md`; see the next section. Finally
superseded by the CAMPAIGN CLOSED section: the verdict landed,
UNCONDITIONAL-CONFIRMED — no pending-review caveat remains.)

## 2026-12-18 G4 critical line closed: blocker list empty

The G4 critical-line closure note landed: `G4_CRITICAL_FINAL.md`
(+ machine-readable `results/g4_critical_final.json`; exact battery in
`~/scratch/g4_final/`, double-run identical modulo timing, 0 failures;
read-only reuse of the certified prior engines `~/scratch/g4int/`,
`~/scratch/g4open/`, `~/scratch/g4crit/`). The same day, the O4 closure
note landed (`O4_R_LAWS.md` + `results/o4_r_laws.json`): [R]/O4 closed at
general L, the σ_L sign law closed, the certified L7 R4 "1:2:1" record
shown to be a subsampling artifact with the true fiber law proved, and the
boundary sign at `k = L-1` closed (Theorem BS). With both, **the G18
blocker list for `invlim(2) = 9088/19685` is EMPTY.**

> **⚠ FINAL HOSTILE REVIEW IN FLIGHT — the governing caveat.** A
> g4final-hostile-review agent is RUNNING on `G4_CRITICAL_FINAL.md`;
> `G4FINAL_HOSTILE_REVIEW.md` was NOT on disk at this revision. Until its
> verdict lands, the exact status of the conclusion is: **`invlim(2) =
> 9088/19685` is unconditional within the campaign model (all G1-G17
> inputs proved-general), pending the final hostile review of
> `G4_CRITICAL_FINAL.md`** — it is not yet a theorem, and the words
> "conditional candidate" stay in external-facing statements until the
> review verdict exists. (`O4_R_LAWS.md` falls under the campaign's
> standing hostile-review requirement as well; the in-flight review named
> here targets `G4_CRITICAL_FINAL.md`.)
>
> **(Superseded 2026-12-18, later the same day: the verdict LANDED —
> `G4FINAL_HOSTILE_REVIEW.md`, CLAIM-SHRUNK, closure confirmed — and
> `BS_SCOPE_RESOLUTION.md` closed blocker 3 at proved-general grade with
> verdict UNCONDITIONAL-CONFIRMED. See the CAMPAIGN CLOSED section below.)**

**The mechanism** (one observation the predecessor's corner analysis
missed). For a **Hankel** coupling matrix `K[i][j] = g_(i+j)` (Theorem C1),
the anti-triangular corner read off the **profile's own top anti-diagonal**
`T = max{m : g_m = 1}` has determinant exactly 1 (Theorem G1): in the
row-ascending / column-descending ordering the corner is upper triangular
with unit diagonal, and the "junk band" that corrupted the h-sheet and
B-sheet corners (the recorded obstruction of `G4_CRITICAL_LINE.md` §7 item
12) sits strictly on the harmless side — strictly above the diagonal of
this ordering, where dirt is determinant-invisible. The committed top laws
(C2) already pin `T` in every regime (`T = p0-1` staircase side, `T = w-1`
f side, `T = tau <= p0-2` on the line). Everything follows by corner
*replacement*, not new estimates:

- **Rank composition off the line** `rank K = max(p0, max(0, r-t))` —
  Theorem G2, PROVED-GENERAL (three regimes, each by G1 at the profile top).
- **Head invertibility** `s = tau+1` on the line — Theorems G1+G5.
- **The profile S-reduction** `Psi = corr(rD, S)` — Theorem G3 (Frobenius
  self-convolution collapse); re-derives the C2 top-law machinery in one
  line each and identifies the precritical flip (the window's top digit
  entering the `j = 0` S-correlation term).
- **Radical law + never-zero off the line** — Theorem G4.
- **The `(s, sig)` closed form on the line, engine-free** — Theorems
  G5+G6: `tau = max{m : G_m = 1}` over `p0-1` explicit digit bits `G_m`,
  then `SJ = (-1)^(f0 ⊕ dp) 2^(2L-s)` with `dp` by an explicit `O(tau^2)`
  back-substitution. No matrix construction, no rank computation, no pivot
  search, no inversion — the non-algorithmic closed form the blocker asked
  for. The long-open `degprobe` question is answered with exact ANFs
  (degree 3 at `(3,2,5)`, degree 5 at `(4,3,7)`): the maps are genuinely
  nonlinear in the low digits, so the explicit-solve form IS the closed
  form.
- **The `p0 = 1` residual** (the `(2,1,3)` zero locus) — Theorem G7: the
  exponent collapses to `f0 ⊕ (h_0 ⊕ chiD_(t-1)) v_0`; zero iff
  `h_0 != chiD_(t-1)`.
- **Sign displacements** — Theorem G8(a) (pure-h piece) PROVED-GENERAL;
  the two auxiliary piece-identities **G8(b) carried at exact-symbolic
  grade (full free-digit cubes, `t <= 5`, both dirty cells) + per-point
  machine grade, flagged honestly, and NOT consumed by the closed form**
  (G6 computes `dp` from scratch; G8(b) would only upgrade the off-line
  sign display from explicit-solve form to the one-line rigid formula).

Machine verification: exact double-run battery S1-S5 (3000-point all-regime
sweeps; exhaustive theorem cells `t = 2..4`; fresh cells `t = 8, 9` with
exhaustive `chiD`; committed-census reproductions e6 (all 48 cells,
2,134,656 points), R3, R1-C/D with exact multiset matches; value-set
completeness; full-cube symbolic identities) — 0 failures.

**The consumption list** (from `G4_CRITICAL_FINAL.md` §10 — the complete
statement of what the empty-blocker-list conclusion consumes; all
proved-general unless graded):

- This note: G1 (Hankel top-corner lemma), G2 (rank composition), G3
  (profile S-reduction), G4 (radical + never-zero), G5 (`s` closed form /
  head invertibility), G6 (complete `(s, sig)` closed form, engine-free),
  G7 (`p0 = 1`), G8(a) (pure-h displacement piece) — all PROVED-GENERAL.
- Committed, consumed as proved-general: Theorem C1 + span bound
  (`G4_CRITICAL_LINE.md` §1), Lemmas I1/I2(a,b,d) (`G4_SHORT_INTERIOR.md`
  §1-2), INNER Lemma 7 (`INNER_PROMOTION_G1G2.md`), the window-digit
  height truncation.
- Carried at exact-symbolic + machine grade (flagged, **not consumed by
  the closed form**): G8(b) — the two auxiliary off-line displacement
  piece-identities.
- Machine laws consumed elsewhere in the campaign, unchanged:
  `f0 = chiD_(t-1)` (display convenience only), critical-line value-set
  completeness at censused cells (re-verified, S4).

**Where this leaves the campaign.** The former three-item blocker list is
empty: [R]/O4 and the boundary sign closed by `O4_R_LAWS.md`; the G4
critical-line residue (its last item) closed by `G4_CRITICAL_FINAL.md`.
Everything blocking `invlim(2) = 9088/19685` inside the campaign model is
proved-general; the ONLY remaining gate is the in-flight hostile review.
Off-route classification debt is unchanged and **non-blocking**: the
independent S/E line review; carrier Open A/B debt (the CA-converse, Open
B's cubic Gauss sum); G15 deep-stratum doubling; G11 Open-3 /
boundary-census classification (`unit_exceptional` cutoff `L >= 9`); the
DD_BIAS sub-items (cascade digits `i >= 5`, the `f_L = σ_{L-1} ⊕ h_1`
recursion proof, odd-H laws — the σ_L sign law itself is closed by
`O4_R_LAWS.md` §6). Full integration:
`UNIFIED_PROOF_DRAFT.md` sections 3, 5, 7.

**Refreshed user-action items (agent cannot do):**

1. **Erratum**: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement text —
   still pending submission. Unchanged by this round.
2. **Revision decision (ePrint 2026/3290)**: the `m=2` ladder's inputs are
   all proved-general and the G18 blocker list is EMPTY — so the paper
   drafts can be **upgraded from conditional to unconditional framing
   AFTER the review verdict lands**. Either wait for
   `G4FINAL_HOSTILE_REVIEW.md` and revise with unconditional framing, or
   revise now stating explicitly: "unconditional within the campaign
   model, pending the final hostile review." Decision needed.
   (Superseded 2026-12-18: the verdict has landed — upgrade to
   unconditional framing outright; see the CAMPAIGN CLOSED section below.)
3. **Venue (cic2027 / crypto2027)**: same gating as item 2 — the drafts
   (`paper/crypto2027.pdf` exists untracked) can be upgraded from
   conditional to unconditional framing AFTER the review verdict; if a
   deadline forces submission before the verdict, keep the pending-review
   caveat prominent in the status line.
   (Superseded 2026-12-18: the verdict has landed; see the CAMPAIGN CLOSED
   section below.)

## 2026-12-18 CAMPAIGN CLOSED: invlim(2) unconditional

**The verdict has landed. `invlim(2) = 9088/19685` is UNCONDITIONAL within
the campaign model.** Every G1-G18 blocker is closed at proved-general
grade; the last hostile review confirmed it.

**The verdict chain.** `G4FINAL_HOSTILE_REVIEW.md` (§6) returned
**CLAIM-SHRUNK** on `G4_CRITICAL_FINAL.md`: no counterexample found, no
failing consumption inside the G4 note's own conclusions, and the
critical-line residue sub-items (i)-(iv) plus the `p0 = 1` closure G7
confirmed closed — with two named conditions: (α) the boundary-stratum
sign law Theorem BS's scope tension must be resolved at general-`k` grade,
and (β) the off-line sign displacements are consumed in the
**explicit-solve form** (G8(a) + the G1 head machinery) — proved-general —
and not in Law I3's rigid one-line display, whose residual piece-identities
G8(b) remain exact-symbolic + machine grade and are NOT consumed (recorded
as required, `BS_UPGRADE.md` §0.1). `BS_SCOPE_RESOLUTION.md` then
discharged (α) the same day and returned **UNCONDITIONAL-CONFIRMED**.

**The scope-bridge mechanism** (the new mathematics;
`BS_SCOPE_RESOLUTION.md` §§4-5). Theorem BS's derivation
(`BS_UPGRADE.md` §§2-6) computes the **in-stratum** cube Gauss sum
(α, β ∈ F2^(k-1)), while every certified numeric check summed the **full
cube** (α, β ∈ F2^k — a 4x larger object), and the certified boundary
checks never touched off-graph stratum characters. The stalled reviewer
read this as a defect; the resolution shows it is bookkeeping, void as
mathematics:

- the derivation's object **is** the object Theorem BS's SelSum law
  consumes: at even centers the stratum-bin sum equals the survivor sum
  (A2, proved-general) and the survivor set is exactly the in-stratum
  h*-graph (EXCL E1/E2 proved-general at the boundary + O1 §8
  unconditional);
- the **Scope-Bridge Lemma** (new, proved at general `k >= 3`):
  `ψ_full ≡ ψ_in` per (center, dl) — every off-quadrant term carries a
  negative-index σ or an A_0/B_0 factor that vanishes on the even scope —
  so the three off-quadrants' (α,β)-sums vanish identically at even
  centers (Corollary 4.3) and the full-cube and in-stratum objects are the
  **same integer**;
- the stratum rows themselves — including the off-graph characters the
  certified checks never touched — are now checked directly at all even
  centers of L4-L6 under all three bin-set conventions (0 bad);
- the two retracted checker assertions (the L7 onezero re-interpretation;
  the off-graph individual-bin zeros) are confirmed correct and mechanized:
  off-graph h0-pairs are both-nonzero with exactly opposite measured
  values (zero violations in 349,184 census pairs) and cancel exactly at
  even centers.

**Verification grade.** ~3.4M exact comparisons, double-run deterministic,
zero failures (`results/bs_scope_resolution.json`): the Scope-Bridge at
~1.8M (center, dl) pairs, the boundary-sign G-law at ALL 559,232 even
centers of L4-L7 — including the **first exhaustive L7 verification**
(524,288 centers) — and the stratum rows off-graph characters included.
The G18 blocker list is empty; **`invlim(2) = 9088/19685` is unconditional
within the campaign model** — the campaign model being the rank-one
uniform-bit even-modulus setting (full scope statement:
`UNIFIED_PROOF_DRAFT.md` section 7; Theorem BS keeps `k = 2` out of scope;
no consumer).

**Classification debt (non-blocking; real, and it stays).** The theorem is
closed; the following is not, and none of it blocks anything: the
independent S/E line review (no wave has covered it); carrier Open A/B
debt (the CA-converse `rho = 2k ⟹ onezero`; Open B's cubic Gauss sum);
G15's deep-stratum doubling at general width (affects only the `v = L`
conditional reading); G11 Open-3 / boundary-census classification
(`unit_exceptional` empty through L = 8, cutoff `L >= 9`); the G4
algebraic-residual debt (the collapse-law step, the general-`t` hybrid
sign boundary, the algebraic proofs of `f0 = chiD_(t-1)` and the chiD=1
value law, and the general-`(t, r, p0)` proof of G8(b) — carried at
exact-symbolic + machine grade, NOT consumed); and the DD_BIAS G9
sub-items (the compact closed-form `sigma_L` display — the σ_L sign law
itself is closed —, cascade digits `i >= 5`, the
`f_L = σ_(L-1) ⊕ h_1` recursion proof, odd-H laws).

**Integrity boundaries unchanged:** no key recovery, no plaintext
recovery, no complete encryption attack, no deployed or standardized
scheme impact, no contradiction of BJTW. The unconditional statement
lives inside the campaign model; nothing here extends beyond it.

**Refreshed user-action items (agent cannot do):**

1. **Erratum**: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement
   text — still pending submission. Unchanged by this round.
2. **ePrint 2026/3290 revision**: the review verdict has landed, so the
   revision can now be **upgraded to unconditional framing outright** —
   no pending-review caveat is needed anywhere. State the scope (the
   rank-one uniform-bit even-modulus campaign model) with the same care
   as elsewhere; the paper drafts already carry the upgraded framing.
   Only the timing decision remains.
3. **Venue decision (cic2027 / crypto2027)**: the follow-up paper's
   central result — the exact two-sample inverse limit, `9088/19685` — is
   now proved; `paper/followup_inverse_limit_skeleton.tex`'s conditional
   subsection has been upgraded to the theorem statement (scope and
   EXPAND markers preserved). Choose the venue and slot the follow-up;
   the main drafts carry the unconditional two-sample value with its
   scope caveat.

Full integration: `UNIFIED_PROOF_DRAFT.md` sections 5 (G18, final verdict)
and 7 (closing statement).

**Integrity boundaries unchanged:** no key recovery, no plaintext
recovery, no complete encryption attack, no deployed or standardized
scheme impact, no contradiction of BJTW. The `m=1` constants `4/7`,
`3923/8680`, `1269/2480` and the refutations/squeeze cap are unaffected.
(Status superseded 2026-12-18, later the same day: the verdict has landed —
`9088/19685` is unconditional within the campaign model; see the CAMPAIGN
CLOSED section above.)

Date: 2026-12-15. Everything below is live on `main` of
`github.com/nikolas-sapa/crypto-research-kcov-mlwe`.

## Proved and published

| Result | Where |
|---|---|
| Six-rung relaxation law `rho_s = 9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))` | `paper/main.tex`, hostile audit `notes/kcov3/SIX_RUNG_HOSTILE_VERIFICATION.md` |
| Fixed-n growing-m exact acceptance = even-rung law; diagonal `9/20` | `notes/kcov3/EXACT_FULL_PRECISION_ASYMPTOTICS.md` |
| Affine-hull extraction theorem (canonical inputs, power-of-two precision) | `notes/kcov3/AFFINE_HULL_THEOREM.md` + hostile audit |
| Inverse limit `m=1`: `a_infty = 3923/8680`, `r_infty = 1269/2480` | `notes/kcov3/INVERSE_LIMIT_INVARIANCE_PROOF.md` |
| Joint `(n,m)` random-branch acceptance limit `9/20` along every joint path | `notes/kcov3/JOINT_FOURIER_MIXING.md` + hostile audit |
| Unconditional refutations `a_infty >= 111/256 > 3/7`, `r_infty >= 1801/3584 > 1/2` | same |
| Scrambling ingredients exact-verified finite math (norms, sums, unit multiplication) | `notes/kcov3/SCRAMBLING_UNIFORMITY.md` |
| ePrint erratum package (norm-image proof line, needs submitter access) | `notes/kcov3/EPRINT_ERRATUM.md` |

## Mission 1: CLOSED — Conjecture U proved 2026-12-15 (`CONJECTURE_U_PROOF.md`)

Spec: `notes/kcov3/SCRAMBLING_UNIFORMITY.md` sections 1-3. Statement:

> For every K and every J < K-2, the map from `(a0,a1) in (F2[q]/q^K)^2` with
> `v_q(Q) = J` (Q = a0^2 + q a0 a1 + q a1^2) to the free digit tuple at positions
> J+2..K-1 of Q is exactly uniform.

Exact-verified through K=12 (2^24 exhaustive inputs, zero deviations). Conjecture U is
proved; the corrected `m=1` inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.

Known dead ends: fiberwise linear invertibility (`matrix_test.c`, rank ~K/2 always);
naive triangularity (quadratic coupling reaches index m-1, degenerate coefficients).

Untried promising angles: induction on K via lift-fiber counting with exact pairing;
character-sum/orthogonality over F2; ramified-extension norm structure
(`F2((t))/F2((t^2))`); the multiplicative group action of norm units.

Reproduce evidence: `gcc -O3 -o t experiments/tuple_audit.c && ./t 12`,
also `sum_audit.c`, `hmult_audit.c`, `matrix_test.c` in `experiments/`.

## Mission 2: REVISED — old `9/20` equality refuted for inverse limit

The relaxation stationary floor remains `9/20`, but the nonunit inverse limit is now
`3923/8680`. The earlier equality claim is therefore false; shared stripping machinery
still explains the common denominator structure. See `INVERSE_LIMIT_INVARIANCE_PROOF.md`.

## Mission 3: CLOSED ASYMPTOTICALLY — exact finite `invlim(2)` remains open (SUPERSEDED 2026-12-18: `invlim(2)` is closed — see the CAMPAIGN CLOSED section above)

Squeeze theorem proved (liminf `>= 9/20` every path; advantage capped at `11/20`). The missing upper-side convergence is now proved by precision-uniform joint Fourier mixing: `invlim(m) -> 9/20`, hence random-branch acceptance tends to `9/20` along every joint `(n,m)` path in the independent-covariance uniform-bit rank-one model. See `JOINT_FOURIER_MIXING.md`, its hostile memo, and `results/joint_fourier_mixing.json` (`all_pass: true`). The exact value `invlim(2)` and optimized finite-`m` mixing rates remain open. (Superseded 2026-12-18: `invlim(2) = 9088/19685` is proved, unconditional within the campaign model; optimized finite-`m` mixing rates remain open.)

## User-action items (agent cannot do)

1. Apply ePrint erratum: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement
   text. Still pending.
2. Decide whether/when to revise ePrint 2026/3290 with the inverse-limit
   results. The `m=1` constants (`4/7`, `3923/8680`, `1269/2480`) are
   hostile-verified and revision-ready; the `m=2` ladder's inputs are all
   proved-general and the G18 blocker list is EMPTY (`9088/19685` is
   unconditional within the campaign model, pending the final hostile
   review of `G4_CRITICAL_FINAL.md` — in flight; see the 2026-12-18 G4
   section above) — so the paper drafts can be upgraded from conditional
   to unconditional framing AFTER the review verdict lands: either wait
   for `G4FINAL_HOSTILE_REVIEW.md` and revise unconditionally, or revise
   now with the pending-review caveat stated explicitly. Decision needed.
   (Superseded 2026-12-18: the verdict has landed — upgrade to
   unconditional framing outright; see the CAMPAIGN CLOSED section above.)
3. Venue decisions for cic2027/crypto2027 drafts. Note: `paper/crypto2027.pdf`
   exists untracked in the working tree. Same gating as item 2: the drafts
   can be upgraded from conditional to unconditional framing AFTER the
   `G4_CRITICAL_FINAL.md` review verdict; if a deadline forces earlier
   submission, keep the pending-review caveat prominent.
   (Superseded 2026-12-18: the verdict has landed; the drafts carry the
   unconditional framing; see the CAMPAIGN CLOSED section above.)

## Integrity boundaries (never cross in writeups)

No key recovery, no plaintext recovery, no complete encryption attack, no deployed or
standardized scheme impact, no contradiction of BJTW. Conjecture U is proved; the `m=1`
inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.
