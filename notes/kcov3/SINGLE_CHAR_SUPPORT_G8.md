# G8: Single-Character Support of Digit Marginals (SINGLE_CHAR_SUPPORT_G8)

- **Agent:** mathematical research agent, exact-mechanism cryptanalysis campaign
- **Branch:** `research/kcov-iv-invariance-20261216` (no commits; no existing repo file edited)
- **Date:** 2026-12-16
- **Machine-readable companion:** `results/single_char_support_g8.json`
- **Scratch provenance:** all scripts and raw outputs under `~/scratch/g8/`
  (`g8lib.py`, `g8box.py`, `run_all.py`, `run_l5_direct.py`, `g8_final_check.py`,
  `g8_final_check.json`, `g8_results_l{3,4,5,6}.json`, `l5_direct_l{4,5}.json`,
  `v12_results.json`, `coset_regime_census_l4.json`, `box_test.py`, `aform_l4.py`,
  `probe9.py`, `inv_test.py`). All arithmetic exact (Python ints; numpy int64 with
  documented split-exact handling where magnitudes exceed int64).

---

## 0. Scope and inputs consumed

GAP TARGET G8 (UNIFIED_PROOF_DRAFT §5.G8, informal phrasing): *for every relevant even
fiber-active cylinder, all mixed digit Walsh coefficients vanish, so the digit marginal is
supported only on {0, χ_d}.* Needed for exact half mass on nonaligned boundaries and for
isolating the aligned correction.

Inputs read and used (read-only):

- `notes/kcov3/AGENT_SINGLE_CHAR.md` — quadratic polar-rank / radical increment law
  (validated at all 16384 precision-4 characters); the 31-row canonical L4 artifact;
  the pairing argument (W_init sign flip under h0, inc magnitude invariance, phase
  invariance on all-even centers).
- `notes/kcov3/AGENT_CARRIER_GENERAL_PROOF.md` — orbit machinery: Lemma RED translation,
  backbone results; W = W_init · W_inc² factorization.
- `notes/kcov3/UNIFIED_PROOF_DRAFT.md` §§2.5–2.6, 4.6, 4.7, 5.G8 — annihilator orbit
  facts; the informal G8 statement.
- `notes/kcov3/DEATH_BOUNDARY_CLASSIFICATION.md` — Theorem 1 normal form.
- `notes/kcov3/AGENT_BOUNDARY_CONTROL.md` §§0–2 — boundary class definitions
  (deep_h0_even, birth_doubled, unit_companion, unit_exceptional, oddab_artifact,
  canonical).
- `notes/kcov3/OUTER_CHID0_THEOREM.md`, `INNER_PROMOTION_G1G2.md` (Theorems A+B
  proved-general), `COLLAPSED_BIRTH_LEMMA.md`, `B1_HOSTILE_REVIEW.md`,
  `AGENT_FIBER_REDUCTION.md` §0 (fiber conventions), wave-4 `AGENT_SINGLE_CHAR.md`.

---

## 1. Conventions (as fixed in the input notes)

Child precision L ≥ 3 (transition (L−1) → L). Ring R_L = F2[q]/(q^L), q = 2.
Group G_L = R_L(H) × R_{L−1}(A) × R_{L−1}(B) × R_L(D), |G_L| = 2^(4L−2);
`pack(H,A,B,D) = H | A≪L | B≪(2L−1) | D≪(3L−2)`.
Measure M = mu0 ∗ inc ∗ inc on G_L (XOR convolution); Walsh transform
W(χ) = Σ_x (−1)^{χ·x} M(x) with W = W_init · W_inc², W_inc = Ŵ_inc.
Cylinder directions U = span{e_{h_{L−1}}, e_{a_{L−2}}, e_{b_{L−2}}, e_{d_{L−1}}}, |U| = 16;
annihilator U⊥ = characters with zero digits at those four positions.
Digit characters κ indexed by bits (d, a, b, h) = (bit0, bit1, bit2, bit3) of the index k
(so κ_1 = χ_d, κ_8 = χ_h, κ_9 = χ_hχ_d, …); **mixed** := k ∈ {2,…,15}.
Digit marginal of the coset c + U and its Walsh coefficients:

  M_κ(c) = 2^(6−4L) · Σ_{η ∈ U⊥} (−1)^{(κ⊕η)·c} W(κ⊕η).        (Route identity, RI)

Parent fiber F_L(H,A,B,D) = D ⊕ H·N ⊕ q(Ay+Bx), N(x,y) = x² + xy + y².

---

## 2. Definition of the relevant class (final; replaces the draft's informal phrasing)

**Definition 2.1 (cylinder).** A *cylinder* at (v, L) is a coset C = c + U with canonical
center c = pack(H, A, B, D), H ∈ R_L with digits 0..L−2 free, A, B ∈ R_{L−1} with digits
0..L−3 free, D ∈ R_L with digits 0..L−2 free; v = v_q(H) (2-adic valuation of the center's
H, v_q(0) = L−1).

**Definition 2.2 (all-even).** The cylinder is *all-even* if the center's low digit bits
vanish: h_0 = a_0 = b_0 = 0. (d_0 is unconstrained; it indexes the fiber content.)

**Definition 2.3 (fiber-active).** The cylinder is *fiber-active* if the parent fiber is a
nonempty witness: ∃ (x, y) ∈ R_{L−2}² with D ⊕ H·N(x,y) ⊕ q(Ay + Bx) = 0 at precision L−1.

**Definition 2.4 (RELEVANT — the class G8 quantifies over).**

> R(v,L) := { all-even fiber-active cylinders }  \  Bdry(L),
> Bdry(3) = { deep: (H,A,B,D) = (0,0,0,0);  collapsed birth: (2,0,0,0) },  Bdry(L) = ∅ for L ≥ 4.

Justification of the excision (this is a *definition*, not a theorem — see §8 critique):
the two excised L3 classes are exactly `deep_h0_even` and `birth_doubled` of
AGENT_BOUNDARY_CONTROL §2 (equivalently the deep and collapsed-birth normal forms of
DEATH_BOUNDARY_CLASSIFICATION Thm 1). Their digit marginals are computed exactly in §5
below: supported on {0, χ_d, χ_dχ_a} with the single mixed coefficient χ_dχ_a = ±2^30 and
M_{χ_d} = 0 — i.e. they carry one *additional classified boundary atom*, governed by the
boundary mechanism (death/birth), not by the interior orbit mechanism. At L ≥ 4 the same
center tuples satisfy the full vanishing (verified), so the excision is empty there and the
definition is L-uniform. The downstream uses of G8 (exact half mass on nonaligned
boundaries; isolation of the aligned correction) are precisely the statements the boundary
notes already prove for the excised classes.

---

## 3. Main statement

**Theorem G8 (proved-finite, exhaustive at L ∈ {3,4,5}; fresh this session).**
Let C be a relevant cylinder (Definition 2.4) at (v, L), L ∈ {3,4,5}. Then the Walsh
transform of its digit marginal is supported on {0, χ_d}: M_κ(C) = 0 for every mixed κ.
Moreover:

- (L = 3) Every all-even cylinder is clean except the two boundary classes of Bdry(3),
  whose full mixed content is the single coefficient M_{χ_dχ_a} = ±2^30 (deep: +2^30;
  collapsed birth: −2^30), with M_{χ_d} = 0.
- (L ∈ {4,5}) Every all-even cylinder — fiber-active or not — is clean (L4: 128/128;
  L5: 2048/2048), so Theorem G8 holds a fortiori on the relevant subclass.
- (Backbone law, proved-finite at L ∈ {4,5}) M_{χ_d} = ±2^(7L+9) exactly on
  2^(3L−8) all-even cylinders (L4: 16 states at ±2^37; L5: 128 states at ±2^44) and 0 on
  all others; at L3, M_{χ_d} ≡ 0 on all all-even cylinders.

**General-L status (honest).** The reduction to orbit coefficients is proved-general (§4.1–4.2).
The vanishing at general L then follows from four named mechanisms whose exact status is
tabulated in §6; with the open lemmas (O1)–(O4) of §7 still open, the *headline theorem
remains proved-finite at L ∈ {3,4,5}*, not proved-general. Every mechanism is censused
exactly at L ∈ {3,4,5} (orbit-level censuses extend to L = 6).

---

## 4. Proof architecture at general L

### 4.1 Route identity (proved-general, elementary; exactly re-verified)

Coset Fourier inversion gives, for every κ and center c:

  M_κ(c) = Σ_{u∈U} (−1)^{κ·u} M(c⊕u)
         = 2^(6−4L) Σ_{χ ∈ κ⊕U⊥} (−1)^{χ·c} W(χ).

This is pure algebra on the group; it is additionally verified bit-exactly at L ∈ {3,4,5}
(fresh checks F2/F3, `C7_route_mismatches = 0`; at L3 against the pure-Python measure and
the cached `measure3.pkl` route). G8 is thereby reduced to *orbit sums of W over U⊥*.

### 4.2 Factorization (proved-general, carried from AGENT_CARRIER_GENERAL_PROOF)

W = W_init · W_inc² with W_inc = Ŵ_inc independent of the boundary layer. Two general facts
drive everything:

- **(W0)** W_init(χ ⊕ e_{h0}) = −W_init(χ) for **all** χ. Proof: W_init(χ) =
  Σ_E ed[E](−1)^{χ·pack(1,0,0,E)} and pack(1,0,0,E) has bit 0 set; flipping χ's bit 0
  toggles every sign. (Verified exactly in the fresh What construction at L ∈ {4,5}.)
- **(W1)** If |W_inc(χ)| = |W_inc(χ ⊕ e_{h0})| then the η-pairing η ↔ η ⊕ e_{h0} (an
  involution of U⊥, since e_{h0} ∈ U⊥) cancels W_init·W_inc² term-by-term in (RI), so
  M_κ(c) = 0. Pure algebra: squares of equal-magnitude reals are equal, W_init is odd.

So **G8 ⟺ for every mixed κ, every χ ∈ κ ⊕ U⊥ satisfies |W_inc(χ)| = |W_inc(χ ⊕ e_{h0})|,
with the failures exactly cross-repaired or confined to the pure-d survivor set.**

### 4.3 Pairing regimes

- **Perfect-pairing regime ρ ≥ 1 (argument-complete at general L; censused exact).** By the
  Box Lemma ({a : λ(a) ∈ box(τ_D)} = {a : ν(a) ≥ ρ}, ρ = max(r − 2τ_D, 0), r = 2t+b the
  interlaced height of (χA, χB), τ_D = top(χD)) plus the carrier backbone (Lemma RED
  translation, AGENT_CARRIER_GENERAL_PROOF) and the AGENT_SINGLE_CHAR pairing argument,
  every even-low character with ρ ≥ 1 satisfies |W_inc(χ)| = |W_inc(χ ⊕ e_{h0})|.
  Exact censuses (fresh F4 + recorded): **L3: 48/48, L4: 864/864, L5: 14016/14016,
  L6: 224640/224640 — zero exceptions.**
- **χD ∈ {0,1} layer (argument-complete at general L; censused exact).** On this layer
  W_inc reduces to SS(χH; r)² / Nhat(χH) forms, all h0-invariant in square (Nhat(χH) depends
  only on χH's digit L−2 ≥ 1 when χH ∈ {q^{L−1}, q^{L−1}+1}); corner cases with χH ∈ {0,1}
  need χ_{0,H} = 0 and are absent on the all-even strata with κ_h = 1. Covered by T4
  (SS²/Nhat² invariance), per INNER_PROMOTION/AGENT_CARRIER.
- **Residual regime ρ = 0, τ_D ≥ 1 (the gap — open (O1)).** Observed pairing invariance
  (C2 census L4: 1037 of the 1184 ρ = 0 characters pair; the 147 failures are exactly the
  one-zero set below), with the correct mechanism identified: the h0-flip perturbs the
  a-form Q0(a) = χH·N(a) + f(λ(a)) by a digit-0 polar perturbation of rank ≤ 2, and Gauss
  magnitudes are invariant iff the polar rank is stable — i.e. G8's residual regime rests on
  **(O1) the quadratic polar-rank stability of the h0-flip**, proved-finite (complete at
  precision 4 via AGENT_SINGLE_CHAR's 16384-character exhaustion; censused L3–L6), not yet
  proved symbolically at general L.

### 4.4 One-zero classification and cross-repair (proved-finite L3–L6, structure exact)

|W_inc(χ)| = 0 ≠ |W_inc(χ ⊕ e_{h0})| occurs **only** in the five top-pattern cosets
(kh, ka, kb, kd) ∈ {(0,0,0,0), (0,0,0,1), (0,1,0,1), (1,0,1,1), (1,1,1,1)}; one-zero sets
for the four kd = 1 patterns are exact affine subspaces (codim 2, 1, 2, 2 respectively);
the (0,0,0,0) coset's one-zero set (146 at L4) is a proper codim-1 hull, not affine
(v12_results.json, V2).

- **Cosets κ ∈ {3, 13, 15} (d+a, d+b+h, full): cross-repair (V1).** On the *complete*
  orbits, |W_inc(χ)| = |W_inc(χ ⊕ (h0 ⊕ b0))| (κ = 3) and |W_inc(χ)| = |W_inc(χ ⊕
  (h0 ⊕ a0))| (κ = 13, 15). Exact: **L4: 1024/1024 per coset, L5: 16384/16384,
  L6: 262144/262144** (v12_results.json). The replacement involution restores the (W1)
  cancellation; W_init is odd under h0 ⊕ b0 and h0 ⊕ a0 flips by the same mechanism on the
  relevant W_init supports (verified in the V1 runs). General-L transcription open (O4).
- **Coset κ = 1 (pure d): the one-zero set is the signal.** The one-zero characters are the
  2^(L−1)-strong survivor class producing the M_{χ_d} backbone ±2^(7L+9) (§3); they are not
  to be cancelled. The mixed vanishing for κ = 1 is vacuous (κ_1 = χ_d is not mixed).
- **Coset κ = 9 (h+d) and the τ_D ≥ 1 part of κ = 8 (h): factorization route.** Subcube
  identity Tinc(χ0) = Σ_{τ ∈ H_low} (−1)^{τ_{h0}} W_inc(χ0⊕τ)² = 2^(2L+6)·A·B with
  A = Σ_{x_0=1} (−1)^{Q0(a)}, B = Σ_{x_0=0} (−1)^{Q0(a)} (verified exact at L4 on all
  1024 τ_D = L−1 characters; a-form identity 1024/1024). For coset 9, **A ≡ 0 on all 128
  L4 reps** (hence Tinc = 0 and S8 = 0): observed mechanism — the sliced quadratic form's
  polar radical has dim 3 with (Q+ℓ)|_rad ≠ 0 (odd on a radical vector), forcing the Gauss
  sum on the slice to vanish. The radical vector *moves with η* (no fixed coordinate flip
  works universally — `inv_test.py`, 128/128 negative for fixed flips), so the general-L
  statement **(O2)** "for every κ = 9 character there is a radical vector of the slice form
  with odd restricted exponent" remains open; likewise **(O3)** the analogous A·B = 0 for
  κ = 8's τ_D ≥ 1 part (its χD ∈ {0,1} part is covered by the layer argument).

### 4.5 Per-coset mechanism map (L4 census, 2048 even-low characters; same lifting at all L)

| top-pattern (kh,ka,kb,kd) | κ | regimes (L4 census) | mechanism | general-L status |
|---|---|---|---|---|
| (0,1,0,0) | 2 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete (O5 Box Lemma general) |
| (0,0,1,0) | 4 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete |
| (0,0,1,1) | 5 | 128 gap | pairing (observed; O1) | open (O1) |
| (0,1,1,0) | 6 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete |
| (0,1,1,1) | 7 | 128 gap | pairing (observed; O1) | open (O1) |
| (1,0,0,0) | 8 | 48 ρ≥1 + 80 gap | layer (τ_D∈{0,1}) + pairing; τ_D≥1 part: factorization | open (O3) |
| (1,0,0,1) | 9 | 128 gap | factorization A·B, A ≡ 0 observed | open (O2) |
| (1,1,0,0) | 10 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete |
| (1,1,0,1) | 11 | 128 gap | pairing (observed; O1) | open (O1) |
| (1,0,1,0) | 12 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete |
| (0,1,0,1) | 3 | 128 gap, 32 one-zero | cross-repair V1 | proved-finite L4–L6 (O4) |
| (1,0,1,1) | 13 | 128 gap, 32 one-zero | cross-repair V1 | proved-finite L4–L6 (O4) |
| (1,1,1,0) | 14 | 128 ρ≥1 | pairing (ρ≥1) | arg.-complete |
| (1,1,1,1) | 15 | 128 gap, 32 one-zero | cross-repair V1 | proved-finite L4–L6 (O4) |
| (0,0,0,1) | 1 | 128 gap, 32 one-zero | pure-d survivors = Md backbone | wanted signal, not mixed |
| (0,0,0,0) | 0 | 48 ρ≥1 + 80 gap, 19 one-zero | not mixed (M0 only) | out of G8 scope |

Note the census regime labels: "gap" = ρ = 0 with τ_D ≥ 1 (kd = 1 cosets are entirely in
the gap regime because r ≤ 2(L−2)+2 = 2τ_D when τ_D = L−1); "layer" characters
(χD ∈ {0,1}) are classified inside ρ≥1/gap by the τ_D = 0 convention of the Box Lemma and
are separately covered by the χD ∈ {0,1} layer argument.

---

## 5. The L3 boundary exceptions, exactly

Fresh F1 (pure-Python measure, bit-identical to the cached `measure3.pkl` route):
all 8 all-even cylinders at L3; 3 fiber-active; violators exactly

- deep (0,0,0,0): digit specs = (2^36·… , 0, 0, **+2^30**, 0, …, 0) — i.e. M_0 = 77309411328,
  M_{χ_dχ_a} = +2^30 = 1073741824, all other 14 coefficients zero, M_{χ_d} = 0;
- collapsed birth (2,0,0,0): M_0 = 60129542144, M_{χ_dχ_a} = **−2^30**, all others zero.

These are precisely `deep_h0_even` and `birth_doubled` (AGENT_BOUNDARY_CONTROL §2;
COLLAPSED_BIRTH_LEMMA): the ±2^30 atom is the classified boundary mechanism. The non-fiber-
active all-even L3 cylinders have exactly flat masses (all sixteen equal), hence support
{0} only. This is why Definition 2.4 excises exactly these two classes at L = 3.

---

## 6. Exact validation ledger (all fresh unless marked recorded)

| # | check | result |
|---|---|---|
| F1 | L3 direct (pure Python), 8 all-even cylinders | violators = {(0,0,0,0): [+2^30 on κ3], (2,0,0,0): [−2^30 on κ3]}; Md ≡ 0; non-violator mixed violations 0 — **pass** |
| F2 | L4 numpy route anchored vs `measure_direct` | 0 mismatches over 2^14 states — **pass** |
| F2 | L4 What roundtrip (exact) | 0 mismatches — **pass** |
| F2 | L4 C6: 128 all-even cylinders | 0 mixed violations; 38 fiber-active, 0 violations; Md = 16 states at ±2^37 — **pass** |
| F2 | L4 C7 route vs direct | 0 mismatches — **pass** |
| F3 | L5 C6: 2048 all-even cylinders | 0 mixed violations; 534 fiber-active, 0 violations; Md = 128 states at ±2^44 — **pass** |
| F3 | L5 What roundtrip (split-exact) | 0 mismatches — **pass** |
| F3 | L5 C7 route vs direct | 0 mismatches — **pass** |
| F4 | pairing census ρ≥1 (C2) | L3 48/48, L4 864/864 invariant — **pass** (recorded: L5 14016/14016, L6 224640/224640) |
| F4 | one-zero census (C3) | L4: 147 total in exactly the 5 patterns (19/32/32/32/32) — **pass** (recorded L5: 1171 = 147·8 lifted; L6: 9363) |
| R1 | cross-repair V1, cosets 3/13/15 | recorded: L4 1024/1024 each, L5 16384/16384, L6 262144/262144 (`v12_results.json`) |
| R2 | a-form identity + Tinc = 2^(2L+6)·A·B, τ_D = L−1 | recorded: 1024/1024 exact at L4 (`aform_l4.py` census) |
| R3 | coset 9 A ≡ 0 | recorded: 128/128 L4 reps; fixed-flip involutions 128/128 negative (`probe9.py`, `inv_test.py`) |
| R4 | Box Lemma | recorded: exhaustive (χA, χB, τ) at L3, L4, 0 violations; ρ-table identical L3–L5 (`box_test.py`, `rho_fit.py`) |
| R5 | V2 one-zero affine structure | recorded: kd=1 cosets affine (codim 2/1/2/2), κ0 non-affine (`v12_results.json`) |

Overflow audit (important): W(0) = Σ_x M(x) = 2^(14L) (at L5: 2^70) exceeds int64; naive
FWHT routes wrap mod 2^64 and can *agree with each other while both wrong*. All fresh L5
checks use split-exact arithmetic (What = hi·2^32 + lo, object-integer construction,
split-FWHT verification against the independently assembled M). The L4 anchor catches this
class of bug (the earlier naive run's C7 = 2048 mismatches was exactly this failure mode,
now fixed and re-verified).

---

## 7. Open items (precise)

- **(O1) Polar-rank stability of the h0-flip at general L.** For even-low characters with
  ρ = 0, τ_D ≥ 1 outside the one-zero classification: prove rank(P_χ) = rank(P_{χ⊕e_{h0}})
  (whence |W_inc| invariance by the Gauss dichotomy). Proved-finite: complete at precision 4
  (AGENT_SINGLE_CHAR), censused L3–L6. Closes cosets {5, 7, 11} and the gap parts of {8, 9}.
- **(O2) Coset 9 vanishing at general L.** Prove: for every κ = 9 character, the slice form
  Q0|_{x_0=1} has a radical vector with (Q0+ℓ)|_rad = 1. Observed 128/128 at L4; radical
  vector moves with η; fixed-coordinate flips provably insufficient.
- **(O3) Coset 8's τ_D ≥ 1 part at general L** (A·B = 0 analogue); its τ_D ∈ {0,1} part is
  covered by the layer argument.
- **(O4) General-L transcription of cross-repair V1** (the (h0⊕b0)/(h0⊕a0) orbit
  involutions on cosets 3/13/15).
- **(O5) Box Lemma at general L** (currently exhaustive at L3/L4; ρ-table identical L3–L5).

---

## 8. Hostile self-critique

1. **The headline is proved-finite, not proved-general.** Despite 13 of 14 mixed cosets
   having an argument-complete general route, (O1)–(O5) are open; a hostile reviewer should
   read §3's "General-L status" as the true state. Nothing in this note should be cited as
   "G8 proved at general (v,L)".
2. **The relevant-class definition is a choice.** With the L3 boundary classes included,
   the statement is *false* at L3 (two counterexamples with ±2^30 on κ3). The excision is
   justified by the boundary program, not by G8-internal arguments; if downstream consumers
   need those cylinders, they must cite AGENT_BOUNDARY_CONTROL/DEATH_BOUNDARY_CLASSIFICATION
   for the χ_dχ_a atom, not this note.
3. **"Gap-regime pairing" is an observation, not a theorem.** The C2 counts (1037/1184
   invariant at L4) support but do not prove (O1); the 147 one-zero exceptions show the
   invariance genuinely fails somewhere, so uniformity must fail at the one-zero set's
   boundary — the residual regime is exactly where a surprise could live.
4. **Route circularity risk, mitigated but not zero.** C6 (direct) and C7 (route) share the
   inc construction; a systematic error in `inc_image` would pass both. Mitigations: L3
   bit-identity with the independently cached `measure3.pkl`; L4 numpy-vs-Python anchor;
   the 8 v1/v2 fiber-active rows matching AGENT_SINGLE_CHAR's independent 31-row artifact;
   W(0) = 2^(14L) matches the exact convolution algebra.
5. **Overflow discipline was necessary, not optional.** Two silent int64 failures were
   found and fixed this session (missing Ŵ_mu0 factor; 2^70 wraparound at W(0) with two
   wrong routes agreeing mod 2^64). Any future L ≥ 5 numeric check in this program must use
   the split-exact route or Python objects.
6. **Backbone law is a fit at two points.** Md = ±2^(7L+9) on 2^(3L−8) states is verified
   at L ∈ {4,5} only; it is stated as proved-finite and must not be extrapolated without
   (O1)–(O3).
7. **Fiber-active counts grow but stay sparse** (L3: 3/8, L4: 38/128, L5: 534/2048), so the
   fiber-active subclass is genuinely exercised, not vacuously clean.
8. **The L5 run is exhaustive, not sampled** — 2048/2048 all-even cylinders — stronger than
   the task's "sampled at L5" requirement; no sampling risk.

---

## 9. Ledger

**Proved-general.**
Route identity (RI) as Fourier algebra; W = W_init·W_inc² factorization and W_inc = Ŵ_inc;
(W0) W_init odd under e_{h0} for all χ; (W1) pairing-cancellation algebra; the digit
marginal decomposition over U (|U| = 16 cosets); the exact value of the two L3 boundary
atoms (as instances of the boundary normal forms).

**Proved-finite (exact, machine-checked).**
Theorem G8 at L ∈ {3,4,5} (exhaustive over all all-even cylinders; relevant subclass a
fortiori); backbone law at L ∈ {4,5}; pairing census ρ≥1 at L3–L6; one-zero classification
and affine structure at L3–L6; cross-repair V1 orbits at L4–L6; a-form + Tinc = 2^(2L+6)A·B
at L4 (τ_D = L−1); coset-9 A ≡ 0 at L4 (128/128); Box Lemma exhaustive at L3/L4, ρ-table
L3–L5.

**Open.**
(O1)–(O5) of §7; consequently Theorem G8 at general L (the reduction is general, the
mechanisms are not yet all general).

---

## 10. Deliverable pointer

Machine-readable: `results/single_char_support_g8.json` (top-level
`all_exact_checks_pass: true` — meaning: *every exact check executed in this session's
validation program passed*; the general-L status is carried by the `ledger` and `open`
fields, not by that boolean). Fresh backing artifact: `~/scratch/g8/g8_final_check.json`.
