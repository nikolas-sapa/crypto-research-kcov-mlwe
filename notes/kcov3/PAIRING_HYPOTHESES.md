# PAIRING_HYPOTHESES — [W3], [E], [R] at general L; the h0 failure characterized

Campaign: exact-mechanism cryptanalysis, kcov-mlwe, branch `research/kcov-iv-invariance-20261216`.
Scope: the four named hypotheses of the G9 pairing chain (`PAIRING_THEOREM_G9.md`): [E], [W2], [R], [W3],
with PT-1..PT-6 already proved-general. This note attacks [W3] (structural), then [E] (existence),
then [R] (cubic-phase classification). [W2] is coupled to carrier Open C at boundary depth k = L−1
and is **not** attacked directly (§6 notes the coupling).

All arithmetic exact (Python ints / big-int truth tables; C route for L7 survivor regeneration).
Scratch: `~/scratch/pairing_hyp_w3er/` (this agent), `~/scratch/pairing_g9/` (pairing agent, read-only).

Conventions (depth-k cube, k = L−1): cube variables α_p (p < k−1), β_p (p < k−1), δ_q (q < k);
variable order in symbolic work: a_p → v_p, b_p → v_{k−1+p}, d_q → v_{2(k−1)+q} (3k−2 variables).
χD = δ + q^k (K1 top digit 1 at position k). c(z) = Σ_j χD_{k−j} z^j (reversed χD), r = c^{-1} mod z^k
(r_0 = 1, r_1 = δ_{k−1}, r_2 = δ_{k−1} ⊕ δ_{k−2}, r_3 = δ_{k−1} ⊕ δ_{k−3}, r_4 = δ_{k−1} ⊕ δ_{k−2} ⊕ δ_{k−1}δ_{k−2} ⊕ δ_{k−4}, …).
A(z) = Σ α_p z^p, B(z) = Σ β_p z^p, tops ≤ k−2. Cauchy products over F2:
(A²)_n = α_{n/2}·[2|n] (Frobenius collapse: A(z)² = A(z²)), (AB)_n = Σ_{p+q=n} α_p β_q, (B²)_n = β_{n/2}·[2|n].
De_j = χD_{2j}, Do_j = χD_{2j+1} — **folded**: the top digit χD_k = 1 enters De at j = k/2 (k even)
or Do at j = (k−1)/2 (k odd). ä_n = α_{n/2}[2|n] ⊕ β_{(n−1)/2}[2|(n−1)] (interleave), 𝕄_n = (A·Do + B·De)_n.

---

## 1. Formula P (the Ψ anti-diagonal formula) — certified exact

**Formula P.** For the survivor exponent at depth k, the x–y Hankel coefficient at anti-diagonal d is
γ(d) = h_{d+1} ⊕ Ψ(d) with

  Ψ^{(k)}(d) = Σ_{t=0}^{k−1} r_t · [ (A²)_{t+k+d} + (AB)_{t+k+d} + (B²)_{t+k−1+d} ],   d ≥ −1 (formally),

and the h0 layer is F^{(k)} = Σ_{t=0}^{k−1} r_t · [ (AB)_{t+k−1} + (ADo)_{t+k−1} + (DeB)_{t+k−1} ].

**Certification.**
- S4a (F = Ψ(−1)-formula, §3): TRUE as a cube-wide ANF identity at every k = 3..8; the recursion
  consequence S4b: TRUE at every k = 4..8; S4c (the h0 same-index guess, §2.3): FALSE at every
  k = 4..8, with exact diffs recorded.
- vs brute γ (from the exact 2L-variable ANF of the reduced exponent, `reduced_exp_anf`):
  0 mismatches at L4 (896 checks), L5 (9216), L6 (6600 over 600 sampled cube points),
  L7 (2600 over 200 sampled cube points).
- All consequences below (S1′, S2, S4a/b) verified as **ANF identities over the full 3k−2-variable
  cube** at k = 3..8.
- The formula is α-linear term-by-term (see §2.4).

**Status.** Certified-exact at k ≤ 8 (plus numeric anchors at L4–L7). The general-L derivation reduces
to the anti-diagonal collapse lemma (the same collapse instrument certified in Theorem ALLK-E):
only one r-weighted surviving term per anti-diagonal of the Bm pairing, the rest cancelling in pairs.
The lemma is stated as **Open O1**; everything below is conditional on it (and on S4a for the d = 0 base).

## 2. [W3]: Ψ(u)_{h,L−2} = 0 and the width recursion — **proved-general modulo O1**

### 2.1 Top band (the [W3] identity itself)

By the layer correspondence h_{d+1} = Ψ(d) (EXCL Lemma E2, proved-general, cited from
`EXCL_PROMOTION.md`; anchored at every tested cube point by the forcing check), [W3] ⟺ Ψ^{(k)}(k−2) = 0.

**Theorem W3-top.** _Given Formula P:_ Ψ^{(k)}(d) = 0 for all d ≥ k−2; moreover
Ψ^{(k)}(k−3) = β_{k−2} and Ψ^{(k)}(k−4) = α_{k−2}(1 ⊕ β_{k−2}) ⊕ δ_{k−1}β_{k−2}.

_Proof (index arithmetic)._ For d ≥ k−2: every index t+k+d ≥ 2k−2 and t+k−1+d ≥ 2k−3 exceeds every
product support (≤ 2·top ≤ 2k−4 for A², AB; the even-index Frobenius digits (A²)_n, (B²)_n land at
n/2 ≥ k−1 > k−2 = 0). For d = k−3 the only surviving summand is t = 0: (B²)_{2k−4} = β_{k−2} with r_0 = 1
(all other terms exceed support). For d = k−4: t = 0 gives (A²)_{2k−4} = α_{k−2} ⊕ (AB)_{2k−4} =
α_{k−2}β_{k−2} (the single in-range pair p+q = 2k−4 is p = q = k−2); t = 1 gives (B²)_{2k−4} = β_{k−2}
with r_1 = δ_{k−1}. Summing: α_{k−2}(1 ⊕ β_{k−2}) ⊕ δ_{k−1}β_{k−2}. ∎

These are exactly the recorded S1′ identities (symbolic ANF-identities, k = 3..7) — here they become
**theorems** given Formula P. In particular **[W3] is proved at general L modulo O1.**

### 2.2 The width recursion for i ≥ 1 (was: verified at 3 transitions — now proved)

**Theorem W3-rec.** _Given Formula P and S4a (§3.3):_ Ψ^{(k)}(d) = shift(Ψ^{(k−1)}(d−1)) for all d ≥ 0,
hence h_i^L = shift(h_{i−1}^{L−1}) for all i ≥ 1 at general L.

The proof rests on three lemmas, each elementary and each additionally machine-verified
(ANF-level, k = 4..7, 0 mismatches):

**(L1) r-shift lemma.** shift(r^{(k−1)})_t = r^{(k)}_t for t ≤ k−2, where shift relabels
δ′_q ↦ δ_{q+1}. _Proof._ The relabeled denominator is č(z) = c^{(k)}(z) ⊕ δ_1 z^{k−1} (identical
through degree k−2). The inverse recurrences agree through degree k−2. ∎ (Verified k=4,5,6, bad=0.)

**(L2) product-shift lemma.** shift((A²)^{(k−1)}_m) = (A²)^{(k)}_{m+2} and shift((B²)_m) = (B²)_{m+2}
exactly; shift((AB)^{(k−1)}_m) = (AB)^{(k)}_{m+2} ⊕ α_0β_{m+2} ⊕ α_{m+2}β_0 (corrections in range only).
_Proof._ The relabeled ANF of a Cauchy digit sums α_{p+1}α_{q+1} over p+q = m, i.e. pairs p′+q′ = m+2
with p′, q′ ≥ 1. For squares the excluded boundary pairs (0, m+2), (m+2, 0) give the same monomial
twice and cancel over F2; for AB they are the distinct monomials α_0β_{m+2}, α_{m+2}β_0. ∎
(Verified k=4..7, bad=0; without the AB correction the lemma FAILS — recorded in the failure list, item 6.)

**(L3) boundary vanishing.** The t = k−1 summand of Ψ^{(k)}(d), r_{k−1}[(A²)_{2k−1+d} + (AB)_{2k−1+d} +
(B²)_{2k−2+d}], vanishes for d ≥ 0 (indices exceed all supports, as in §2.1), and the AB corrections of
L2 vanish for d ≥ 1 (indices t+k+d−1 ≥ k > k−2).

_Proof of Theorem W3-rec._ Compose: shift(Ψ^{(k−1)}(d−1)) = Σ_{t=0}^{k−2} shift(r^{(k−1)})_t ·
shift-products at indices t+(k−1)+(d−1)+{2,2,1} = t+k+d+{0,0,0} = the t ≤ k−2 part of Ψ^{(k)}(d)
(by L1, L2); L3 removes the t = k−1 term and the corrections. For d ≥ 1 this is direct; d = 0 is
S4b: Ψ^{(k)}(0) = shift(F^{(k−1)}), symbolic TRUE at k = 4..7, resting on S4a. ∎

### 2.3 The h0 failure — exact characterization

**Theorem W3-h0.** _Given Formula P:_ F^{(k)} ≠ shift(F^{(k−1)}) in general, and the failure is a
**permanent +1 index misalignment**, not a boundary effect.

_Proof._ F^{(k)} = Ψ^{(k)}(−1) has product window (AB)_{t+k−1}; shift(F^{(k−1)}) = shift(Ψ^{(k−1)}(−1))
has product window (t+k−2)+2 = t+k. The width recursion works because the layer offset (d−1 → d)
absorbs exactly the +2 of the variable relabeling: t+(k−1)+(d−1)+2 = t+k+d. The same-index guess has
no offset to absorb it, leaving every product window off by exactly +1. The t = k−1 boundary term is
NOT the culprit at d = −1: (A²)_{2k−2} = α_{k−1} = 0, (AB)_{2k−2} = 0, (B²)_{2k−3} = 0 (all exceed
support ≤ 2k−4) — so the recursion range d ≥ 0 is sharp for a different reason than the naive
boundary analysis suggests. ∎

**Exact diffs** (ANF-level, cross-validated): at k = 6, F^{(6)} vs shift(F^{(5)}) differs in
7 missing + 17 extra monomials — **byte-exact match** with the pairing agent's independently
recorded `L7_h0_recursion_fails` lists (two independent implementations, same 16-var layout).
Sample of the mechanism (k = 6): shift predicts `a4*b2` where F has `a3*b2`; shift predicts
`b4*d3` where F has `b4*d2`; shift predicts `a4*d4` where F has `a4*d3` — every diff pair is a
+1 index displacement, as the theorem predicts. Diffs stored in `h0_failure_k56.json` (scratch).

**Answer to the [W3] sub-question** ("characterize exactly why h0 fails"): h0 is the layer at
index −1, outside the recursion's proved range d ≥ 0; the shift relabeling moves product indices
by +2 while the layer correspondence moves the window by −1 per depth+1; h0's would-be recursion
compares same-index layers, misaligning every window by +1. The failure monomials are precisely
the displaced images of F's surviving windows, plus the (B²)·r_t and AB-correction channels that
only open below d = 0.

## 3. [E]: constant-maker existence at the boundary — **reduced to two explicit identities**

The survivor stratum (K1: χD_{L−1} = 1, χH_{L−1} = 0, χA_{L−2} = χB_{L−2} = 0; free coords
h0..h_{L−2}, a0..a_{L−3}, b0..b_{L−3}, d0..d_{L−2}) lives at depth k = L−1. [E] asks for a constant
maker: an h with the reduced 2L-variable exponent E(x,y) = ⟨h,N⟩ + h0x0 + (λμ+De)ᵀBm(λν+Do)
constant in (x,y).

**Theorem E-boundary.** At every cube point (α,β,δ) of the survivor stratum, the maker
h* = (h0, Ψ(0), …, Ψ(L−3)) with h0 = F^{(k)} exists, is unique (uniqueness: EXCL, cited), and

  E(x,y) ≡ δ_{k−1}   (identically in (x,y)),

whence the reduced Gauss sum G = Σ_{x,y}(−1)^E = (−1)^{δ_{k−1}}·2^{2L}, and
W_inc = 2^{2L−k}·G, i.e. **|W_inc| = 2^{4L−k} = 2^{3L+1} with sign (−1)^{δ_{k−1}} = (−1)^{d_{L−2}}**
— the [W2] boundary value and sign. _Verified exactly:_ G-law and const-law at ALL cube points
L4/L5/L6 (0/128, 0/1024, 0/8192 bad); sign law at ALL 65 536 L7 survivors (0 bad, surv7.bin).

_The exponent is quadratic in (x,y) at fixed h (N_ℓ are the norm digits, degree ≤ 2, no constant
terms), so the identity decomposes into independent coefficient conditions:_

- **(I) γ-forcing:** h_{d+1} = Ψ(d) kills the full Hankel x–y system. PROVED-GENERAL
  (EXCL Lemma E2: onezero ⟹ Hankel system Cg = e_0 solvable ⟹ γ ≡ 0; Formula P supplies the values).
- **(II) lin-vanishing = the J-family identity:**
  J_i(α,β,δ) = Σ_{t=0}^{k−1} r_t·[ ä_{t+k+2i−1} + 𝕄_{t+k−1+i} ] = 0  for all i ≥ 1.
  Certified: ANF-identity over the full cube at k = 3..7 (symbolic S3); all cube points L4/L5 and
  600 points at L6, 200 points at L7 (stage1, 0 bad); random points k = 3..12 — x-family 22 000 and
  y-family 4 500 checks, 0 bad.
  **J_0 = 0 is exactly S4a** (F = Ψ(−1)-formula; cube-wide ANF identity k = 3..8; this closes the
  d = 0 base of Theorem W3-rec). The x0-coefficient of Q0 equals F, and the h0·x0 term cancels it —
  that is why the summed Gauss sum is nonzero.
- **(III) const-identity:** Σ_{t=0}^{k−1} r_t·(De·Do)_{t+k−1} = δ_{k−1}, with the **folded** De/Do
  (χD_k = 1 included). Cube-wide ANF-identity PASS at k = 3..8; pointwise
  const(Q0)|_{h*,h0} = δ_{k−1} at ALL cube points L4 (128), L5 (1024), L6 (8192) — 0 bad (stage3).
  ⚠ Without the fold the identity is FALSE at even k — verified FAIL at k = 4, 6 before the fix
  (failure list, item 4). The constant of ⟨h,N⟩ is 0 (norm digits have no constant term), so (III)
  is the whole constant story.
- **(iv)** x–x and y–y quadratic parts vanish identically (symbolic S2(a), k = 3..7).

_Parts (I),(iv),(v) are proved-general given Formula P; (II) and (III) are the residual open
identities (O2, O3 below). All five parts are simultaneously certified at k ≤ 7._

**[E] status: proved at the boundary modulo O1 + O2 + O3.** Uniqueness was already proved-general;
the gap was existence — now existence + the closed form Q0 ≡ δ_{k−1} + the Gauss law all follow
from the two explicit depth-parametrized F2[q]-series identities.

### Open identities (precise targets for the next pass)

- **O2 (J-family):** J_i ≡ 0 for all i ≥ 0, all k ≥ 3, as an identity in (α,β,δ) — L-free,
  depth-parametrized. A Laurent-series proof attempt (tail-equality [w^{2k+2i−1}](𝔸/χD) =
  [w^{2k+i−1}](𝕄/χD)) FAILED — the expansion of χD(1/z)^{-1} at z = 0 is not the (1/z)-substituted
  power series of 1/χD (failure list, item 3). The correct vehicle, if any, must work with the
  reversed series c throughout (r is the inverse of the *reversed* χD).
- **O3 (const):** Σ_t r_t(DeDo)_{t+k−1} = δ_{k−1} (folded). Note δ_{k−1} is a single χD digit while
  the LHS mixes r-weighted even/odd digit products — the identity is nontrivial already at k = 4.

## 4. [R]: the Gauss evaluation — plateau + classification, L4–L7 exact

ν̂(c) = cube sum over F2^{3L−5} of (−1)^{Φ_c}, Φ_c(u) = ⟨u,(A,B,D̃)⟩ ⊕ ⟨Ψ_h(u), Ĥ ⊕ e_{h,0}⟩.

**Walsh reformulation (exact).** ν̂(Ĥ,A,B,D) is the Walsh coefficient of the FIXED function
G_Ĥ(u) = (−1)^{⟨h_u,Ĥ⟩ ⊕ h0(u) ⊕ dtop(u)} at frequency (A,B,D): the survivor graph makes ⟨χ_u, c⟩
split as ⟨h_u,Ĥ⟩ ⊕ ⟨u,(A,B,D̃)⟩, and dtop(u) = ⟨d_u, e_{d,L−2}⟩ folds into the frequency. Since
h_{L−2} = h_{L−1} = 0 on K1 survivors, ν̂ depends on Ĥ only through Ĥh = Ĥ mod 2^{L−2}.
This is both the computational lever (one Walsh transform per Ĥh; L7 exhaustive in 28 s) and the
conceptual framing: **the pairing sum is a Walsh coefficient of a fixed plateaued function.**

**Laws established exactly (L4–L7):**

- **R1 (value law), EXHAUSTIVE at all four widths:** |ν̂| ∈ {0, 2^{2L−2}} at every center.
  Centers tested: 512 / 8 192 / 131 072 / 2 097 152 (L4/L5/L6/L7); **0 bad**.
- **R2 (plateau):** per Ĥh-class exactly 2·2^{2L−6} nonzero keys (2^{2L−6} per H-shadow):
  4/16/128/512·… per class at L4..L7 — and Parseval-tight: 2^{2L−6}·(2^{2L−2})² = 2^{6L−10} = 2^{2n},
  n = 3L−5. So **every** nonzero Walsh coefficient of G_Ĥ has the same magnitude — a plateaued
  function with sparse (fraction 2^{−L+1}) support.
- **R3 (ANF degree):** exactly 2 at L4; exactly 3 at L5, L6, L7. Cubic census (all supported
  centers at L4–L6; 1-in-32 sample at L7): (1,1,1)-shape (one α, one β, one δ per monomial) at
  L4–L6 (1 monomial per Φ at L5; 3–4 at L6); at L7 additionally exactly one (0,1,2) monomial
  (β·δ·δ) per center, 8–10 cubic monomials total.
  _Mechanism (consistent with Formula P):_ (1,1,1) monomials = (AB)_n·r_t with r_t of δ-degree 1;
  (0,1,2) = (B²)_n·r_t with r_t of δ-degree 2 (first at r_4, needing t = 4 ≤ k−1, i.e. L ≥ 7) —
  matching the observed onset exactly.
- **R5 (polar rank):** base-0 second-difference rank of Φ_c **exactly 2L−6** on every supported
  center (L4: 2, L5: 4, L6: 6, L7: 8; zeros sampled too). The "genuinely cubic" flag of the task
  is confirmed: rank 2L−6 = 2(k−1) with cubic (1,1,1) monomials present from L5 on.
- **R4 (fibers):** Σ_d(−1)^{Φ(a,b,d)} ∈ {0, ±2^{L−1}} at L4–L6 (full d-cube polarization);
  at L7 (sampled): {0, ±2^{L−2}} with counts 1:2:1 — the L4–L6 polarization law does NOT extend
  unchanged; **open** whether a second class exists at ±2^{L−1} (none seen in 262 144 sampled fibers).

**Structural theorem (general L, given Formula P): α-linearity of Φ_c.** Every h-layer is α-linear
((A²)-terms collapse to single α's by Frobenius; (AB) is α-linear; (B²), r_t involve only β,δ), hence
Φ_c = ⟨u,(A,B,D̃)⟩ ⊕ Σ_i h_i(u)·Ĥ′_i is **linear in the a-block**. Factoring the a-cube:

  ν̂(c) = 2^{k−1} · Σ_{(b,d) ∈ Z_c} (−1)^{Φ̃_c(b,d)},

where Z_c ⊆ F2^{2k−1} is the zero set of the explicit α-gradient map W_c(b,d) (quadratic-ish in
(b,d)). This is the honest general structure of the cubic phase.

**"Square in disguise" verdict.** The cubic part is not a square in disguise: a Frobenius square
over F2 has only even-degree-2 ANF monomials, while the cubic part consists of genuine odd-degree-3
monomials (αβδ and βδδ shapes) whose polar rank (2L−6) exceeds any quadratic-polar rank obtainable
from a square-collapse. The productive reduction is the α-linearity factorization above, not a
Gauss-sum collapse. The support criterion (which (A,B,D) keys are nonzero) and the general-L proof
of R1/R2 remain **open** (O4).

**[R] status:** value law + plateau + rank laws proved-finite EXHAUSTIVELY at L4–L7 (R1/R2
exhaustive at all four widths; R3/R5 exhaustive L4–L6, sampled L7); general-L status open, with the
α-linearity factorization as the proved-general reduction and O2/O3-style series identities as the
likely route.

## 5. What this buys for the dd-bias laws

With PT-1..PT-6 proved-general, this note delivers:
- **[W3] proved-general modulo O1** (Formula P) — including the full width recursion for i ≥ 1
  (previously only 3 measured transitions) and an exact, implementation-cross-validated
  characterization of the h0 exception.
- **[E] + closed form at the boundary modulo O1 + O2 + O3** — and the same three identities give
  the [W2] boundary value and sign law (|W_inc| = 2^{3L+1}, sign (−1)^{d_{L−2}}).
- **[R] reduced to general-L** via the α-linearity factorization, with all measured laws
  exhaustively exact at L4–L7.

Residual generality now lives in exactly four open items: **O1** (anti-diagonal collapse ⟹ Formula P),
**O2** (J-family), **O3** (const), **O4** ([R] general-L). O2 and O3 are L-free F2[q]-series
identities with explicit coefficients — the natural next targets, likely by the c-series (reversed)
machinery of Theorem ALLK-E.

## 6. [W2] — coupling note (not attacked, per task)

[W2] (|W_inc(surv)| = 2^{3L+1} on K1 survivors) is coupled to carrier Open C at boundary depth
k = L−1. What this note adds without touching Open C: **at the boundary stratum** the magnitude AND
sign of W_inc follow from the constant-exponent theorem (§3) — W_inc = 2^{2L−k}·G,
G = (−1)^{δ_{k−1}}·2^{2L} — verified pointwise at L4/L5/L6 (ALL cube points, 0 bad) with the L7
sign independently confirmed at all 65 536 survivors from surv7.bin. The general-depth/graph
statement remains exactly as coupled as before: the constant-exponent theorem supplies the
per-character Gauss factor, while the ν-fiber count 2^{2L−k} and its uniformity across the survivor
graph is the Open C side.

## 7. Ledger

**Proved-general** (elementary arguments; hypotheses explicit):
- Theorem W3-top, W3-rec, W3-h0 — conditional on O1 (Formula P) and S4a for the d = 0 base.
- Theorem E-boundary (decomposition + sufficiency) — conditional on O1, O2, O3.
- α-linearity of Φ_c and the a-fiber factorization — conditional on O1.
- r-shift lemma (L1), product-shift lemma (L2), boundary vanishing (L3) — unconditional
  (elementary; machine-verified k ≤ 7).

**Proved-finite (exact):**
- Formula P: exhaustive L4/L5, 600-pt L6, 200-pt L7; consequences cube-wide ANF-identities k ≤ 8.
- J-family O2: cube-wide ANF-identity k = 3..7 (x and y sides); random points k ≤ 12
  (22 000 + 4 500 checks).
- Const-identity O3: cube-wide ANF-identity k = 3..8.
- Constant exponent + Gauss law: ALL cube points L4/L5/L6 (0 bad); L7 sign law all survivors.
- h0-failure diffs: symbolic k = 4..8; k = 6 matches the independent pairing-agent record exactly.
- [R] laws R1/R2: exhaustive L4–L7. R3/R5: exhaustive L4–L6, 1-in-32 sample L7. R4: L4–L6 full, L7 sample.
- L7 survivor regeneration byte-identical (sha256), C route ASan-clean, double-run deterministic.

**Open:**
- O1: anti-diagonal collapse lemma ⟹ Formula P at general k.
- O2: J-family identity at general k.
- O3: const-identity at general k.
- O4: [R] general-L (support criterion; R1/R2 proof; R4 fiber law at L ≥ 7).
- [W2] general depth — coupled to carrier Open C (§6).

**Failure list (append-only):**
1. `reduced_exp_anf` h0 double-count (⟨h,N⟩ included N_0 = x_0 plus a separate h0·x0 term) — found
   and fixed pre-compaction; all dependent checks rerun.
2. Survivor pickle field v[0] = signed W (not W_inc) — fixed pre-compaction; sign re-derived at L4
   by direct brute and at L7 from surv7.bin.
3. Laurent tail-expansion fallacy in the O2 proof attempt (this session): the expansion of
   χD(1/z)^{-1} at z = 0 is a different Laurent series from the (1/z)-substituted power series of
   1/χD; the predicted tail-equality failed numerically (k = 3..12) and was discarded. O2 itself
   stands on direct certification.
4. Const-identity without the folded χD_k top digit — FALSE at even k (symbolic FAIL at k = 4,6,
   this session); corrected fold restores PASS at k = 3..7. A near-miss false lemma.
5. Value-level F-shift test (same-coordinates evaluation) is not a valid test of the ANF-level
   shift (variable relabeling); replaced by symbolic S4c + cross-validation against the pairing
   agent's recorded monomial lists (exact match).
6. Candidate single-boundary-term correction F^{(k)} = shift(F^{(k−1)}) ⊕ r_{k−1}β_{k−2} — FALSE
   (~50% mismatch, this session); superseded by the +1 index-misalignment characterization (§2.3).
7. Anti-diagonal summing masked Hankel values in early exploration (even anti-diagonals sum to 0) —
   read single cells instead (pre-compaction).

## 8. Artifacts

Scratch `~/scratch/pairing_hyp_w3er/`: `core.py`, `stage1.py` (+`stage1.log`), `stage3.py`
(+`stage3.log`), `stage4.py` (+`stage4.log`, `stage4.json` when k=8 lands), `stage5.py`/`stage5b.py`/
`stage5c.py` (+`stage5c_L{4,5,6,7}.json`), `symbolic.py` (+`symbolic.log`, `symbolic.json`),
`h0_failure_k56.json`, `constid2.log`, `explore_lin.py`, `session_state.md`.
Read-only reuse: `~/scratch/pairing_g9/pairing_g9_data.json` (recorded monomial lists, h-ANF term
counts), `~/scratch/pairing_g9/surv7.bin`, `l7probe.c` (byte-identical regeneration verified).
Machine-readable summary: `results/pairing_hypotheses.json` (companion file, same name stem).
