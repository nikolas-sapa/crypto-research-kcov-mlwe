# Regeneration orthogonality and mass transport at general width (G12)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: G12 of `UNIFIED_PROOF_DRAFT.md` §5 ("Prove general regeneration
orthogonality and mass transport"). Machine-readable companion:
`results/regen_orthogonality_g12.json` (top-level `all_exact_checks_pass`;
every number below is an exact integer or exact fraction). Scratch harness:
`~/scratch/g12_regen/` (pure Python `int`/`fractions`; no floating point
anywhere; the L5 measure was built twice by independent routes).

**Headline.** The literal G12 target statement — "at general width, every
automaton-selected affine lift coset is transverse to all biased
digit-marginal characters of its parent cylinder, so parent mass ratios
transport exactly" — is **FALSE at general width**, and this note proves the
correct replacement. At transition 4→5 exactly 16 in-scope transport rows
(8 in stratum v=1, 8 in stratum v=0) have a dd-constant automaton coset while
their parent's dd digit-marginal coefficient is nonzero (`C_dd = ±2^44`), so
the biased character is constant on the selected coset and **per-coset
transport fails by exactly ±2^43**. What survives — and is what the chain
recursion (Lemma L2 / G13) actually consumes — is **census-level transport**:
at both audited transitions the failures cancel by exact partner pairing, the
selected census mass equals `Σ_P ρ_P · cyl_P` in every stratum, and the chain
ratios continue exactly (`r_1 = 1`, `r_2 = 9/8`, `r_3 = 73/64` at width 5).
The precision-4 per-coset transport recorded in `AGENT_REGEN_ORTHOGONALITY.md`
was a coincidence of the width-2 boundary structure (its exceptional class
never overlaps the biased class there); it must not be promoted.

## 0. Ledger (read this first)

```text
PROVED-GENERAL   Theorem A (affine-selection mass formula + transport
                 criterion), Corollary A.1 (codim-1 reduction: the constraint
                 normal is the UNIQUE character that can break transport),
                 Corollary A.2 (Exc-classification of the failing normals,
                 given the width-m direction law).  Pure F2/Fourier algebra;
                 no induction on L, no finite step.
PROVED-FINITE    Proposition B (selected set = death-positive lifts, affine
                 coset, strip-pullback form: re-verified 72/72 m>=2 rows at
                 3->4 and 576/576 m>=3 rows at 4->5, plus the inherited
                 664/664 audit); Theorem D (exact width-5 anatomy: 16 failure
                 rows, excesses ±2^43, pairwise cancellation, census-level
                 transport in every stratum, chain ratios at width 5);
                 the L4 reproduction of all 11 curated transport rows;
                 every measure control.
HYPOTHESIS (labeled)  H1 = G8 (concurrent, another agent): biased digit-marginal
                 support ⊆ {0, χ_d} for the transport-scope cylinders.
                 H2 = the width-m direction law at m >= 5 (canonical form
                 (1,β,α,α); proved-inherited at m=2, verified at m=3,4).
OPEN             the general-width dd-bias law (which parents have C_dd != 0 —
                 a G9-class problem); the general pairing/cancellation theorem
                 behind census-level transport; the general birth/deep
                 death-positive-lift coset law; per-coset transport at general
                 width (refuted, see NK1).
```

Integrity: this note EDITS NO EXISTING FILE and makes no inverse-limit or
cryptographic claim. Where a statement rests on a concurrent or inherited
input, it is named in place.

## 1. Setting and conventions

Exactly those of `AGENT_FIBER_REDUCTION.md` §0 and
`AGENT_BOUNDARY_CONTROL.md` §0: `R_L = F2[t]/(t^L)`, `q = t = 2`; state
`S = (H,A,B,D)`, `H,D ∈ R_L`, `A,B ∈ R_{L-1}`; witness `z = (x,y) ∈ R_{L-1}^2`;
`F_L(S;z) = D ⊕ H·N_L(z) ⊕ q(Ay ⊕ Bx)`, `N_L = x^2 ⊕ qxy ⊕ qy^2`;
`deathinfo(S,L)` = the e=0-only linear-system death predictor (exact
`Fraction`); children of `S` = the 16 lifts to `L+1` with new digits
`(dd,a,b,h)` at positions `(L, L-1, L-1, L)`.

**Lift cube convention.** The lift tuple is `t = dd + 2a + 4b + 8h` (physical
order `(dd,a,b,h)`); characters `φ ∈ F2^4` use the same indexing;
`⟨φ,t⟩` = parity of the bitwise AND. (The census script
`experiments/verify_regeneration_law.py` packs its pattern with bit1=`b`,
bit2=`a`; every index below is converted to the physical order, per the
standing packing warning.)

**Deep-lift convention (fixed here, used by all censuses).** For the deep
parent `(0,0,0,0)` at `H=0, (A,B)=0`, the death-positive lift `t = 0` (the
deep continuation, `H' = A' = B' = 0`) belongs to the deeper stratum's own
collapsed ledger, not to the current chain class; the selected set is the rest.
This convention is forced by the 11-row reproduction (`results/agent_regen.json`
boundary row: selected lifts `[8,9]`, the two newborn births), and it is the
only convention under which the boundary row transports.

**Measures.** L4: the cached `work/dist4_measure.pkl`
(sha256 `cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256`;
total exactly `2^56`). L5: built exactly by the character route
(`W(χ) = W_init(χ)·W_inc(χ)^2`, `W_init(χ) = (−1)^{χH_0}·Nhat(χD)^3`, exact
integer FWHT over `2^18` characters), certified four ways (§6). Total exactly
`2^70`.

## 2. Theorem A (affine-selection mass formula and transport criterion) — PROVED-GENERAL

Fix an accepted parent `P` at precision `L`, its lift cube `F2^4`, the exact
child-mass marginal `m(t) = M_{L+1}(child_t(P)) ≥ 0`, `cyl = Σ_t m(t)`, and
the Walsh coefficients `C_φ = Σ_t m(t)(−1)^{⟨φ,t⟩}` (so `C_0 = cyl`; Walsh
inversion `m(t) = (1/16) Σ_φ C_φ (−1)^{⟨φ,t⟩}`). Let the selection be an
affine subspace `S = t_0 ⊕ V`, `V ≤ F2^4`, with annihilator
`V^⊥ = {φ : ⟨φ,v⟩ = 0 ∀ v ∈ V}` — for a constraint system `N_i·t = c_i`,
`V^⊥` is exactly the rowspace of the normals `N_i`.

**Theorem A.**

```text
sel(S) := Σ_{t∈S} m(t) = ρ·cyl + ρ·Σ_{φ ∈ V^⊥\{0}} C_φ·(−1)^{⟨φ,t_0⟩},
ρ = |V|/16.
```

*Proof.* Sum the inversion over `t ∈ t_0 ⊕ V` and exchange the finite sums:

```text
sel = (1/16) Σ_φ C_φ Σ_{t∈S} (−1)^{⟨φ,t⟩}
    = (1/16) Σ_φ C_φ (−1)^{⟨φ,t_0⟩} Σ_{v∈V} (−1)^{⟨φ,v⟩}.
```

The inner sum is `|V|` when `φ ∈ V^⊥` and `0` otherwise (if `φ ∉ V^⊥` the
functional `v ↦ ⟨φ,v⟩` is nonzero on `V`, so exactly half of `V` gives `−1`).
∎

Every step is an identity of finite `F2`/integer algebra; no width, no
induction, no finite extrapolation. (The proof is identical for any
`2^k`-point lift cube; only the normalizer `16` changes.)

**Corollary A.1 (transport criterion).** `sel = ρ·cyl` (exact mass-ratio
transport at density `ρ`) holds **iff** `Σ_{φ∈V^⊥\{0}} C_φ(−1)^{⟨φ,t_0⟩} = 0`.
Transversality — `V^⊥ ∩ supp = ∅`, where `supp = {φ ≠ 0 : C_φ ≠ 0}` is the
biased character support — is always sufficient; it is also necessary when
`|V^⊥| = 2`.

**Corollary A.2 (codim-1 reduction).** If `V^⊥ = {0,N}` (single affine
constraint with normal `N`):

```text
sel = cyl/2 + (C_N/2)·(−1)^{⟨N,t_0⟩},
```

so transport holds **iff `C_N = 0`**. The constraint normal is the *unique*
character that can break transport; every mixed character cancels
automatically on a hyperplane coset. This is the "general multi-character
annihilator statement" G12 asked for, and it is why:

- **literal kernel-membership selection is exactly wrong**: a character is
  constant on the coset iff it lies in `V^⊥` (then it contributes
  `±C_φ·ρ ≠ 0` when `C_φ ≠ 0`); choosing the coset inside a χ-kernel coset
  forces the non-cancelling configuration;
- **literal equal-dd selection is sufficient but not necessary**: equal dd
  counts iff `χ_dd ∉ V^⊥`; dd-constant cosets transport whenever `C_dd = 0`
  (rows `(2,0,2,4)`, `(6,0,2,4)` at 3→4; and, before its refutation below,
  the Exc-class rows with vanishing `C_dd`).

Both refutations are re-demonstrated mechanically in §7 (NC1, NC2).

## 3. Proposition B (the selection rule) — what provably picks the coset

The automaton-selected set is **the death-positive lift set**
`{t : deathinfo(child_t(P), L+1) > 0}` — a property of the automaton alone,
which never reads the biased marginal. At every audited width it is an affine
coset, and (for `m = L − v ≥ 2`) it equals the **strip-pullback** of the
positive-lift hyperplane of the stripped unit shadow
`S = (H ≫ v, A ≫ v, B ≫ v, D ≫ v)` at width `m`:

```text
m = 2 :  dd ⊕ (1⊕β)a ⊕ αb ⊕ αh = 1 ⊕ u(α⊕β⊕αβ)      [inherited: Boolean
                                                      elimination, 512/512]
m ≥ 3 :  dd ⊕ βa ⊕ αb ⊕ αh = c(S,m)                  [(α,β) = (X_0,Y_0) of S;
                                                      verified m = 3,4; H2
                                                      hypothesis at m ≥ 5]
m ≤ 1 :  codim ≥ 2 systems (births / deep)           [death-region law proved
                                                      all-L in DEATH_BOUNDARY_
                                                      CLASSIFICATION Thms 2-3;
                                                      the death-POSITIVE-lift
                                                      systems are proved-finite]
```

with `α = X_0 = A_v`, `β = Y_0 = B_v` (shadow bottom digits).

**Re-verification (this note, exact).** At 3→4: 72/72 `m ≥ 2` rows match the
shadow pullback (64 unit `m=3` rows + 8 `v1` `m=2` rows). At 4→5: 576/576
`m ≥ 3` rows match (512 unit `m=4` + 64 `v1` `m=3`). Combined with the
inherited 664/664 strip-pullback audit, the pullback law now stands at
**1312/1312** re-verified rows across `m = 2,3,4`, zero mismatches. `m ≥ 5`
remains unmeasured (open, inherited from G11).

The transport-relevant property of this rule is Corollary A.2: for the
canonical hyperplane cosets, the only character that can survive on the coset
is the normal itself, and the four normals that occur are exactly

```text
N ∈ { (1,0,0,0), (1,1,0,0), (1,0,1,1), (1,1,1,1) }   (dd-coefficient always 1)
```

so a mixed biased character (`χ_dd⊕χ_a`, `χ_h`, …) can never break transport
on a canonical coset. This is the precise sense in which "no digit-only
balancing rule is needed": the automaton does not select by cancellation; the
cancellation is forced except at the one normal that can carry a bias.

## 4. Theorem C (transversality classification at general width)

**Hypotheses.**
- **H1 = G8 (concurrent).** For every transport-scope parent cylinder the
  biased digit-marginal support is `⊆ {0, χ_d}` (single dd character).
  Status: being proved by another agent (`UNIFIED_PROOF_DRAFT.md` G8); used
  here only as a labeled hypothesis. Scope caveat from this note's data: the
  in-scope unit parents with `H ≡ 1 (mod 4)` and vanishing low digits, e.g.
  `(5,0,0,0)`, `(13,0,0,0)` at width 5, carry the single character
  `χ_dd⊕χ_a` with coefficient `±5·2^44`, not `χ_d` — see §8 (G8 handoff).
  H1 is used only to replace `C_N` by `C_{χ_d}` in the criterion.
- **H2 = the width-`m` direction law** of Proposition B (`m = 2` inherited
  proof; `m = 3,4` verified here; `m ≥ 5` hypothesis form).

**Theorem C.** Assume H2 and let `P` be a parent with a canonical hyperplane
selection at width `m ≥ 2`, normal `N_m(α,β)`. Then:

```text
χ_d ∈ V^⊥  ⟺  N_m(α,β) = χ_d  ⟺  (α,β) ∈ Exc(m),
Exc(2) = {(0,1)},   Exc(m≥3) = {(0,0)}
```

(the equivalences are two-line algebra on `N = (1,1⊕β,α,α)` resp.
`N = (1,β,α,α)`). Hence, **unconditionally of H1**:

```text
transport holds  ⟺  C_{N_m(α,β)} = 0,
```

and **under H1** this becomes: transversality (hence transport) fails
**exactly** on the class

```text
F(P)  ⟺  (α,β) ∈ Exc(m)  and  C_dd ≠ 0,
```

with failure excess exactly `±(1/2)·C_dd·(−1)^c`, where `c` is the coset's
constant dd value (for `N = χ_d` the coset is dd-constant with `c = c(S,m)`).
For the codim ≥ 2 selections (births `m ≤ 1`, deep): at the audited widths
`V^⊥` never contains `χ_d` (birth systems `{a=0, dd⊕b=1}` /
`{a=1, dd⊕h=1}`, deep `{h=1, a=0, b=0}` on the selected sets; direct span
computation), so under H1 they are unconditionally transverse; their coset
laws at general width are inherited only up to the death-boundary theorems and
remain ledgered below.

**This is the honest general-width transversality theorem:** it is a
reduction, not a blanket statement — the residual content "Exc-class ⟹
`C_dd = 0`" is a statement about the parent measure (the dd-bias law), and it
is **false in general** (§5, NK1/NK2).

## 5. Theorem D (exact width-5 anatomy and census-level transport) — PROVED-FINITE

### 5.1 Reproduction at 3→4 (exact, exhaustive)

All 534 accepted parents at L3 swept; 123 rows with positive lifts; **0
transport failures, 0 transversality failures** (biased-support ∩ `V^⊥` empty
in every row, with the trivial character excluded); Lemma A's formula matches
the direct excess on 123/123 rows. The 11 curated rows of
`results/agent_regen.json` are reproduced exactly (support, ±2^37 magnitudes
and signs, cosets, densities 8/16, 4/16, 2/16, ratios 55/64, 57/64, 9/8,
73/64, 71/64, 73/64 — full table in the JSON). Chain censuses
(regen-parent lifts only, plus the birth/deep classes):

```text
v=0: 512 lifts, ratio 1        v=2: 8 lifts (births), ratio 9/8
v=1: 64 lifts,  ratio 1        v=3: 2 lifts (newborn births), ratio 73/64
```

— the published precision-4 chain table exactly.

### 5.2 The 4→5 transition (exact, exhaustive over all parents)

L5 measure certified (§6). All 7958 accepted parents at L4 swept (matching
`AGENT_BOUNDARY_CONTROL`'s accepted count exactly); 843 rows with positive
lifts; 683 in transport scope (v≥1 with even `A,B`; unit stratum; births;
deep). Results:

- **16 per-coset transport failures**, each with singleton-dd support and
  dd-constant automaton coset (`V^⊥ = {0, χ_d}`), each failing by **exactly
  ±2^43 = (1/2)·C_dd·(−1)^c**:

```text
v=1 (m=3), 8 rows: (H,0,B,0), H ∈ {2,6,10,14}, B ∈ {0,4}, D = 0;
     C_dd = −2^44 on all 8;  excess = +2^43 (B_2 = 0, coset dd = 1)
                              or −2^43 (B_2 = 4, coset dd = 0);
v=0 (m=4), 8 rows: (H,0,B,0), H ∈ {3,7,11,15}, B ∈ {0,4}, D = 0;
     C_dd = +2^44 (H_2 = 0) or −2^44 (H_2 = 1), flipped by the B_2-partner;
     coset dd = 1 on all 8;  excess = (1/2)C_dd·(−1) accordingly.
```

- **All other 667 in-scope rows transport exactly**, including biased
  non-exceptional rows — e.g. the v3 birth `(8,0,0,0)` (`C_dd = +2^44`,
  balanced-dd codim-2 coset) and the v2 regenerating parent `(12,0,0,0)`
  (`C_dd = +2^44`, `(α,β) = (0,0)` at `m = 2`, normal `(1,1,0,0) ≠ χ_d`) —
  per Corollaries A.2/C.
- **Census-level transport is exact in every stratum**:
  `Σ_P sel_P = Σ_P ρ_P·cyl_P` at v = 0,1,2,3,4 (the 16 excesses cancel in
  exact ± pairs; total excess 0 in each stratum).
- **Chain censuses at width 5** (regen lifts + birth/deep classes):

```text
v=0: 4096 lifts, ratio 1       v=3: 8 lifts (births),     ratio 73/64
v=1: 512 lifts,  ratio 1       v=4: 2 lifts (newborn      ratio 585/512
v=2: 64 lifts,   ratio 9/8          births at (4,5))
```

  — `r_1 = 1`, `r_2 = 9/8`, `r_3 = 73/64` continue exactly at width 5, the
  G13 ratios `c_v/8^(v-1)`.
- **The deep E-cascade continues exactly**: the deep parent cylinder ratio is
  `73/64` at 3→4 and `585/512` at 4→5 (`SVL`: `1 + Σ_{k≤w-1} 8^-k`, all-even
  `E = 0` center), and the two newborn births at (4,5) have state-mass ratios
  `4681/4096` and `4679/4096` (`= 1 ± E^4` around `1+E+E^2+E^3`): the
  dd-carrier level advances from `E^3` to `E^4`, one level per width, exactly
  as the deletion mechanism predicts.

### 5.3 The two pairing mechanisms (mechanism, draft grade)

The exact cancellation that rescues census-level transport is achieved by the
`B_{v+1}`-structured partners `(H,0,B,0) ↔ (H,0,B⊕4,0)` (a flip of the
shadow's top `Y` digit `Y_{m-1}`), through **two different mechanisms**:

```text
v=1 (m=3): C_dd is EQUAL in the pair (−2^44 both) and the coset constant c
           FLIPS (m=3 constant formula c = κ ⊕ 1 ⊕ Y1 ⊕ U1·Y0 sees Y1 = B_2);
v=0 (m=4): the coset constant is EQUAL (the m=4 constant formula does not see
           Y2) and C_dd FLIPS (sign (−1)^(H_2 ⊕ B_2) exactly on all 8 rows).
```

Both yield excesses `+2^43 / −2^43` that cancel exactly. A third mechanism
exists off-census: `A_2` flips the SIGN of `C_dd` while preserving magnitude
(`(2,0,0,0)`: `−2^44`; `(2,4,0,0)`: `+2^44`) — but the `A_2`-flipped partners
are not regenerating, so they never enter a transport row. `D_2 ≠ 0` or
`D_3 ≠ 0` kills the bias outright. The general theorem behind this (for all
`(v,L)`) requires the general dd-bias law (G9-class) and the general constant
law (the open `κ`/flatness law of G11); it is ledgered open with these exact
data as its finite base.

## 6. Validation record (all exact; harness `~/scratch/g12_regen/`)

```text
L4 cached measure      sha256 cb4988be…4256; total 2^56 exact
L4 route certification character-route rebuild (W_init·W_inc^2, exact FWHT)
                       reproduces all 16384 cached entries, 0 mismatches
L5 measure             total 2^70 = 1180591620717411303424 exact;
                       0 negative masses
projection 5→4         Σ over 16 lifts of M5 = 2^14 · M4[state],
                       0/16384 mismatches
L5 direct convolution  8/8 states (children of (2,0,0,0) incl. all four
                       dd/h patterns, plus (1,0,0,0), (21,13,11,7)) match the
                       FWHT-route masses exactly (independent μ0 triple-norm
                       convolution, 2^20 terms each)
Lemma A formula        excess-from-FWHT == excess-from-masses on 123/123 rows
                       (3→4) and 843/843 rows (4→5), 0 mismatches
deathinfo semantics    reproduces all 11 curated rows of agent_regen.json
                       exactly (support chars, magnitudes, cosets, par values)
direction law          72/72 m≥2 rows at 3→4; 576/576 m≥3 rows at 4→5;
                       zero mismatches (plus inherited 664/664)
transport/transvers.   3→4: 123/123 rows pass; 4→5: 667/683 in-scope rows pass,
                       16 exact failures (table above), census-level transport
                       exact in all 5 strata of both transitions
chain ratios           3→4: 1, 1, 9/8, 73/64; 4→5: 1, 1, 9/8, 73/64, 585/512
                       (v=0..4) — all exact
```

## 7. Negative controls (all behave as required)

- **NC1 (kernel-membership refutation, mechanical).** Parent `(2,0,0,0)` at
  3→4 has `C_dd = −2^37 ≠ 0`. Both dd-kernel ("annihilator-coset") halves
  fail transport by exactly `∓2^36 = C_dd/2`: dd=0 half excess `−2^36`,
  dd=1 half `+2^36`; the automaton coset `{dd⊕a = 1}` transports exactly.
  Choosing the coset inside the character's kernel forces the failure.
- **NC2 (Exc∧biased vs regen overlap).** All 64 Exc(2)-class parents
  `(α,β) = (0,1)` at (1,3): exactly 8 carry `C_dd = +2^37 ≠ 0` (the `D = 0`
  rows) — yet **none is regenerating** (no positive lifts), so the failure
  class is empty at 3→4. At (1,4) the overlap is nonempty (8+8 rows). The
  failure class is `Regen ∩ Exc(m) ∩ Biased`, and each factor is
  width-dependent.
- **NC3 (equal-dd is not the rule).** The automaton cosets of all 16 failing
  rows are dd-constant; no equal-dd coset exists with the same normal (every
  coset of `ker(χ_d)` is dd-constant). Any selection rule that demands dd
  balance contradicts the death-positive census itself.

## 8. Negative knowledge (new) and the G8 handoff

- **NK1.** The literal G12 universal per-coset transport statement is FALSE:
  16 exact counterexamples at 4→5 (excess exactly ±2^43 each). Do not promote
  per-coset transport from the precision-4 data.
- **NK2.** "`dd`-constant cosets occur exactly when the parent dd coefficient
  is zero" (a precision-4 statement in `AGENT_REGEN_ORTHOGONALITY.md` §6.3 of
  the draft's negative register) is FALSE at general width: at `m ≥ 3` the
  Exc-class `(α,β) = (0,0)` has dd-constant cosets for *all* its parents, and
  8 (v=1) + 8 (v=0) of them carry `C_dd = ±2^44 ≠ 0`. The precision-4
  equivalence was the m=2 accident `Exc(2) = {(0,1)}` requiring `B_v = 1`,
  which at the audited widths never coincided with the bias conditions inside
  the regenerating class.
- **NK3.** Per-coset transport is NOT the mechanism of the chain-mass law at
  general width; census-level transport via exact partner pairing is. Any G13
  promotion that quotes per-coset neutrality is unsound beyond width 4.
- **NK4 (G8 handoff — exact support census at the audited transitions).**
  Within transport scope, supports are `⊆ {0, χ_d}` at 3→4 (123/123) — G8
  consistent — but at 4→5 the in-scope unit parents `(5,0,0,0)`, `(13,0,0,0)`
  (`H ≡ 1 mod 4`, low-flat) carry the single character `χ_dd⊕χ_a` with
  coefficient `±5·2^44`, and unit parents `(1,0,·,·)`, `(9,·,·,·)`-types carry
  the single `χ_h` with coefficients `2^50…2^55`. So even at unit level,
  single-character support holds but the character is `χ_d` only on the
  `H_1 = 1` low-flat class. G8's scope ("relevant even fiber-active
  cylinders") must either exclude these classes or weaken `χ_d` to "the
  unique biased digit character". Out of scope (oddab parents, `v ≥ 1`,
  `A` or `B` odd): supports `{χ_dd⊕χ_a}` occur (18 rows at 4→5) — still
  single-character. Full censuses in the JSON (`support_census`).

## 9. Hostile self-critique

1. **"You refuted G12 only because your L5 measure is wrong."** The L5
   measure is certified four independent ways: entry-exact L4 rebuild by the
   same route (0/16384), projection control 5→4 (0/16384 — this ties every
   cylinder of M5 to the cached M4), 8/8 exact direct-convolution spot checks
   through a fully independent μ0 triple-norm route, and total `2^70`. A
   convention error that survives all four while producing a *targeted*
   16-row failure pattern consistent with the direction law, the backbone
   sign laws, and both chain-ratio tables is not a plausible failure mode.
   SURVIVES.
2. **"Your death-positive semantics differ from the campaign's."** The
   harness reproduces all 11 curated rows exactly (support, magnitudes, cosets,
   par values) and the accepted counts (534, 7958) and regen counts
   (8/64/512-chain, 512 unit, 8 v2) match the campaign censuses. The apparent
   R1 conflict (64 death-positive v2 parents with positive lifts) was traced
   exactly to the campaign's even-`A,B` census scope: those are the
   `oddab_artifact` parents (predicted-positive, zero actual death, Theorem
   B1.1) — a scope fact, not a semantics conflict. SURVIVES.
3. **"The 16 failures are an artifact of your deep-lift convention."** The
   convention (deep continuation `t = 0` excluded from the boundary row's
   selection) is forced by the campaign's own 11-row artifact and affects
   exactly ONE row (`(0,0,0,0)`), which transports under it; none of the 16
   failures involves a deep parent. Reversed convention would BREAK the
   boundary row's transport — the adopted convention is the consistent one.
   SURVIVES.
4. **"The failures contradict the validated ladder (through precision 7)."**
   They do not: the ladder's `d(v,L)` law is a stratum-level statement, and
   the census-level transport it consumes is exact at both audited transitions
   (total excess 0 in every stratum). Per-coset failures average out by exact
   pairing; nothing in the ladder bookkeeping reads per-coset neutrality.
   SURVIVES — and this is precisely why NK3 matters: the ladder never tested
   per-coset transport, so the precision-4 per-coset reading was untested, not
   confirmed.
5. **"Theorem A is trivial."** It is short, but it is the exact replacement
   for the refuted selection rules and it carries the only general-width
   content that does not depend on unproved orbit laws; its two corollaries
   decide every row of both transitions (966/966 formula-vs-direct matches).
   The hostile risk is a convention slip in the pairing `⟨φ,t⟩` — closed by
   the 966-row numeric certification and the 11-row reproduction. SURVIVES.
6. **"You quietly used G8 where you claimed unconditionality."** The
   unconditional statements are exactly: Theorem A/A.1/A.2 (no H1), the
   criterion `transport ⟺ C_N = 0` (no H1), and the Exc-classification of the
   *normal* (no H1). H1 enters only when re-expressing `C_N` as `C_{χ_d}` and
   in Theorem C's final corollary; every such use is labeled. The 4 possible
   normals make the mixed-character safety automatic even without H1 — noted
   in §3. SURVIVES.
7. **"The census-level cancellation could fail at the next width."** Yes — it
   is proved-finite at two transitions and mechanistically drafted (§5.3);
   the general pairing theorem is open and precisely stated. This note does
   not claim it. RESIDUAL (ledgered).
8. **"m ≥ 5 is unmeasured; your Theorem C is vacuous there."** Theorem C is
   stated with H2 as an explicit hypothesis; at `m ≥ 5` it evaluates to the
   conditional claim "`Exc(5)`-overlap ∧ `C_{N_5}` ≠ 0 is the only possible
   failure", which is exactly as much as the current direction-law knowledge
   supports. RESIDUAL (inherited from G11).
9. **"Selected-mass ratios: you checked transport but not that the selected
   children have death probability exactly 1/2."** R6 (prob exactly 1/2) is
   inherited and not re-audited here except implicitly (all deathinfo values
   of selected lifts at both transitions equal 1/2 — verified in passing in
   the row sweeps). The transport theorem does not need it; the chain law
   does (G13's debt, not re-proven here). RESIDUAL (noted).

## 10. What this note does NOT establish

- The general-width dd-bias law (which parents carry `C_dd ≠ 0`, and the
  magnitudes/signs) — G9-class, open; the exact width-4/width-5 censuses here
  are its finite base.
- The general pairing/cancellation theorem for census-level transport (open;
  §5.3 mechanism + exact two-width base).
- The direction law at `m ≥ 5` and the all-width `κ`/flatness law (G11 debt).
- The general birth/deep death-positive-lift coset laws (death-REGION laws are
  proved all-L in `DEATH_BOUNDARY_CLASSIFICATION.md`; the death-positive-lift
  systems are proved-finite here at two transitions).
- Anything about `d(v,L)` closed forms beyond the two transitions, the
  collapsed-birth telescope (G16, proved elsewhere), countable additivity
  (G17), or `9088/19685`.
- No key-recovery, plaintext-recovery, or deployed-scheme implication of any
  kind; the entire scope is the uniform-bit rank-one xor-digit model.
