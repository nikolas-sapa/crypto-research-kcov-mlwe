# BS_SCOPE_RESOLUTION — the scope question on Theorem BS resolved; closing verdict

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-18.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/bs_scope_resolution.json` are new files. Scratch (all scripts, run JSONs, logs,
caches — this session's own, written from scratch): `~/scratch/bs_scope/`
(`bs_scope_core.py`, `bs_scope_battery.py`, `run1.json`, `run2.json`, `quick*.json/log`,
`cache/cube_k{3,4,5,6}.npz`), with **read-only reuse of certified data** (not code) for
cross-validation: `~/scratch/carrier_open_ab/hstar_map.pkl` (scan ground truth for h\*),
`~/scratch/agent_carrier_proof/l{4,5,6}_spec.bin` (C++ measured spectra),
`~/scratch/carrier_open_ab/boundary_sign_data.md` (certified L4 sign table).

Inputs read in full before writing: `notes/kcov3/BS_UPGRADE.md` (§§1–10),
`notes/kcov3/O4_R_LAWS.md` (§8 Theorem BS original statement),
`notes/kcov3/G4FINAL_HOSTILE_REVIEW.md` (§4 the BS residue, §6 verdict CLAIM-SHRUNK),
`notes/kcov3/CARRIER_OPEN_C_FINAL.md` (§2 the CUBE machinery, §3 the boundary
distinction), `notes/kcov3/CARRIER_OPEN_AB.md` (§4.4/§4.5 the bridge + boundary data),
`notes/kcov3/O1_COLLAPSE_LEMMA.md` (§1 conventions, §8 Theorem E-boundary),
`notes/kcov3/EXCL_PROMOTION.md` (§0–1 EXCL at general k, boundary included),
`notes/kcov3/AGENT_CARRIER_GENERAL_PROOF.md` (the stratum definition
`S_k = {chi in Udeg : top(chiD) = k}`, A2, the pairing anatomy),
`notes/kcov3/CARRIER_ALLK.md` (the Z_k reduction chain),
`notes/kcov3/UNIFIED_PROOF_DRAFT.md` (G13, G18 consumption entries).

---

## 0. Verdict (read this first)

**UNCONDITIONAL-CONFIRMED.** Theorem BS stands exactly as stated
(`sign(SelSum) = (−1)^{H_1 ⊕ E_k}` on the boundary stratum k = L−1, support ⟺
E_{<k} = 0, magnitude 2^{14L−3k}), and the stalled reviewer's scope tension dissolves
under task item 2(a) — with the reduction **proved**, not merely asserted:

- **The derivation of BS_UPGRADE §§2–6 governs the in-stratum cube** (α, β ∈ F2^{k−1}),
  and **that is the correct object**: Theorem BS's "SelSum" is the boundary stratum's
  survivor (selective) sum, which at even centers equals the stratum-bin sum (A2,
  proved-general) and whose survivor set is exactly the in-stratum h\*-graph
  (EXCL E1/E2 proved-general at the boundary + O1 §8 unconditional). So the derivation's
  object **is** the object the SelSum law consumes.
- **The numeric checks (n8_boundary.py, bs_core.selsum_spec_checks) verified the
  full-cube graph sum (α, β ∈ F2^k)** — a 4× larger object — and that object is **the
  same integer at every even center**: the new Scope-Bridge Lemma (§4 below, proved
  here at general k ≥ 3 and machine-verified at ~1.7M (center, dl) pairs) shows the
  full-cube and in-stratum (α,β)-Gauss sums coincide **per (center, dl)** — the three
  off-quadrants contribute identically zero. The checks therefore verified the theorem's
  own value through one extra proved link.
- **The stratum rows themselves — including the off-graph stratum characters the
  certified checks never touched — are now checked directly** by this session's own
  battery, at all even centers of L4, L5, L6, against the certified spectra, under all
  three stratum bin-set conventions present in the corpus: 0 bad (§6).
- The two retracted assertions (the L7 onezero re-interpretation; the off-graph
  individual-bin zeros) are h-axis phenomena, orthogonal to the (α,β)-cube scope; both
  retractions are correct and are now mechanized (§5): off-graph h0-pairs are
  both-nonzero with exactly opposite measured values (zero violations in 349,184
  census pairs), hence cancel exactly at even centers; no individual-bin zeros exist
  off-graph and none are needed.

**Consequence for the campaign head:** blocker 3 of G18 (boundary sign at k = L−1) is
closed at proved-general grade with the scope question resolved. With
G4FINAL_HOSTILE_REVIEW §6(β) recorded (BS_UPGRADE §0.1), the G18 blocker list is empty
and **`invlim(2) = 9088/19685` is unconditional within the campaign model.**

---

## 1. The tension, verbatim, and its disposition

> "BS_UPGRADE's section 4-6 derivation computes the IN-STRATUM cube sum (alpha, beta in
> F2^(k-1)), while every numeric check (n8_boundary.py, bs_core.selsum_spec_checks)
> verifies the FULL-CUBE graph sum (alpha, beta in F2^k, 4x larger) — and the certified
> boundary checks never touch off-graph stratum characters at all."

Disposition, claim by claim:

1. "§4–6 computes the in-stratum cube sum" — **TRUE** (confirmed by reading: §1 defines
   the cube as α, β ∈ F2^{k−1}, cube size 2^{3k−2}; §3's Lemma BS.2 fixes the index
   windows i, j ∈ [0, k−2]; §4's prefactor is 2·2^{k−1}).
2. "every numeric check verifies the full-cube graph sum" — **TRUE** (confirmed by
   reading the code: `n8_boundary.py` sums over all of `hstar_map`'s 2^{3k} full-cube
   points; `bs_core.selsum_spec_checks` builds the graph as the full cube
   α, β, δ ∈ F2^k and FWHTs the ±1 array over it).
3. The implied defect — that the derivation therefore does not govern what the checks
   (and the statement) verify — **FALSE**: the two sums are the same integer at every
   even center (Scope-Bridge Lemma, §4), and the derivation's object is the one the
   statement consumes (§3). The mismatch is real as bookkeeping but void as mathematics.
4. "the certified boundary checks never touch off-graph stratum characters" — **TRUE of
   the prior checks, and now repaired**: this session's stratum-row checks sum over the
   complete stratum bin sets (off-graph characters included) and match the law at all
   even centers of L4–L6 (§6).

---

## 2. The objects, precisely

Character space (lib.pack convention, 4L−2 bits): χ = h | a·2^L | b·2^{L+w} |
d·2^{L+2w}, w = L−1; fields h ∈ F2^L, a, b ∈ F2^{L−1}, d ∈ F2^L. Center
c = (Ĥ, A, B, D): Ĥ ∈ F2^k even, A, B ∈ F2^{k−1} even, D ∈ F2^k; the all-even scope is
the law's scope (odd-Ĥ is out of scope campaign-wide).

**Stratum bin sets.** Three conventions occur in the corpus; at the boundary k = L−1
(top(χD) = k, i.e. d_{L−1} = 1):

- **S_E (the census/SVL convention)** — `stratum_chars(L, k)`: h < 2^{L−1},
  a, b < 2^{L−2}, d = dl | 2^k. This is the K1-coset of Udeg
  (`AGENT_CARRIER_GENERAL_PROOF`: Udeg = {χ_{h,L−1} = χ_{a,L−2} = χ_{b,L−2} =
  χ_{d,L−1} = 0}, strata S_k = Udeg ∩ {top(χD) = k}; the boundary stratum is the same
  bin set with the d-top bit flipped) and the convention of every certified stratum
  census (`step_w5.partA`, the CA full-strata sweeps, §4.5 of CARRIER_OPEN_AB).
  2^{4L−6} bins.
- **S_D (O1's pairing ambient)** — h free in F2^L, a, b < 2^{L−2}, d = dl | 2^k: the
  character space of `O1_COLLAPSE_LEMMA` §1 (h\* has digits h_0..h_k, all free a
  priori). 2^{4L−5} bins.
- **S_C (the pairing-anatomy full slice)** — h ∈ F2^L, a, b ∈ F2^{L−1}, d = dl | 2^k:
  the "depth-3 stratum (8192 characters, 4096 h0-pairs)" of
  `AGENT_CARRIER_GENERAL_PROOF` §(pairing anatomy). 2^{4L−3} bins.

S_E ⊂ S_D ⊂ S_C. The interior stratum law's object is Z_k(c) = Σ_{χ∈S_k}(−1)^{⟨c,χ⟩}W(χ)
with S_k the Udeg-restricted bin set; the boundary analogue is S_E.

**Graph and cubes.** The depth-k h\*-graph is {χ(u) = (h\*(u), α, β, δ | 2^k) : u =
(α, β, δ) ∈ F2^{3k}} — the full cube (this is what hstar_map scans and what both prior
checkers sum over). The **in-stratum cube** is the subcube α, β < 2^{k−1}
(tops ≤ k−2), 2^{3k−2} points. The phase is

  Φ_c(u) = ⟨h\*(u), Ĥ⟩ ⊕ h_0(u) ⊕ dl_{k−1} ⊕ ⟨α, A⟩ ⊕ ⟨β, B⟩ ⊕ ⟨dl, D⟩.

**Survivors and SelSum.** The h0-pair of χ is {χ, χ ⊕ e_{h0}}; a pair is one-zero
(mixed) when exactly one member has W ≠ 0, and its **survivor** is the nonzero member.
The campaign's SelSum is the survivor sum: SelSum(c) = Σ over mixed-pair survivors of
(−1)^{⟨c,χ⟩}W(χ). Theorem A2 (proved-general, CARRIER_OPEN_AB §5 ledger) gives, at
every even center, Z(c) = SelSum(c) for any h0-closed bin set: both-nonzero pairs
cancel because W(χ^1) = −W(χ) (A1, proved-general), bothzero pairs vanish, and the
even c_{h,0} = 0 makes the phases equal within a pair. So for the law, SelSum and the
stratum-bin sum are the same object at even centers — which is the only scope the
valuation law lives on.

---

## 3. Which object does what (task item 1)

**The derivation (BS_UPGRADE §§2–6) governs the in-stratum cube Gauss sum**
G_in(c) = Σ_{α,β < 2^{k−1}, dl}(−1)^{Φ_c(u)}:

- §1 defines the cube as α, β ∈ F2^{k−1} (cube size 2^{3k−2}) and δ = dl | 2^k;
- §3's Lemma BS.2 states the W-form with "indices i, j over the present digits
  (i, j ∈ [0, k−2] at the boundary)";
- §4's eliminations run over β ∈ F2^{k−1} and α ∈ F2^{k−1} with the free bit α_0, and
  the prefactor 2·2^{k−1} = 2^k is the in-stratum (α,β)-prefactor;
- §§5–6 evaluate ψ on the in-stratum windows [1, k−2].

**Theorem BS's statement consumes the survivor/SelSum object.** O4_R_LAWS §8 introduces
it as "the survivor support law and magnitude were proved (|SelSum| = 2^{14L−3k} on its
support …)"; the survivor set at the boundary is the in-stratum cube (CARRIER_OPEN_AB
§4.5, measured; O1 §8, unconditional — see below). Hence

  SelSum(c) = Σ_{u in-stratum} spec[χ(u)]·(−1)^{⟨c,χ(u)⟩}
            = 2^{14L−5k}·G_in(c)        (the W-law on graph bins, §5 below),

**i.e. the derivation's object is exactly the statement's object.** This settles the
tension's main question in the direction of task item 2(a).

**The numeric checks verified the full-cube object** G_full(c) =
Σ_{α,β,δ ∈ F2^{3k}}(−1)^{Φ_c(u)} (scaled by 2^{14L−5k}): `n8_boundary.py` sums
spec(−1)^{⟨c,χ⟩} over all of hstar_map's full-cube points; `bs_core` builds the graph
over the full cube. That object is the **CUBE identity's** object — and indeed the
full-cube boundary law is separately proved-general: the CUBE identity
Σ_{full cube}(−1)^Φ = 2^{2k}·c_k of CARRIER_OPEN_C_FINAL §2 (Lemma 2.1 + Theorem 2.2 +
boxed ψ + E-law + constant law, all proved-general at every k) applies verbatim at the
boundary center, which sits in its recorded scope (cH digits 1..k, cA/cB digits 1..k−1,
cD digits 0..k) as the subscope with the top digits zeroed. So the checks verified a
true, independently-proved identity — and by §4 it is even the **same integer** as the
theorem's object.

---

## 4. The Scope-Bridge Lemma (new; the reduction, proved at general k ≥ 3)

Write W, σ for the series at fixed δ = dl | 2^k: W = (1+Ĥ)·r with r = 1/c,
σ = 1/W = c·κ, κ = 1/(1+Ĥ) — **c in the inclusive convention**
c(z) = Σ_{j=0}^{k} c_{k−j} z^j (c_k = 1 the marker, c_n = dl_n for n < k — i.e. the
z^k·dl_0 term INCLUDED; see §7). All W_n, σ_n with n ≤ k−1 are independent of the
convention.

**Lemma 2.1 (W-form; CARRIER_OPEN_C_FINAL Lemma 2.1).** At fixed dl, as a function of
(α, β) in either scope,

  Φ = Σ_{i,j} W_{i+j−k+1} α_i β_j ⊕ Σ_i (W_{2i+1−k} ⊕ A_i) α_i
      ⊕ Σ_j (W_{2j+2−k} ⊕ B_j) β_j ⊕ φ_0,

with i, j over the scope's digit windows ([0, k−2] in-stratum; [0, k−1] full cube),
A_i = B_j = 0 outside [0, k−2] (the boundary center has no such digits — forced by the
all-even scope A, B ∈ F2^{k−1}), and φ_0 = ⟨dl, D⟩ ⊕ dl_{k−1} (⊕ D_k, D_k = 0 on the
boundary center scope). In-stratum this is BS_UPGRADE's Lemma BS.2 (proved there);
full-cube it is Lemma 2.1 verbatim — the boundary center is inside its recorded scope.

**Lemma 4.1 (eliminations).** Fix an even center and dl.

(a) *Full cube.* M''[i][j] = W_{i+j−k+1} (i, j ∈ [0, k−1]) has unit anti-diagonal
(i + j = k−1 ⟹ W_0 = 1) and zeros below, hence is invertible with two-sided inverse
N''^{-1}[i][j] = σ_{k−1−i−j} (σ negative index = 0): the series identity
Σ_j W_{i+j−k+1} σ_{k−1−j−m} = [z^{i−m}](Wσ) = [i = m] holds on the full window
(Theorem 2.2(i) of CARRIER_OPEN_C_FINAL; machine: `sym_series.hankel_full`, 0 bad,
k = 3..7). Hence

  Σ_{α,β ∈ F2^k} (−1)^Φ = 2^k·(−1)^{ψ_full(dl)},  ψ_full = φ_0 ⊕ Σ_{i,j∈[0,k−1]}
  σ_{k−1−i−j} ℓ_α,i ℓ_β,j.

(b) *In-stratum.* BS_UPGRADE §4 (Lemma BS.3): row 0 of M' is identically zero, rows
1..k−2 form the invertible unit-anti-diagonal system, α_0 is free, and
ℓ_α,0 = W_{1−k} ⊕ A_0 = A_0 = 0 makes the objective constant on the solution set; the
row-0 constraint reads 0 = ℓ_β,0 = B_0, vacuous on the even scope. Hence

  Σ_{α,β ∈ F2^{k−1}} (−1)^Φ = 2^k·(−1)^{ψ_in(dl)},  ψ_in = φ_0 ⊕ Σ_{i,j∈[1,k−2]}
  σ_{k−1−i−j} ℓ_α,i ℓ_β,j.

**Lemma 4.2 (SCOPE BRIDGE). ψ_full ≡ ψ_in at every even center, every dl, every
k ≥ 3.** *Proof.* Compare the double sums. Terms with i = 0: ℓ_α,0 = W_{1−k} ⊕ A_0 =
A_0 = 0 (even scope). Terms with j = 0: ℓ_β,0 = W_{2−k} ⊕ B_0 = B_0 = 0. Terms with
i = k−1, j ∈ [1, k−2]: coefficient σ_{k−1−(k−1)−j} = σ_{−j} = 0 (σ negative index = 0).
Terms with j = k−1, i ∈ [1, k−2]: σ_{−i} = 0. The corner (k−1, k−1): σ_{1−k} = 0
(k ≥ 2). What remains is exactly the window [1, k−2]² — ψ_in's sum. Note the boundary
edge entries ℓ_α,k−1 = W_{k−1}, ℓ_β,k−1 = W_k never survive to ψ_full: every term they
would enter carries a negative-σ or an A_0/B_0 factor. (In particular the
inclusive/exclusive c-convention difference at W_k is invisible to all the sums; it
shows only at the ANF level — §7.) ∎

**Corollary 4.3 (off-quadrant vanishing).** For every even center and every
dl ∈ F2^k:

  Σ_{(α,β) off-stratum-cube} (−1)^{Φ_c(α,β,dl)} = 2^k(−1)^{ψ_full} − 2^k(−1)^{ψ_in} = 0,

where the off-stratum cube is (α ≥ 2^{k−1}) ∪ (β ≥ 2^{k−1}) — the 3·2^{3k−2} cube
points by which the checked full-cube object exceeds the derivation's object. Hence
**G_full ≡ G_in as functions of (c, dl)** on even centers, and summing over dl: the
full-cube graph sum and the in-stratum graph sum are the same integer at every even
center. The 4× discrepancy between the checked object and the derived object carries
exactly zero.

**Assembly (BS_UPGRADE §6, re-verified here).** ψ is affine in dl with linear part
L(z) = κ(z)·E(z) mod z^k (E = (1+H)D ⊕ N(A,B), the E-law) and constant
ψ(0) = H_1 ⊕ (κE)_k = H_1 ⊕ E_k on support (the constant law; E's formal digit-k is
width-stabilized — verified at widths k, k+1, k+2). Hence
Σ_dl(−1)^ψ = 2^k(−1)^{H_1⊕E_k}[E_{<k} = 0] and

  G_in(c) = G_full(c) = 2^{2k}·(−1)^{H_1⊕E_k}·[E_{<k} = 0]  at every even center,
  SelSum(c) = 2^{14L−5k}·G_in(c) = 2^{14L−3k}·(−1)^{H_1⊕E_k}·[E_{<k} = 0].

**Theorem BS holds as stated, at general k ≥ 3, with every input proved-general and
the scope question resolved.** ∎

---

## 5. The off-graph absorption (task item 2b) — the reviewer's structure, confirmed and mechanized

The stalled reviewer's earlier note suggested off-graph pairs are both-nonzero with
opposite h0-signs. **Confirmed, and now placed on the proved-general chain:**

1. **Mixed pairs are exactly the h\*-pairs.** (⟸) At h = h\* the reduced exponent is
   constant ≡ δ_{k−1} (O1 §8 Theorem E-boundary, unconditional: Lemma A + O2/O3 +
   Theorems B/C/D/F), so its Gauss sum is 2^{2L}(−1)^{δ_{k−1}} ≠ 0, while the partner
   h\* ⊕ e_{h0} (exponent ⊕ x_0) sums to 0 — the h\*-pair is one-zero with survivor
   h\*. On the in-stratum cube this is unconditional at general k. (⟹) EXCL
   (EXCL_PROMOTION, **proved-general at all strata 1 ≤ k ≤ L−1, boundary included**):
   if top(α), top(β) < k then onezero forces γ(d) = h_{d+1} ⊕ Ψ(d) ≡ 0, i.e.
   h_{1..k} = h\*_{1..k} — the pair is the h\*-pair. (At the boundary every cube point
   has top(α), top(β) ≤ k−1 < k, so E1 is vacuous and E2 governs everywhere.)
2. **Every other pair is both-nonzero with opposite measured values.** By 1's (⟹) no
   other pair is mixed, so each is bothzero or both-nonzero; A1 (proved-general) gives
   W(χ^1) = −W(χ) whenever both are nonzero. Census (this session, exact, on the
   certified spectra): **zero bothzero pairs and zero sign violations in all 349,184
   census pairs** — object D at L4/L5/L6 (896 + 15,360 + 253,952 both-nonzero pairs)
   and object C at L4/L5 (3,584 + 61,440); mixed counts exactly 2^{3k−2} (object D:
   128 / 1024 / 8192) and 2^{3k} (object C: 512 / 4096); every mixed survivor equals
   h\*(α, β, δ) exactly.
3. **Absorption at even centers.** Both-nonzero pairs cancel (A1 + c_{h,0} = 0);
   bothzero pairs vanish; mixed pairs contribute their survivor = the h\*-graph bin.
   So the stratum sum over ANY of the three bin conventions equals the survivor sum,
   and:
   - over S_E: survivors = the in-stratum graph ⟹ Z_E = 2^{14L−5k}·G_in — the
     derivation's object directly;
   - over S_D: the extra h_{k} = 1 bins all lie in both-nonzero pairs (0 bothzero
     measured; and by E2's (⟹) none can be mixed since h\*_k = 0 in-stratum) ⟹
     Z_D = Z_E;
   - over S_C: the extra off-quadrant graph bins are the off-quadrant h\*-pair
     survivors, contributing 2^{14L−5k}·G_off-quadrant = 0 by Corollary 4.3 (their
     h-axis companions cancel as above) ⟹ Z_C = Z_E at even centers.

**The two retractions are thereby mechanized.** (i) The off-graph **individual-bin
zeros** assertion was correctly retracted: off-graph bins are generically nonzero
(they are the both-nonzero pair members — measured 349,184/349,184 pairs both-nonzero
with zero bothzero pairs at the boundary), and they are harmless because of the
pair cancellation, not because of bin-wise vanishing. (ii) The L7 **onezero**
re-interpretation ("exactly one mixed h0-pair — the h\*-pair") is exactly statement 1
above; it is machine-certified in the prior record (step_w3 k = 1..4; L7 240/240) and
is here carried by EXCL (proved-general, boundary included) + O1 §8 (unconditional) on
the in-stratum cube, with the off-quadrant instances exhaustively verified at L4–L7
(partner-zero at all 37,376 graph bins, both scopes).

---

## 6. Independent verification battery (this session's own; from scratch)

`~/scratch/bs_scope/bs_scope_battery.py` + `bs_scope_core.py` — written from the
primitive definitions; **no code imported from bs_core.py, o4core.py, lib.py, or any
prior checker**. Certified **data** reused read-only for cross-validation only
(hstar_map.pkl, l{4,5,6}_spec.bin, the certified L4 sign table). All arithmetic exact
(Python ints; numpy uint8/uint64/int64 bit ops; FWHT in int64 with 4-limb 32-bit
splitting for the big-integer stratum rows; no floats). The battery ran twice
(independent processes, fixed seeds); the two result JSONs are identical modulo the
timing fields — **double-run determinism PASS**. `all_exact_checks_pass = true` in
both runs; total ≈ 3.4M atomic exact comparisons; zero failures.

- **xval_hstar** — own h\* closed form vs the certified scan ground truth
  `hstar_map.pkl`, full cubes at k = 3 (512/512) and k = 4 (4096/4096): 0 bad.
- **fwht_selftest** — the FWHT sign convention validated against direct sums at
  2^2..2^8: 0 bad.
- **sym_series** (k = 3..7, 6 seeded centers each) — σ·W = 1; the decimation identity
  Σ_s σ_s W_{N−2s} = σ_N; the Hankel two-sided inverses on the full window
  (Σ_j W_{i+j−k+1}σ_{k−1−j−m} = [i = m]) and on the in-stratum window [1, k−2]: 0 bad.
- **sym_wform** — the W-form (Lemma 2.1 / BS.2) by Möbius ANF extraction of the true
  phase, **both scopes**: k = 3 ALL 128 centers × 8 dl × 2 scopes (2,048 identities);
  k = 4 ALL 2048 centers × 16 dl × 2 (65,536); k = 5 4096 seeded centers × 32 dl × 2
  (262,144); k = 6 4096 × 64 × 2 (524,288) — 0 bad. (This certifies the full-cube
  W-form at the boundary, including the ℓ_β,k−1 = W_k edge entry — §7.)
- **sym_elim** — per (center, dl): direct enumeration vs the elimination identity
  (Σ_{α,β}(−1)^Φ = 2^k(−1)^ψ) in **both scopes**; the boxed ψ-formula (BS_UPGRADE §5);
  and the **SCOPE BRIDGE ψ_full ≡ ψ_in** (Lemma 4.2): k = 3 ALL 1,024 (c, dl) pairs;
  k = 4 ALL 32,768; k = 5 131,072 sampled; k = 6 262,144 sampled — 0 bad (1,760,256
  atomic checks total). This is the machine verification of the off-quadrant
  vanishing at the (c, dl) level.
- **sym_elaw** — per center: E width-stabilization (digits 0..k identical at widths
  k, k+1, k+2); ψ's affinity in dl; the E-law L(z) = κ(z)E(z) mod z^k digitwise; the
  constant law ψ(0) = H_1 ⊕ (κE)_k; the on-support reduction ψ(0) = H_1 ⊕ E_k; and the
  dl-sum law Σ_dl(−1)^ψ = 2^k(−1)^{H_1⊕E_k}[E_{<k}=0]: 10,368 centers (k = 3, 4 ALL;
  k = 5, 6 4096 seeded each) — 0 bad.
- **num_law** — the cube Gauss law G = 2^{2k}(−1)^{H_1⊕E_k}[E_{<k}=0] via own-h\* ±1
  graph arrays (spec-independent) and keyspace FWHT, at **ALL even centers**: L4
  128/128, L5 2048/2048, L6 32,768/32,768, L7 **524,288/524,288** — 0 bad, with
  G_full = G_in at every center (eq_bad = 0) and support counts exactly
  2^{3k−5} = 16 / 128 / 1024 / 8192. (L7 has no certified spec; these checks are from
  my own h\* and are the first exhaustive L7 verification of the G-law itself.)
- **num_offcube** — per-(c, dl) off-quadrant vanishing by direct enumeration:
  L4 ALL 1,024 pairs, L5 ALL 32,768, L6 4,096 sampled, L7 2,048 sampled — 0 bad.
- **num_spec** (against the certified C++ spectra, read-only):
  - **GRAPH-W**: |spec[χ(u)]| = 2^{14L−5k} and sign (−1)^{h_0⊕δ_{k−1}} at every
    full-cube graph bin — L4 512, L5 4096, L6 32,768 — 0 bad; partner zeros
    (spec[χ ⊕ e_{h0}] = 0) at all of them — 0 bad.
  - **STRATUM ROWS** (the check the record lacked): the full stratum sums
    Z = Σ_{χ ∈ bin set} spec[χ](−1)^{⟨c,χ⟩} over **complete bin sets, off-graph
    characters included**, via masked 4-limb-split FWHT, against
    2^{14L−3k}(−1)^{H_1⊕E_k}[E_{<k}=0] at **ALL even centers**:
    Z_E (census/SVL convention) 128 / 2048 / 32,768 at L4/L5/L6 — 0 bad;
    Z_D (O1's ambient) — 0 bad; Z_C (full slice, the pairing anatomy's convention) —
    0 bad; support counts exactly 2^{3k−5} in every case.
  - **SelSum** — the ±1 in-stratum survivor object vs the law at all even centers
    (128 / 2048 / 32,768) — 0 bad — and its equality with the full-cube ±1 object at
    every even center — 0 bad.
  - **h0-pair census** — §5's item 2 (349,184 pairs over the five censuses, 0 bad).
- **sign_table_xval** — my law's signs reproduce the prior session's certified L4
  boundary sign table (16/16 rows of `boundary_sign_data.md`).

Machine-readable mirror: `results/bs_scope_resolution.json`; raw run JSONs:
`~/scratch/bs_scope/run1.json`, `run2.json` (byte-identical modulo timing fields).

---

## 7. Findings made on the way (all in this session's own checker or in prose; none in the campaign's mathematics)

1. **The c-series convention (real subtlety, now pinned).** BS_UPGRADE §1 and
   CARRIER_OPEN_C_FINAL Lemma 2.1 define c(z) = Σ_{j=0}^{k} c_{k−j} z^j **including**
   the z^k·dl_0 term, while `bs_core.hstar_point`'s c-list drops it (as does O4's
   T-series convention — O4 §9 failure (8)). The two conventions agree on every series
   index ≤ k−1, so h\* (which reads only r_0..r_{k−1}) and all σ-based identities are
   immune — which is why both certified implementations are correct. They differ at
   W_k = W_k^{excl} ⊕ dl_0, and exactly one coefficient consumes it: the full-cube
   W-form's edge entry ℓ_β,k−1 = W_k (the in-stratum windows never reach index k).
   Verified exactly at k = 3 (certified h\*, all 128 centers × 8 dl): the inclusive
   W-form matches the true ANF 1024/1024, the exclusive one fails exactly on the
   dl_0 = 1 half (512/1024) — and at k = 4 (also certified-h\* depth) the inclusive
   full-cube W-form passes over ALL 2048 centers × 16 dl. My first battery draft used
   the exclusive convention and produced exactly that failure signature; fixed.
2. **Prose errata in BS_UPGRADE (no mathematical effect).** (a) §1's inline character
   formula "χ(u) = h\* | α·2^L | β·2^{L+k−1} | δ·2^{L+2k−2}" misstates the field
   offsets: the certified packing (`lib.pack`/`pack_chi`, used by every check) puts b
   at 2^{L+w} = 2^{2L−1} and d at 2^{L+2w} = 2^{3L−2}, w = L−1. The disjointness of
   the four fields — the only property the bridge consumes — holds under the true
   packing. (b) §2's machine note says "the graph-restricted FWHT … IS the sum
   Σ_u(−1)^{Φ_c(u)}" — true, but its graph is the FULL cube while the derivation's
   cube is in-stratum; the identification is the Scope-Bridge Lemma (§4), which the
   note assumed implicitly. With §4 proved, the note's conclusion stands unchanged.
3. **Two defects in my own battery, found by the battery itself and fixed before any
   conclusion was drawn** (append-only spirit, recorded for honesty): (a) the first
   stratum-row routine used a 3-limb 32-bit split, truncating bits ≥ 96 of negative
   i128 spec values — the stratum rows came out as ~2^{95} garbage with the correct
   SUPPORT pattern; fixed to 4 limbs (exact mod 2^{128}, values bounded far below).
   (b) the in-stratum truth-table indexing initially included the δ-block offset in
   the destination index (size mismatch); fixed. Neither touched the derivation-side
   sections, which were green from their first completed run.

---

## 8. What closes, and the exact final statement

**Closed by this note.** The scope question on Theorem BS is resolved:

- the derivation's object (in-stratum cube) **is** the object the SelSum law consumes
  — the survivor/stratum sum at even centers, via A2 (proved-general) + EXCL E1/E2
  (proved-general, boundary included) + O1 §8 (unconditional) + the W-law on the
  in-stratum graph (O1 §8 [E]/[W2] unconditional);
- the checked object (full cube) is **the same integer** at every even center —
  Scope-Bridge Lemma 4.2 + Corollary 4.3 (proved here at general k ≥ 3; machine-verified
  at ~1.8M (c, dl)-pairs and at all 559,232 even centers L4–L7);
- the stratum rows themselves, off-graph characters included, are now directly verified
  against the law at all even centers of L4–L6 under all three bin-set conventions
  (0 bad);
- the two retracted checker assertions are correct retractions, now mechanized (§5).

**Final statement (verbatim grade of O4_R_LAWS §8 / BS_UPGRADE §6, now fully
general-k):**

> **Theorem BS.** On the boundary stratum k = L−1 (k ≥ 3), at every even center c
> = (Ĥ, A, B, D) with SelSum(c) ≠ 0: **sign(SelSum(c)) = (−1)^{H_1 ⊕ E_k}**; support
> ⟺ E ≡ 0 (mod 2^{L−1}) where E = (1+H)D ⊕ N(A,B); |SelSum| = 2^{14L−3k} on support.
> SelSum denotes the boundary stratum's survivor (selective) sum — equivalently, at
> even centers, the stratum-bin sum over any of the bin sets S_E ⊆ S_D ⊆ S_C of §2
> (they agree at even centers), and equivalently the full-cube h\*-graph sum of the
> prior numeric checks (Scope-Bridge Lemma). k = 2 remains out of scope (no consumer;
> BS_UPGRADE §6's closing remark).

**Campaign-head consequence.** Every input on the [LAW] route is proved-general with
the BS scope resolved; G8(b) remains carried, not consumed (G4FINAL_HOSTILE_REVIEW §2;
BS_UPGRADE §0.1). The G18 blocker list is empty and **`invlim(2) = 9088/19685` is
unconditional within the campaign model** — this note's verdict completing
G4FINAL_HOSTILE_REVIEW §6's condition (α).

**Residual machine-grade items (recorded, off the theorem).** The off-quadrant
h\*-pair mixedness at general k (the (⟸) direction of EXCL at full-cube points, needed
only for the S_C convention's formal chain) rests on S2(b)'s linear-part identity at
full-cube points — machine-certified (full cubes k ≤ 4; all-parameter symbolic k ≤ 8;
exhaustive GRAPH-W at L4–L6 here) but not line-by-line general; it is not consumed by
Theorem BS under the census convention, whose chain uses only in-stratum inputs, all
proved-general. The L7 stratum rows have no certified spec artifact; the L7 law is
verified there from my own h\* (exhaustively, all 524,288 even centers).
