# BS_UPGRADE — Theorem BS (boundary sign at k = L−1) proved at general k

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-18.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/bs_upgrade.json` are new files. Scratch (all scripts/logs/JSONs, this session's own):
`~/scratch/bs_upgrade/` (`bs_core.py` — the general-k checker with CLI
`python3 bs_core.py --symbolic|--numeric L4|L5|L6|L7|ALL|--xval|--all [--kmin --kmax]`,
run JSONs `run_sym_r{1,2}.json`, `num_L4_r{1,2}.json`, `num_L5_r{1,2}.json`,
`run_xval_r{1,2}.json`, `run_num_L6.json`/`run_num_L7.json` (coordinator-run, first pass),
debug scripts inline), with **read-only** reuse of the certified prior routes
`~/scratch/agent_carrier_proof/l{4,5,6}_spec.bin` (C++ measured stratum spectra),
`~/scratch/carrier_open_ab/` (`hstar_map.pkl`, `lib.py`, `step_w3.py`),
`~/scratch/o4_r/` (`o4core.py`, `battery_o4.py`), `~/scratch/o1_collapse/o1core.py`.

Inputs read in full before writing: `notes/kcov3/O4_R_LAWS.md` (§8 Theorem BS in its
pre-upgrade form, §§1–5 the T/V/W/R machinery, §9 failure log, §11 residue),
`notes/kcov3/G4FINAL_HOSTILE_REVIEW.md` (§2(a) the G8(b) wording hazard + grep finding,
§4 the BS residue, §6 the exact required upgrade path, verdict CLAIM-SHRUNK),
`notes/kcov3/CARRIER_OPEN_C_FINAL.md` (§2 the W-form Lemma 2.1, the inverse-Hankel collapse
Theorem 2.2, the boxed ψ-formula, the E-law and constant law — all proved-general; §3 the
then-open boundary sign), `notes/kcov3/CARRIER_OPEN_AB.md` (§4.4 the bridge identity
`Z = 2^{14L−5k}·Σ_cube(−1)^Φ`, §4.5 the boundary-stratum survivor data),
`notes/kcov3/O1_COLLAPSE_LEMMA.md` (the digit-top pinch; the decimation lemma in exact form),
`notes/kcov3/G4_CRITICAL_FINAL.md` (§8–10 the consumption list; G8(b) carried, not consumed).

---

## 0. Result summary and ledger (read this first)

| Item | Status before | Status now | Scope |
|---|---|---|---|
| **Theorem BS (boundary sign)** | exhaustive L4 (128/128) + L5 (2048/2048); general-k derivation compressed prose (G4FINAL_HOSTILE_REVIEW §4: CLAIM-SHRUNK) | **CLOSED — PROVED-GENERAL** (this note, §§2–6): line-by-line, every step an F2 series identity or index arithmetic at arbitrary k | k = L−1, all k ≥ 3 (L ≥ 4); machine-verified L4–L7 |
| Boundary-stratum magnitude + support | proved (O4 §8 / CARRIER_OPEN_AB §4.5) | unchanged, re-confirmed | all k |
| invlim(2) blocker 3 | closed at BS's stated grade | **closed at proved-general grade** | |
| G8(b) wording fix (review finding 2) | flagged as a reading, not recorded | **recorded** (§0.1): explicit-solve reading adopted; no consumer exists (review's grep) | campaign-wide |

**Headline.** Theorem BS is now proved at general k with no finite extrapolation anywhere in
its derivation. The one mechanism that is genuinely special at the boundary — the phase
matrix loses its row 0 and acquires the free bit α_0 — is isolated in §3 as pure index
arithmetic and is exactly where the extra factor 2^{+1} of the boundary magnitude comes
from; the boxed ψ-formula, the E-law and the constant law carry over from
CARRIER_OPEN_C_FINAL §2 **index-for-index** (§5). The [LAW] route at the campaign head is
free of non-proved-general inputs (§10), modulo this note's own hostile review.

### 0.1 Ledger entry: the G8(b) wording fix (review finding 2 — recorded as required)

G4FINAL_HOSTILE_REVIEW.md §2(a) found a wording hazard: the blocker item that
G4_CRITICAL_FINAL closes is worded, in all four places it lives (`G4_CRITICAL_LINE.md` §7
items 12/14, `UNIFIED_PROOF_DRAFT.md` §5 G18, `HANDOFF.md`, `O4_R_LAWS.md` §11), as
"…, the sign-displacement proofs, and a non-algorithmic `(s, sig)` closed form". The
review established:

- the sign-displacement content is proved-general **only in explicit-solve form**
  (G8(a) + the G1 head machinery, computing `dp = le·(M^{-1} lo)`);
- the rigid one-line display (`dp = h_(p0-1) ⊕ [precritical]` / `dp = f0 ⊕ [postcritical]`)
  rests on G8(b), which is exact-symbolic + machine grade, **not** proved-general;
- the closed form does **not** consume G8(b) (review §2 table: "not consumed by the closed
  form; per-point re-verified here too (0 violations)"); and
- **grep over every carrier/pairing/G15/G9 note found no consumer of the rigid display**
  (no `stair_sig`/`f_sig`/displacement consumption anywhere on the [LAW] route).

**Recorded ruling (this note's ledger):** the blocker item's phrase "sign-displacement
proofs" is to be read as **"available at general parameters in explicit-solve form"**, not
as "the rigid display is proved". The reading is safe because no consumer of the rigid
display exists on the [LAW] route (the review's grep finding, quoted above). This entry is
the recording the review asked for; nothing further is consumed.

---

## 1. Setup and conventions

Throughout, k ≥ 3 and L = k+1; the boundary stratum is k = L−1. All arithmetic is in F2;
series are formal F2 series; `W_n = 0` for `n < 0` by convention.

**Centers.** c = (Ĥ, A, B, D): h-mask Ĥ with Ĥ_0 = 0 (even scope), A, B (k−1)-bit with
A_0 = B_0 = 0 (even scope — forced by the support criterion, O4 §3), D k-bit.

**Cube.** u = (α, β, dl): α, β ∈ F2^{k−1} (i.e. α, β < 2^{k−1} = 2^{L−2} — the boundary
in-stratum cube of CARRIER_OPEN_AB §4.5), δ = dl | 2^k (the χD_k = 1 marker), dl ∈ F2^k.
Cube size 2^{3k−2}. Index packing: u = α | β·2^{k−1} | δ·2^{2(k−1)}.

**Characters.** χ(u) = h* | α·2^L | β·2^{L+k−1} | δ·2^{L+2k−2} (`pack_chi`), where h* =
h*(α, β, dl) ∈ [0, 2^{k+1}) is the campaign closed form:

- h_0 = F = Σ_{t≥0} r_t [(AB)_{t+k−1} ⊕ (ADo)_{t+k−1} ⊕ (DeB)_{t+k−1}],
- h_p = Ψ(p−1) = Σ_{t≥0} r_t [(A²)_{t+k+p−1} ⊕ (AB)_{t+k+p−1} ⊕ (B²)_{t+k+p−2}], p ≥ 1,

with r = 1/c the formal inverse of c(z) = Σ_{j=0}^{k} c_{k−j} z^j (c_k = 1 the marker;
c_n = dl_n for n < k), and the Cauchy channels (AB)_N = Σ_{s+q=N} α_s β_q, (A²)_N =
α_{N/2}[N even] (Frobenius), (B²)_N = β_{N/2}[N even], (ADo)_N = Σ_{s+q=N} α_s χD_{2q+1},
(DeB)_N = Σ_{s+q=N} χD_{2s} β_q, χD_n = δ_n (n < k), χD_k = 1, χD_n = 0 (n > k). This
closed form is machine-certified against the independent implementations: `hstar_map.pkl`
(scan ground truth, all 512/4096 graph points at k = 3/4, prior session), `o4core.hstar_digits`
and `lib.exponent_anf` (this session's xval: 192 checks, 0 bad), and pointwise against
`o1core.linf_x_pt/linf_y_pt/F_pt` (this session's xval: 6960 checks, 0 bad).

**Series.** W(z) = (1+H)(z)·r(z) (H-series 1 + Σ_{p≥1} Ĥ_p z^p), σ = 1/W = c·κ with
κ = 1/(1+H); κ̂ = 1/K where K is the mask series (O4's notation: σ = c·κ̂ with κ̂ = 1/K —
same object on the even scope). W_0 = (1+H)_0·r_0 = 1 on scope.

**The two objects.** The stratum's measured character sum (the C++ engine's SelSum at the
boundary stratum, certified artifacts `l{L}_spec.bin`) and its phase:

  Φ_c(u) = ⟨h*(u), Ĥ⟩ ⊕ h_0(u) ⊕ δ_{k−1}(u) ⊕ ⟨α, A⟩ ⊕ ⟨β, B⟩ ⊕ ⟨δ, D⟩

(δ_{k−1} = dl_{k−1}; note h_0 = F **is included** — CARRIER_OPEN_AB §4.4 records that an
intermediate check omitting the h_0 ⊕ δ_{k−1} terms produced spurious failures, resolved in
favor of the law; this session re-confirmed numerically at L4: with-h0 matches 128/128,
without-h0 matches 0/128).

---

## 2. Step 1 [BRIDGE]: the stratum sum is the cube Gauss sum

**Lemma BS.1 (bridge; proved-general inputs A2/S2/S3 of CARRIER_OPEN_AB §4.4).** At every
even center on the boundary stratum,

  SelSum(c) = 2^{14L−5k} · Σ_{u ∈ cube} (−1)^{Φ_c(u)}.

*Proof.* The stratum's character expansion (the reduction to survivors A2, the survivor
structure S1/S2 and the magnitude/phase law S3 — all proved-general per CARRIER_OPEN_AB
§4.4) is supported on the graph {χ(u) : u ∈ cube}: the boundary survivor set is the full
in-stratum cube (§4.5: top(α), top(β) ≤ k−2 < k automatically, |Surv| = 2^{2L−4+k} =
2^{3k−2} = the whole cube; A2/S2 re-verified Z = SelSum 0/128 at L4 k=3 and re-confirmed
this session, §8). Each graph character carries the measured magnitude 2^{14L−5k} and sign
(−1)^{h_0 ⊕ δ_{k−1}} (§4, Lemma BS.3), and the center couples through the disjoint bit
fields: ⟨c, χ(u)⟩ = ⟨Ĥ, h*(u)⟩ ⊕ ⟨A, α⟩ ⊕ ⟨B, β⟩ ⊕ ⟨D, δ⟩. Absorbing the sign into the
summand turns Σ_graph spec[χ]·(−1)^{⟨c,χ⟩} into 2^{14L−5k}·Σ_u (−1)^{Φ_c(u)}. The
off-graph bins carry the other strata's contributions and do not enter the stratum's
SelSum (measured: the certified spectra are nonzero almost everywhere off the graph — L4:
14 525/16 384 bins; L6: 4 073 277/4 194 304, |spec| up to 2^85 — so the stratum
decomposition, not bin-wise vanishing, is what isolates the graph; the engine-level
stratum SelSum was separately verified against the law by `n8_boundary.py`, L4 128/128 and
L5 2048/2048, prior session). ∎

Machine note: the graph-restricted FWHT of the ±1 sign array IS the sum Σ_u (−1)^{Φ_c(u)}
— this is what the battery's `centers` check evaluates (bs_core.py `selsum_spec_checks`),
and it matched 2^{14L−3k}·(−1)^{H_1⊕E_k}[E_{<k}=0] at every even center at L4 (128), L5
(2048), L6 (32 768) and L7 (524 288) — §8.

---

## 3. Step 2 [W-FORM at the boundary]: the phase is a truncated Hankel quadratic

**Lemma BS.2 (W-form; CARRIER_OPEN_C_FINAL Lemma 2.1 applied at the boundary cube).** The
phase of §1 equals

  Φ_c(α, β, dl) = Σ_{i,j} M'[i][j] α_i β_j ⊕ Σ_i ℓ_α,i α_i ⊕ Σ_j ℓ_β,j β_j ⊕ φ_0,

with the Hankel matrix and linear parts

  M'[i][j] = W_{i+j−k+1},   ℓ_α,i = W_{2i+1−k} ⊕ A_i,   ℓ_β,j = W_{2j+2−k} ⊕ B_j,
  φ_0 = ⟨dl, D⟩ ⊕ dl_{k−1} ⊕ D_k,

indices i, j over the present digits (i, j ∈ [0, k−2] at the boundary), W_n = 0 for n < 0.
This is Lemma 2.1 of CARRIER_OPEN_C_FINAL verbatim (its scope cH digits 1..k, cA/cB digits
1..k−1, cD digits 0..k contains the boundary center; the W-form is an ANF-coefficient
identity, proved-general there by the digit-top pinch argument — the α_iβ_j cross-channel
of ⟨h*, Ĥ⟩ ⊕ h_0 collects to W_{i+j−k+1} because Σ_{p≥0}(1+H)_p r_{i+j−p−k+1}[i+j−p ≥ k−1]
= W_{i+j−k+1}; the square-folds give exactly the W_{2i+1−k}, W_{2j+2−k} linear entries; the
certificate `wform_sym.py` there is all-parameter symbolic at k = 1..7, 0 bad).

**Lemma BS.3 (boundary truncation; pure index arithmetic).** At the boundary the
(k−1)×(k−1) matrix M' has:

(a) **row 0 identically zero**: M'[0][j] = W_{j−k+2} with j ≤ k−2, so j−k+2 ≤ −1 < 0 and
    every entry is 0 by convention;

(b) **kernel exactly ⟨e_0⟩**: rows 1..k−2 against columns 1..k−2 form the submatrix
    N[i'][j'] = W_{i'+j'−k+3} (i', j' ∈ [0, k−3]), which is anti-triangular with **unit
    anti-diagonal** (i'+j' = k−3 ⟹ W_0 = 1; i'+j' < k−3 ⟹ W-negative = 0), hence
    invertible; so M'α = 0 forces α_1 = … = α_{k−2} = 0 and leaves α_0 free;

(c) **the row-0 constraint is vacuous on scope**: the β-elimination of §4 produces the
    system M'α = ℓ_β, whose row 0 reads 0 = ℓ_β,0 = W_{2−k} ⊕ B_0 = 0 ⊕ B_0 = B_0 — zero by
    the even scope (A_0 = B_0 = 0);

(d) **the free bit is phase-invisible**: ℓ_α,0 = W_{1−k} ⊕ A_0 = 0 ⊕ A_0 = 0 on scope.

Every claim in (a)–(d) is an index bound plus the convention W_n = 0 (n < 0), W_0 = 1 and
the even scope — no computation, no extrapolation. ∎

This lemma is the boundary phenomenon in nuce: in the interior (CUBE scope, α, β ∈ F2^k)
M' is k×k with unit anti-diagonal and the elimination is square; at the boundary the cube
loses its top α, β digits, M' loses row 0's anti-diagonal pivot, and the kernel direction
α_0 appears — which is exactly where the boundary magnitude gains its factor 2 (§4) and why
the interior sign law's (−1)^{E_k} factor is replaced by the boundary sign (−1)^{H_1⊕E_k}.

---

## 4. Step 3 [ELIM]: double elimination with a free bit

Fix dl; all W-, σ-, κ-entries below are evaluated at δ = dl | 2^k.

**β-elimination.** Σ_{β ∈ F2^{k−1}} (−1)^{⟨β, M'α ⊕ ℓ_β⟩} = 2^{k−1}·[M'α = ℓ_β] (the
standard complete-linear-form identity; the phase's β-degree is exactly linear in β by
Lemma BS.2 — the ββ-folds are β-diagonals, already inside ℓ_β).

**α-elimination with the free bit.** By Lemma BS.3(a)–(c) the system M'α = ℓ_β is rows
1..k−2 of N α̂ = ρ (N as in BS.3(b), ρ_{i'} = ℓ_β,i'+1), a square invertible system with
unknowns α_1..α_{k−2}; α_0 is unconstrained. For each dl the solution set is
{α̂(dl) + α_0 e_0 : α_0 ∈ F2}, and by Lemma BS.3(d) the objective ⟨α, ℓ_α⟩ =
Σ_{i≥1} α_i ℓ_α,i is **constant on the solution set** — the two branches carry the same
sign and ADD. Hence

  Σ_{α, β} (−1)^{⟨α, ℓ_α⟩ ⊕ ⟨β, M'α ⊕ ℓ_β⟩} = 2 · 2^{k−1} · (−1)^{⟨α̂, ℓ_α⟩_trunc},

with α̂ = N^{-1}ρ the gauge solution (α_0 = 0) and ⟨·,·⟩_trunc the sum over i ∈ [1, k−2].

**ψ-definition.**

  Σ_{cube} (−1)^{Φ_c} = 2^k · Σ_{dl ∈ F2^k} (−1)^{ψ(dl)},   ψ = φ_0 ⊕ ⟨α̂, ℓ_α⟩_trunc,

where the prefactor 2^k = 2 · 2^{k−1} collects the free bit and the β-cube.

**The inverse in closed form (two-sided inverse, range-free).** The series identity
W·σ = 1 gives, for any index window, Σ_j W_{i+j−k+1} σ_{k−1−j−m} = Σ_n W_n σ_{i−m−n} =
[z^{i−m}](Wσ) = [i = m]; restricted to the boundary window (j ∈ [1, k−2]) this says

  N^{-1}[i'][j'] = σ_{k−3−i'−j'}  (σ negative index = 0),

— the same two-sided-inverse argument as CARRIER_OPEN_C_FINAL Theorem 2.2(i); the series
identity is index-free, so the window change costs nothing. This is the Hankel-elimination
route flagged in CARRIER_OPEN_C_FINAL §3, here executed at the boundary truncation.

---

## 5. Step 4 [ψ-BOXED]: the boxed ψ-formula at the boundary

Expanding ψ = φ_0 ⊕ ⟨α̂, ℓ_α⟩_trunc with α̂ = N^{-1}ρ, ℓ_α,i = O_i ⊕ A_i,
ℓ_β,m = E_m ⊕ B_m (O_i = W_{2i+1−k}, E_m = W_{2m+2−k}; the [· ≥ k] guards of Lemma 2.1 are
absorbed into W_n = 0 for n < 0):

  ⟨α̂, ℓ_α⟩_trunc = ⟨O, N^{-1}E⟩ ⊕ ⟨A, N^{-1}E⟩ ⊕ ⟨O, N^{-1}B⟩ ⊕ ⟨A, N^{-1}B⟩,

all inner index windows [1, k−2]. Each piece collapses by the decimation lemma in its
exact form (O1_COLLAPSE_LEMMA; CARRIER_OPEN_C_FINAL Theorem 2.2(ii)): with
T(N) := Σ_{t≥0} σ_t W_{N−2t}, the identity σ(z²)W(z) = σ(z)²W(z) = σ(z) (Frobenius +
σW = 1) gives **T(N) = σ_N identically**. Concretely:

(i) ⟨A, N^{-1}E⟩ = Σ_{i≥1} A_i Σ_{m∈[1,k−2]} σ_{k−1−i−m} W_{2m+2−k}. Substituting
t = k−1−i−m: the window becomes t ∈ [1−i, k−2−i], and the summand is σ_t W_{k−2i−2t}; for
t < 0, σ_t = 0, so the sum is Σ_{t≥0} σ_t W_{(k−2i)−2t} = T(k−2i), provided the window's
top t = k−2−i covers every t with W_{k−2i−2t} ≠ 0, i.e. k−2−i ≥ (k−2i)/2 ⟺ k ≥ 4 — and at
k = 3 the only in-scope i is i = 1, window top t = 0, needed top (k−2i)/2 = 1/2 → t ≤ 0:
covered. So ⟨A, N^{-1}E⟩ = Σ_{i≥1} A_i σ_{k−2i} (σ_{k−2i} = 0 kills i > k/2
automatically).

(ii) ⟨O, N^{-1}B⟩ = Σ_{m≥1} B_m Σ_{i∈[1,k−2]} σ_{k−1−i−m} W_{2i+1−k} = Σ_{m≥1} B_m T(k−1−2m)
= Σ_{m≥1} B_m σ_{k−1−2m}, the window check being t-top k−2−m ≥ (k−1−2m)/2 ⟺ k ≥ 3. ✓

(iii) ⟨O, N^{-1}E⟩ = Σ_{i,m∈[1,k−2]} σ_{k−1−i−m} W_{2i+1−k} W_{2m+2−k}. Grouping by
t = k−1−i−m: the two W-indices sum to 1−2t, so for t ≥ 1 at least one is negative and the
product vanishes; t = 0 leaves i+m = k−1 with 2i+1−k ≥ 0, 2m+2−k ≥ 0 — the single pair
(i, m) = (k/2, k/2−1) for even k, ((k−1)/2, (k−1)/2) for odd k — in the boundary window
[1, k−2] for all k ≥ 3 (check: k even needs k/2 ≤ k−2 ⟺ k ≥ 4 ✓; k odd needs
(k−1)/2 ≤ k−2 ⟺ k ≥ 3 ✓). The t = 0 term is σ_0·W_1·W_0 = σ_1. So ⟨O, N^{-1}E⟩ = σ_1,
exactly as in CUBE (Theorem 2.2(iii)).

(iv) ⟨A, N^{-1}B⟩ = Σ_{i,m∈[1,k−2]} A_i B_m σ_{k−1−i−m}. The CUBE-scope sum
Σ_{i,m≥1}^{k−1} differs only by edge terms with i = k−1 or m = k−1: those carry
σ_{k−1−i−m} = σ_{−(something ≥ 1)} = 0, except (i, m) = (0, k−1), (k−1, 0) which carry
A_0 = B_0 = 0. So the boundary sum equals CUBE's Σ_{i,m≥1} A_i B_m σ_{k−1−i−m}. ✓

**Boxed ψ-formula at the boundary (proved-general, k ≥ 3):**

  ψ(dl) = φ_0(dl) ⊕ σ_1 ⊕ Σ_{i≥1} A_i σ_{k−2i} ⊕ Σ_{j≥1} B_j σ_{k−1−2j} ⊕ Σ_{i,j≥1} A_i B_j σ_{k−1−i−j}.

This is **character-for-character the boxed ψ-formula of CARRIER_OPEN_C_FINAL §2.3** — the
boundary truncation costs nothing in the ψ-algebra; its entire effect is the prefactor
2^k = 2·2^{k−1} of §4 and the fate of the digit-k constant, below.

---

## 6. Step 5 [E-LAW, CONSTANT, ASSEMBLY]: Theorem BS

The remaining steps are the CUBE §2.3(b)–(d) arguments, which consume only the boxed
formula and the affinity σ = c·κ (every σ-sample is affine in the dl digits — no
cancellation needed), so they carry over verbatim; they are restated for completeness with
the boundary readings fixed.

**(a) Affinity.** ψ is affine in dl (each piece is a σ-linear functional; σ_n(dl) =
σ̂_n ⊕ Σ_{e=1}^{k} dl_{k−e} σ̂_{n−e}).

**(b) E-law.** Let L_n be the coefficient of c_n = dl_n in ψ (n < k) and L(z) = Σ_{n<k} L_n z^n.
Collecting: φ_0 contributes D_n plus dl_{k−1} → +1·c_{k−1}; the σ_1 piece contributes
c_{k−1}-coefficient κ_0 = 1 (cancelling the dl_{k−1} term); the A/B/AB pieces contribute
Σ_i A_i κ_{n−2i}, Σ_j B_j κ_{n−1−2j}, Σ_{i,j} A_i B_j κ_{n−1−i−j} (the i+j ≤ k−1 truncation
is automatic for n < k). Hence

  L(z) = D(z) ⊕ κ(z)·[ã(z²) ⊕ z b̃(z²) ⊕ z ã(z) b̃(z)]  (mod z^k),  ã(z) = Σ_{i≥1} A_i z^i,

and with the campaign's E-series E(z) = (1+H)(z)D(z) ⊕ ã(z²) ⊕ z b̃(z²) ⊕ z ã(z)b̃(z) and
κ(1+H) = 1: **L(z) = κ(z)E(z) (mod z^k)**. κ_0 = 1 is a unit, so

  ψ's dl-linear part ≡ 0 ⟺ E_j = 0 ∀ j < k — the boundary support law (E ≡ 0 mod 2^{L−1}),
  digit-for-digit the same digit set as CUBE's support condition.

**(c) Constant law.** At dl = 0: c = 1, σ = κ, and

  ψ(0) = D_k ⊕ κ_1 ⊕ Σ_i A_i κ_{k−2i} ⊕ Σ_j B_j κ_{k−1−2j} ⊕ Σ_{i,j} A_i B_j κ_{k−1−i−j}
       = D_k ⊕ H_1 ⊕ [κ·(ã(z²) ⊕ z b̃(z²) ⊕ z ã(z)b̃(z))]_k
       = D_k ⊕ H_1 ⊕ [κ(E ⊕ (1+H)D)]_k = H_1 ⊕ (κE)_k  — exactly, unconditionally

(using κ_1 = H_1 from (1+H)κ = 1, and [κ(1+H)D]_k = D_k). On the support locus E_{<k} = 0
the E-series' digits 0..k−1 vanish, so (κE)_k = κ_0·E_k = E_k (the E-series stabilizes
digitwise, so E_k is the well-defined formal digit-k — computed at width k+2 it agrees with
any width ≥ k+1; this is O4 §8's canonical-choice remark):

  **ψ(0) = H_1 ⊕ E_k on support.**

**(d) Assembly.** ψ affine with linear part κE:

  Σ_{dl} (−1)^ψ = 2^k·(−1)^{ψ(0)}·[E_{<k} = 0] = 2^k·(−1)^{H_1 ⊕ E_k}·[E_{<k} = 0],

and by §4's prefactor and §2's bridge:

  Σ_{cube} (−1)^{Φ_c} = 2^k · 2^k · (−1)^{H_1⊕E_k}[E_{<k}=0] = 2^{2k}·(−1)^{H_1⊕E_k}[E_{<k}=0],
  SelSum(c) = 2^{14L−5k}·2^{2k}·(−1)^{H_1⊕E_k}[E_{<k}=0] = **2^{14L−3k}·(−1)^{H_1⊕E_k}·[E_{<k}=0]**.

**Theorem BS (general k ≥ 3).** On the boundary stratum k = L−1, where SelSum ≠ 0:

  **sign(SelSum) = (−1)^{H_1 ⊕ E_k},**

with H_1 the h-mask's digit-1 bit and E_k the formal digit-k of E = (1+H)D ⊕ N(A, B)
(digitwise-stabilized; width-(k+2) evaluation canonical). Support ⟺ E ≡ 0 (mod 2^{L−1});
magnitude 2^{14L−3k}. Every step above is an F2 series identity or index arithmetic at
arbitrary k ≥ 3; no finite extrapolation enters. k = 2 (L = 3) is out of scope: the
boundary statement needs k ≥ 3 for the decimation window checks of §5(i)–(ii) (at k = 2
the in-stratum cube is single-bit and Theorem V's solve windows are empty — the certified
battery_o4.py itself runs its Theorem-V check only for k ∈ [3, 10)); no consumer reaches
below L = 4. ∎

---

## 7. The in-stratum O4 route, line-by-line (second general-k reading)

For completeness and cross-checking, the O4-internal route to the same identities, written
out at general k (this is the route the battery's symbolic sections exercise):

- **[T′] Phase decomposition (Theorem T).** With T = K·r (K = 1 + Σ_{i≥1} Ĥ_i z^i, K_0 = 1),
  Φ_c(α, β, δ) = ⟨α, A⟩ ⊕ ⟨β, B⟩ ⊕ ⟨δ, D̃⟩ ⊕ Σ_{p≥0} α_p T_{2p−k+1} ⊕ Σ_{m≥0} β_m T_{2m−k+2}
  ⊕ Σ_{p,m≥0} α_p β_m T_{p+m−k+1} (D̃ = D ⊕ 2^{k−1}). Machine-verified pointwise at
  k = 2..9 in O4 (S/N0) and symbolically here (SYM-T, k = 2..8, 0 bad).
- **[V′] Double elimination (Theorem V).** ν̂(c) = 0 unless A_0 = B_0 = 0; on scope, the
  α-cube sum forces the unique-solvability condition, whose triangular solve has gauge
  α_0 = 0, giving ν̂(c) = 2^k Σ_δ (−1)^{Ψ(δ)}, Ψ(δ) = ⟨α*(δ), A ⊕ θ⟩ ⊕ ⟨δ, D̃⟩. Machine-
  verified against the certified `o4core.nuhat_viaV` here (NUM-V, k = 3..8, 0 bad) and
  against the direct FWHT at k = 3..9 in O4 (N2).
- **[W′] Boxed form (Theorem W).** Ψ is affine in δ; with Ψ_0 = Ψ ⊕ δ_{k−1},
  Ψ_0(δ) = κ_1 ⊕ Σ_{i≥1} A_i κ_{k−2i} ⊕ Σ_{j≥1} B_j κ_{k−1−2j} ⊕ Σ_{i,j≥1} A_i B_j κ_{k−1−i−j}
  — κ-affine (κ = c·κ̂). Machine-verified pointwise at k = 3..12 in O4 (N3) and symbolically
  here (SYM-BOXED A/B/C, k = 2..8 with the k = 2 degenerate cells empty, 0 bad).
- **[DEC] Decimation lemma (exact form).** Σ_{s≥0} σ_s T_{N−2s} = σ_N for all N ≥ 0, i.e.
  κ(z²)T(z) = κ(z): the F2 Frobenius κ(z)² = κ(z²) plus κ·T = 1. Machine-verified exactly
  at k = 2..8 in O4 (SD, 46 880 identity checks) and here (SYM-TSINV/SYM-DEC, 0 bad),
  including at odd δ (which required O4's c-degree fix, O4 §9 failure (8): the χD_0·z^k
  term is NOT part of c).
- **[Λ] The Λ-identity.** Λ(z) = κ̂(z)(N(z) ⊕ z^{k−1}) mod z^k, where N(z) = ã(z²) ⊕
  z b̃(z²) ⊕ z ã(z)b̃(z): hence the support criterion "Λ ≡ 0" ⟺ "N ≡ 0 mod z^k" ⟺ E_{<k} = 0
  (E = (1+H)D ⊕ N and κ̂_0 = 1 a unit). Symbolic here (SYM-LAMBDA, 0 bad).
- **[γ] The γ-identity.** γ = κ̂_1 ⊕ (κ̂N)_k = H_1 ⊕ E_k on support (κ̂_1 = H_1; on support
  E_{<k} = 0 so (κ̂E)_k = E_k and (κ̂(1+H)D)_k = D_k cancels the D_k bookkeeping exactly as
  in §6(c)). Symbolic here (SYM-GAMMA, 0 bad).

The two readings agree because both reduce to the same boxed ψ-formula; the primary §2–6
route is the one CARRIER_OPEN_C_FINAL §3 flagged ("the ψ-machinery of §2 … is the natural
route to the open boundary sign"), here executed at the boundary truncation.

---

## 8. Validation summary (exact arithmetic; double-run determinism)

Battery `bs_core.py` (seeds fixed; deterministic; exact integers/numpy bit-ops only — no
floats anywhere; JSON to stdout, logs to stderr). All runs executed twice; result JSONs
identical modulo the elapsed-time field (double-run determinism **PASS** for every
section). Top-level `all_exact_checks_pass = true` in every completed run.

**Symbolic, k = 2..8, full parameter range (all-parameter F2 coefficient identities):**
- `sym_series` — [SYM-TSINV] T = K·r inverse-series coefficients; [SYM-DEC] the decimation
  identity Σ_s σ_s T_{N−2s} = σ_N; [SYM-KHAT1] κ̂_1 = H_1: 0 bad at every k.
- `sym_boxed` — [W′] boxed coefficient identities (U_q = σ_{k−2i}; the B-decimation;
  constant = σ_1) + [Λ] + [γ]: 0 bad (k = 2 degenerate cells empty, as in O4 N3's k ≥ 3 scope).
- `sym_formula_p` — [FP-full] on the **full cube and the in-stratum cube**: Theorem B cells
  P_{ij} = Ψ(i+j) ((k+1)² cells per k per mode); Lemma A linear parts vs the closed Cauchy
  channels (pairing-only coefficients; the h-layer is a separate summand); Theorem F
  (ℓ^x_0 = F); Theorems C/D (J-forms vanish; C = δ_{k−1}); [E-FULL] the reduced exponent at
  h = h* has all linear coefficients 0 (x_i: pairing ⊕ h_{2i}[1 ≤ 2i ≤ L−1] ⊕ h_0[i = 0];
  y_j: pairing ⊕ h_{2j+1}[2j+1 ≤ L−1]) and constant δ_{k−1} — 0 bad at every k, both modes.
- `sym_theorem_t` — [T′] coefficient tables: 0 bad.

**Cross-validation against the certified prior implementations (read-only reuse):**
- `xval.anf_hstar` — my f_chi ANF builder and h* closed form vs `lib.exponent_anf` and
  `o4core.hstar_digits` at L4–L6 sampled centers: 192 checks, 0 bad.
- `xval.o1_linf` — my closed linear-form channels vs `o1core.linf_x_pt/linf_y_pt` (= F_pt
  at i = 0, certifying Theorem F's closed form against the certified implementation)
  pointwise, in-stratum, k = 3..5: 6960 checks, 0 bad.

**Numeric, exact:**
- `num_norm_spectrum` — N̂ brute vs the digit law at L4..L7: 8+16+32+64 checks, 0 bad.
- `num_polar_vs_brute` — the polar-Gauss W_inc vs direct 2^{4L} enumeration: L4 **all 512
  graph points**, L5 200 sampled: 0 bad. (This section exists because the polar route had a
  real bug — see §9(1).)
- `num_bs_L4` — [NUM-BS] at L4 against the certified `l4_spec.bin`: 512/512 graph bins with
  |spec| = 2^{14L−5k} and sign (−1)^{h_0 ⊕ δ_{k−1}}; 512/512 h0-pair partner zeros;
  **128/128 even centers** SelSum = 2^{14L−3k}(−1)^{H_1⊕E_k}[E_{<k}=0]; support count
  16 = expected. 0 bad. (Extends and re-confirms O4 §8's n8_boundary 128/128.)
- `num_bs_L5` — L5 against `l5_spec.bin`: 4096/4096 graph bins, partner zeros,
  **2048/2048 even centers**, support 128. 0 bad.
- `num_bs_L6` (coordinator-run, first pass) — L6 against `l6_spec.bin`: **32 768/32 768
  graph bins** (magnitude and sign 0 bad), partner zeros 0 bad, **32 768/32 768 even
  centers** 0 bad, support count 1024 = expected. The first pass's only failures were
  produced by a wrong auxiliary assertion in my checker (off-graph individual-bin zeros —
  §9(3)), not by the data; the corrected checker drops that assertion (the graph, partner,
  center and support results above are assertion-independent and all passed).
- `num_L6_polar_xval` (coordinator-run, first pass) — polar-Gauss W_inc vs the certified
  spec at all 32 768 graph points: 0 bad.
- `num_bs_L7` (coordinator-run, first pass; no `l7_spec.bin` exists, so L7 is the
  polar-Gauss measured-law route) — **all 262 144 graph points**: |W_inc| = 2^{4L−k},
  polar rank 2k, e0rad partner-zero flag, assembled W-law magnitude 2^{14L−5k} — 0 bad on
  all four counts; **SelSum at all 524 288 even centers** via per-Ĥ full-cube FWHT of the
  measured ±1 weights vs the law — 0 bad; support count 8192 = expected.
- `num_theorem_v` — [V′] my FWHT ν̂ vs the certified `o4core.nuhat_viaV`, k = 3..8, 24
  seeded centers each: 0 bad. (k = 2 excluded — see §9(5); BS needs k ≥ 3.)

**Double-run confirmation (complete).** The corrected L6/L7 runs (coordinator, run 1;
this session, run 2 = `num_L6_r2.json`/`num_L7_r2.json`) are fully green with empty failure
lists, and the result JSONs are byte-identical across runs modulo the elapsed-time fields
(`wall_secs`, `polar_secs`, `fwht_secs`) — double-run determinism verified first-hand on
**every** section: symbolic k = 2..8, numeric L4, L5, L6, L7, and xval. The pre-fix
first-pass artifacts are archived as `run_num_L6.firstpass.json` /
`run_num_L7.firstpass.json`; their 243 failure entries are preserved verbatim in the
append-only failure log of `results/bs_upgrade.json`, each dispositioned as a defect of
this session's own checker assertions (§9(3), §9(4)), not of the data.

---

## 9. Failure log (append-only; all found and fixed this session)

1. **The polar-Gauss Gauss-sum route had two WRONG zero-criteria (real bug, found by the
   battery itself).** The first `gauss_quad` returned 0 when "ℓ ∉ rowspace(P)" and when
   "Q|_rad ≠ 0". Both criteria are mathematically wrong: the Gauss sum of f = Q + ℓ over
   F2^n vanishes iff **(Q+ℓ)|_rad is not identically zero** — Q and ℓ can cancel on the
   radical. Live instance: L5 chi = 170326 (graph point (α, β, δ) = (10, 12, 1)): polar = 0
   vs brute = 2^16. Fix: `gauss_quad` rewritten as an exact pair-elimination recursion
   (pick an edge (i, j); f = x_i(x_j + T + ℓ_i) + g; summing over x_i forces x_j = T + ℓ_i
   and contributes a factor 2; substitute term-by-term and recurse; base case a linear form
   on the residual free vars) — correct unconditionally, with the radical computed
   separately and used only for the e0rad partner flag. Validation: 300/300 random-ANF
   stress vs brute enumeration at n = 10; L4 512/512 graph sweep vs brute; the failing
   chi now exact. The coordinator's L6/L7 first-pass runs used the FIXED route (their
   graph/center results passing at that scale is itself confirmation).
2. **Lemma A(b)/E-FULL h-term placement in my checker (convention bug, not math).** My
   lab-check double-counted the h-layer term on the closed side of Lemma A(b) (the
   pairing-only linear coefficient has NO h-term; the full exponent's linear coefficient
   Q_0 = pairing ⊕ h-layer is what E-FULL checks) and omitted h_0 at E-FULL's i = 0
   (the h_0·x_0 term is legitimately present and cancels against ℓ^x_0 = F at h*).
   Certified-o1core pointwise comparison (xval.o1_linf, now including i = 0 via F_pt)
   pinned the convention: o1core's linear parts are the pairing-only coefficients. Fixed;
   symbolic k = 2..8 all green.
3. **"Off-graph individual-bin zeros" was a wrong codification (my checker, never before
   executed).** The L4 numeric run had always timed out at the (then unvectorized) brute
   section before reaching it. The certified spectra are nonzero almost everywhere off the
   graph (L4: 14 525/16 384 bins; L6: 4 073 277/4 194 304, up to 2^85) — off-graph bins
   carry the OTHER strata's contributions, which Theorem BS does not constrain; the
   stratum decomposition (§2) is what isolates the graph. The assertion was removed; the
   L6 first-pass `offgraph_bad` entries it produced are preserved in
   `~/scratch/bs_upgrade/run_num_L6.json` (append-only) and are checker artifacts, not
   data violations. A full-spec split-exact FWHT probe at L6 (all 2^22 bins, 3-way 32-bit
   split, exact) confirms the all-strata character sum at even centers is 0 — a different
   object from the stratum SelSum, recorded here to pre-empt confusion.
4. **The L7 onezero law was mis-stated twice by me, then fixed to the certified form.**
   Draft 1 asserted a single survivor across the whole h-range; draft 2 asserted one
   survivor per h0-pair. The CERTIFIED law (step_w3.py, k = 1..4) is: exactly one **mixed**
   h0-pair {h, h^1} (members differing in nonzero-ness) in the full h range — the h*-pair
   — with survivor h* at rank 2k. At k = 6 the machine shows the off-graph pairs are
   BOTH-nonzero (equal magnitude, opposite h_0-signs) — consistent with the certified
   law, invisible to my draft-2 assertion's counting. Fixed to the certified mixed-pair
   form; standalone re-test at L7: 240/240, 0 bad. Measured off-graph structure at k = 6:
   polar rank 24 over the F2^{4L} = F2^{28} internal space, |W_inc| = 2^{28−12} = 2^{16}
   (vs rank 2k = 12, |W_inc| = 2^{4L−k} = 2^{22} on the graph); both-nonzero pairs carry
   opposite h_0-signs with equal magnitude. Recorded as a new structural observation (not
   consumed by BS).
5. **NUM-V center convention (my checker).** My draft sampled Hh, A, B as even values <
   2^k (index out of bounds for the (δ, β, α) = (2^k, 2^{k−1}, 2^{k−1}) FWHT layout); the
   certified battery_o4.py convention is even values < 2^{k−1}. Mirrored; also replaced my
   hand-rolled closed-form side with the certified `o4core.nuhat_viaV` (the hand-rolled
   solve had a window off-by-one that silently forced ahat[k−2] = 0 at k = 2 — the
   certified side eliminates the entire risk class).
6. **w_inc_brute was unvectorized (performance, not correctness).** Pure-Python 2^{4L}
   enumeration per point made the L4 numeric run exceed every command timeout (which is
   why defect 3 went undetected until the L6 coordinator run). Vectorized exactly
   (index-reshape parity flips over numpy uint8, sum in int64); validated against the loop
   version 20/20 at L4.
7. **k = 2 residual convention discrepancy (recorded, not fixed — out of scope).** At
   k = 2 my FWHT ν̂ and `o4core.nuhat_viaV` disagree at center (0,0,0,2) (0 vs 16): the
   in-stratum cube is single-bit there and Theorem V's solve windows are empty; the
   certified battery itself runs Theorem V only at k ∈ [3, 10). No consumer reaches
   k = 2 (Theorem BS is a boundary statement, k = L−1 ≥ 3 ⟺ L ≥ 4). Recorded honestly
   rather than patched.

---

## 10. What closes, and what remains

**Theorem BS is proved at general k.** The derivation of §§2–6 is line-by-line at
arbitrary k ≥ 3: the only boundary-specific inputs are Lemma BS.3's four index facts
(row 0 ≡ 0, kernel ⟨e_0⟩, vacuous row-0 constraint ⟺ B_0 = 0, ℓ_α,0 = 0) and the
prefactor assembly 2·2^{k−1}·2^k = 2^{2k}; everything else is the proved-general
CARRIER_OPEN_C_FINAL §2 machinery consumed index-for-index. The machine battery covers the
symbolic identities at k = 2..8 full-range, the certified cross-checks (192 + 6960 + 512 +
200 pointwise), and the stratum laws at L4 (512 graph / 128 centers), L5 (4096 / 2048), L6
(32 768 / 32 768) and L7 (262 144 polar graph / 524 288 centers) — the largest exhaustive
boundary cells in the campaign, all exact, all double-run deterministic.

**[LAW] route status at the campaign head.** With Theorem BS at proved-general grade, every
input on the [LAW] route is proved-general: O1 (anti-diagonal collapse, decimation lemma),
the carrier ψ-machinery (W-form, inverse-Hankel collapse, boxed ψ-formula, E-law, constant
law), O4's T/V/W/R chain, the G4 critical-line closure items (i)–(iv) and G7 — and G8(b)
is **not consumed** anywhere on the route (review's grep finding; the explicit-solve reading
of the blocker wording is now recorded in §0.1 as the review required). **The [LAW] route is
free of non-proved-general inputs** — with exactly one standing item, stated exactly:

1. this note's own hostile review has not landed (by the campaign's own standard, a note
   closes at its stated grade only after one). The machine side is complete: every battery
   section green, every section double-run deterministic, every failure ever emitted
   dispositioned in the append-only log.

No counterexample to Theorem BS was found at any depth; the failure log §9 records seven
defects, all in this session's own checker or conventions, none in the campaign machinery.
