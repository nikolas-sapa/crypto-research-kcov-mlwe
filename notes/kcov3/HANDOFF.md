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

Still open but **not on the [LAW] route** (classification debt): the
independent S/E line review (no wave has covered it); G15's deep-stratum
doubling; G11 Open-3 / boundary-census classification (`unit_exceptional`
cutoff `L >= 9`); and the DD_BIAS G9 sub-items — `σ_L` closed form, cascade
digits `i >= 5`, the `f_L = σ_{L−1} ⊕ h_1` recursion proof, odd-H laws.
**In flight:** an o4-gauss-law agent is running on [R]/O4 + the boundary
sign; `notes/kcov3/O4_R_LAWS.md` was not yet on disk at this revision —
when it lands, fold it into the G9/[R] scoreboard entries.

**Integrity boundaries unchanged:** no key recovery, no plaintext recovery,
no complete encryption attack, no deployed or standardized scheme impact,
no contradiction of BJTW. `9088/19685` remains a sharp conditional
candidate conditional on the three items above — not a theorem.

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

## Mission 3: CLOSED ASYMPTOTICALLY — exact finite `invlim(2)` remains open

Squeeze theorem proved (liminf `>= 9/20` every path; advantage capped at `11/20`). The missing upper-side convergence is now proved by precision-uniform joint Fourier mixing: `invlim(m) -> 9/20`, hence random-branch acceptance tends to `9/20` along every joint `(n,m)` path in the independent-covariance uniform-bit rank-one model. See `JOINT_FOURIER_MIXING.md`, its hostile memo, and `results/joint_fourier_mixing.json` (`all_pass: true`). The exact value `invlim(2)` and optimized finite-`m` mixing rates remain open.

## User-action items (agent cannot do)

1. Apply ePrint erratum: `notes/kcov3/EPRINT_ERRATUM.md` has exact replacement
   text. Still pending.
2. Decide whether/when to revise ePrint 2026/3290 with the inverse-limit
   results. The `m=1` constants (`4/7`, `3923/8680`, `1269/2480`) are
   hostile-verified and revision-ready; the `m=2` ladder remains a conditional
   candidate (`9088/19685`, conditional on [R]/O4 + the G4 critical-line
   residue + the boundary sign at `k = L-1` — O1-O3 are closed and
   hostile-reviewed, see the 2026-12-18 section above) — so either revise
   now with the explicit conditional status, or wait for the [R]/O4 closure
   (`O4_R_LAWS.md` agent in flight). Decision needed.
3. Venue decisions for cic2027/crypto2027 drafts. Note: `paper/crypto2027.pdf`
   exists untracked in the working tree.

## Integrity boundaries (never cross in writeups)

No key recovery, no plaintext recovery, no complete encryption attack, no deployed or
standardized scheme impact, no contradiction of BJTW. Conjecture U is proved; the `m=1`
inverse-limit constants are `4/7`, `3923/8680`, and `1269/2480`.
