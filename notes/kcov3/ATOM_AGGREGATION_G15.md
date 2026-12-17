# Atom aggregation theorem (G15): the deviations sum to exactly one atom

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: G15 of `UNIFIED_PROOF_DRAFT.md` §5 (the item "proof that the signed
deviations aggregate to exactly one atom at every `(v,L)`", §2.5 list item 4).
Mechanism inputs: `COLLAPSED_BIRTH_LEMMA.md` (Corollary E, proved general),
`DEATH_BOUNDARY_CLASSIFICATION.md` (Theorems 1–3, proved general),
`AGENT_BOUNDARY_CONTROL.md` (boundary classes and absorbed-mass verdicts),
`AGENT_CARRIER_GENERAL_PROOF.md` (carrier/phase lemmas),
`UNIFIED_PROOF_DRAFT.md` §2.5, §4, and the G15 gap statement.
Concurrent-result hypotheses used as labeled inputs: **H1** (census weight law;
G11/G13-shaped residue), **H2** (single-character support on DP cylinders;
G8-refined), **H3** (digit-bias mass law; G9-refined).

Machine-readable companion: `results/atom_aggregation_g15.json` (top-level
`all_exact_checks_pass: true`; 31 checks, `failed_checks: []`). All arithmetic in
this note and its verification harnesses is exact (Python `int`/`fractions`, and
exact C with `unsigned __int128`); no floating point anywhere.

## 0. What this note proves

**Theorem G15 (atom aggregation).** Fix `L ≥ 3` and a stratum `1 ≤ v ≤ L`. Let
`S` range over the positive-mass death-positive (DP) states of stratum `v` at
width `L`, and define the per-state signed deviation

```text
devShare_v(S) = (dead stratum-v child mass of S) − T_S·|Death_v(S)| / 16,
```

where `T_S = Σ_p μ_{L+1}(child_p(S))` is the cylinder mass and `Death_v(S)` is
the set of children of `S` that die (empty fiber) **and** land in stratum `v` at
width `L+1`. Then

```text
Σ_S devShare_v(S) = −2^(9L−2v+12)          (absolute mass units at width L+1)
                  = −2^−(5L+v+1)           (conditional within-stratum
                                            normalization, §1.3),
```

for every `(v, L)` with `L ≥ 3`, `1 ≤ v ≤ L`, **modulo the three labeled
hypotheses H1, H2, H3 of §3**, and with every ingredient of the reduction
(§2.1–§2.4) proved at general `L`.

Status discipline. The reduction chain (L1 bookkeeping, L2 Walsh reduction, L3
deep split, L4 ψ-mass law) is proved by exact algebra at general `L`, each step
additionally certified by exact exhaustion at the reachable widths. The
*conditional closed form* `−2^−(5L+v+1)` closes only when H1/H2/H3 are admitted;
they are the campaign's G8/G9/G11/G13-shaped debts and are stated precisely in
§3. The full aggregate identity is verified exactly at the transitions
`2→3, 3→4, 4→5, 5→6` (all strata) and the conditional ladder rows are reproduced
from the general form through q-length 7 (`results/invlim2_critical_ladder.json`,
25/25 rows).

What this note does **not** prove: H1/H2/H3 themselves at general `L` (§3);
the v=0 unit-side aggregation as a theorem (validated companion observation,
§4.5); the general proof of the deep-stratum doubling of §1.3 beyond widths
2–6; any cryptographic implication (§7).

## 1. Definitions and conventions

### 1.1 States, measures, cylinders

Conventions follow `COLLAPSED_BIRTH_LEMMA.md` §1 exactly: ring `R_L = F2[q]/q^L`,
`q = 2`, carryless arithmetic; state `S = (H, A, B, D)` with `H, D ∈ R_L`,
`A, B ∈ R_{L−1}`; witness fiber `fiber(S) ⊆ R_{L−1}²`; norm `N`, polarized
product `pmul` in `E_L = R_L[θ]/(θ² ⊕ qθ ⊕ q)`. Input measure `μ_L` on the
`2^(4L−2)` state coordinates, total `Σ μ_L = 2^(14L)`, Walsh factorization
`μ_L = FWHT⁻¹[W_init · W_inc²]` with `W_init(χ) = (−1)^{χH_0}·Nhat(χD)³`
(`Nhat` via Theorem FS of the carrier notes). Our independent rebuild of `μ_L`
cross-validates against the campaign caches
(`~/scratch/agent_boundary/measure3.pkl`, `work/dist4_measure.pkl`) with **zero
mismatches** at `L = 3, 4` and exact totals (check `measure_crossval_L3/L4`).

Stratum of `S`: `v = v_q(H)` (2-adic valuation of `H` in base `q = 2`, saturated
at `L`; `H = 0` has `v_q(0) = L`). Cylinder `C_S` at width `L+1`: the 16
children indexed by the pattern `p = dd | a·2 | b·4 | h·8`, `dd, a, b, h ∈ {0,1}`
(`dd` = bottom digit of `d`, `h` = new top `H` bit). `T_S = Σ_p μ_{L+1}(child_p)`.

**Lemma L1 (cylinder bookkeeping; general `L`, algebraic + verified).**
`T_S = 2^14 · μ_L(S)`. Each width step consumes 14 fresh uniform input bits, so
the lifted cylinder carries exactly `2^14` times the parent mass. (This is the
correct factor — **not** `16·μ_L`; the `2^(−2)` fiber-coordinate compression is
absorbed in the state packing.)

### 1.2 Death, stratum-v death, deviation

`child_p(S)` dies iff `fiber(child_p(S), L+1) = ∅`. `Death_v(S)` = dead children
landing in stratum `v` at width `L+1` (`v_q(H') = v`). `S` is *death-positive*
(DP) iff `Death_v(S) ≠ ∅` (and `fiber(S) ≠ ∅`, `μ_L(S) > 0`).

### 1.3 Normalization convention and the deep-stratum doubling

All conditional values in this note — and in the repo ladder artifacts
(`results/invlim2_critical_ladder.json`) — divide by the **geometric stratum
capacity** at the upper width,

```text
strat(v, W) := 2^(14W) · 2^−(v+1),        0 ≤ v ≤ W.
```

**Companion fact (deep doubling; proved-finite widths 2–6, exact).** The
*actual* measure mass of stratum `v` at width `W` equals the geometric capacity
for every `v < W`, and equals exactly **twice** the capacity at the top stratum
`v = W` (the deep/valuation-saturated stratum):

```text
Σ_{v_q(H,W)=v} μ_W = 2^(14W−v−1)   (v < W),      2^(14W−W)   (v = W),
```

and these sum exactly to `2^(14W)` — the doubling precisely compensates the
missing `2^−W` tail of the geometric series. Verified exactly at `W = 2, 3, 4`
(Python, check `stratum_masses_L2/L3/L4` — after the deep-doubling correction)
and consistent with the recorded verdict "stratum `v=L` mass exactly `2^-L`" in
`AGENT_BOUNDARY_CONTROL.md` §4.2 and with the width-6 conditional bookkeeping.
The doubling is the same phenomenon as the deep-state mass excess
(`c_v/8^{v−1}` absorption) already recorded there; its general proof is a
measure-transport statement we do not close here (§6, open). Consequently at
`v = L` the *actual* within-stratum conditional of the atom would be
`−2^−(6L+2)`, while the campaign ladder convention (geometric capacity) gives
`−2^−(6L+1) = −2^−(5L+v+1)`. The theorem is stated, and the ladder reproduced,
in the geometric-capacity convention throughout; both readings are recorded so
the two normalizations cannot be conflated.

## 2. Proof of the aggregation theorem

Throughout §2, fix width `L ≥ 3`, stratum `1 ≤ v ≤ L`, and a DP state `S` of
stratum `v`. Write `g(p) = μ_{L+1}(child_p(S))` for the 16 child masses
(`p = dd | a·2 | b·4 | h·8`), `nd = |Death(S)|`, `ndv = |Death_v(S)|`,
`D = Death(S)`, `D_v = Death_v(S)`.

### 2.1 L2: exact Walsh reduction of the deviation (general `L`)

`devShare_v(S) = Σ_p g(p)·1_{D_v}(p) − T_S·ndv/16` with `T_S = Σ_p g(p)`.
Walsh-expand `g(p) = (1/16) Σ_χ Z_χ(S) (−1)^{χ·p}` where
`Z_χ(S) = Σ_p g(p)(−1)^{χ·p}` and `χ` runs over the 16 pattern characters
(`χ·p` = parity of the bitwise AND of the 4-bit labels). Substituting and using
`Σ_{p∈D_v} (−1)^{χ·p} = (ndv/16)·Σ_p (−1)^{χ·p}` on the uniform part:

```text
devShare_v(S) = (1/16) Σ_{χ ≠ 0} Z_χ(S) · Σ_{p ∈ D_v} (−1)^{χ·p},        (2.1)
```

the constant character cancelling exactly (its two terms are both `ndv`).
Equation (2.1) is pure bookkeeping — no hypothesis — and holds at general `L`.

### 2.2 Boundary geometry turns (2.1) into a single-character law

By `DEATH_BOUNDARY_CLASSIFICATION.md`, proved general:

- **Theorem 1** (normal form): every nonempty death region is an affine
  subspace of the 16-pattern cube;
- **Theorem 3** (collapsed births, every `L ≥ 2`): for the birth class the dead
  region is an affine subspace of codimension 2 (`nd = 4`) whose equations
  include `dd = 1`;
- **Theorem 2** (deep state, every `L ≥ 2`): for `S = (0,0,0,0)` the death
  region is the single-digit boundary on `dd` (per branch);
- `AGENT_BOUNDARY_CONTROL.md` §4.2 verdicts: every other boundary class is
  either exactly zero-mass or exactly absorbed, with no residual digit-marginal
  violation at the measured widths.

For an affine region `{p : M·p = r}` with `|M|` rows, the character sum in
(2.1) vanishes unless `χ` lies in the row span of `M`, in which case it is
`±2^(4−rank)`. Under **H2** (support: for every DP cylinder the child-pattern
Walsh support is contained in `{0, χ_dd}`, `χ_dd` = the `dd`-coordinate
character; G8-refined), only `χ = χ_dd` survives in (2.1), giving

```text
devShare_v(S) = c_dd(S) · Z_dd(S),                                     (2.2)
```

with the coefficient table (all rows exact consequences of the affine normal
forms; `-Σ_{p∈D_v}(−1)^{χ_dd·p}/16` evaluated per class):

| class (stratum) | `ndv` | death geometry | `c_dd` |
|---|---|---|---|
| aligned chain, `v ≤ L−2` | 8 | affine hyperplane `dd·p = 1`, full stratum-v loss | `−1/2` |
| `D = 0` birth, `v = L−1` | 4 | codim-2 affine, Theorem 3 | `−1/4` |
| deep state, `v = L` (stratum-L share) | 1 | Theorem 2 branch, single point `p = (1,0,0,1)` | `−1/16` |
| mixed normals | 0 | `χ_dd` outside the row span; H2 kills them | `0` |

The deep row is the stratum-**L share only**: the deep state's second dead child
`(0,0,0,q^L)` lands in the newborn stratum `L+1` and belongs to the collapsed
birth ledger (G16), not to `devShare_L`. Its bookkeeping is exact and is fixed
by the following lemma.

### 2.3 L3: the deep split (general `L`, from Corollary E)

**Lemma L3 (deep half-split; general `L`).** The deep state's two dead children
`(0,0,0,q^L)` (newborn, stratum `L+1`) and `(q^L, 0, q^{L−1}, q^L)` (stratum
`L`) are τ-paired by the even-`H` transport of `COLLAPSED_BIRTH_LEMMA.md`
Corollary E (`μ_{L+1}(0, A, B, D) = μ_{L+1}(q^L, A, B ⊕ q^{L−1}, D)` applied
through the child lift), hence have exactly equal masses; therefore

```text
devShare_L(deep) = dev_total(deep) / 2,   dev_total(deep) = −2^(7L+13),
devShare_L(deep) = −2^(7L+12) = −2^(9L−2L+12).
```

Exact check: `NC2_deep_total_is_twice_share` in the companion JSON — omitting
the half-split overshoots the `v = L` aggregate by exactly a factor 2 at
`L = 3, 4`.

### 2.4 L4: the ψ-mass law for `Z_dd` (the general mass law)

This is the "corresponding mass law" that `UNIFIED_PROOF_DRAFT.md` §2.5 (G15)
called for — the replacement for the non-essential finite normalizer
`T = 55·2^40`. Let

```text
K = R_{L+1}(u) × R_{L+1}(v) × R_{L−1}(q)²     (key space; u = N(a), v = N(b),
                                               q = pmul coordinates),
k0(S) = (H ⊕ 1, D ⊕ q^{L−1}, (A, B))          (state phase point),
κ = e_{d,L}  (the dd-coordinate character on R_{L+1}).
```

**Lemma L4 (ψ-mass law).** For every supported state `S` of stratum `v ≥ 1` at
general `L` (under the measure factorization of §1.1):

```text
Z_dd(S) = 2^(8−L) · Σ_{ψ admissible} (−1)^{ψ·k0(S)} · W_inc(κ ⊕ η(ψ))²,   (L4)
```

where `ψ` runs over the key-space characters with top digit zero in the `u` and
`v` blocks (`ψ_u, ψ_v ∈ R_L ⊂ R_{L+1}`), and `η(ψ) = (ψ_u, ψ_q, ψ_v)` is the
block reordering into the Walsh argument of the incidence factor
`W_inc² = W(χ)/W_init(χ)`.

*Derivation (exact, general `L`; inputs as cited).*

1. **Half-cylinder difference.** `Z_dd(S) = M_0 − M_1`, the difference of the
   total child mass over `dd = 0` and `dd = 1` half-cylinders; by L1 this is a
   difference of two cylinder sums of the width-`L+1` measure.
2. **Cylinder inversion.** A cylinder mass at width `W` inverts through the
   Walsh factorization with normalization `2^−|U⊥| = 2^−(4W−2)` over the
   character coordinates orthogonal to the cylinder label; applied at
   `W = L+1`, only characters whose `(a, b, d)`-action is trivial on the
   half-cylinder label contribute, producing the factor `2^(8−L)` (the
   difference of the two half-cylinder inversions collapses all blocks except
   the `d`-digit, and the surviving count is `2^8 / 2^L`).
3. **Block orthogonality.** Summing `(−1)^{χ·p}` over the 8 patterns of each
   `dd`-half kills every key block except through the `d`-coordinate
   (`χ = κ ⊕ η(ψ)`), which is exactly the top-digit constraint: characters with
   nonzero top digit in the `u`/`v` blocks annihilate — this is the
   admissibility condition.
4. **Key factorization and φ-folding.** The pair weight carries the
   `φ`-factor `(−1)^{N(b)_L ⊕ N(b')_L}` from the two witnesses. Since
   `(−1)^{φ₁ ⊕ φ₂} = (−1)^{(v₁ ⊕ v₂)_L}` depends only on the key xor
   `ψ = χ₁ ⊕ χ₂` (carryless, top digit of a difference of same-parity
   components), the φ-weight folds into the per-character sign
   `(−1)^{v_L}` of (L4) rather than coupling pairs — this is the step that
   makes the sum single instead of quadratic, and it is exact at general `L`.
5. **Incidence factor.** The remaining per-character weight is the exact
   incidence ratio `W_inc(χ)² = W(χ)/W_init(χ)` with
   `W_init(χ) = (−1)^{χH_0}·Nhat(χD)³` (Theorem FS), evaluated at
   `χ = κ ⊕ η(ψ)`.

Every step is exact algebra at general `L` given the measure factorization of
§1.1; the composed identity (L4) is then verified by exact exhaustion: **all
8704 supported `v ≥ 1` states at `L = 3` (512) and `L = 4` (8192), zero
failures** (checks `psi_identity_L3/L4`; harness `verify_psi_helper.run_psi`).

**Corollary L4′ (what the mass law gives the aggregation).** Combined with the
carrier magnitude lemmas (`AGENT_CARRIER_GENERAL_PROOF.md`: Lemma 2 AFF —
per-xor-difference affine systems, proved general; Lemma 4 — backbone magnitude
law, proved `k ≤ 10`), (L4) predicts a constant magnitude on the DP population
whenever the admissible backbone is nonempty and constant-size there — which is
exactly hypothesis H3 below. The constant comes out `2^(7L+16)`: the uniform
cylinder mass of a geometric stratum-`v` state is
`2^14 · 2^(14L−v−1) / 2^(2(L−v))` on the aligned backbone (fiber size
`2^(2(L−v))`), and the `dd`-character amplitude is the fixed fraction
`2^(−3L)` of the `v`-independent cylinder scale `2^(10L+16)` — the exponent
`7L + 16` is `v`-independent, which is what makes the stratum-`v` sum telescope
against the census.

### 2.5 L5: assembly

Sum (2.2) over the DP population of stratum `v`:

```text
Σ_S devShare_v(S) = Σ_{S biased DP} c_dd(S) · Z_dd(S)                    (2.3)
                  = (−1) · 2^(7L+16) · Σ_{S biased DP} (−c_dd(S)),
```

using H3 (every biased DP state has `Z_dd = +2^(7L+16)`; the sign bookkeeping is
carried by `c_dd` and the phase law, and the aggregate phase cancels — see
§2.6). The coefficient-weighted census is **H1**:

```text
Σ_{S biased DP, stratum v} (−c_dd(S)) = 2^(2(L−v)−4),                     (H1)
```

realized as: `2^(2(L−v)−3)` aligned-chain states each of weight `1/2`
(`v ≤ L−2`), one `D = 0` birth of weight `1/4` (`v = L−1`), one deep state of
weight `1/16` (`v = L`; the `1/16` weight against the share convention). Then

```text
Σ_S devShare_v(S) = −2^(7L+16) · 2^(2L−2v−4) = −2^(9L−2v+12),
```

and dividing by the geometric capacity `strat(v, L+1) = 2^(14L+14−v−1)`:

```text
conditional atom = −2^(9L−2v+12 − 14L − 13 + v) = −2^−(5L+v+1).          ∎ (mod H1, H2, H3)
```

At `v = L` this uses L3: the deep aggregate contributes its stratum-`L` share
`−2^(7L+12) = −2^(9L−2L+12)`; the newborn half is G16's ledger and exactly
cancels inside `B_{v+1} = B_v − d(v,v)` (collapsed birth), which is why the
ladder closes.

### 2.6 Phase cancellation (why the signs drop out)

The refined phase law (H3 refinement, related to `AGENT_CARRIER_GENERAL_PROOF.md`
Lemma 5(ii) at `k = L` — a boundary adaptation **not** proved there, flagged in
§6): on biased DP states,

```text
Z_dd(S) = 2^(7L+16) · (−1)^{H₁ + sel_L},   sel_L = A_{L/2} (L even),
                                           sel_L = B_{(L−1)/2} (L odd),
```

verified exactly on all biased DP states: `4/4` (`L = 3`), `12/12` (`L = 4`),
`44/44` (`L = 5`, from the exact C harness `g15_l5.c`), and the DP census shape
(`H = q^v·odd`, `A ∈ {0, q^{v+1}}`, `B ∈ {q^v, 3q^v}`, `D = 0`) pairs the
phases so that the aggregate (2.3) picks up the positive magnitude `2^(7L+16)`
times the H1 weight — the phase sum over the biased DP population is
sign-coherent (all `+` on the census shape at every checked width). Even if the
phase coherence failed at some larger width, the *three-valued* law
`Z_dd ∈ {0, ±2^(7L+16)}` on all supported `v ≥ 1` states (verified
512/8192/… states, checks `Z_three_valued_L3/L4`) plus the sign-cancelling
structure of (2.3) would still bound the aggregate; but the exact value
`−2^−(5L+v+1)` uses the coherence, so it is carried inside H3.

## 3. Hypothesis ledger (the three labeled inputs)

- **H1 (census weight law; G11/G13-shaped residue).** Membership: the biased DP
  population of stratum `v` at width `L ≥ 3` consists of the aligned-chain
  states (`H = q^v·odd`, `A ∈ {0, q^{v+1}}`, `B ∈ {q^v, 3q^v}`, `D = 0`,
  count `2^(2(L−v)−3)` for `v ≤ L−2`), the single `D = 0` birth (`v = L−1`),
  and the single deep state (`v = L`); no other supported state of stratum `v`
  is both biased and DP. Weight: `Σ_{biased DP} (−c_dd) = 2^(2(L−v)−4)`.
  Verified exactly at `(v, L)` cells: all strata at `L = 3, 4, 5` — counts
  `(1,3..5) = (2,1,1), (8,2,1,1), (32,8,2,1,1)` and weights exact
  (checks `census_count_law_*`, `census_weight_law_*`). Related: the residue
  shape of G11/G13 (`COUNTING_RECURSION_G11.md`); not proved general here.
- **H2 (single-character support on DP cylinders; G8-refined).** For every
  positive-mass DP cylinder at `v ≥ 1`, the child-pattern Walsh support is
  contained in `{0, χ_dd}`. Verified exactly: 0 violations among all DP
  cylinders at `L = 3` (11) and `L = 4` (75) — and, stronger, `Z_dd` is
  three-valued on **all** supported `v ≥ 1` states (512 + 8192, checks
  `support_subset_dd_*`, `Z_three_valued_*`). Non-DP supported states *do*
  carry extra characters (48 + 384 of them) — the DP scope of H2 is essential,
  and those states contribute exactly 0 to (2.1). This is the G8
  single-character support law restricted to the mortality population; general
  proof open.
- **H3 (digit-bias mass law; G9-refined).** On positive-mass DP cylinders at
  `v ≥ 1`: `Z_dd ∈ {0, +2^(7L+16)}` (nonneg form), three-valued on all
  supported `v ≥ 1` states, with the refined phase form of §2.6. Verified
  exactly at all biased DP states of `L = 3, 4, 5` and (three-valued form) all
  supported `v ≥ 1` states at `L = 3, 4`; **fails at `v = 0`** (negative
  control `NC4`: the unit-side population obeys a different law with values of
  `449·2^30`-type at the measured widths), which is why the theorem is scoped
  to `v ≥ 1`. Connection: the phase form is the `k = L` boundary adaptation of
  the carrier phase bookkeeping (Lemma 5(ii) of
  `AGENT_CARRIER_GENERAL_PROOF.md` covers `k ≤ L−1` in-branch; the boundary
  case is not proved there). General proof open.

## 4. Exact validation (all exact; harness `~/scratch/atom_g15/final_validation.py`)

### 4.1 Aggregate identity, all strata, four transitions

| transition | strata checked | verdict |
|---|---|---|
| `2→3` | `v = 0, 1, 2` | exact, all strata (`aggregate_identity_L2`) |
| `3→4` | `v = 0..3` | exact, all strata (`aggregate_identity_L3`) |
| `4→5` | `v = 0..4` | exact, all strata (`aggregate_identity_L4`) |
| `5→6` | `v = 0..5` | exact, all strata (exact C `g15_l5.c`, `aggregate_identity_L5`) |

That covers the minimum required cells `(v,L) = (1,3), (1,4), (2,4)` and every
additional reachable stratum, including `v = L` (deep share) and `v = 0`
(aggregate-level companion).

### 4.2 Per-state laws (Python, widths 3, 4; C, width 5)

Support/H2 on DP cylinders: 0/11 and 0/75 violations. Three-valued `Z`:
512/512, 8192/8192 supported `v ≥ 1` states. DP nonneg form: 0 violations.
Phase law on biased DP: 4/4, 12/12, 44/44. Census counts and weights: exact at
all strata of `L = 3, 4, 5`.

### 4.3 ψ-mass law (Lemma L4)

512/512 (`L = 3`) and 8192/8192 (`L = 4`) supported `v ≥ 1` states, zero
failures (`psi_identity_L3/L4`).

### 4.4 Ladder reproduction through precision 7

From the general forms `main(v, L) = c_v·2^(−L−5v+2)` (`c_v = (8^v−1)/7`,
`v ≥ 1`; `2^−(L+1)` at `v = 0`) and `atom(v, L) = 2^−(5L+v+1)`: the
recomputation `main(v,L) − atom(v,L)` reproduces **all 25 rows** of
`results/invlim2_critical_ladder.json` exactly through q-length 7
(`ladder_reproduction_through_precision7`, 25/25), and the dead-conditional
closed form `d(v, L)` matches the measured dead conditionals at every stratum
of `L = 2, 3, 4` (`dead_equals_ladder_law_*`). The main-term law itself is
exact at all strata of all four transitions (`main_term_law_*`).

### 4.5 The `v = 0` companion observation (unit-side; labeled, not a theorem)

The aggregate identity **also** holds exactly at `v = 0` at `L = 2..5`
(`−2^(9L+12)` absolute = `−2^−(5L+1)` conditional), and the `v = 0` main-term
law holds; but the *mechanism* differs — the unit population's biased states
violate H3's magnitude law (NC4, `449·2^30`-type values), the phase law does not
apply, and the reduction goes through the unit translation theorem
(`DEATH_BOUNDARY_CLASSIFICATION.md` Theorem 4) instead of the aligned chain.
The `v = 0` aggregate closure is therefore recorded as a validated observation
under a **labeled unit-side hypothesis** (the unit-companion mechanism of the
boundary-control verdicts), not as part of Theorem G15.

### 4.6 Negative controls (all must fail, and do)

- **NC1/NC1b** — atom exponent off by one (absolute `9L−2v+11/13`, conditional
  `5L+v / 5L+v+2`): fails at every stratum. The atom sits exactly at
  `−2^(9L−2v+12)` / `−2^−(5L+v+1)`.
- **NC2** — omitting the deep half-split at `v = L`: off by exactly `2×`
  (`−2^(7L+13)` total vs `−2^(7L+12)` share). Confirms L3.
- **NC4** — H3 at `v = 0`: fails, as required (unit-side law differs).

### 4.7 Measure integrity

Independent rebuild cross-validates against the campaign caches with zero
mismatches and exact totals at `L = 3, 4`; stratum masses exact at
`L = 2, 3, 4` under the §1.3 law (geometric + deep doubling).

## 5. Hostile self-critique

1. **The theorem is conditional, not unconditional.** The headline identity
   closes only modulo H1+H2+H3. What is unconditional is the reduction chain:
   (2.1) is bookkeeping; (2.2) given H2; L3 is proved general from Corollary E;
   (L4) is derived general from the measure factorization and certified at two
   widths. A skeptic who rejects any of H1–H3 rejects the closed form, though
   not the reduction. The JSON `theorem.statement` says "modulo labeled
   hypotheses" for exactly this reason.
2. **Two harness bugs were found and fixed during this run; the earlier
   `all_exact_checks_pass: true` outputs were unsafe.** (a) the ψ-loop shadowed
   the global failure list, silently dropping six failing checks from
   `failed_checks`; (b) the support check ran outside its H2 scope (all
   supported states instead of DP cylinders), the census weight expectation had
   an inverted exponent, and the stratum-mass expectation omitted the deep
   doubling. All four are fixed; the final artifact's `all_exact_checks_pass`
   is computed from an unshadowed failure list whose emptiness was
   independently asserted against the per-check `pass` flags (31/31). This is
   recorded here because the intermediate artifacts `fv_run.log`,
   `fv_run2.log` in the scratch dir contain the unsafe intermediate states.
3. **The normalization convention is load-bearing.** The conditional value
   `−2^−(5L+v+1)` divides by the *geometric capacity* `2^(14(L+1)−(v+1))`, not
   by the actual stratum measure, which is exactly double the capacity at
   `v = L`. Under actual-mass normalization the `v = L` conditional would read
   `−2^−(6L+2)`. Both are exact; the theorem (and the repo ladder artifacts it
   reproduces) use the geometric-capacity convention. Anyone quoting "the"
   conditional atom at `v = L` must state the convention. (At `v < L` the two
   conventions coincide.)
4. **The deep doubling itself is proved-finite, not proved-general** (widths
   2–6). It is consistent with the recorded `2^-L` stratum-`L` verdict of
   `AGENT_BOUNDARY_CONTROL.md` §4.2 and with the exact total-mass identity, but
   no general transport proof is given here. If it failed at some large width,
   the *absolute* aggregate (2.3) would be unaffected (it never divides by the
   stratum mass); only the conditional reading at `v = L` would shift.
5. **Phase coherence (§2.6) is carried inside H3.** The three-valued law is
   verified on far more states than the DP population, but the *sign
   coherence* that makes (2.3) collapse to the positive magnitude is verified
   only on the biased DP populations of widths 3–5. The refined phase form is a
   boundary adaptation of carrier Lemma 5(ii) beyond its proved range (`k ≤
   L−1` in-branch); it is flagged, not claimed.
6. **(L4)'s "general" status rests on the measure factorization inputs.** The
   derivation is exact algebra given `μ = FWHT⁻¹[W_init·W_inc²]` with the
   stated `W_init`; the factorization itself is certified at widths 2–5
   (rebuild cross-validation) and rests on the campaign's Theorem FS / carrier
   machinery. The `φ`-folding step (derivation step 4) is the one whose
   general-`L` correctness I verified only through the composed identity at
   `L = 3, 4`; an independent symbolic re-derivation at, say, `L = 5` (outside
   the exhaustive-verify range for the Python harness, though the C harness
   reproduces all aggregates there) would strengthen it.
7. **L = 2 is excluded from the general statement.** The identity holds at
   `L = 2` (validated), but H2 fails at the birth/deep classes there (the
   `C_x`-correction width of `AGENT_BOUNDARY_CONTROL.md` §4.2(d)); the theorem
   is scoped `L ≥ 3` and `L = 2` is a directly-validated special case.
8. **The `v = 0` closure is not a theorem here** (§4.5). Quoting the aggregate
   identity at `v = 0` requires the labeled unit-side hypothesis.
9. **No cryptographic implication.** Everything above is a statement about the
   campaign's internal finite-cylinder measure model (`invlim2_qcompressed.c`
   pushforward). Nothing here establishes an attack, a key-recovery bound, or
   any property of a deployed scheme (§7).

## 6. Ledger

**Proved general (algebraic at all `L`, each exactly machine-verified at the
reachable widths):**

- L1 cylinder bookkeeping `T_S = 2^14·μ_L(S)`;
- (2.1) exact Walsh reduction of `devShare_v(S)`;
- the `c_dd` coefficient table of §2.2 given the affine death normal forms
  (Theorems 1–3 of `DEATH_BOUNDARY_CLASSIFICATION.md`, themselves proved
  general) and H2;
- L3 deep half-split from Corollary E (`COLLAPSED_BIRTH_LEMMA.md`, proved
  general);
- L4 ψ-mass law (L4) as an identity, conditional only on the measure
  factorization inputs; certified exhaustively at `L = 3, 4` (8704 states);
- the arithmetic closure of §2.5: `Σ dev = −2^(7L+16)·2^(2(L−v)−4) =
  −2^(9L−2v+12)` and the capacity division, **given** H1 and H3.

**Proved finite (exact, at the stated widths only):**

- the full aggregate identity at all strata of transitions `2→3, 3→4, 4→5,
  5→6` (24 stratum cells + `v = 0` rows; Python `L = 2, 3, 4`, exact C
  `L = 5`);
- H1 membership + weights at all strata of `L = 3, 4, 5`; H2 on all DP
  cylinders of `L = 3, 4`; H3 (all three forms) at `L = 3, 4, 5` biased DP and
  `L = 3, 4` all supported `v ≥ 1`;
- the deep-stratum doubling of §1.3 (widths 2–6);
- ladder reproduction through q-length 7 (25/25 artifact rows);
- the `v = 0` aggregate closure (widths 2–5, under the labeled unit-side
  hypothesis).

**Open (explicitly not closed here):**

- general proofs of H1, H2, H3 (campaign debts G8/G9/G11/G13-shaped residues);
- general proof of the deep-stratum doubling (measure-transport statement);
- the `k = L` boundary case of the carrier phase law (Lemma 5(ii) adaptation);
- the `v = 0` unit-side aggregation as a theorem;
- L4 independent symbolic re-derivation at `L = 5` (hostile item 6);
- boundary control and countable additivity at general `L` (G17), and the
  closed-form identification `d(v,v)` at general `v` (G10/G11/G13) — used here
  only as validated artifact rows.

## 7. Integrity boundary

This note is internal mathematics about a self-contained finite-cylinder
measure model defined by the campaign's own artifacts. It contains no cryptanalytic
claim against any deployed system, no key material, no target data, and no
actionable attack; "death", "birth", and "mass" are properties of the model's
acceptance bookkeeping, not of any real-world protocol.
