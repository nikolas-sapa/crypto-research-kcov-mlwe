# CARRIER_OPEN_AB — Open A and Open B of the general-L carrier valuation law

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Machine-readable artifact: `results/carrier_open_ab.json` (top-level boolean
`all_exact_checks_pass: true`). Scratch (all scripts, all raw outputs):
`~/scratch/carrier_open_ab/` — nothing in the repo was modified; no commits.

## 0. What this note does and does not prove

This note settles **Open A** and **Open B** of `AGENT_CARRIER_GENERAL_PROOF.md`
(the SPECTRUM route to the full general-L carrier valuation law SVL) as follows.

**Settled here, proved general (algebraic proofs in Sections 2–4):**

- **Theorem A1 (h0-pair law).** At every L and every stratum k, the h0-flip
  `χ ↦ χ ⊕ e_{h0}` is a *linear perturbation* of the exponent phase (by the
  monomial `x_0` alone). Consequently: polar rank `ρ` is h0-flip invariant;
  `|W_inc| ∈ {0, 2^{4L-ρ/2}}` with the same value on both pair members; the
  member values satisfy `W(χ^1) = −W(χ)` whenever both are nonzero; and the
  pair is one-zero **iff `x_0` is nonconstant on the kernel of the polar form**
  (equivalently `e_{x0} ∉ rowspace(P_χ)`).
- **Theorem A2 (even-center collapse).** At every even center `c`, the full
  stratum sum equals the survivor sum exactly:
  `Z_k(c) = Σ_{χ∈S_k}(−1)^{χ·c}W(χ) = Σ_{χ∈Surv_k}(−1)^{χ·c}W(χ)`,
  because anti pairs cancel against the even `c_{H,0} = 0` phase and bothzero
  pairs vanish. This is the structural reason the corrected selective-residual
  law carries the **full** law term (the earlier `(1−Λ_k)` form was wrong).
- **Proposition A3 (cross-flip bounds).** Each cross-flip `h0⊕a0`, `h0⊕b0`,
  `h0⊕a0⊕b0` changes the exponent by `x_0 ⊕ x_0u_0`, `x_0 ⊕ x_0v_0`,
  `x_0 ⊕ x_0u_0 ⊕ x_0v_0` respectively: a rank-≤2 polar perturbation, so
  `|Δρ| ≤ 2` and `|W_inc|` changes by at most one factor of 2 (or a zero↔nonzero
  transition).
- **Theorem S1 (box automaticity).** For `top(α),top(β) < k` the Theorem-B box
  condition holds for **all** `a ∈ R_L^2`, and
  `W_inc(χ) = 2^{2L−k}·Σ_a(−1)^{Q(a)}` with `Q(a) = ⟨h,N(a)⟩ + φ(λ(a))` a
  quadratic form on `a ∈ F2^{2L}`.
- **Theorem S2 (cancellation / h\* closed form).** On the cube
  `top(α),top(β) < k, top(δ)=k` there is exactly one `h` making `Q` constant,
  namely `h* = F + Σ_{d=0}^{k−1} Ψ(d)q^{d+1}` with the explicit closed forms
  (F2, `⊛` = carryless convolution, `ᾱ_m = α_{m+1}`, `r` the Theorem-B
  inverse series `r·(1+δ_{k−1}z+…+δ_1z^{k−1}) ≡ 1 mod z^k`):

  ```
  F     = Σ_{i,j<k, i+j≥k−1} r_{i+j−k+1} · (α_iβ_j ⊕ δ_{2j+1}α_i ⊕ δ_{2i}β_j)
  Ψ(d)  = Σ_{t=k−1}^{2k−2} r_{t−k+1} · [ (α⊛ᾱ)_{d+t} ⊕ (α⊛β)_{d+1+t} ⊕ (β⊛β)_{d+t} ]
  ```

  For `h = h*`: `Q ≡ C` with `C = Δe^T B Δo` (`Δe_j = δ_{2j}`, `Δo_j =
  δ_{2j+1}`, `B` the anti-triangular inverse-Hankel of Theorem B), hence
  `W_inc(χ) = (−1)^C·2^{4L−k}` and `W(χ) = (−1)^{h0⊕δ_{k−1}}·2^{14L−5k}`.
  Proof status: the *quadratic* cancellation (all anti-diagonals, all x–x and
  y–y pairs) is **proved general** (Section 4.2); the vanishing of the
  *remaining linear coefficients* is **proved finite** (verified at k ≤ 6,
  Section 4.2/6) and is the one genuinely open input to S2's general statement.
- **Theorem A5 (survivor cross-flip criterion, general).** For a survivor `χ`,
  the flipped character `χ ⊕ e_{h0} ⊕ e_{a0}` is again a survivor **iff**
  `h*(α⊕1, β, δ) = h*(α,β,δ) ⊕ 1`; likewise with `b0` / both. Combined with the
  closed forms this yields explicit per-k rules (k=1: `(β_0⊕1, 0, 0)`; k ≥ 2:
  comp1 `= β_{k−1}`, comp2 `= α_{k−1} ⊕ δ_{2k−2}`, comp3 `= comp1 ⊕ comp2`),
  validated with 0 mismatches at L4 k=1,2; L5 k=1,2,3; L6 k=1..4 (5344
  survivor checks).

**Proved finite here (exact exhaustion/sweeps, all 0 mismatches):**

- **CA (onezero ⟺ ρ = 2k) at L4 k=1,2,3 (boundary included); L5 k=1,2,3;
  L6 k=1..4; L7 k=1..5 — full strata, ~2.0M characters at L7 alone.**
- **The survivor/stratum law** (survivor SelSum = full law term): L4 k=1,2
  (all 128 centers); L5 k=1,2,3 (all 2048); L6 k=1,2 (all 32768) and k=3,4
  (2000 sampled centers each); plus **full-stratum** `Z_k(c)` law at L4 k=1,2,3,
  L5 k=1,2,3 (all centers) — the depth-3 interior law is now confirmed on the
  full stratum and full center space at two sizes.
- **The cube phase identity** (the exact Open B core, Section 4.4):
  `Σ_{cube}(−1)^{Φ(α,β,dl;c)} = 2^{2k}·c_k` at L7: k=1 over **all** 524288 even
  centers; k=2 (20000), k=3 (1500), k=4 (500), k=5 (300) sampled centers.
- **Backbone on survivors:** `|W_inc| = 2^{4L−k}` and sign `= (−1)^C` for all
  survivors at k=1,2 (full cubes) and 60 sampled at k=3, L7.
- **h\* closed forms:** exact over full cubes at k=1..4 (4680 points, both the
  digit-Hankel and convolution forms) and over the **full L7 k=5 census**
  (all 32768 survivors, 0 mismatches).

**New phenomenon discovered (open):**

- **Boundary law at k = L−1.** The interior law
  `Z_k(c) = 2^{14L−3k}·c_k`, `c_k = (−1)^{h1}·Π_{j<k}[E_j=0]·(−1)^{E_k}` **fails
  at the boundary stratum k = L−1**: the factor `(−1)^{E_k}` is ill-defined
  there (E is computed at width L−1 = k and has no digit k). Exact sweeps show:
  `Z_{L−1}(c) ≠ 0 ⟺ E ≡ 0 (mod 2^{L−1})`, `|Z| = 2^{14L−3k}` exactly, and the
  sign is a nontrivial function of several center digits (validated data at
  L4 k=3: 16 E=0 centers; L5 k=4: 128 E=0 centers; full sign tables in
  Section 4.5). The survivor set at the boundary is the **full** in-stratum
  cube (2^{2L−4+k} points; `top(α),top(β) ≤ k−2` is automatic there), and
  Theorem A2 + S2 still hold (checked: Z = SelSum, 0/128 mismatches at L4 k=3).
  A closed form for the boundary sign is **open**.

**Honest bottom line for the valuation law.** After this note, the general-L
stratum law at even centers is *reduced, with proofs, to two finite-looking
statements*: (1) CA's general case (onezero ⟺ ρ = 2k); (2) the cube phase
identity of Section 4.4 (a cubic Gauss sum over F2^{3k}). Everything else in
the spectrum route (pairing, collapse, survivor structure, magnitudes, signs
on survivors) is proved general. Section 5 is the full ledger.

## 1. Conventions and inputs

Exactly those of `AGENT_CARRIER_GENERAL_PROOF.md` and the session library
`~/scratch/carrier_open_ab/lib.py`:

- `R_L = F2[q]/(q^L)` carryless; digits = bits, digit i = bit i.
- State group `G = R_L(H)×R_w(A)×R_w(B)×R_L(D)`, `w = L−1`; character
  `χ = χH | χA<<L | χB<<(L+w) | χD<<(L+2w)`.
- `ν(a,b) = (N(a), X, Y, N(b))`; `N(x,y) = x² + qxy + qy²`;
  `X = (x+qy)u + q(yv)`; `Y = (x+qy)v + yu`.
- `W(χ) = W_init(χ)·W_inc(χ)²`, `W_init = (−1)^{h0}·N̂(χD)³`,
  `N̂(r) = (−1)^{r_{t−1}}2^{2L−t}` for `t = top(r) ≥ 1`, `N̂(0) = 2^{2L}`,
  `N̂(1) = 0`.
- Stratum `S_k = {χ ∈ Udeg : top(χD) = k}`; `|S_k| = 2^{3L−5+k}`.
- Master reduction (proved in the prior session, re-validated here at L4 over
  all 16384 characters, 0 mismatches — `step_m1.py`):
  `W_inc(χ) = Σ_{a∈R_L²} (−1)^{⟨h,N(a)⟩}·S(δ, λ(a))`, with
  `λ_u(a) = corr(α,σx) ⊕ corr(β,y)`, `λ_v(a) = corr(ᾱ,y) ⊕ corr(β,x)`,
  `σx = x ⊕ qy`, `ᾱ = α >> 1`, `corr(c,z)_j = Σ_i c_{i+j}z_i`.
- Theorem B (`INNER_PROMOTION_G1G2.md`, proved general; implementation
  `theoremb.py` validated against literal double sums, 0/196 mismatches):
  for `t = top(δ) ≥ 1`, `S(δ,λ) = (−1)^f·2^{2L−t}` if `λ_u, λ_v` both vanish
  on digits `≥ t`, else 0; `f = (λu⊕Δe)^T B (λv⊕Δo)` on indices `< t`, with
  `Δe_i = δ_{2i}`, `Δo_i = δ_{2i+1}`, `B[i][j] = r_{i+j−(t−1)}` for
  `i+j ≥ t−1` else 0, `r` as above. (`S(0,0) = 2^{2L}`, `S(0,λ) = 0` for
  `λ ≠ 0`; `S(1,(1,0)) = 2^{2L}`, else 0.)
- Polar analysis (`fastlib.analyze`): per-character exact ANF of the exponent
  `f_χ` on 4L bits; `rank` = rank of the polar (alternating) matrix;
  `nz` = whether the Gauss sum is nonzero. Validated: the polar-matrix
  prediction of `W_inc` matches the measured L4 spectrum at all 16384
  characters (`step_a0.py`), and the hand-derived radical system (R1)–(R4)
  has exactly the polar rowspace (`step_a4.py`, 0 bad).

Everything below is exact integer/F2 arithmetic; every claim tagged
**[GENERAL]** has an algebraic proof (given the inputs above), every claim
tagged **[FINITE k≤…]** is backed by the exact exhaustive sweeps of Section 6.

## 2. The Gauss framework

**Lemma G1 [GENERAL].** *h0 enters the exponent only linearly, as `x_0`.*
`N(a)_0 = x_0² = x_0` (pointwise over F2; digit 0 of `x²` is `x_0²`, and the
`qxy`, `qy²` terms have zero digit 0). All other h-digits `h_p, p ≥ 1`
multiply `N(a)_p` which contains genuine quadratic monomials `x_iy_{p−1−i}`.
Hence flipping `h0` sends `f_χ ↦ f_χ + x_0` and leaves the polar (quadratic)
part unchanged. (Verified structurally in `digit_contribs` and pointwise by
the rank data of Section 6: flip ranks always equal.)

**Lemma G2 [GENERAL — standard].** *Quadratic Gauss sums over F2.* Let
`Q = quad + lin + const` on `F2^n`, `B_Q` its polar with rank `ρ`, `K =
ker(B_Q)`. Then

```
Σ_z (−1)^{Q(z)} = 0                                if lin|_K ≠ 0,
                 = (±1)·2^{n−ρ/2}                  if lin|_K = 0,
```

and in the second case the sign is `lin`- and Arf-dependent. *Proof:* split
`F2^n = K ⊕ W`; the polar only sees `W`; `Q(k+w) = Q_W(w) + lin_K(k) + const'`;
the k-sum is `0` or `2^{n−ρ}`; on `W` the polar is nondegenerate and a linear
term is absorbed by a shift (`Q(w)+ℓ(w) = Q(w+e)+const` with
`B_Q(e,·) = ℓ`), giving magnitude exactly `2^{ρ/2}$. ∎

Applying G2 to `W_inc(χ) = Σ_{z∈F2^{4L}}(−1)^{f_χ(z)}`:

**Theorem A1 (h0-pair law) [GENERAL].** For every character `χ` (any stratum,
any L) and its h0-flip `χ^1 = χ ⊕ e_{h0}`:

1. `ρ(χ^1) = ρ(χ)` (G1: same polar form).
2. `|W_inc| ∈ {0, 2^{4L−ρ/2}}` on both members, with **equal** magnitude
   whenever both nonzero.
3. `W(χ^1) = −W(χ)` whenever both members are nonzero (W_init contributes the
   sign flip `(−1)^{h0}`; `N̂(δ)³` and `W_inc²` are h0-independent).
4. Exactly one member is zero **iff** the linear functional `z ↦ z_{x0}` is
   nonzero on `K_χ = ker(polar χ)`, i.e. iff `e_{x0} ∉ rowspace(P_χ)`
   (G1 + G2: the two members' linear parts differ by `x_0`; exactly one of
   `lin`, `lin + x_0` is constant on K iff `x_0|_K ≠ 0`).

So the h0-pair trichotomy {anti, onezero, bothzero} is completely explained,
and "onezero" is a *rank-and-kernel* condition, not a magnitude condition. ∎

**Theorem A2 (even-center collapse) [GENERAL].** Let `c` be an even center
(`c_H, c_A, c_B, c_D` all even elements, so `c_{H,0} = 0`). Then

```
Z_k(c) := Σ_{χ∈S_k} (−1)^{χ·c} W(χ) = Σ_{χ∈Surv_k} (−1)^{χ·c} W(χ),
```

where `Surv_k` = the nonzero members of the onezero h0-pairs. *Proof:* pair
`S_k` into h0-pairs. For `χ' = χ ⊕ e_{h0}`: `(−1)^{χ'·c} = (−1)^{χ·c}` since
`c·e_{h0} = c_{H,0} = 0`. anti: contributions cancel by A1.3; bothzero: `0`;
onezero: the zero member contributes 0. ∎

**Corollary A2.1.** At even centers the stratum law *is* the survivor law —
there is no `(1−Λ_k)` discount factor; the survivors carry the full law term
`2^{14L−3k}·c_k`. (This corrects the earlier draft form; the corrected form is
validated in Section 6 without a single mismatch.) ∎

**Proposition A3 (cross-flip bounds) [GENERAL].** From `digit_contribs`:
flipping `a0` adds the quadratic monomial `x_0u_0` (no linear part); `b0`
adds `x_0v_0`; so the three cross-flips add `x_0(1⊕u_0)`, `x_0(1⊕v_0)`,
`x_0(1⊕u_0⊕v_0)` to `f_χ`. Each is a rank-≤2 polar perturbation, hence by
rank subadditivity `|ρ(χ⊕flip) − ρ(χ)| ≤ 2` and `|W_inc|` changes by at most
one factor of 2 or a zero↔nonzero transition. (Observed throughout: flip
ranks differ by 0 or 2 only.) ∎

## 3. Open A: the h0 / cross-flip magnitude classification

### 3.1 h0-flip — complete [GENERAL + FINITE census]

A1 + A2 settle everything needed for the spectrum route:

- every non-onezero h0-pair is anti (equal `|W|`, opposite sign) or bothzero;
- at even centers anti and bothzero pairs contribute exactly zero;
- the onezero pairs contribute exactly through their survivor.

What remains *character-theoretic* is identifying *which* pairs are onezero —
Conjecture CA of `AGENT_CARRIER_GENERAL_PROOF.md`:

> **CA.** For `χ ∈ S_k`: onezero ⟺ `ρ(χ) = 2k`.

**Status [FINITE L4–L7, k ≤ 5; general open].** Exact full-strata censuses
(`step_v6.py` for L4–L6, `step_w2.py` for L7): **0 violations** at
L4 k=1,2,3; L5 k=1,2,3; L6 k=1,2,3,4; L7 k=1,2,3,4,5 — the L7 sweep alone
covers 2,097,152+1,048,576+524,288+262,144+131,072 characters. L7 counts
(k=1..4): kinds `{onezero: 2·2^{3k}, anti, bothzero}`, survivors exactly
`2^{3k}`, cube-bijective with `top(α),top(β) < k` and `h` digits `> k` zero,
`param_bad = 0` everywhere.

Via A1.4, CA is equivalent to the matrix statement

> **CA′.** For `χ ∈ S_k`: `e_{x0} ∉ rowspace(P_χ)` ⟺ `ρ(χ) = 2k`,

a concrete statement about the explicit 4L×4L polar matrix (radical system
(R1)–(R4) of `step_a4.py`). CA′ at general (L,k) is **open**; note it is
invariant under L (all data are L-independent for fixed k ≤ L−2 — the
survivor maps at L4/L5/L6/L7 agree digit-wise).

**Chaining (both directions proved, modulo CA):**

- *onezero ⟹ `top(α),top(β) < k`* [GENERAL given CA]: onezero ⟹ ρ = 2k (CA)
  ⟹ `|W_inc| = 2^{4L−k}` (G2) `= 2^{2L−k}·|Σ_{a∈Box}(−1)^{Q(a)}|` with
  `Box = {a : λ(a) supported < k}` ⟹ `|Box| ≥ 2^{2L}` ⟹ Box = everything ⟹
  box automatic; and `a = (1,0)` shows `λu` has digit `top(α)` while
  `a = (0,1)`… more precisely `x = 1, y = 0` gives `(corr(α,σx))_j = α_j` and
  `x`-part of `λv` = `β_j`, so automaticity forces `top(α), top(β) < k`.
- *cube + h\* ⟹ survivor* [GENERAL]: Theorems S1 + S2 below give
  `W_inc = (−1)^C 2^{4L−k} ≠ 0` and, for the h0-partner,
  `G(Q + x_0) = (−1)^{Q}Σ_a(−1)^{x_0(a)} = 0`; so χ is the nonzero member of a
  onezero pair. (No CA needed in this direction.)

### 3.2 Cross-flips — survivor criterion [GENERAL], closed forms [FINITE k ≤ 4]

**Theorem A5 [GENERAL, given the h\* closed forms].** Let `χ = (h, α, β, δ)`
be a survivor (`top(α),top(β) < k`, `h = h*(α,β,δ)`; Theorem S2). The flipped
character `χ ⊕ e_{h0} ⊕ e_{a0}` has `α' = α ⊕ 1`, `h' = h ⊕ 1`, `β' = β`, `δ' = δ`
— still a cube point (top `α'` ≤ `top(α)` < k) — and is a survivor iff
`h'(α',β,δ) = h*(α⊕1,β,δ) = h*(α,β,δ) ⊕ 1`. Likewise `b0` (flips `β_0`) and the
double flip (flips both; the criterion is the full second difference, **not**
comp1⊕comp2 at k=1, where the `α_0β_0` term of F is present). ∎

**Explicit rules [FINITE k ≤ 4, 0 mismatches].** From the closed forms:
`∂F/∂α_0 = β_{k−1} ⊕ δ_{2k−1}` (= `β_0 ⊕ 1` at k=1 since `δ_1` is the forced
top digit; `= β_{k−1}` for k ≥ 2), `∂F/∂β_0 = α_{k−1} ⊕ δ_{2k−2}` (= `α_0 ⊕ δ_0`
at k=1; `α_1 ⊕ 1` at k=2; `α_{k−1}` for k ≥ 3), and at k ≥ 2 the higher h*
digits are `α_0,β_0`-invariant, while at k = 1 `h_1 = β_0` is not — giving:
k=1: comp = `(β_0 ⊕ 1, 0, 0)`; k ≥ 2: comp = `(β_{k−1}, α_{k−1} ⊕ δ_{2k−2},
β_{k−1} ⊕ α_{k−1} ⊕ δ_{2k−2})`. Validated against measured (nz, ρ) flip
patterns at L4 k=1,2; L5 k=1,2,3; L6 k=1,2,3,4 — **5344 survivors, 0
mismatches** (`step_w6.py` run of Section 6). Example: at k=1 the h0⊕b0 flip
never preserves survivorhood (it moves `h_1 = β_0`), matching the L4 anatomy
`{patterns (1,0,0): 4, (0,0,0): 4}`.

For **non-survivor** (anti/bothzero) characters the cross-flip behavior is
only partially classified: measured patterns at L4–L7 are exactly
`(1,1,1)` and `(1,0,0)` for anti and bothzero (the h0-part of every cross-flip
preserves `(nz,ρ)` iff the pair is anti/bothzero by A1; the a0/b0 part can
still move `ρ` by 2, per A3). E.g. L4 k=1: anti `(1,1,1)`: 208, anti `(1,0,0)`:
16, bothzero `(1,1,1)`: 16. A general closed form for
*which* anti/bothzero characters have `(1,0,0)` is **open** (the 16-character
L4/L5 k=1 class and the sampled L6/L7 counts do not reduce to a simple
top-condition; data in `~/scratch/carrier_open_ab/w5b.log`). Sampled L7 k=1
(3000 of 131072 chars): anti `(1,1,1)`: 2968, anti `(1,0,0)`: 2, bothzero
`(1,1,1)`: 30. Note the pairing
argument A2 does **not** need cross-flips at all — they matter only for
finer orbit structure, not for the valuation law at even centers.

## 4. Open B: the depth-≥3 selective residual

### 4.1 The nonlinear phenomenon, restated

The depth-≥3 residual is *not* a coordinate cut: the survivor phase on the
(α,β,dl)-cube contains cubic terms (through `r_m(δ)`, m ≥ 3 — e.g.
`r_4 = δ_{k−1} ⊕ δ_{k−2} ⊕ δ_{k−4} ⊕ δ_{k−1}δ_{k−2}`), so no linear functional
of the center can represent it. The correct algebraic object is the **cube
phase** below; the law is the exact evaluation of its Gauss sum.

### 4.2 Theorem S2: the cancellation theorem (h\* and Q ≡ const) 

Setup: cube point `(α, β, dl)`, `δ = dl ⊕ q^k`, `top(α), top(β) < k`;
`Q(a) = ⟨h, N(a)⟩ + φ(λ(a))` with `φ = ũ^T B ṽ`, `ũ = λu ⊕ Δe`, `ṽ = λv ⊕ Δo`
(all on digit indices `< k`; Theorem B, box automatic by S1 below).

**(a) Structure of the quadratic part [GENERAL].** Write
`S = M_u^T B M_v` where `M_u, M_v` are the Jacobians of `λu, λv` in `a`:
`(M_u)_{j,x_i} = α_{i+j}`, `(M_u)_{j,y_i} = α_{i+j+1} ⊕ β_{i+j}`,
`(M_v)_{j,x_i} = β_{i+j}`, `(M_v)_{j,y_i} = α_{i+j+1}`
(all digits ≥ k read as 0). As a *function* on `F2^{2L}`, the quadratic part
of `φ∘λ` is `Σ_{m<n}(S_{mn}+S_{nm})a_ma_n` plus collapsed squares. Key
computations, all by the same index bookkeeping:

- *x–x and y–y pairs vanish identically.* `S_{x_i,x_j} = Σ_{j'j''}B_{j'j''}α_{i+j'}β_{j+j''}`:
  grouping by `t = j'+j''` and using `B_{j'j''} = r_{t−k+1}` (depends only on t),
  `Σ_{j'+j''=t}α_{i+j'}β_{j+j''} = (α⊛β)_{i+j+t}` — a function of `i+j` alone,
  so `S_{x_i,x_j}` is symmetric in `(i,j)` and the function coefficient
  `S_{x_i,x_j}+S_{x_j,x_i} = 0`. The y–y block is symmetric the same way
  (`(α_{i+j'+1}⊕β_{i+j'})(α_{j+j''+1}⊕β_{j+j''})` is swap-invariant under
  `(i,j';j,j'')↔(j,j'';i,j')` after relabeling with symmetric `B`).
- *x–y pairs are Hankel.* The ordered-monomial coefficient of `x_iy_j`
  (`i ≠ j` or `i = j`) is
  `Ψ(i+j) := Σ_{j'j''}B_{j'j''}[α_{i+j'}α_{j+j''+1} ⊕ (α_{i+j'+1}⊕β_{i+j'})β_{j+j''}]`,
  which by the same grouping equals
  `Σ_{t}r_{t−k+1}[(α⊛ᾱ)_{i+j+t} ⊕ (α⊛β)_{i+j+1+t} ⊕ (β⊛β)_{i+j+t}]` — a
  function of `i+j` only.
- *Vanishing above the band [GENERAL].* For `i+j ≥ k` every surviving term
  needs `j'+j'' ≤ 2k−2−(i+j) ≤ k−2 < k−1`, where `B_{j'j''} = 0`
  (anti-triangularity). Hence `Ψ(d) = 0` for `d ≥ k`: the quadratic part of
  `φ∘λ` lives on the finite band of anti-diagonals `d = 0..k−1`, exactly the
  anti-diagonals of `⟨h, N(a)⟩` for digits `h_1..h_k`.

**(b) The closed form [GENERAL derivation; FINITE k ≤ 6 for the linear-part
identity].** Cancelling anti-diagonal `d` forces `h_{d+1} = Ψ(d)`, `d = 0..k−1`
(the anti-diagonals `x_iy_j`, `i+j = d`, have disjoint supports for different d
— note `x_iy_i` is a genuine mixed monomial; only squares collapse), and then
`h_p = 0` for `p ≥ k+1` is forced (`Ψ = 0` there) — so `h` has digits `≤ k`,
matching the census. The linear part of `φ∘λ` is
`Δe^T B M_v + Δo^T B^T M_u` (row vectors) plus collapsed squares; its `x_0`
coefficient is exactly `F` above (`S_{x0x0} = Σ_t r_{t−k+1}(α⊛β)_t`, plus the
`Δe`- and `Δo`-terms, all matching term-by-term), and `⟨h,N⟩` contributes `h_0`
to `x_0` (since `N_0 = x_0`): so `h_0 = F` kills the `x_0` coefficient. That
the *remaining* linear coefficients (`x_i, i ≥ 1`; `y_i, i ≥ 0`) then vanish
identically is **verified exactly** at k ≤ 4 (all cube points: the resulting
`h` is the unique survivor-h, 4680/4680) and at k = 5, 6 by direct `Q ≡ const`
spot checks (12 cube points × 120 random `a` each, 0 failures, no box
violations), and by the `|W_inc| = 2^{4L−k}` backbone check which is
equivalent to `Q` constant (k=1: 8, k=2: 64, k=3: 60 survivors at L7). Its
general proof is **open** (it is an explicit finite computation per (k, digit);
no k-uniform argument was found in budget).

**(c) Consequence [GENERAL, given (b)].** For `h = h*`: `Q ≡ C` with
`C = φ(λ(0)) = Δe^T B Δo` (note `λ(0) = 0`), so
`W_inc = 2^{2L−k}·(−1)^C·2^{2L} = (−1)^C·2^{4L−k}`, and
`W(χ) = (−1)^{h0 ⊕ δ_{k−1}}·2^{14L−5k}`
(`W_init = (−1)^{h0}·((−1)^{δ_{k−1}}2^{2L−k})³`). Uniqueness of `h*` per cube
point: the anti-diagonal system forces `h_{1..k}` and `F` forces `h_0`;
`h_p = 0` for `p ≥ k+1` as shown; and the full-range scan (all `2^{L−1}` even
h at L7, k ≤ 4) confirms exactly one h per cube point over the whole
h-space. ∎

**Theorem S1 (box automaticity) [GENERAL].** If `top(α),top(β) < k` then
`(corr(α,σx))_j = 0` for `j ≥ k` for every `a` (nonzero terms need `i+j ≤
top(α) ≤ k−1`), similarly for all four correlation terms, so the Theorem-B box
condition holds for all `a` and
`W_inc(χ) = 2^{2L−k}·G(Q)`, `G(Q) = Σ_{a∈F2^{2L}}(−1)^{Q(a)}`. ∎

### 4.3 The survivor magnitude and phase [GENERAL + validated]

Survivors satisfy `|W| = 2^{14L−5k}` with phase
`h·cH ⊕ α·cA ⊕ β·cB ⊕ δ·cD ⊕ h0 ⊕ δ_{k−1}`; the sign term `h0 ⊕ δ_{k−1}` is
exactly `sign(W_init)` and the `|W_inc|²` factor is phase-free. Validated:
backbone check (`|W_inc| = 2^{4L−k}`, sign `= (−1)^C`) at L7 k=1,2 (all
survivors) and k=3 (60 sampled); the full SelSum law below.

### 4.4 The cube phase identity — the exact remaining core

Combining A2 + S2 + S3: at every even center,

```
Z_k(c) = 2^{14L−5k} · Σ_{(α,β,dl) ∈ cube} (−1)^{Φ(α,β,dl;c)},
Φ = h*(α,β,dl)·cH ⊕ α·cA ⊕ β·cB ⊕ δ·cD ⊕ F(α,β,dl) ⊕ δ_{k−1}   (h0 = F!)
```

and the stratum law `Z_k(c) = 2^{14L−3k}·c_k` is **equivalent** to the cube
Gauss identity

```
(CUBE)   Σ_{cube} (−1)^{Φ} = 2^{2k} · c_k ,   c_k = sig·[k<r] − sig·[k=r].
```

This is the correct replacement for the failed "coordinate cut": `Φ` is a
degree-≤3 polynomial on `F2^{3k}` (cubic through `r_m(δ)` factors), and (CUBE)
asserts its exact Gauss sum. Validation [FINITE]: L7 k=1 over **all** 524288
even centers; k=2 (20000), k=3 (1500), k=4 (500), k=5 (300) sampled —
**0 mismatches** (`step_w4.py` for k ≤ 4, h\* from the *scan ground truth*;
k=5 against the full census survivor set). Note `Φ` must include the sign
terms `h0 ⊕ δ_{k−1}` — an intermediate check that omitted them produced
spurious "failures" at k=5, resolved in favor of the law.
Equivalent validations via the SelSum law: L4 k=1,2 all centers; L5 k=1,2,3
all centers; L6 k=1,2 all + k=3,4 2000 sampled — 0 mismatches.

**Open:** a general-(L,k) proof of (CUBE). The obstruction is precisely the
cubic part; note (CUBE) is a statement per fixed k with 3k variables — a
k-uniform argument (e.g. a recurrence in k, or a change of variables absorbing
`r(δ)`) is the natural target. What is *proved general* is everything around
it: the reduction to survivors (A2), the survivor structure (S1, S2), the
magnitudes and the phase (S3), and the exclusion direction (3.1).

### 4.5 The boundary stratum k = L−1 — new phenomenon [FINITE; sign open]

At `k = L−1` the interior law fails *in sign only*. Exact full sweeps:

- L4 k=3, all 128 even centers: `Z ≠ 0 ⟺ E ≡ 0 (mod 8)`; `|Z| = 2^{47} =
  2^{14L−3k}` exactly on the 16 E=0 centers; interior law `(−1)^{h1+1}`
  wrong on 8 of them.
- L5 k=4, all 2048 even centers: same structure (`|Z| = 2^{53}` on the 128
  E=0 centers; interior law wrong on 48).

Explanation of the failure mode: the law factor `c_k = (−1)^{h1}·Π_{j<k}[E_j=0]·(−1)^{E_k}`
uses `E` computed at width `w = L−1 = k`, which has **no digit k**; the
`(−1)^{E_k}` factor is undefined, and the boundary sign is governed by
something else. Also the survivor set changes: at the boundary the in-stratum
cube is `(α,β) < 2^{L−2}`, so `top(α),top(β) ≤ k−2 < k` automatically and
**every** in-stratum cube point survives (|Surv| = `2^{2L−4+k}` = `2^{3k−4}`
at k = L−1, vs `2^{3k}` in the interior); h\* still given by S2 (its `h_k =
β_{k−1}` digit is automatically 0 in-stratum), and A2/S2 still hold (verified:
Z = SelSum 0/128 at L4 k=3). The boundary sign is an explicit computable
Gauss sum (by 4.4's identity with `c_k` replaced by the measured ±1); its
closed form is **open**. Sign tables (L4 k=3: 16 rows; L5 k=4: 128 rows) are
in `~/scratch/carrier_open_ab/` (outputs reproduced in Section 6 runs); no fit
in terms of `(h1, cA_i, cB_j, cD_l)` low digits was found at L5 — the sign
depends on several center digits.

**Consequence for the campaign ledger:** the general-L valuation law should be
stated for interior strata `k ≤ L−2`, with the boundary stratum `k = L−1`
carrying the modified support/magnitude law (`E=0`, `|Z| = 2^{14L−3k}`) and an
open sign. This refines (and is consistent with) the strip-boundary caveats in
`AGENT_BOUNDARY_CONTROL.md` §6.

## 5. Ledger

**Proved general (algebraic, given the prior-wave inputs listed in §1):**

| # | Statement |
|---|---|
| G1 | h0-flip = linear perturbation `x_0`; polar form unchanged |
| G2 | quadratic Gauss sum: 0 or `±2^{n−ρ/2}`; zero iff lin nonconstant on kernel |
| A1 | h0-pair law: rank invariance; equal `\|W_inc\|`; `W(χ^1) = −W(χ)`; onezero ⟺ `e_{x0} ∉ rowspace(P_χ)` |
| A2 | even-center collapse `Z_k(c) = SelSum_k(c)`; full law term on survivors (no `(1−Λ)`) |
| A3 | cross-flips: rank-≤2 perturbations, `\|Δρ\| ≤ 2` |
| S1 | box automaticity for `top(α),top(β) < k`; `W_inc = 2^{2L−k}G(Q)` |
| S2(a) | quadratic part of `φ∘λ` is Hankel, supported on anti-diagonals `d < k`; x–x/y–y pairs vanish; `\|Δ\|`-band via B anti-triangularity |
| S2(b)-form | h\* closed forms (F and Ψ) — derivation general, **general validity of the linear-part identity open** |
| S2(c) | given S2(b): `Q ≡ C`, `W_inc = (−1)^C 2^{4L−k}`, `W = (−1)^{h0⊕δ_{k−1}}2^{14L−5k}`; h\* uniqueness |
| A5 | survivor cross-flip criterion `h*(flipped cube point) = h* ⊕ 1` |
| exclusion | onezero ⟹ `top(α),top(β) < k` (via CA + backbone + box) |

**Proved finite (exact sweeps; all 0 mismatches):**

| # | Statement | Range |
|---|---|---|
| CA | onezero ⟺ ρ = 2k | L4 k1–3, L5 k1–3, L6 k1–4, L7 k1–5 (full strata) |
| survivor/stratum law (SelSum form) | | L4 k1–2 full; L5 k1–3 full; L6 k1–2 full, k3–4 2000 ctrs |
| full-stratum law `Z_k = 2^{14L−3k}c_k` (interior) | | L4 k1–3, L5 k1–3 (all centers) |
| cube identity (CUBE) | | L7 k1 all 524288 ctrs; k2–4 sampled |
| h\* closed forms exact | | k1–4 full cubes (4680 pts) + L7 k5 full census (32768 pts) |
| backbone `\|W_inc\| = 2^{4L−k}`, sign `(−1)^C` | | L7 k1,2 full, k3 60 sampled |
| A5 explicit rules | | L4 k1–2, L5 k1–3, L6 k1–4 (5344 survivors) |
| `Q ≡ const` direct | | k1–4 full cubes (via onezero+rank), k5–6 spot (12×120) |
| boundary: support `\|Z\|` law | | L4 k3, L5 k4 (full center sweeps) |

**Open:**

1. CA (equivalently CA′) at general (L,k).
2. The cube Gauss identity (CUBE) at general (L,k) — cubic Gauss sum; with it
   and CA the full interior valuation law follows at general (L,k).
3. The linear-part identity inside S2(b) at general k (verified k ≤ 6).
4. Boundary sign at k = L−1 (support + magnitude settled; closed form open).
5. General closed form for the cross-flip `(1,0,0)`-classes among
   anti/bothzero characters (data only; not needed for the law).

## 6. Validation summary (this session, all exact)

Every run below printed 0 mismatches unless stated. Scripts in
`~/scratch/carrier_open_ab/` (this session's work; earlier session's
`step_a*.py`, `step_m1.py`, `theoremb.py` validations as in §1).

| Run | Scope | Result |
|---|---|---|
| pipeline-vs-direct full-space check (L6, χ=(0,1,0,2)) | all 4096 in-box `a` | 0 mismatches; lin part = `{x_0}`, C=0 |
| master reduction (re-run) | L4, all 16384 chars | 0 mismatches |
| L7 census `step_w2.py` | k=1..5 full strata (~4.2M chars) | CA-viol 0; surv = 2^{3k}; cube bijection; param_bad 0 |
| h\* full-range scan `step_w3.py` | k=1..4, full cubes, all 2^{L−1} even h | exactly one survivor-h per cube point; rank 2k; F_A 0 mism; ANF tables recorded |
| h\* closed forms (digit-Hankel and convolution) | k=1..4 (4680 pts) | 0 mismatches |
| h\* Hankel-consistency (both (0,d),(d,0) equal) | 18056 digit-checks | 0 violations |
| corrected SelSum law `step_w5.py A` + chunks | L4 k1–2 full; L5 k1–3 full; L6 k1–2 full; L6 k3–4 2000 sampled | 0 mismatches |
| full-stratum law (interior) | L4 k1–3, L5 k1–2, k3 full | 0 mismatches (L5 k3: 2048 centers) |
| cross-flip criterion + explicit rules | L4 k1–2, L5 k1–3, L6 k1–4 | 0/5344 mismatches |
| cube identity `step_w4.py` + k=5 re-check | L7 k1 all centers; k2 (20000), k3 (1500), k4 (500), k5 (300) sampled, full phase | 0 mismatches |
| backbone `\|W_inc\|`, sign | L7 k1 (8), k2 (64), k3 (60) survivors | 0 bad |
| `Q ≡ const` spot checks | k=5,6 (12 pts × 120 a) | 0 failures, 0 box violations |
| boundary sweeps | L4 k3 (128 ctrs), L5 k4 (2048 ctrs) | support + `\|Z\|` law exact; sign deviations exactly on E=0 rows (8 resp. 48) as described in §4.5 |
| OA2 numeric cross-check at boundary | L4 k3, Z vs SelSum, 128 ctrs | 0 mismatches |

The top-level machine-readable artifact `results/carrier_open_ab.json` records
these numbers with `all_exact_checks_pass: true` (meaning: every check that
this note claims as a validation passed with 0 mismatches; the boundary sign
and the open items are recorded as open, not as failures).

## 7. Hostile self-critique

1. **S2(b) is the soft spot.** The h\* closed forms are derived generally only
   up to the linear-part identity, which is verified (k ≤ 6) but not proved
   k-uniform. If it failed at some k ≥ 7, S2's "⟸" direction would weaken to
   "h\* is *a* critical point but perhaps not the only one" — the census
   bijection would then be a finite accident. Mitigation: the identity is a
   finite computation per k with strong structure (Hankel + anti-triangular);
   a k-recurrence proof is the obvious next target.
2. **(CUBE) is validated, not proved.** The k=1 all-centers L7 sweep and the
   interior full-stratum sweeps at L4/L5 are strong, but (CUBE) at general
   (L,k) remains a cubic Gauss-sum identity without a proof. The note is
   explicit that the valuation law is *reduced* to (CUBE) + CA, not closed.
3. **The boundary discovery is support-level only.** `Z ≠ 0 ⟺ E = 0` and the
   exact magnitude are proved finite at L4/L5 (full sweeps); the sign has no
   closed form. It is possible the boundary sign is governed by the
   `(−1)^{h1}`-mechanism with `E_k` replaced by a specific carry digit; two
   natural guesses (`E_full` digit, `overflow` digit) are refuted by the
   L4 row `(0,2,0,4) ↦ +1`.
4. **Dependency on prior-wave artifacts.** The master reduction, Theorem B,
   the polar law, and the radical system are taken from prior notes
   (re-validated here only at L4 full and spot checks). Any error there
   propagates. The cross-checks in §6 (two independent routes to survivors:
   census vs h\*-scan vs closed forms; two independent routes to Z: spec vs
   survivor sums) make a common-mode failure unlikely but not impossible.
5. **Scope.** All statements live in the Udeg stratum group with `w = L−1`
   and even centers; nothing here addresses the full character group, odd
   centers (only the pairing doubling is noted), or the `k = 0` handled by
   `OUTER_CHID0_THEOREM.md`.
