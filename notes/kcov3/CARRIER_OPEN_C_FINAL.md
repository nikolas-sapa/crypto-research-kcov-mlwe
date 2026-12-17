# CARRIER_OPEN_C_FINAL — carrier Open C closed at general (k, L): S2(b)-linear and CUBE both proved-general

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-16.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/carrier_open_c_final.json` are new files. Scratch (all scripts referenced below):
`~/scratch/carrier_open_c_final/` (this session's own files), with read-only reuse of
`~/scratch/excl/excl_core.py`, `~/scratch/carrier_allk/oc_cube12.py`, and the earlier
session dirs `~/scratch/carrier_open_ab/`, `~/scratch/agent_carrier_general/`.

Inputs read before writing: `notes/kcov3/CARRIER_ALLK.md` (Theorems ALLK-D/ALLK-E, Open C
reduction, §3.2 uniqueness of `h*`), `notes/kcov3/EXCL_PROMOTION.md` (Theorem EXCL
proved-general; Open C reduced to the TWO identities S2(b)-linear and CUBE; corrected Gauss
criterion), `notes/kcov3/CARRIER_OPEN_AB.md` (Theorems A1/A2/S1/S2/A5, `h*` closed forms,
CUBE statement, §4.5 boundary stratum `k = L−1`), `notes/kcov3/CARRIER_OPEN_CD.md`,
`notes/kcov3/INNER_PROMOTION_G1G2.md` (Theorem B, Lemma 7: `Bm` anti-triangular,
`r(z)c(z) ≡ 1 mod z^k`), `notes/kcov3/AGENT_CARRIER_GENERAL_PROOF.md` (SVL, Lemma RED,
Open C form).

## 0. Result summary and ledger (read this first)

| Item | Status | Scope |
|---|---|---|
| **S2(b)-linear** (linear part of the reduced form) | **PROVED-GENERAL (this session + prior session work, completed here)** | all `k ≥ 1`, all centers (§1) |
| **CUBE** (`Σ_cube (−1)^Φ = 2^{2k} c_k`) | **PROVED-GENERAL (this session)** | all `k ≥ 1`, all centers in the recorded scope, via the new inverse-Hankel collapse Theorem C2 (§2) |
| W-form of the cube phase (Φ-parts from the single series `W = (1+H)r`) | **PROVED-GENERAL** (quadratic part by coefficient extraction, Lemma C1; linear/constant parts = the §1 computation; all-parameter symbolic certificate `k ≤ 7`, `wform_sym.py`) | all `k` |
| Inverse-Hankel collapse `M'^{-1}[i][j] = σ_{k−1−i−j}`, `T(z) = σ(z²)W(z) = σ(z)`, `η_i = σ_{k−2i}`, `θ_i = σ_{k−1−2i}` | **PROVED-GENERAL (new)** | all `k` (Theorem C2) |
| Residual phase `ψ`: affinity in `δ`; `ψ_lin ≡ 0 ⟺ E_{<k} ≡ 0`; `ψ(0) = H_1 + (κE)_k` | **PROVED-GENERAL (new)**; all-parameter symbolic certificates `k ≤ 10` (`psi_sym.py`, `psi_law.py`, `psi_law_910.py`); numeric `k ≤ 14`, 1 680 centers, 0 bad | all `k` |
| **Carrier Open C at general (k, L)** | **CLOSED** (both remaining identities proved-general; with EXCL(k), ALLK-D/E, uniqueness of `h*` — all proved-general — the Open C identity set is complete) | all `k ≥ 1`, all `L ≥ k+2` (interior), boundary caveats §3 |
| Boundary sign of the measured stratum law at `k = L−1` | unchanged: **open** (campaign); our identities are consistent with the boundary support law digit-for-digit (§3) | open |

`all_exact_checks_pass = true` in `results/carrier_open_c_final.json` means every exact
checker reported in this note completed with zero mismatches on exact arithmetic (Python
`int` / ANF over `F2[x]/(x²=x)`; no floating point anywhere; battery run twice, byte-identical
JSON results apart from the elapsed-time field).

**Headline.** The two identities to which Open C had been reduced are both now proved at
general `k`:
1. **S2(b)-linear**: the linear part of the reduced quadratic form is `F·x_0` (vanishes on
   every other cube direction). Proof: one new series lemma (`r(z²)c(z) = r(z)`) plus the
   directional-derivative extraction against the `Ψ`-closed forms (§1).
2. **CUBE**: the signed cube sum is exactly the carrier coefficient, `Σ_cube (−1)^Φ =
   2^{2k} c_k`. Proof: the inverse-Hankel collapse `T(z) = σ(z²)W(z) = σ(z)` turns the
   residual phase into an **explicit affine** function of the `δ`-digits,
   `ψ = φ_0 + σ_1 + Σ_i A_i σ_{k−2i} + Σ_j B_j σ_{k−1−2j} + Σ_{i,j} A_i B_j σ_{k−1−i−j}`,
   whose linear coefficients satisfy `L(z) = κ(z)E(z) mod z^k` and whose constant is
   `ψ(0) = H_1 + (κE)_k` — the cube sum is then a finished Gauss evaluation (§2).

## 1. S2(b)-linear at general k — PROVED-GENERAL

Setting as in `EXCL_PROMOTION.md` / `CARRIER_ALLK.md` §3: after S2(a) (campaign,
proved-general) the reduced form `Q_0` is affine; S2(b) is the identity for its linear part.

**Lemma 1.1 (decimation lemma, (★)).** Let `c(z) = Σ_{j=0}^{k} c_{k−j} z^j` with `c_k = 1`,
`r = 1/c` as formal `F2` series (`r_n := 0` for `n < 0`). Then `r(z²)c(z) = r(z)`, i.e. for
every `γ ≥ 0`:
`Σ_s r_s c_{2s+γ} = r_{k−γ}`  (equivalently `Σ_j r_{k−γ−2j}c_{k−j}·…` in the reversed
indexing used by Lemma 7 of `INNER_PROMOTION_G1G2.md`).
*Proof.* `r(z²) = r(z)²` (Frobenius on formal series), so `r(z²)c(z) = r(z)·(r(z)c(z)) =
r(z)`. Coefficient extraction gives the stated digit form. ∎

**Theorem 1.2 (S2(b)-linear).** With `h* = F + Σ_{d<k} Ψ(d) q^{d+1}` the campaign's closed
form (proved-general), `Ψ(d) = Σ_{t=k−1}^{2k−2} r_{t−k+1}[(α⊛ᾱ)_{d+t} + (α⊛β)_{d+1+t} +
(β⊛β)_{d+t}]`, with the digit collapses `(α⊛ᾱ)_s = α_{(s−1)/2}[s odd]` (with the
`abar[m] = α_{m+1}` convention), `(β⊛β)_s = β_{s/2}[s even]`, the linear part of the reduced
form is `lin(Q_0) = F·x_0`:
- x-direction `i ≥ 1`: `D_{x_i} = h_{2i}[2i ≤ k] + Σ_{s≥k−1} r_{s−k+1}(α⊛β)_{2i+s} +
  Σ_j α_{i+j} r_{2j−k+1} + Σ_t β_{i+t} r_{2t−k+2} = 0`, in both regimes `2i ≤ k` (matches
  `Ψ(2i−1)` term-by-term via (★)) and `2i > k` (vanishes by `r`-support / `c`-range);
- x-direction `i = 0`: `D_{x_0} = F` (the three sums re-express `F`'s three pieces via (★));
- y-directions: with the raw all-forward-window pieces
  `aa = Σ_{p+t≥k−1} w(α_{j+p+1}+β_{j+p})α_{j+t+1}`, `aDo = Σ w·Do_t(α_{j+p+1}+β_{j+p})`,
  `Dea = Σ w·De_p α_{j+t+1}` (`w = Bm[p][t]`, the anti-triangular inverse of Lemma 7),
  `D_{y_j} = h_{2j+1}[2j+1 ≤ k] + aa + aDo + Dea = Ψ(2j)[2j+1 ≤ k]` and `= 0` for
  `2j+1 > k`. Proof chain: `Bm` is symmetric (Hankel), so the αα cross-terms cancel
  pairwise, leaving only the diagonal `Bm[p][p]`; the diagonal and single-sum pieces factor
  as `(Bm·Do)_p = r_{2p−k+1}` and `(Bm^T De)_t = r_{2t−k+2}` via (★); the βα double sum
  regroups to `Ψ(2j)`'s `(α⊛β)`-piece (extra `m < j` terms vanish by `r`-support:
  `m+n−2j−k ≤ −2`).

Existence of `h*` with this linear part + the uniqueness of `h*`
(`CARRIER_ALLK.md` §3.2, proved-general) closes S2(b) at all `k`; the S2(c) chain then
applies at all `k`, and with Theorem EXCL the survivor set is the cube image at all `k`.

**Certificates.** `core.py::check_s2b_linear`: the identity `lin(Q_0) = F·x_0` as an exact
all-parameter symbolic ANF identity, `k = 1..20` in the recorded battery run (previously
`k = 1..32`, < 20 s at `k = 32`), 0 bad. Cross-validation against the campaign's numeric
`twoL_anf`/`hstar_closed` at `k ≤ 7` (`xval.py`): 0 bad. y-side raw-piece identity
(`yside2.py`): 0 bad, `k ≤ 13`.

## 2. CUBE at general k — PROVED-GENERAL

### 2.1 The W-form of the cube phase

Even scope `H_0 = A_0 = B_0 = 0`; center digits `(cH, cA, cB, cD)` with `cH` digits `1..k`,
`cA/cB` digits `1..k−1`, `cD` digits `0..k` (the recorded scope, `oc_cube12.py`). Cube
points `(α, β, δ)`, `δ = dl | 2^k`, `dl ∈ F2^k`. Define
`c(z) = Σ_{j=0}^{k} c_{k−j} z^j` (`c_k = 1`; `c_n = dl_n` for `n < k`), `r = 1/c`,
`κ = 1/(1+H)` (H-series `1 + Σ_{p≥1} H_p z^p`), `W = (1+H)·r`, `σ = 1/W = c·κ`.

**Lemma 2.1 (W-form).** The cube phase
`Φ(α,β,δ) = ⟨h*, cH⟩ + ⟨α, cA⟩ + ⟨β, cB⟩ + ⟨δ, cD⟩ + h*_0 + δ_{k−1}`
(with `h*` the campaign closed form) equals
`Φ = Σ_{i,j} M'[i][j] α_i β_j + Σ_i ℓ_α,i α_i + Σ_j ℓ_β,j β_j + φ_0`,
with `M'[i][j] = W_{i+j−k+1}` (Hankel; `W_n = 0` for `n < 0`),
`ℓ_α,i = W_{2i+1−k}[2i+1 ≥ k] + A_i`, `ℓ_β,j = W_{2j+2−k}[2j+2 ≥ k] + B_j`,
`φ_0 = ⟨dl, D⟩ + dl_{k−1} + D_k`.

*Proof (general k).* The α_iβ_j cross-coefficient of `⟨h*, cH⟩ + h*_0`: `h*_0 = F`
contributes `r_{i+j−k+1}[i+j ≥ k−1]`; digit `p ≥ 1` contributes `H_p Ψ(p−1)`, whose
`(α⊛β)`-channel contributes `H_p r_{i+j−p−k+1}[i+j−p ≥ k−1]` (the `(α⊛ᾱ)` and `(β⊛β)`
channels contribute only square-folds and β-diagonals). Total: `Σ_{p≥0} (1+H)_p
r_{i+j−p−k+1}[i+j−p ≥ k−1] = W_{i+j−k+1}` — exactly `M'[i][j]`. The linear parts and the
δ-constant are exactly the directional-derivative extraction of Theorem 1.2 (the same
computation with the `⟨α,A⟩ + ⟨β,B⟩ + ⟨δ,D⟩ + δ_{k−1}` additions), and the square-folds
`(α⊛ᾱ)`, `(β⊛β)` produce precisely the `W_{2i+1−k}`, `W_{2j+2−k}` entries of `ℓ_α, ℓ_β`. ∎

All-parameter symbolic certificate (`wform_sym.py`): the identity above with every center
digit symbolic, `k = 1..7`, 0 bad (battery §B). Numeric cross-check `k ≤ 8`
(`cube_struct.py::check_reduction`, prior session). Exhaustive true-Φ end-to-end `k ≤ 3`
(battery §E).

### 2.2 The inverse-Hankel collapse (new)

**Theorem 2.2 (collapse).** On the even scope `W_0 = 1`, so `M'` is anti-triangular-dominant
with unit anti-diagonal, hence invertible, and:
(i) `M'^{-1}[i][j] = σ_{k−1−i−j}` for **all** `i, j` (σ negative index `= 0`).
(ii) With `T(N) := Σ_{t≥0} σ_t W_{N−2t}`: `Σ_N T(N) z^N = σ(z²) W(z) = σ(z)² W(z) = σ(z)`,
    hence **`T(N) = σ_N` identically**.
(iii) Writing `ℓ_β = E + B`, `ℓ_α = O + A` (`E_j = W_{2j+2−k}[·]`, `O_i = W_{2i+1−k}[·]`):
    `(M'^{-1}E)_i = T(k−2i) = σ_{k−2i}`, `(M'^{-1}O)_j = T(k−1−2j) = σ_{k−1−2j}`, and
    `⟨O, M'^{-1}E⟩ = W_1 = σ_1` (the inner sum is empty for `t ≥ 1` since the two W-indices
    sum to `1−2t < 0`; the `t = 0` term is the single pair `(u,v) = (1,0)` for even `k`,
    `(0,1)` for odd `k`).

*Proof.* (i) `Σ_j M'[i][j] σ_{k−1−j−m} = Σ_n W_n σ_{i−m−n} = [z^{i−m}](Wσ) = [i = m]` — the
σ-Hankel matrix is a full two-sided inverse of `M'`; `M'` invertible forces equality. (ii)
`Σ_N T(N) z^N = Σ_t σ_t z^{2t} W(z) = σ(z²)W(z)` and `σ(z²) = σ(z)²` (Frobenius), `σW = 1`.
(iii) index substitution `t = k−1−i−j` and (ii). ∎

### 2.3 The residual phase, explicitly

Summing the cube over `β` (complete the linear form: `Σ_β (−1)^{β·(M'α + ℓ_β)} =
2^k [M'α = ℓ_β]`) and then over `α` (unique solution `α* = M'^{-1}ℓ_β`):

`Σ_cube (−1)^Φ = 2^k Σ_dl (−1)^{ψ(dl)}`, `ψ = φ_0 + ⟨ℓ_α, M'^{-1}ℓ_β⟩`.

By Theorem 2.2, expanding `⟓_α, M'^{-1}ℓ_β⟩ = ⟨O, M'^{-1}E⟩ + ⟨A, M'^{-1}E⟩ + ⟨O, M'^{-1}B⟩
+ ⟨A, M'^{-1}B⟩`:

**Boxed ψ-formula (proved-general):**
`ψ(dl) = φ_0(dl) + σ_1 + Σ_{i≥1} A_i σ_{k−2i} + Σ_{j≥1} B_j σ_{k−1−2j} + Σ_{i,j≥1} A_i B_j σ_{k−1−i−j}`.

Since `σ(z) = c(z)κ(z)` and `κ` is δ-free, **every σ-sample is an affine function of the
δ-digits**. This proves:

**(a) Affinity of ψ in δ — PROVED-GENERAL.** (No cancellation needed; the earlier per-piece
affinity observed numerically — `psi_pieces.py`, 0 bad `k ≤ 9` — is explained: each piece is
a σ-linear functional.)

**(b) E-law — PROVED-GENERAL.** Let `L_n` = coefficient of `c_n` in ψ (`n < k`) and
`L(z) = Σ_{n<k} L_n z^n`. Collecting: `φ_0` gives `D_n` plus `dl_{k−1} → +1·c_{k−1}`; `σ_1`
gives `c_{k−1}`-coefficient `κ_0 = 1` (cancels the `dl_{k−1}` term); the A/B/AB pieces give
`Σ_i A_i κ_{n−2i}`, `Σ_j B_j κ_{n−1−2j}`, `Σ_{i,j} A_i B_j κ_{n−1−i−j}` (the `i+j ≤ k−1`
truncation is automatic for `n < k`). Hence
`L(z) = D(z) + κ(z)[ã(z²) + z b̃(z²) + z ã(z) b̃(z)]  (mod z^k)`,
with `ã(z) = Σ_{i≥1} A_i z^i`, `b̃` likewise. The campaign's `E` series is
`E(z) = (1+H)(z) D(z) + ã(z²) + z b̃(z²) + z ã(z) b̃(z)` (digits of `E = (1+H)D + N(A,B)`,
using `(A²)_n = A_{n/2}[n even]` etc.). Since `κ(1+H) = 1`:
**`L(z) = κ(z) E(z)  (mod z^k)`.** `κ_0 = 1` is a unit, so
`ψ_lin ≡ 0 ⟺ E_j = 0 ∀ j < k`.

**(c) Constant law — PROVED-GENERAL.** At `dl = 0`: `c(z) = 1`, `σ = κ`, and
`ψ(0) = D_k + κ_1 + Σ_i A_i κ_{k−2i} + Σ_j B_j κ_{k−1−2j} + Σ_{i,j} A_i B_j κ_{k−1−i−j}
       = D_k + H_1 + [κ(z)(ã(z²) + z b̃(z²) + z ã(z) b̃(z))]_k
       = D_k + H_1 + [κ(E + (1+H)D)]_k = H_1 + (κE)_k`  — exactly, unconditionally.
On the locus `E_{<k} = 0`: `(κE)_k = E_k`, so **`ψ(0) = H_1 + E_k`**.

**(d) Conclusion.** `Σ_dl (−1)^ψ = (−1)^{ψ(0)} Σ_dl (−1)^{⟨dl, L⟩} = 2^k (−1)^{H_1+E_k}
[E_{<k} = 0] = 2^k c_k` (the campaign's `c_k` law at width `w = k+3`), hence
**`Σ_cube (−1)^Φ = 2^{2k} c_k` at all `k`** — CUBE is PROVED-GENERAL (given the W-form,
which is proved-general by Lemma 2.1 + §1).

### 2.4 Certificates for §2

- `psi_closed.py`: the boxed ψ-formula vs the numeric `M'`-solve (`psi_table`, Gaussian
  elimination, campaign pipeline) — 245 700 points (`k = 1..12`, 30 centers each, all
  `2^k` dl per center), **0 bad** (battery §C).
- `psi_sym.py` / `psi_law.py` / `psi_law_910.py`: all-parameter symbolic — (i) ψ's ANF has
  **zero** monomials of c-degree ≥ 2 (`k = 1..10`); (ii) `E = (1+H)L` digit-wise for
  `n < k` (`k = 1..10`); (iii) `const(ψ) + H_1 + E_k` reduces to **exactly 0** under the
  elimination `D_n ↦ (non-D part of L_n)` (`k = 1..10`) — 0 bad.
- `psi_test.py`: numeric, `k = 1..10`, 200 seeded centers each — affinity / ⟺-law /
  constant law, 0 bad (prior session, re-confirmed).
- True-Φ end-to-end (campaign `hstar_closed` + `Φ`-definition, independent of all ψ
  machinery): `k = 1, 2` exhaustive centers (8 / 128 settings), `k = 3` **full census**
  (all 2 048 center-digit settings × 512 cube points), `k = 4` (40 sampled centers),
  `k = 5` (12 sampled centers) — `Σ_{α,β,dl}(−1)^Φ = 2^{2k} c_k`, **0 bad** (battery §E).
- ψ-level cube-sum law `Σ_dl (−1)^ψ = 2^k (−1)^{H_1+E_k}[E_{<k}=0]`: `k = 1..14`,
  120 seeded centers each (1 680 centers), 0 bad (battery §D).

## 3. The boundary stratum k = L−1

The CUBE identity is a pure depth-`k` statement (no `L` enters); its `E` is computed at
width `w = k+3`, where the digit `E_k` is well-defined. The boundary phenomenon of
`CARRIER_OPEN_AB.md` §4.5 concerns the **measured** stratum law `Z_{L−1}(c)`, whose `E` is
computed at width `w = L−1 = k` and has no digit `k`; the measured boundary sign is a
different Gauss sum (over the in-stratum sub-cube `(α,β) < 2^{L−2}`) and remains **open**
in the campaign. Consistency, digit-for-digit: the support condition of the boundary law,
`E ≡ 0 (mod 2^{L−1})`, is exactly `E_j = 0 ∀ j < k`, which is the same digit set `0..k−1`
as CUBE's support condition — the two support laws agree. The exhaustive true-Φ census at
`k ≤ 3` covers every center-digit setting that occurs at the boundary for those depths
(the census is over all `(cH, cA, cB, cD)` in the recorded scope regardless of `L`). The
ψ-machinery of §2 (Hankel elimination over the in-stratum sub-cube, with the truncation
`tops ≤ k−2`) is the natural route to the open boundary sign; not executed here.

## 4. Validation summary (exact, double-run)

Battery `battery.py` (seeds fixed; deterministic):
- **A** S2(b)-linear all-parameter symbolic, `k = 1..20`: 0 bad.
- **B** W-form all-parameter symbolic, `k = 1..7`: 0 bad.
- **C** ψ closed form vs numeric Gauss elimination, `k = 1..12`, 245 700 points: 0 bad.
- **D** ψ-level cube-sum law + affinity + constant, `k = 1..14`, 1 680 centers: 0 bad.
- **E** true-Φ end-to-end: `k = 1, 2` exhaustive (8, 128 settings), `k = 3` full census
  (2 048 settings), `k = 4, 5` sampled (40, 12 centers): 0 bad.
- `all_exact_checks_pass = true`; battery run twice (`run1`, `run2`), result JSONs
  identical modulo the elapsed-time field (double-run determinism).

## 5. Ledger

**PROVED-GENERAL** (this note):
- Lemma 1.1 (★), Theorem 1.2 (S2(b)-linear), Lemma 2.1 (W-form quadratic part; full form
  with §1), Theorem 2.2 (inverse-Hankel collapse), ψ-formula, claims (a) affinity,
  (b) `L = κE` / `ψ_lin ≡ 0 ⟺ E_{<k} = 0`, (c) `ψ(0) = H_1 + (κE)_k`, (d) CUBE.
- Consequence: **carrier Open C closed at general (k, L)** (both remaining identities;
  combined with the campaign's proved-general EXCL(k), ALLK-D/E, `h*`-uniqueness).

**PROVED-FINITE (certificates)**: all-parameter symbolic ANF certificates (S2(b) `k ≤ 32`
cumulative; W-form `k ≤ 7`; ψ-claims `k ≤ 10`); exhaustive true-Φ census `k ≤ 3`;
numeric/sample certificates as in §4 (ψ closed form `k ≤ 12`; ψ-law `k ≤ 14`; true-Φ
sampled `k = 4, 5`).

**OPEN (unchanged, outside this note's identities)**: boundary sign of the measured
stratum law at `k = L−1` (campaign open; §3); Open A / Open B (untouched).

**Hypotheses used (all campaign proved-general inputs)**: `h*` closed form
(`CARRIER_OPEN_AB`), S2(a), uniqueness of `h*` (`CARRIER_ALLK` §3.2), Lemma 7 /
anti-triangular `Bm` (`INNER_PROMOTION_G1G2`), Theorem EXCL (`EXCL_PROMOTION`), the `c_k`
law at width `k+3` (`CARRIER_OPEN_AB`). No new unproved hypotheses were introduced.

## 6. Hostile self-critique

1. *"The W-form is only certified to `k ≤ 7` symbolically."* The quadratic part is proved
   at general `k` by the coefficient extraction in Lemma 2.1 (three displayed lines); the
   linear/constant parts are the same extraction as Theorem 1.2, whose y-side chain was
   symbolically certified to `k ≤ 13` and proved as a term-by-term regrouping. Residual
   risk: a bookkeeping slip in the square-fold terms — mitigated by the all-parameter
   certificate (`k ≤ 7`), the exhaustive true-Φ census (`k ≤ 3`), and 245 700 numeric
   points.
2. *"The σ-Hankel inverse formula."* Proved directly (`M' · σ-Hankel = I` by one
   convolution), not merely observed; the earlier `k = 2` hand-check failure was an
   arithmetic slip (mis-indexed `M'` row), re-verified.
3. *"T = σ relies on Frobenius."* `σ(z²) = σ(z)²` is exact for formal `F2` series; the
   collapse was additionally verified numerically (`W`, `σ`, `T_1(3)` checks: 0 bad at
   `k = 5, 6, 7`).
4. *"Bugs found this session."* Four real bugs were caught and fixed during development
   (ψ-piece monomial parsing; `E`-parity of the `(B²)_{n−1}` digit; a `D_k` omission in the
   Φ-definition side; an off-by-one in a hand numeric check that produced a false
   contradiction). All fixes re-ran the full relevant batteries; no check was weakened to
   pass.
5. *"Boundary."* We do not claim the boundary sign; §3 states precisely what is and is not
   covered.

## 7. Artifacts

`~/scratch/carrier_open_c_final/`: `sym.py`, `core.py` (S2(b) engine + certificate),
`xval.py`, `pieces.py`, `yside.py`, `yside2.py`, `oc_helpers.py`, `cube_struct.py`,
`psi_test.py`, `psi_sym.py`, `psi_law.py`, `psi_law_910.py`, `psi_pieces.py`,
`psi_closed.py`, `wform_sym.py`, `battery.py`, `battery_run1.json`, `battery_run2.json`,
`battery_run1.log`, `battery_run2.log`, `psi_law_9_10.log`, `xval.log`.
Read-only reuse: `~/scratch/excl/excl_core.py`, `~/scratch/carrier_allk/oc_cube12.py`.
