# O1_COLLAPSE_LEMMA — the anti-diagonal collapse proved at general k; Formula P, [W3], [E], O2, O3 unconditional

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-17/18.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/o1_collapse_lemma.json` are new files. Scratch (all scripts/logs/JSONs):
`~/scratch/o1_collapse/` (this session's own files), with **read-only** reuse of the
certified prior routes `~/scratch/pairing_g9/` (`surv_L4.pkl`, `surv_L5.pkl`,
`surv_L6.pkl`, `surv7.bin`) and `~/scratch/pairing_hyp_w3er/core.py` (independent-
implementation cross-checks only).

Inputs read in full before writing: `notes/kcov3/PAIRING_HYPOTHESES.md` (§1–3, §5, §7:
Formula P certification, W3 theorems modulo O1, the O2/O3 statements, ledger),
`notes/kcov3/CARRIER_ALLK.md` (Theorem ALLK-E and its five-step pinch — the collapse
instrument this note was asked to reuse), `notes/kcov3/CARRIER_OPEN_C_FINAL.md`
(Lemma 1.1 decimation, Theorem 2.2 inverse-Hankel collapse), `notes/kcov3/EXCL_PROMOTION.md`
(Lemmas E1/E2, the h-forcing Hankel-system route), `notes/kcov3/PAIRING_THEOREM_G9.md`
(§1–3: PT-1..PT-9, the promotion statement), `notes/kcov3/DD_BIAS_LAW_G9.md` (Theorem G9.1).

---

## 0. Result summary and ledger (read this first)

| Item | Status before | Status now | Scope |
|---|---|---|---|
| **O1** (anti-diagonal collapse ⟹ Formula P) | open; certified k ≤ 8 + anchors L4–L7 | **CLOSED — PROVED-GENERAL** (Theorem B, §3) | all k ≥ 1 (k=1 degenerate), all cube points, all anti-diagonals d |
| S4a (F = Ψ(−1)-formula) | certified ANF k ≤ 8 | **PROVED-GENERAL** (Theorem F, §4) — unconditional, does not even need O1 | all k |
| **O2** (J-family J_i ≡ 0) | open; certified ANF k ≤ 7 + 26 500 random points k ≤ 12 | **CLOSED — PROVED-GENERAL** (Theorem C, §5), x- and y-family, all i ≥ 0 | all k ≥ 1 |
| **O3** (const-identity) | open; certified ANF k ≤ 8 + all cube points L4–L6 | **CLOSED — PROVED-GENERAL** (Theorem D, §6); two-line fold argument | all k ≥ 1 |
| Theorems W3-top / W3-rec / W3-h0 | proved-general **modulo O1** (+S4a for the d = 0 base) | **UNCONDITIONAL** (§7; the d = 0 base S4b gets a new general proof) | all k, all L ≥ k+2… (boundary: k = L−1) |
| [E] (constant-maker existence + closed form) | proved modulo O1+O2+O3 | **UNCONDITIONAL** (§8); the survivor set is now an **explicit graph** `S = {(u, h*(u))}` | boundary stratum k = L−1, all L ≥ 4… (all k ≥ 2) |
| [W2] (|W_inc| = 2^{3L+1} on survivors) | proved-finite L4–L7 | **UNCONDITIONAL at the boundary stratum** (§8), magnitude **and** sign | per-character law |
| α-linearity of Φ_c (the [R] reduction) | modulo O1 | **UNCONDITIONAL** (Ψ is α-linear term-by-term in the now-general closed form) | all k |
| [R] / O4 (value law, plateau, support criterion, R4 fibers at general L) | open | **OPEN** (unchanged) — the α-linearity factorization is now an unconditional reduction | — |
| dd-bias G9.1(d) (Ĥ-only table) | conditional on [W3] | **UNCONDITIONAL** (PT-8 consumes [W3] only) | all L |
| dd-bias G9.1(c) (magnitude 2^{7L+9}) | conditional on [E]+[W2]+[R] | **conditional on [R] alone** (PT-9; [E], [W2] now unconditional) | all L |
| Carrier Open C interior; boundary sign at k = L−1; Open A/B | unchanged | unchanged (see §10) | — |

`all_exact_checks_pass = true` in `results/o1_collapse_lemma.json` means every exact
checker reported in §9 completed with zero mismatches on exact arithmetic (Python ints
and truth tables over F2; no floats; no compiled code; battery run twice, JSONs
byte-identical apart from the timing fields).

**Headline.** The anti-diagonal collapse lemma — the one open item behind Formula P,
and through it behind [W3], [E], O2 and O3 — has a short general proof once the right
coordinates are found. The mechanism is **not** the forced-top corner pinch of Theorem
ALLK-E (nothing is forced here: the cube's α, β tops are free up to k−2). It is a
**digit-top pinch**: after reindexing each Bm anti-diagonal's contribution from the
pairing cell coordinates (j′, t′) to the Cauchy coordinates (s, q) = the actual α/β
digit indices, (i) the r-weight r_{s+q−d−k} forces s+q ≥ d+k, and this makes every
window-boundary term carry a factor α_m or β_m with m ≥ k−1 — a digit the cube does
not have — so the anti-diagonal window is invisible and each family's restricted sum
**equals a full Cauchy coefficient**; (ii) over F2 the self-Cauchys then collapse by
pairwise cancellation ((s,q) ↔ (q,s)), leaving exactly one digit each, while the mixed
Cauchy (AB)_n stays whole. Per anti-diagonal m = t+k−1 of the Bm pairing exactly the
r-weighted triple r_t·[(A²)_{t+k+d} ⊕ (AB)_{t+k+d} ⊕ (B²)_{t+k−1+d}] survives —
Formula P. The anchoring c_0 = χD_k = 1 (the K1 top digit) enters as r_0 = 1: it makes
the t = 0 term unweighted, which is what the top-band closed forms (Ψ(k−3) = β_{k−2},
etc.) are made of. O2 then dies to the decimation lemma (each of the six y-family /
four x-family coefficient channels cancels against its Ψ-partner), and O3 is a
two-line consequence of the same fold: all (De·Do) digits of index ≥ k vanish, so the
r-weighted sum collapses to its single corner term (De·Do)_{k−1} = δ_{k−1}.

---

## 1. Setup and conventions

Depth-k boundary stratum (k = L−1), K1 coset; conventions exactly as in
`PAIRING_HYPOTHESES.md` preamble, restated for completeness:

- Cube variables: α_p (0 ≤ p ≤ k−2), β_p (0 ≤ p ≤ k−2), δ_q (0 ≤ q ≤ k−1) — 3k−2 free
  bits; **the α, β digit tops are ≤ k−2** (this is the only support fact the proof
  uses). L = k+1. All functions below live on F2^{3k−2}; "≡ 0" / "identity" means
  equality of functions on the full cube (equivalently equality of ANFs); over F2
  equal digits multiply to themselves (x·x = x), which is the Frobenius collapse.
- χD = δ + q^k: digits χD_n = δ_n (n < k), **χD_k = 1** (the K1 top digit).
- c(z) = Σ_{j=0}^{k−1} χD_{k−j} z^j (constant term c_0 = χD_k = 1, degree ≤ k−1);
  r(z) = c(z)^{−1} as a formal F2 series — r_m well defined for every m ≥ 0 by the
  recurrence, and r_m = 0 for m < 0 by convention. Only r_0..r_{k−1} ever carry
  weight (Lemma A); "r" below is c^{-1} mod z^k as in the campaign.
- Bm[j][t] = r_{j+t−(k−1)} if j+t ≥ k−1, else 0 (j, t ∈ [0, k−1]) — Lemma 7 of
  `INNER_PROMOTION_G1G2.md`, proved-general (anti-triangular Hankel).
- λ-forms (Theorem-B reduced variables), for a = (x, y) ∈ F2^L × F2^L:
  λμ_j = Σ_i α_{i+j} x_i ⊕ Σ_i (α_{i+j+1} ⊕ β_{i+j}) y_i,
  λν_j = Σ_i β_{i+j} x_i ⊕ Σ_i α_{i+j+1} y_i   (indices read as 0 above the tops).
- De_j = χD_{2j}, Do_j = χD_{2j+1} for j = 0..k−1 — **folded** (χD_k = 1 enters at
  De_{k/2} for even k, Do_{(k−1)/2} for odd k).
- Reduced exponent: Q0(a) = ⟨h_{≥1}, N(a)⟩ ⊕ h_0 x_0 ⊕ (λμ+De)^T Bm (λν+Do), with
  N(x,y) = x² ⊕ (xy≪1) ⊕ (y²≪1) mod q^L (carryless), digits N_p = w_p ⊕
  ⊕_{u+v=p−1} x_u y_v, w_{2r} = x_r, w_{2r+1} = y_r.

Theorems consumed as proved-general black boxes (each re-anchored in §9): Theorem B of
`INNER_PROMOTION_G1G2.md` (the 2L-variable reduction with factor 2^{2L−k}), Lemma 7
(the Bm form), the digit formulas above, S1 (box automaticity on the cube), and the
corrected Gauss zero-criterion of `EXCL_PROMOTION.md` §3 Step 0.

**Notation.** (A²)_n = α_{n/2}·[2|n], (B²)_n = β_{n/2}·[2|n] (Frobenius collapse of
A(z)², B(z)²), (AB)_n = Σ_{p+q=n} α_p β_q; Cauchys are over all integer index pairs,
digits outside [0, k−2] being 0. ä_n = (A²)_n ⊕ (B²)_{n−1} (the campaign's interleave:
ä_{2m} = α_m, ä_{2m+1} = β_m). 𝕄 = A·Do ⊕ B·De, i.e. (ADo)_n = Σ_{p+q=n} α_p Do_q,
(DeB)_n = Σ_{p+q=n} β_p De_q, and likewise (BDo), (DeA).

---

## 2. Lemma A (extraction): the raw polar data of the Bm pairing — PROVED-GENERAL

Write Ψ_raw(i, j) for the x_i y_j coefficient of the pairing part
(λμ+De)^T Bm (λν+Do) of Q0, ℓ^x_i resp. ℓ^y_j for its x_i resp. y_j ANF-linear
coefficients, and C for its constant. All four are computed from the coefficient
forms of §1; the only subtlety is the ANF square collapse: the x_i² (resp. y_j²)
diagonal of the product of two linear forms is a **linear** term.

**(a) The x_i y_j coefficient.** The x-coefficients of λμ_j, λν_t are α_{i+j}, β_{i+t};
the y-coefficients are α_{j+j+1}⊕β_{j+j}... precisely: [y_j]λμ_{j'} = α_{j+j'+1} ⊕ β_{j+j'}
and [y_j]λν_{t'} = α_{j+t'+1}. Hence (i, j ≥ 0, d = i+j):

```text
Ψ_raw(i,j) = Σ_{j′,t′ ∈ [0,k−1], j′+t′ ≥ k−1} r_{j′+t′−k+1} ·
             [ α_{i+j′} α_{j+t′+1}  ⊕  α_{j+j′+1} β_{i+t′}  ⊕  β_{j+j′} β_{i+t′} ].   (raw)
```

(The h-layer ⟨h_{≥1}, N(a)⟩ contributes exactly h_{d+1}·[d+1 ≤ L−1]: the x_u y_v
monomials sit in norm digit u+v+1 only; w-digits are linear; there is no constant.)

**(b) Linear parts.** The product (λμ+De)_{j'}(λν+Do)_{t'} = quadratic ⊕ linear ⊕ const;
its ANF x_i-linear coefficient gets the **x_i²-diagonal** α_{i+j'}β_{i+t'} of the
quadratic part (x_i·x_i ↦ x_i in the ANF), plus α_{i+j'}Do_{t'} from λμ·Do, plus
β_{i+t'}De_{j'} from De·λν. Summing over the anti-triangular window with the
reindexings s = i+j′, q = i+t′ (x²-diagonal), s = i+j′, q = t′ (ADo), s = i+t′,
q = j′ (DeB) — in each case the window constraints on (s, q) are dead by the digit-top
pinch of §3, so each restricted sum **is** the displayed Cauchy digit:

```text
ℓ^x_i = h_{2i}·[2i ≤ L−1] ⊕ Σ_{t=0}^{k−1} r_t [ (AB)_{t+k+2i−1} ⊕ (ADo)_{t+k−1+i} ⊕ (DeB)_{t+k−1+i} ],
```

(i = 0 included, with no h-term — h_0 is excluded from ⟨h_{≥1}, N⟩). For the y-side,
the y_j²-diagonal of the quadratic part is (α_{j+j′+1} ⊕ β_{j+j′})·α_{j+t′+1}; its αα
half reindexes to the full self-Cauchy at 2j+j′+t′+2 and its βα half to the full mixed
Cauchy at 2j+j′+t′+1 (same pinch), giving

```text
ℓ^y_j = h_{2j+1}·[2j+1 ≤ L−1] ⊕ Σ_{t=0}^{k−1} r_t [ (A²)_{t+k+2j+1} ⊕ (AB)_{t+k+2j}
        ⊕ (BDo)_{t+k−1+j} ⊕ (ADo)_{t+k+j} ⊕ (DeA)_{t+k+j} ].
```

(The (A²)_{t+k+2j+1} digit is **not** vacuous: it is α_{(t+k+2j+1)/2} exactly when
t+k is odd. This term is present in the campaign's certified `lin_formula`; an
extraction that drops it is wrong — see §10.)

**(c) Constant.** C = Σ_{j′,t′} Bm[j′][t′] De_{j′} Do_{t′} = Σ_{t≥0} r_t (De·Do)_{t+k−1}
(⟨h_{≥1}, N⟩ and h_0 x_0 have no constant).

**(d) x–x and y–y quadratic coefficients vanish (S2(a), re-proved).** For i < i′ the
x_i x_{i′} coefficient is Σ_{j′,t′} w_{j′t′}[α_{i+j′}β_{i′+t′} ⊕ α_{i′+j′}β_{i+t′}].
Reindex the second sum by (j, t) ↦ (j+Δ, t−Δ), Δ = i′−i: the weight r_{j+t−k+1} and the
indicator are invariant (j+t is), and the two sums become the same summand over the two
windows W₁ = [0,k−1]² and W₂ = W₁ + (Δ, −Δ). On W₁ ∩ W₂ they cancel pairwise. The four
strata of W₁ △ W₂ die by the digit-top pinch: (j < Δ, j+t ≥ k−1) forces
t ≥ k−i′+i > k−2−i′ so β_{i′+t} = 0; (t > k−1−Δ) forces t > k−2−i′ as well;
(t < 0) is a negative index; (j > k−1) gives α_{i+j} = 0. So the coefficient is ≡ 0.
The y_i y_{i′} coefficient has the same four-strata structure on its αα and βα halves.
∎ (This re-proves S2(a) of `CARRIER_OPEN_AB` §4.2(a); certified symbolically k ≤ 8, §9.)

Machine check: `battery.py` S2 compares (a)–(c) against the raw polar data extracted
from 4-point polar evaluation of the pairing, symbolically over the full cube, k ≤ 8,
and pointwise k ≤ 12.

---

## 3. Theorem B (= O1, the anti-diagonal collapse lemma ⟹ Formula P) — PROVED-GENERAL

> **Theorem B.** For every k ≥ 1, every cube point (α, β, δ) (α, β tops ≤ k−2, δ
> arbitrary in F2^k), every i, j ≥ 0 with d = i+j:
>
> ```text
> Ψ_raw(i,j) = Ψ^{(k)}(d) := Σ_{t=0}^{k−1} r_t [ (A²)_{t+k+d} ⊕ (AB)_{t+k+d} ⊕ (B²)_{t+k−1+d} ].
> ```
>
> Consequently the reduced exponent's x–y system is Hankel with
> **γ(d) = h_{d+1}·[d+1 ≤ L−1] ⊕ Ψ^{(k)}(d)** — Formula P — at general k, as an
> identity on the full 3k−2-variable cube.

*Proof.* Reindex each of the three families of (raw) by its Cauchy coordinates
(s, q) = (actual α- resp. β-digit indices), for which j′ = s−i, t′ = q−j−1 (family 1),
j′ = s−j−1, t′ = q−i (family 2), j′ = s−j, t′ = q−i (family 3):

```text
family 1 (αα):  Σ_{s ≥ i, q ≥ j+1, s+q ≥ d+k}   r_{s+q−d−k}   α_s α_q ;
family 2 (αβ):  Σ_{s ≥ j+1, q ≥ i, s+q ≥ d+k}   r_{s+q−d−k}   α_s β_q ;
family 3 (ββ):  Σ_{s ≥ j,   q ≥ i, s+q ≥ d+k−1} r_{s+q−d−k+1} β_s β_q ,
```

the weight index being j′+t′−k+1 = s+q−d−k (families 1, 2) resp. s+q−d−k+1 (family 3),
and r_m = 0 for m < 0 enforcing the displayed conditions. (The upper window bounds
s ≤ i+k−1, q ≤ j+k, s ≤ j+k, q ≤ i+k−1 have been dropped.) Now, per family:

1. **The dropped upper bounds are dead:** s ≥ i+k ≥ k > k−2 (family 1) forces
   α_s = 0; q ≥ j+k+1 ≥ k+1 forces α_q = 0; likewise families 2, 3 (i, j ≥ 0).
2. **The quadrant restrictions are dead:** in family 1, a pair with s ≤ i−1 has
   (if weighted at all) q = n−s ≥ d+k−i+1 = j+k+1 > k−2, so α_q = 0; a pair with
   q ≤ j has s ≥ d+k−j = i+k, so α_s = 0. Families 2, 3: a pair violating s ≥ j+1
   resp. s ≥ j has q ≥ d+k−j = i+k resp. q ≥ d+k−1−j+1 = i+k, so β_q = 0; a pair
   violating q ≥ i has s ≥ j+k+1 resp. j+k, so α_s = 0 / β_s = 0.
3. Hence each family **equals the full Cauchy coefficient** at its index, weighted:
   family 1 = Σ_{n≥d+k} r_{n−d−k} (A²)_n, family 2 = Σ_{n≥d+k} r_{n−d−k} (AB)_n,
   family 3 = Σ_{n≥d+k−1} r_{n−d−k+1} (B²)_n. (Terms with weight index ≥ k vanish in
   step 1–2 as well: n ≤ 2k−4 always, so the index is ≤ k−4 resp. k−3 — only
   r_0..r_{k−1} ever carry weight, i.e. r = c^{-1} mod z^k suffices.)
4. **Frobenius collapse of the self-Cauchys:** (A²)_n = Σ_{s+q=n} α_sα_q counts every
   off-diagonal pair {(s,q), (q,s)} twice — cancelled in pairs — and the diagonal
   s = q once with α_{n/2}² = α_{n/2}; so exactly one digit survives, α_{n/2}·[2|n].
   Likewise (B²)_n = β_{n/2}·[2|n]. The mixed Cauchy (AB)_n stays whole.

Collecting with t = n−d−k (families 1,2) resp. t = n−d−k+1 (family 3) gives the
displayed Ψ^{(k)}(d); the nominal t-range 0..k−1 is exact since all digits die beyond
t ≤ k−3−d. The right side depends only on d, so Ψ_raw is constant on x–y anti-diagonals.
∎

**Where the named mechanisms sit.** (i) The **c_{k−1} = 1 anchoring**: c_0 = χD_k = 1
is what makes r well defined at all and gives r_0 = 1; it is why the t = 0 terms are
unweighted — this is the entire content of the top-band evaluations in Theorem W3-top
(e.g. Ψ(k−3) = r_0 β_{k−2}). (ii) The **ALLK-E corner pinch**: Theorem ALLK-E pinches
the inverse-Hankel block onto the single corner (μ, ν) using the *forced* backbone
tops; here nothing is forced, and the same support-pinch flavor is executed instead by
the cube digit-top bound k−2 against the weight-forced index floor s+q ≥ d+k — every
window-boundary term dies, which is what makes the restricted sums equal full Cauchys.
(iii) The **"rest cancelling in pairs"**: step 4's (s,q) ↔ (q,s) cancellations.

**Honesty note on the campaign slogan.** "Only one r-weighted surviving term per
anti-diagonal of the Bm pairing" is imprecise: per anti-diagonal m = t+k−1 the
surviving content is the single r-weighted *triple*
r_t·[(A²)_{t+k+d} ⊕ (AB)_{t+k+d} ⊕ (B²)_{t+k−1+d}]; inside it, the two self-Cauchys
are single digits (pair cancellation), but the mixed Cauchy (AB)_{t+k+d} does not
collapse — nor does Formula P want it to.

---

## 4. Theorem F (S4a at general k) — PROVED-GENERAL, unconditional

> **Theorem F.** The x_0-linear coefficient of Q0 (h_0 excluded) is
> F = Σ_{t=0}^{k−1} r_t[(AB)_{t+k−1} ⊕ (ADo)_{t+k−1} ⊕ (DeB)_{t+k−1}] —
> the Ψ(−1)-formula — at every k, as a cube identity.

*Proof.* Lemma A(b) at i = 0. (No O1 needed.) Consequently J_0 (§5, i = 0) satisfies
J_0 = Ψ(−1)-formula ⊕ ℓ^x_0 = 0. ∎

---

## 5. Theorem C (= O2, the J-family) — PROVED-GENERAL

> **Theorem C.** For every k ≥ 1 and every i ≥ 0, as an identity on the full cube:
>
> ```text
> J_i := Σ_{t=0}^{k−1} r_t [ ä_{t+k+2i−1} ⊕ 𝕄_{t+k−1+i} ] = 0 ,
>       ä_n = (A²)_n ⊕ (B²)_{n−1} ,  𝕄 = A·Do ⊕ B·De ,
> ```
>
> and likewise the y-family Σ_t r_t[(A²)_{t+k+2j} ⊕ (A²)_{t+k+2j+1} ⊕ (B²)_{t+k+2j−1}
> ⊕ (BDo)_{t+k−1+j} ⊕ (ADo)_{t+k+j} ⊕ (DeA)_{t+k+j}] = 0 for every j ≥ 0. Equivalently:
> with the aligned h-substitution h_{2i} = Ψ(2i−1), h_{2j+1} = Ψ(2j) (Theorem B), the
> linear part of Q0 is exactly F·x_0.

*Proof.* For i ≥ 1: by Lemma A(b) and Theorem B,
J_i = Ψ(2i−1) ⊕ ℓ^x_i ⊕ h_{2i}·[2i ≤ L−1] term-by-term in t (the (AB)-digits of
Ψ(2i−1) and ℓ^x_i carry the same weight r_t and cancel; ä_{t+k+2i−1} = (A²)_{t+k+2i−1} ⊕
(B²)_{t+k+2i−2}); for 2i > L−1 both h_{2i} and Ψ(2i−1) vanish (d = 2i−1 ≥ k−1... in
fact Ψ(d) = 0 for d ≥ k−2 by the support bound, so the identity is uniform in i).
For i = 0, J_0 = 0 is Theorem F. So it remains to show the h-substituted coefficient
sums vanish, which is a **coefficient-wise cancellation via the decimation lemma**:

> **Decimation lemma (exact form, this convention).** For every integer Q:
> Σ_{t≥0} r_t · χD_{2t+Q} ·[1 ≤ 2t+Q ≤ k] = r_{k−Q} (r_m = 0 for m < 0).
> *Proof.* r(z²)c(z) = r(z)²c(z) = r(z)·(r(z)c(z)) = r(z) (Frobenius on bit
> coefficients; c has degree ≤ k−1). [z^{k−Q}] extraction with c_e = χD_{k−e}
> (e ≤ k−1) gives the displayed form; the lower constraint 2t+Q ≥ 1 is the statement
> that c(z) drops the bottom χD digit χD_0. ∎

(The mis-stated form without the [1 ≤ 2t+Q] constraint is **false** — failure list,
item F2 — this is exactly the truncated-reversed-series boundary.)

x-family, α-channel: Σ_t r_t(A²)_{t+k+2i−1} = Σ_p α_p r_{2p−k−2i+1} (t = 2p−k−2i+1;
parity automatic) and Σ_t r_t(ADo)_{t+k−1+i} = Σ_p α_p Σ_t r_t χD_{2t+2(k+i−1−p)+1}
= Σ_p α_p r_{2p−k−2i+1} — the χD-indices are odd, so the [≥1] constraint is automatic,
and the two sums are **identical** ⟹ cancel. β-channel: (B²)_{t+k+2i−2} gives
Σ_q β_q r_{2q−k−2i+2}; (DeB)_{t+k−1+i} gives the same (even χD-indices, but index 0
would force q = t+k+i−1 ≥ k−1, i.e. β_q = 0 — the pinch again). Sum ≡ 0.

y-family, three channels, same computation: (A²)_{t+k+2j} ↔ (DeA)_{t+k+j} (coefficient
r_{2p−k−2j}); (A²)_{t+k+2j+1} ↔ (ADo)_{t+k+j} (r_{2p−k−2j−1}); (B²)_{t+k+2j−1} ↔
(BDo)_{t+k−1+j} (r_{2q−k−2j+1}). All six digits cancel pairwise. ∎

*Remarks.* (1) The proof works with the **reversed** series c throughout — the Laurent
vehicle whose tail-expansion failed (failure-list item 3 of `PAIRING_HYPOTHESES`) is
not used. (2) Every r-index produced is < k, so r = c^{-1} mod z^k suffices. (3) The
campaign's random-point certification of O2 (x-family 22 000, y-family 4 500, k ≤ 12)
is subsumed.

---

## 6. Theorem D (= O3, the const-identity) — PROVED-GENERAL

> **Theorem D.** For every k ≥ 1, with the **folded** De, Do:
> Σ_{t=0}^{k−1} r_t (De·Do)_{t+k−1} = δ_{k−1}, as a cube identity.

*Proof.* Digit bounds: De_p ≠ 0 needs 2p ≤ k; Do_q ≠ 0 needs 2q+1 ≤ k; hence
(De·Do)_N = 0 for N ≥ ⌊k/2⌋ + ⌊(k−1)/2⌋ = k−1... more precisely (De·Do)_N = 0 for all
**N ≥ k**. So every term t ≥ 1 of the sum vanishes and the sum is r_0·(De·Do)_{k−1} =
(De·Do)_{k−1}. On the anti-diagonal p+q = k−1: 2p ≤ k and 2(k−1−p)+1 ≤ k force
p ∈ {⌈(k−1)/2⌉, ⌊k/2⌋} — a single value in each parity:
- k = 2m even: p = m, q = m−1: De_m = χD_k = **1** (the fold), Do_{m−1} = χD_{k−1} = δ_{k−1};
- k = 2m+1 odd: p = q = m: De_m = χD_{k−1} = δ_{k−1}, Do_m = χD_k = **1** (the fold).
In both parities exactly one term survives: δ_{k−1}. ∎

(Without the fold both parities give 0 — re-verified at k = 4..7, matching the
campaign's recorded failure item 4. The fold digit χD_k = 1 is thus doubly load-bearing:
as r_0 = 1 in Theorems B/F and as the surviving corner factor here.)

---

## 7. [W3] unconditional: Theorems W3-top, W3-rec, W3-h0

With Theorem B (Formula P) unconditional, the three §2 theorems of
`PAIRING_HYPOTHESES.md` lose their hypotheses:

- **Theorem W3-top (unconditional).** Ψ^{(k)}(d) = 0 for all d ≥ k−2 (all k ≥ 1);
  and for k ≥ 3: Ψ^{(k)}(k−3) = β_{k−2}, Ψ^{(k)}(k−4) = α_{k−2}(1 ⊕ β_{k−2}) ⊕ δ_{k−1}β_{k−2}
  (the closed forms need the top α/β digits to exist).
  Proof unchanged (support ≤ 2k−4 index arithmetic on Formula P; r_0 = 1 anchoring).
- **Theorem W3-rec (unconditional).** Ψ^{(k)}(d) = shift(Ψ^{(k−1)}(d−1)) for all d ≥ 1
  (composition of the unconditional lemmas L1/L2/L3, applied to the now-unconditional
  Formula P at both depths), and for d = 0 the base S4b — previously only certified
  symbolically — now also has a general proof:
  shift(F^{(k−1)}) = Σ_{t≤k−2} r^{(k)}_t[(AB)_{t+k} ⊕ (A·De)_{t+k} ⊕ (Do·B)_{t+k−1}]
  — using L1 (r-shift) and the relabeling δ′_q ↦ δ_{q+1}, which **swaps the folded
  De/Do with an index shift**: shift(De′)_q = Do_q and shift(Do′)_q = De_{q+1}, the
  fold flags matching (2q = k−2 at depth k−1 ⟺ 2q+2 = k at depth k, etc.) — and then
  the decimation lemma identifies Σ_t r_t(A·De)_{t+k} = Σ_p α_p r_{2p−k} =
  Σ_t r_t(A²)_{t+k} and Σ_t r_t(Do·B)_{t+k−1} = Σ_q β_q r_{2q−k+1} =
  Σ_t r_t(B²)_{t+k−1}, i.e. shift(F^{(k−1)}) = Ψ^{(k)}(0). Hence
  h_i^L = shift(h_{i−1}^{L−1}) for all i ≥ 1 at general L.
- **Theorem W3-h0 (unconditional).** The h0-layer failure F^{(k)} ≠ shift(F^{(k−1)})
  with the +1 index-misalignment characterization: proof unchanged (it only used
  Formula P's product windows and Theorem F).

Certified: S6/S8 of the battery, k = 2..8 (k = 2 included: 0 bad), including the
previously-uncertified d = 0 recursion step at the symbolic level and the exact
top-band closed forms.

---

## 8. [E] and [W2] at the boundary stratum — UNCONDITIONAL; the survivor graph is explicit

> **Theorem E-boundary (unconditional).** For every k ≥ 1, every cube point
> (α, β, δ), the maker h* = (h_0, h_1, …, h_k) with h_0 = F,
> h_p = Ψ^{(k)}(p−1) for 1 ≤ p ≤ k (note h_k = Ψ(k−1) = 0 automatically, and
> h_{L−2} = Ψ(k−2) = 0 — W3-top) makes the reduced exponent
> E(a) = ⟨h*,N(a)⟩ ⊕ h_0 x_0 ⊕ (λμ+De)^T Bm (λν+Do) **constant**:
> E ≡ δ_{k−1} ⊕ (F ⊕ h_0) x_0; at h_0 = F, E ≡ δ_{k−1}. It is the unique such h
> (uniqueness was already proved-general, `CARRIER_ALLK` §3.2). Consequently the
> survivor set S ⊂ K1 (one member of each h0-pair) is the **explicit graph**
> S = { (u, h*(u)) : u ∈ F2^{3k−1} }, and for every survivor
>
> ```text
> W_inc = 2^{2L−k}·G = 2^{2L−k}·(−1)^{δ_{k−1}}·2^{2L} = (−1)^{d_{L−2}}·2^{3L+1}
> ```
>
> (magnitude and sign — Theorem B of `INNER_PROMOTION_G1G2` supplies the 2^{2L−k}
> factor and the corrected Gauss criterion the membership). This is [E] and [W2]
> unconditional at the boundary stratum; with PT-3/PT-5 (proved-general) the
> dd-bias promotion `PAIRING_THEOREM_G9` §3 is conditional on **[R] alone**.

*Proof.* Decompose E by Lemma A and the theorems: x–y quadratic part γ(d) =
h*_{d+1} ⊕ Ψ(d) ≡ 0 (Theorem B + the h*-definition); x–x, y–y parts ≡ 0 (Lemma A(d));
linear part F·x_0 (Theorem F + Theorem C); constant δ_{k−1} (Theorem D). So
E = δ_{k−1} ⊕ (F ⊕ h_0)x_0. At h_0 = F: E ≡ δ_{k−1}, G = 2^{2L}(−1)^{δ_{k−1}} ≠ 0 —
the h0-pair member with h_0 = F has nonzero Gauss sum, the other member (E ⊕ x_0
linear flip) sums to 0: exactly one member per pair survives, it is h*, and the
onezero classification agrees with the graph. ∎

The L7 sign instance of the W_inc law is confirmed at **all 65 536 survivors** of the
certified `surv7.bin` (byte = sign(W_inc) = (−1)^{d_{L−2}}: 65 536/65 536, §9 W-section),
and the W-sign law sign(W) = (−1)^{h_0 ⊕ d_{L−2}} (PT-4) at all L4/L5/L6 survivors.

---

## 9. Validation battery (exact; double-run)

`~/scratch/o1_collapse/battery.py` (engine `o1core.py`), run twice (`run1`, `run2`,
independent processes, identical seeds), results `battery_run{1,2}.json`,
logs `log_run{1,2}.txt`. All arithmetic Python-int exact (truth tables over F2 as
big ints; pointwise int evaluation; no floats, no compiled code).

- **S (symbolic, full 3k−2-variable cube, k = 2..8; k = 1 degenerate — A ≡ B ≡ 0,
  all three identities trivial, noted in §3/§5/§6):**
  - S1 Formula P: raw pairing anti-diagonal Ψ_raw(i,j) == Ψ^{(k)}(i+j) for **all**
    (k+1)² cells (i, j) ∈ [0,k]² and all anti-diagonals — (k+1)² pairs per k
    (9+16+25+36+49+64+81 = 280 cells over k = 2..8), all-parameter truth-table
    identities.
  - S2 extraction: raw polar linear data == closed forms (Lemma A(b)), all i, j.
  - S3 S4a: ℓ^x_0 == F-formula.
  - S4 O2: h-substituted linear parts ≡ 0, all i ≥ 1, all j ≥ 0.
  - S5 O3: const == δ_{k−1}.
  - S6 W3-top: the three closed forms.
  - S7 S2(a): x–x and y–y quadratic coefficients ≡ 0, all pairs i < i′.
  - S8 W3-rec: Ψ^{(k)}(d) == shift(Ψ^{(k−1)}(d−1)) for d = 0..3 (d = 0 included —
    the previously-uncertified base).
  - S9 decimation lemma (exact form) at 15 depths n per k.
  All: **0 mismatches** (bad = 0 at every k).
- **N (numeric anchors; certified survivor routes reused read-only):** L4: all 128
  cube points; L5: all 1024; L6: 600 stride-sampled of 8192; L7: 200 stride-sampled
  of 65 536. Per point: brute 2L-variable ANF of the reduced exponent (independent
  implementation) — forcing (γ ≡ 0 at h = h*), const == δ_{k−1}, Formula P vs brute
  γ0 (h = 0) at all 2L−1 anti-diagonals, all 2L closed-form linear coefficients vs
  brute ANF; the survivor closed form h* == measured h (all four widths, 0 bad);
  end-to-end [E]+[W2]: brute Gauss sum of the full exponent equals
  W_inc = (−1)^{d_{L−2}}·2^{3L+1} (magnitude and sign) at every checked point.
  **0 mismatches** in ≈ 48 000 coefficient-level comparisons.
- **W (all-survivor sweeps, no ANF):** sign(W) = (−1)^{h_0⊕d_{L−2}} at all 128 + 1024
  + 8192 survivors (L4/L5/L6) with the magnitude laws W_inc² = 2^{2(3L+1)},
  |W_init| = 2^{3(L+1)}, |W| = 2^{9L+5}; sign(W_inc) = (−1)^{d_{L−2}} at **all 65 536**
  L7 survivors. **0 mismatches.**
- **X (pointwise spots beyond the certified range):** k = 9, 10, 11, 12; 24 seeded
  random cube points each; per point: Formula P at all anti-diagonals vs polar
  extraction at 3 cells each; extraction of all linear coefficients; O2 verbatim
  (J-form, i = 1..3 and y-family j = 0..2); O3 verbatim; W3-top verbatim; h* end-to-end
  (all (k+1)² polar cells of E(h*, F) vanish; x–x/y–y spot cells; E ≡ δ_{k−1} on
  random (x,y)). **0 mismatches** in ≈ 23 000 checks.
- **Determinism:** the two full runs produced byte-identical JSONs apart from the
  `secs`/`wall_secs` fields (`double_run_match: true` in the deliverable JSON).
- **Cross-validation with the prior certified implementation** (read-only import of
  `~/scratch/pairing_hyp_w3er/core.py`, `~/scratch/o1_collapse/xval_prior.py`):
  at 8 seeded random cube points per k, k = 3..8 (**1200 checks, 0 mismatches**):
  r = c⁻¹ mod z^k, all 2L−1 values of the Ψ-formula, all 2L linear coefficients
  (both families, prior `lin_formula` vs pointwise closed forms), and h* vs the
  prior survivor-pair construction. One harness subtlety (defect 6): the prior
  `lin_formula` takes δ = the **full D-field** (forced top digit χD_k = 1 at bit
  k), which is exactly how the fold enters there; feeding it the free k-bit δ
  produced 100 spurious mismatches that vanished once the contract was honoured —
  the two conventions are identical, implemented differently.

Bugs found and fixed during development (each caught by disagreement, fixed, re-run;
no check was weakened):
1. γ-extraction packed y_j at bit L+j (2L-variable layout) into an L-bit argument —
   caught immediately by all-zero γ rows vs brute ANF.
2. First restatement of the decimation lemma dropped the [1 ≤ 2t+Q] constraint —
   FALSE at Q ∈ {0, −2} (symbolic S9 caught it); the exact form is proved in §5.
3. Truth-table shift had two bugs (source-bit base off by one; scatter instead of
   target-side projection — the shifted function is α_0/β_0/δ_0-independent, so the
   map is non-surjective) — caught by pointwise cross-checks.
4. The battery's first numeric linear-part check compared h-free closed forms against
   the h-literal brute ANF — caught at L4 (the h_{2i} terms); fixed by adding the
   literal h digits.
5. surv7.bin's byte was initially assumed to be sign(W); it is sign(W_inc)
   (verified against a direct brute W_inc computation at L4 and the full L7 sweep).
6. The xval harness passed the free k-bit δ to the prior `lin_formula`, whose
   contract is the full D-field (the fold enters there as the forced top bit at
   position k) — 100 spurious mismatches, all gone after honouring the contract;
   both conventions coincide, no defect in either implementation.

---

## 10. What closes, what remains (honest ledger)

**Closes unconditionally (proved-general, this note):**
- O1 — the anti-diagonal collapse lemma; Formula P at general k.
- S4a/Theorem F (needed no O1).
- O2 — the J-family (x and y), all i ≥ 0; hence the [E] lin-vanishing part.
- O3 — the const-identity (the fold is the whole mechanism).
- [W3] — Theorems W3-top, W3-rec (with the new general S4b), W3-h0.
- [E] — constant-maker existence + closed form; the survivor set is the explicit
  graph S = {(u, h*(u))}; Q0 ≡ δ_{k−1} + (F ⊕ h_0)x_0 at h = h*.
- [W2] at the boundary stratum — |W_inc| = 2^{3L+1} with sign (−1)^{d_{L−2}} for
  every survivor, all k ≥ 2 (all L ≥ 3).
- The α-linearity factorization of Φ_c (the [R] reduction) — unconditional.
- dd-bias G9.1(d) (Ĥ-only table) — via PT-8, which consumed only [W3].

**Now conditional on [R]/O4 only:**
- The dd-bias magnitude law G9.1(c) (|Md| = 2^{7L+9}) and the PT-9 layer of
  `PAIRING_THEOREM_G9`; the value/plateau/support laws R1/R2/R4 of `PAIRING_HYPOTHESES`
  §4 at general L (O4). The [R] gap itself is untouched by this note.

**Unchanged / still open (not claimed here):**
- O4 ([R] at general L: support criterion, R1/R2 proofs, the R4 fiber law at L ≥ 7).
- The boundary sign of the **measured stratum law** at k = L−1
  (`CARRIER_OPEN_C_FINAL` §3) — a different Gauss sum; this note does not touch it.
- Carrier Open C items not implied by the above (none known: its interior identity
  set was already complete after `CARRIER_OPEN_C_FINAL`; this note's contribution is
  the boundary-stratum instantiation, which was the κ1/K1 gap of
  `PAIRING_THEOREM_G9` §3).
- Open A / Open B; G9.1(b) cascade digits i ≥ 5 (O3 of that note); σ_L closed form
  (O2 of that note); f_L = σ_{L−1} ⊕ h_1 (O4 of that note); odd-H laws (O5).

**Failure list (append-only; also in the deliverable JSON):**
1. γ-extraction y-bit packing bug (pre-validation; caught by brute-ANF disagreement).
2. Decimation lemma mis-statement (dropped lower χD-index constraint) — FALSE; exact
   form proved and used (§5).
3. Truth-table shift: source-base bug; then scatter-vs-projection bug.
4. h-free vs h-literal linear-part comparison mismatch in battery v1.
5. surv7.bin sign-field misidentification (sign(W) vs sign(W_inc)).
6. xval harness fed prior `lin_formula` the free k-bit δ instead of the full
   D-field (its contract; the fold enters there via the forced top bit at
   position k) — 100 spurious mismatches, all vanishing once corrected; both
   conventions agree, no mathematical defect on either side.
None of these produced a wrong mathematical conclusion; each was caught by an
independent path before any statement was recorded.

## 11. Artifacts

`~/scratch/o1_collapse/`: `o1core.py` (exact engine: pointwise polar extraction,
symbolic truth-table identities, shift, brute ANF), `battery.py` (sections S/N/W/X),
`xval_prior.py` (cross-validation vs the prior certified core, writes
`xval_prior.json`), `make_results.py` (assembles the deliverable JSON),
`smoke.py`, `debug1..9.py`, `fold_referee{,2}.py` (bug forensics),
`battery_run{1,2}.json`, `log_run{1,2}.txt`.
Reused read-only: `~/scratch/pairing_g9/surv_L{4,5,6}.pkl`, `surv7.bin`;
`~/scratch/pairing_hyp_w3er/core.py` (cross-checks only).
Machine-readable companion: `results/o1_collapse_lemma.json`.
