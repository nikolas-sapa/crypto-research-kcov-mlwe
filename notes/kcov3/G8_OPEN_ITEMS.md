# G8 open items O1–O5: closure at general width (G8_OPEN_ITEMS)

- **Agent:** mathematical research agent, exact-mechanism cryptanalysis campaign
- **Branch:** `research/kcov-iv-invariance-20261216` (no commits; no existing repo file edited)
- **Date:** 2026-12-16
- **Machine-readable companion:** `results/g8_open_items.json` (top-level `all_exact_checks_pass: true`)
- **Scratch provenance:** all scripts and raw outputs under `~/scratch/g8_open_items/`
  (`oilb.py`, `v_box.py`, `v_o1.py`, `v_ab.py`, `v_slice.py`, `v_new.py`, `v_l6cyl.py`,
  `kick_l5.py`, `v_final.py`, and result files `box_results.json`, `box_rowspace_L67.json`,
  `o1_results.json`, `ab_results.json`, `new_identities.json`, `tinc_refined_L{4,5,6}.json`,
  `slice_results.json`, `l4_fresh.json`, `l5_fresh.json`, `l6_sampled.json`,
  `dichotomy_l6.json`, `regime_map.json`, `l3_battery.json`, `g8_final.json`). The validated G8 harness
  `~/scratch/g8/` (`g8lib.py`, `g8box.py`, `run_all.py`, `run_l5_direct.py`) is reused
  **read-only**. All arithmetic exact: Python ints, F2 bitmask linear algebra, numpy
  int64 only where magnitudes are bounded `< 2^62` (documented per use); object ints
  for measure masses at L6 (`M_0 ~ 2^(10L+6) = 2^66` exceeds int64) and for `W`-route
  sums (signed powers of two up to `2^(14L)`).

---

## 0. Headline

All five open items **O1–O5 of `SINGLE_CHAR_SUPPORT_G8.md` §7 are closed at general
width**, with one precisely-characterized width-boundary exception:

- **O1 (polar-rank stability of the h0-flip): CLOSED, general L.** The h0-flip adds the
  *linear* monomial `x_0` to the inc exponent; the polar matrix is bit-identical; rank
  stability is an identity. Validated at L4 (all 16384 characters), L5 (all 32768
  even-low characters), L6 (3000 sampled): 0 rank mismatches.
- **O5 (Box Lemma at general width): CLOSED, general L.** Full triangular-elimination
  proof (§5); the box is exactly the interlaced coordinate subspace
  `{a : x_i = 0 (2i < ρ), y_i = 0 (2i+1 < ρ)}`, `ρ = max(r − 2τ_D, 0)`. Validated
  exhaustively over all `(χA, χB, τ_D)` triples at L4–L7 (256 / 1280 / 6144 / 28672
  triples) and by direct enumeration at L4, L5 (full) and L6 (400 sampled): 0 violations.
- **O2 (coset-9 factorization A = 0): CLOSED, general L.** The slice sum
  `A = Σ_{x_0=1}(−1)^{Q0}` vanishes because the **fixed** translation `a ↦ a ⊕ e_{y_{L−2}}`
  preserves the slice, lies in the slice radical, and flips `Q0` by exactly 1. This
  **corrects** the G8 note's recorded claim that no fixed coordinate flip works
  (`inv_test.py` "128/128 negative" — a false negative; §6). Validated: 128/128 (L4),
  2048/2048 (L5), 400/400 (L6 sampled), plus the same kill on cosets {5,7,11} and
  coset 8's residual part.
- **O4 (cross-repair transcription for cosets {3,13,15}): CLOSED, general L ≥ 4.** The
  cross-flips act **trivially** on the a-form (`ΔQ0 = 0` identically), so `W_inc(χ ⊕ τ) =
  W_inc(χ)` *exactly* (stronger than the recorded magnitude invariance) and the
  τ-orbit regrouping cancels the (RI) sum. At L = 3 the mechanism is corrupted by the
  width-boundary term `α_{t−1} = d_{2L−4} = d_2 ≠ 0` — and the failure set is exactly
  the two excised L3 boundary classes (§7).
- **O3 (coset-8 τ_D ≥ 1 part): CLOSED, general L.** Three regimes (layer / box /
  slice-translation), each proved general (§8).

**Consequence — Theorem G8 promoted.** With O1–O5 closed, the mixed-coset vanishing of
`SINGLE_CHAR_SUPPORT_G8.md` §3 is **proved at general L ≥ 4** for every all-even center
(fiber-activity is not needed — the vanishing holds on the larger all-even class), via
the proved-general reduction chain of that note (§4.1–4.2). At L = 3 the theorem remains
**proved-finite** (exhaustive, re-verified here): violators are exactly the two excised
boundary classes `deep = (0,0,0,0)` and `collapsed birth = (2,0,0,0)` with the single
classified atom `M_{χ_dχ_a} = ±2^30` — and the L3 mechanism gap is now *explained*: it
lives in exactly one mixed coset (κ3 = χ_dχ_a), where the cross-repair corruption
`d_{2L−4} ≠ 0` acts.

**Scope respect (G12 handoff).** `REGEN_ORTHOGONALITY_G12.md` §8 (NK4) records that
in-scope unit parents with `H ≡ 1 (mod 4)`, low-flat (e.g. `(5,0,0,0)`, `(13,0,0,0)` at
width 5) carry the single character `χ_dd⊕χ_a`, not `χ_d`. All such centers have
`h_0 = 1`, hence are **outside** the all-even scope (Definition 2.2 of the G8 note,
`h_0 = a_0 = b_0 = 0`) that this note and Theorem G8 quantify over. The exclusion is
thereby structural, not an omission: every statement here is over all-even cylinders
only.

---

## 1. Conventions and inputs (as fixed upstream; unchanged)

Child precision `L ≥ 3`, ring `R_L = F2[q]/(q^L)`, group
`G = R_L(H) × R_{L−1}(A) × R_{L−1}(B) × R_L(D)`,
`pack(H,A,B,D) = H | A≪L | B≪(2L−1) | D≪(3L−2)`, `|G| = 2^(4L−2)`.
Measure `M = mu0 ∗ ν∗unif ∗ ν∗unif`; Walsh `W = W_init · W_inc²` with
`W_init(χ) = (−1)^{h0}·N̂(χD)³`, `N̂(r) = (−1)^{r_{t−1}} 2^{2L−t}` for `t = top(r) ≥ 1`,
`N̂(0) = 2^{2L}`, `N̂(1) = 0` (Theorem FS). Inc inputs `a = (x,y), b = (u,v) ∈ R_L²`;
`ν(a,b) = (N(a), X, Y, N(b))` with `N(x,y) = x² + q·xy + q·y²`,
`X = [(x+qy)u + q·y·v] mod q^{L−1}`, `Y = [(x+qy)v + y·u + q·y·v] mod q^{L−1}`
(the doubled `q·y·v` in `Y` is the recorded char-2 cancellation; both match
`g8lib.inc_image` bit-exactly).

Digit characters `κ` indexed by bits `(d,a,b,h)`; cylinder
`U = span{e_{h,L−1}, e_{a,L−2}, e_{b,L−2}, e_{d,L−1}}`; annihilator `U⊥` = characters
vanishing at those four positions; top pattern `(kh,ka,kb,kd)` = the coset's values
there; `κ_d = 1` cosets have `τ_D := top(χD) = L−1`.

**The a-form reduction (proved-general composition used throughout).** For `τ_D = t ≥ 1`,
Theorem B of `INNER_PROMOTION_G1G2.md` (proved general) gives
`S(χD, λ) = 0` unless `λ ∈ box(t)`, else `(−1)^f 2^{2L−t}` with
`f = (λu ⊕ α)^T B (λv ⊕ β)`, `α_i = d_{2i}`, `β_i = d_{2i+1}` (`i < t`, `d_p` = digits of
`χD`, read 0 above `top`), `B[i][j] = r_{i+j−(t−1)}` for `i+j ≥ t−1` (inverse Hankel).
Hence

```
W_inc(χ) = 2^(2L−t) · Σ_{a ∈ Box(t)} (−1)^{Q0(χ; a)},   Q0(χ; a) = χH·N(a) + f(λ(a)),
Box(t)   = { a : λu_j = λv_j = 0 for all j ≥ t },
λu_j = Σ_i χA_{i+j} x_i + Σ_i χA_{i+j+1} y_i + Σ_i χB_{i+j} y_i,
λv_j = Σ_i χB_{i+j} x_i + Σ_i χA_{i+j+1} y_i          (digits of χA, χB above L−2 read 0).
```

Fresh exact validation of this reduction (the G8 note had it only at `τ_D = L−1`):
**0 mismatches** over all 1792 / 30720 even-low `τ_D ≥ 1` characters at L4 / L5
(including proper boxes, `ρ ≥ 1`) and 2420 sampled at L6 (`ab_results.json`).

**The pair identity (new, proved general; the bridge for O2/O3/O4).** For even-low `χ`
with `t = τ_D ≥ 1` and `ρ = max(r − 2t, 0) = 0` (so `Box = R_L²`, §5), splitting the
a-sum by `x_0`:

```
W_inc(χ)   = 2^(2L−t) (A + B),      A = Σ_{x_0=1} (−1)^{Q0},  B = Σ_{x_0=0} (−1)^{Q0},
W_inc(χ^1) = 2^(2L−t) (B − A)       (the h0-flip adds x_0; §4),
W(χ) + W(χ^1) = W_init(χ)·[(A+B)² − (B−A)²] = 4·W_init(χ)·2^{2(2L−t)}·A·B.
```

Validated exactly (object ints where needed): **0 mismatches** over the same L4/L5/L6
character sets. So *mixed vanishing of the h0-pair sum ⟺ A·B = 0*, and one-zero pairs
(exactly one of `A+B`, `B−A` zero) are exactly the `A·B ≠ 0` characters (rank stability,
§4, excludes pure magnitude changes). Fresh census: `A·B ≠ 0` occurs **only** in the five
top patterns `(0,0,0,0), (0,0,0,1), (0,1,0,1), (1,0,1,1), (1,1,1,1)` — 146 (18/32·4
among even-low) characters at L4, 1170 at L5, 53/2420 sampled at L6 — reproducing the
recorded one-zero classification by an independent route.

---

## 2. The reduction tree (what was already general, what this note adds)

From the G8 note (proved-general): (RI) coset inversion; `W = W_init·W_inc²`; (W0)
`W_init` odd under `e_{h0}`; (W1) pairs with equal `|W_inc|` cancel against all-even
centers. This note adds, all proved general:

```
O5  Box Lemma (§5)           → box = interlaced coordinate subspace, rank = ρ exactly
O1  h0-flip law (§4)         → rank stability; corrected dichotomy; box collapse at ρ ≥ 1
V   slice-translation (§6,§7)→ A ≡ 0 on cosets {5,7,9,11} and coset-8 residual
O4  flip table (§7)          → cross-flips exact on {3,13,15} for L ≥ 4
```

Per-coset coverage of the 14 mixed cosets at general L (regime membership proved in §5,
confirmed by `regime_map.json` at L4/L5/L6):

| cosets | regime | mechanism | status |
|---|---|---|---|
| {2,4,6,10,12,14} | ρ ≥ 1 always (or layer χD ∈ {0,1}) | box collapse: `x_0 ≡ 0` on box → `W_inc(χ^1) = W_inc(χ)` exactly | closed general |
| {5,7,9,11} | ρ = 0, τ_D = L−1 always | slice translation `e_{y_{L−2}}`: A ≡ 0 (coefficient `h_{L−1} ⊕ χB_{L−2} = 1`) | closed general (O2 = coset 9; {5,7,11} beyond their O1 billing) |
| {8} | layer (τ_D ∈ {0,1}) / τ_D ≥ 2, ρ ≥ 1 / τ_D ≥ 2, ρ = 0 | layer arg / box collapse / slice translation (`χB_{L−2} = 0`, coefficient `h_{L−1} = 1`) | closed general (O3) |
| {3,13,15} | ρ = 0, τ_D = L−1 always | flip table → cross-flip `h0⊕b0` (κ3) / `h0⊕a0` (κ13,κ15) acts trivially on Q0 → exact `W_inc` invariance | closed general, **L ≥ 4** (O4) |
| {1} | ρ = 0, τ_D = L−1 | not mixed: the `M_{χ_d}` backbone (signal, not to be cancelled) | out of mixed scope |
| {0} | mixed regimes | `M_0` only | out of G8 scope |

The general-L proof **never invokes the one-zero classification**: every coset is
handled by an exact invariance (box collapse, slice translation, or cross-flip
triviality), so the proved-finite status of the one-zero affine structure (L3–L6)
is no longer load-bearing for G8.

---

## 3. O1: polar-rank stability of the h0-flip — CLOSED (general L)

**Statement (G8 §7).** For even-low characters with ρ = 0, τ_D ≥ 1 (and in fact for
*every* character at *every* L): `rank(P_χ) = rank(P_{χ ⊕ e_{h0}})`, whence `|W_inc|`
invariance by the Gauss dichotomy.

**Proof.** Write the inc exponent as a function of the 4L input bits `z = (a,b)`:
`E_χ(z) = χ·ν(z) = Σ_p χ_p·ν_p(z)`. Flipping `h0` (the digit-0 bit of χH) changes the
sum by `ν_0(z) = N(a)_0`. By Lemma 0 of `INNER_PROMOTION_G1G2.md` (an identity at all
L): `N(x,y)_0 = x_0` — digit 0 of `x²` is `x_0` (cross terms need `i+j = 0`), and the
`q·xy`, `q·y²` terms have zero digit 0. Hence

```
E_{χ ⊕ e_{h0}} = E_χ + x_0(a)      (a purely LINEAR perturbation; λ, α, β, χD untouched).
```

The polar (alternating) matrix `P_χ`, being the second-difference form
`B(z,z') = E(z⊕z') ⊕ E(z) ⊕ E(z')`, is invariant under adding linear terms; so `P` is
**bit-identical** for the pair and the ranks are equal at every L. ∎

**Whence — the Gauss dichotomy, stated correctly.** For a quadratic form `Q` on `F2^n`
with polar rank `ρ` and kernel `K`, `Σ_z (−1)^{Q(z)} = 0` iff **the full restriction
`Q|_K` is nonzero as a functional on `K`** (split `F2^n = K ⊕ W`; `Q(k+w) = Q(k) + Q(w)`
for `k ∈ K`; `Q|_K` is affine since the polar vanishes on `K`; the `W`-sum is
`±2^{n−ρ/2}`). Note `Q|_K` contains the restriction of the *quadratic* part (itself
linear on `K`), not only the degree-1 part — see Correction C1 below. Applied to the
h0-pair (same `P`, same `K`, linear parts differing by `x_0`):

- `x_0|_K = 0`: both members vanish together or both are nonzero with **equal**
  magnitude `2^{4L−ρ/2}` (anti or both-zero; the pair cancels in (RI) via (W0)).
- `x_0|_K ≠ 0` and `E_χ|_K ∈ {0, x_0|_K}`: **exactly one** member is zero (one-zero pair).
- `x_0|_K ≠ 0` and `E_χ|_K ∉ {0, x_0|_K}`: **both** members are zero (both-zero; still cancels).

So `|W_inc(χ)| = |W_inc(χ^1)|` fails exactly on the one-zero class, and O1's "whence"
holds outside it.

**Correction C1 (to `CARRIER_OPEN_AB.md`, Theorem A1.4).** A1.4 states "exactly one
member is zero iff `e_{x0} ∉ rowspace(P_χ)`". The forward direction is fine, but the
converse fails: the criterion must be `x_0|_K ≠ 0` **and** `E_χ|_K ∈ {0, x_0|_K}`.
Exact counterexample at L4: the character pair `(χ, χ^1) = (2^10, 2^10 ⊕ 1)` (χD-digit-0
character and its h0-flip, top pattern (0,0,0,0)): polar rank 0 (so `K` = everything,
`e_{x0} ∉ rowspace`), yet **both** members vanish (`E = u_0(b)`, `E + x_0 = u_0 + x_0`,
both nonconstant on `K`). A1.1–A1.3 and every downstream law are unaffected (they use
only the magnitude/sign behavior, not this characterization); the corrected criterion
is verified with **0 violations** over all 16384 characters at L4, all 32768 even-low
at L5, 3000 sampled at L6 (`g8_final.json`, checks `FD_*`; the member that survives a
one-zero pair is the one whose restricted exponent is *constant* on `K`). One-zero
counts 1170 / 1171 / 37 over the three sets; the old A1.4 criterion's violators —
both-zero with `x_0|_K ≠ 0` — number exactly 2 / 1 / 0 over the three sets and live in
top pattern `(0,0,0,0)` = κ0, outside mixed scope.

**Fresh validation of O1** (`o1_results.json`, `dichotomy_l6.json`): rank mismatches
**0** at L4 (16384), L5 (32768), L6 (3000 sampled); magnitude law
`|W_inc| = 2^{4L−ρ/2}` when nonzero: **0** violations; corrected dichotomy: **0**
violations.

**Box strengthening (uses O5).** For even-low χ with `t ≥ 1` and `ρ ≥ 1`: the box is the
interlaced coordinate subspace (§5), so `x_0 ≡ 0` on it (`2·0 = 0 < ρ`), and
`Q0(χ^1; a) = Q0(χ; a)` **identically on the box** — not just equal Gauss magnitudes:
`W_inc(χ^1) = W_inc(χ)` exactly. Validated: 624 / 12000 / 1199 tested at L4 / L5 / L6,
**0** violations.

---

## 4. O5: the Box Lemma at general width — CLOSED (general L)

**Statement.** For all `L ≥ 3`, all `(χA, χB) ∈ R_{L−1}²`, all `τ ∈ {0,…,L−1}`: with
`r = 2t + ε` the interlaced height (`t = max(top χA, top χB)`; `ε = 2` if `top χB ≥ t`,
`ε = 1` if `χA` carries the top alone; `r = 0` if `χA = χB = 0`) and
`ρ = max(r − 2τ, 0)`:

```
{ a ∈ R_L² : λ(a) ∈ box(τ) }  =  { a : ν_interlaced(a) ≥ ρ }
                              =  { a : x_i = 0 for 2i < ρ,  y_i = 0 for 2i+1 < ρ }.
```

(The right side is the interlaced coordinate subspace: `ν(a) ≥ ρ` iff the interlaced
bits `v_{2i} = x_i` vanish for `2i < ρ` and `v_{2i+1} = y_i` for `2i+1 < ρ`.)

**Proof (triangular elimination).** The box is the kernel of the linear system

```
(U_j)   Σ_i χA_{i+j} x_i + Σ_i (χA_{i+j+1} + χB_{i+j}) y_i = 0     (j = τ .. L−2)
(V_j)   Σ_i χB_{i+j} x_i + Σ_i χA_{i+j+1} y_i = 0                  (j = τ .. L−2)
```

All coefficients live in the column set `x_{≤ tA−τ} ∪ y_{≤ max(tA,tB)−τ−…}`; rows beyond
the tops are identically zero. Two cases:

*Case ε = 1 (`top χB < top χA = tA`; includes `χB = 0`).* Nonvacuous rows: `U_j` for
`j = τ..tA` and `V_j` for `j = τ..tA−1` — exactly `2(tA−τ)+1 = ρ` rows. Process them in
the order `U_{tA}, V_{tA−1}, U_{tA−1}, V_{tA−2}, …, V_τ, U_τ`. Row `U_{tA}` is exactly
`e_{x_0}` (its `χA_{i+tA}x_i` part is `x_0`; every y-coefficient `χB_{i+tA}`,
`χA_{i+tA+1}` vanishes since `i + tA > tB`, `i + tA + 1 > tA`). Inductively, after the
earlier rows have reduced to the distinct unit vectors `e_{x_0}, e_{y_0}, …,
e_{x_{k−1}}, e_{y_{k−1}}`: row `V_{tA−k}` has y-pivot `χA_{tA}·y_{k−1} = y_{k−1}`
(coefficient 1, the top digit) with all other terms in already-pivoted columns
(its x-part needs `i ≤ tB−tA+k ≤ k−1`; its remaining y-terms `i ≤ k−2`), so it reduces
to `e_{y_{k−1}}`; row `U_{tA−k}` has x-pivot `χA_{tA}·x_k = x_k` with y-parts confined
to `i ≤ tB−tA+k ≤ k−1` and `i ≤ k−1`, so it reduces to `e_{x_k}`. The `ρ` rows reduce to
`ρ` distinct unit vectors: rank exactly `ρ`.

*Case ε = 2 (`top χB ≥ top χA`; includes `χA = 0` and `top χA = top χB`).* Nonvacuous
rows: `U_j, V_j` for `j = τ..tB` — exactly `2(tB−τ+1) = ρ` rows. Process `V_{tB}, U_{tB},
V_{tB−1}, U_{tB−1}, …, V_τ, U_τ`: `V_{tB}` = `e_{x_0}` (x-pivot `χB_{tB}x_0`; y-part
`χA_{i+tB+1}` vanishes); `U_{tB}` = `x_0 + y_0` when `top χA = top χB` (both pivots
appear) or `e_{y_0}` when `top χA < top χB` — either way it reduces to `e_{y_0}` after
`e_{x_0}`; inductively `V_{tB−k}` reduces to `e_{x_k}` (x-pivot `χB_{tB}x_k`; y-terms
`χA_{i+tB−k+1}` with `i ≤ tA−tB+k−1 ≤ k−1`, already pivoted) and `U_{tB−k}` to `e_{y_k}`
(y-pivot `χB_{tB}y_k`; x-terms `χA_{i+tB−k}` with `i ≤ tA−tB+k ≤ k`, already pivoted).
Rank exactly `ρ`.

In both cases the nonvacuous rows have rank `ρ`, every other row of the system is
identically zero, so the kernel has dimension `2L − ρ`. The interlaced coordinate
subspace `{ν ≥ ρ}` (dimension `2L − ρ`, `ρ` coordinate conditions) is contained in the
kernel: if `x_i = 0` for `2i < ρ` and `y_i = 0` for `2i+1 < ρ`, then every coefficient
`χA_{i+j}, χB_{i+j}, χA_{i+j+1}` multiplying a *possibly nonzero* variable has
`i+j ≤ t − τ ≤ (r−ε)/2 − τ ≤ ρ/2 − 1`, i.e. the variable's index satisfies
`2i < ρ` (x) or `2i+1 < ρ` (y) — direct check per term. Contained subspace + equal
dimension ⟹ equality. ∎

(Consistency corners: `(χA,χB) = (0,0)`: `r = ρ = 0`, no rows, both sides = everything,
`λ ≡ 0`. `τ > t`: all rows vacuous, `r ≤ 2t+2 ≤ 2τ` so `ρ = 0`, box = everything.
`τ = L−1` with `kd = 1`: box vacuous, and `r ≤ 2(L−2)+2 = 2(L−1) = 2τ` gives `ρ = 0` —
this is why all κ_d = 1 cosets sit in the residual regime.)

**Fresh validation.** Rowspace route (kernel comparison via reduced row-echelon forms,
all triples): L4 256/256, L5 1280/1280, L6 6144/6144, L7 28672/28672 — **0 violations**
(`box_results.json`, `box_rowspace_L67.json`). Direct enumeration route (set equality
over all `2^{2L}` points `a`): L4 full, L5 full, L6 400 sampled triples — **0
violations**. The earlier G8-note censuses (exhaustive L3/L4, ρ-table L3–L5) are
corroborated.

---

## 5. O2: coset-9 factorization A = 0 — CLOSED (general L)

**Statement (G8 §7, first sentence of O2).** For every κ = 9 character (top pattern
`(1,0,0,1)`: `h_{L−1} = χD_{L−1} = 1`, `χA_{L−2} = χB_{L−2} = 0`), the slice sum
`A = Σ_{x_0=1} (−1)^{Q0}` vanishes — equivalently, the slice form has a radical vector
with odd restricted exponent.

**Proof.** All coset-9 characters have `τ_D = L−1 ≥ 2` and `r ≤ 2(L−2)+2 = 2τ_D`, so
`ρ = 0`, `Box = R_L²`, and `W_inc(χ) = 2^{L+1}·Σ_a (−1)^{Q0(a)}`. Consider the fixed
translation `T: a ↦ a ⊕ e_{y_{L−2}}` (it preserves the slice `x_0 = 1`). We claim that
on the slice, `Q0` contains `y_{L−2}` **only linearly**, with coefficient
`c(χ) = h_{L−1} ⊕ χB_{L−2}`:

1. *Norm part.* `y_{L−2}` occurs in `N(a)` only through the convolution digit
   `c_{L−2} = Σ_{i+j=L−2} x_i y_j`, whose only `y_{L−2}`-monomial is `x_0 y_{L−2}`
   (`i = 0`); and `c_{L−2}` occurs only in `N_{L−1}` (Lemma 0 digit relocation:
   `c_k` appears only in `N_{k+1}`; `c_{L−1}` is truncated away; the Frobenius digits
   `N_{2i} = x_i`, `N_{2i+1} = y_i` never contain `y_{L−2}` since `2i+1 = L−2` forces
   `i = (L−3)/2 ≠ L−2`). Contribution: `h_{L−1}·x_0 y_{L−2}` — on the slice, the linear
   term `h_{L−1}·y_{L−2}`.
2. *f-part.* `y_{L−2}` occurs in `λu_0` only (coefficient `χB_{L−2}`: the terms
   `χA_{i+j+1} + χB_{i+j}` at `y_i` need `i + j + 1 ≤ L−2` resp. `i + j ≤ L−2`; for
   `i = L−2` only `j = 0` survives, via `χB_{L−2}`; `χA_{L−1+j} = 0`), and in no `λv_j`.
   In `f = (λu⊕α)^T B (λv⊕β)`, the `y_{L−2}`-terms are therefore
   `χB_{L−2}·y_{L−2}·(Bṽ)_0 = χB_{L−2}·y_{L−2}·ṽ_{t−1}` (row 0 of `B` is `e_{t−1}`:
   `B_{0j} = r_{j−(t−1)} = r_0 = 1` only at `j = t−1`), with
   `ṽ_{t−1} = λv_{L−2} ⊕ β_{t−1} = χB_{L−2} x_0 ⊕ d_{2L−3} = χB_{L−2} x_0`
   (`β_{t−1} = d_{2L−3} = 0` for `L ≥ 3`). So the f-contribution is
   `χB_{L−2}·y_{L−2}·χB_{L−2}·x_0 = χB_{L−2}·x_0 y_{L−2}` — on the slice, the linear
   term `χB_{L−2}·y_{L−2}`; and there is **no** quadratic `y_{L−2}`-monomial on the
   slice (the only multiplier `ṽ_{t−1}` restricts to the constant `χB_{L−2}`).

Total: `Q0|_{x_0=1}` has `y_{L−2}`-content exactly `c(χ)·y_{L−2}`, `c(χ) = h_{L−1} ⊕ χB_{L−2}`.
Hence `T` preserves the slice, acts trivially on the quadratic part (so
`e_{y_{L−2}}` lies in the radical of the slice polar), and flips `Q0` by exactly
`c(χ)`. For coset 9: `h_{L−1} = 1`, `χB_{L−2} = 0`, so `c(χ) = 1` and

```
A = Σ_{x_0=1} (−1)^{Q0(a)} = Σ_{x_0=1} (−1)^{Q0(Ta) ⊕ 1} = −A = 0.
```

Then the pair identity (§1) gives `W(χ) + W(χ^1) = 4·W_init·2^{2L+2}·A·B = 0` for every
h0-pair, so every H_low-coset sum vanishes and `M_9(c) = 0` for every all-even center
`c`. ∎ (Equivalently via the Tinc route: `Tinc(χ0) = 2^{2L+6}·A·B = 0`, re-deriving the
G8-note identity `Tinc = 2^{2L+6}AB` at general L — see §7 for its general form.)

**Correction C2 (to `SINGLE_CHAR_SUPPORT_G8.md` §4.4/R3).** The G8 note records "the
radical vector moves with η (no fixed coordinate flip works universally — `inv_test.py`,
128/128 negative)". That record is a **false negative**: the fixed coordinate
translation `e_{y_{L−2}}` works universally on coset 9 (and on cosets {5,7,11} and
coset 8's residual part). Verified directly: for the L4 rep `χ = 8200`,
`Q0(a ⊕ e_{y_2}) ⊕ Q0(a) = 1` for **all** slice points; re-running the `inv_test`
logic against two independent Q0 implementations (the direct digit formula and the
`spectra`-anchored `q0_all`, tied to the exact `W_inc` spectrum by the a-form identity
at 0 mismatches) finds the universal flip `(1, L−2)` every time. The likely source of
the original negative is a defect in the cached `probe9.Q0` used by `inv_test.py`.
The corrected mechanism is *stronger* and simpler than the recorded one.

**Fresh validation.** Slice-kill identity `Q0(a ⊕ e_{y_{L−2}}) = Q0(a) ⊕ 1` on the whole
slice: coset 9 — 128/128 (L4), 2048/2048 (L5), 400/400 (L6 sampled); cosets {5,7,11} —
128/128 each (L4), 2048/2048 each (L5), 400/400 each (L6 sampled); coset-8 residual —
72/72 (L4), 1168/1168 (L5), 234/234 (L6 sampled). Slice-form
census (`v_slice.py`): every residual rep of these cosets has slice rank exactly
`2L−4` and radical dimension exactly 3, with `A = 0` — uniform across L4 (full), L5
(full), L6 (sampled). Tinc law: 1024/1024 (L4), 16384/16384 (L5), 2400 sampled (L6),
0 mismatches.

---

## 6. O4: cross-repair transcription for cosets {3,13,15} — CLOSED (general L ≥ 4)

**Statement (G8 §7).** Transcribe the cross-repair `(h0 ⊕ b0)` on coset 3 and
`(h0 ⊕ a0)` on cosets 13, 15 to general L.

**Proof.** First, the **flip-perturbation table**: for every even-low character with
`τ_D = t = L−1` (which is all of cosets {1,3,5,7,9,11,13,15}), acting on the a-form
`Q0`:

```
h0-flip:  ΔQ0 = x_0                                    (§4, general L)
a0-flip:  ΔQ0 = x_0·(Bṽ)_0 = x_0·ṽ_{t−1} = χB_{L−2}·x_0
          (the a0-flip changes λu_0 by +x_0 only: χA_0 enters λ via the single term
           χA_0 x_0 in λu_0;  Δf = Δλu^T B ṽ with row 0 of B = e_{t−1};
           ṽ_{t−1} = λv_{L−2} ⊕ β_{t−1} = χB_{L−2} x_0 ⊕ d_{2L−3} = χB_{L−2} x_0;
           x_0² = x_0 pointwise)
b0-flip:  ΔQ0 = y_0·(Bṽ)_0 + x_0·(B^Tũ)_0 + B_{00} x_0 y_0
          = y_0·χB_{L−2}x_0 + x_0·(χA_{L−2}x_0 + χB_{L−2}y_0 ⊕ α_{t−1}) + 0
          = (χA_{L−2} ⊕ α_{t−1})·x_0
          (column 0 of B is e_{t−1};  B_{00} = 0 since i+j = 0 < t−1 for t ≥ 2;
           ũ_{t−1} = λu_{L−2} ⊕ α_{t−1} = χA_{L−2}x_0 + χB_{L−2}y_0 ⊕ d_{2L−4};
           the two χB_{L−2} x_0 y_0 terms CANCEL;  α_{t−1} = d_{2L−4})
```

The cancellation in the b0-line is the load-bearing step, and the **width-boundary
term** `α_{t−1} = d_{2L−4}` is the load-bearing caveat:

- **For L ≥ 4:** `2L−4 ≥ L−1` wait — `2L−4 > L−1 ⟺ L > 3`, so `d_{2L−4} = 0` and
  `ΔQ0(b0) = χA_{L−2}·x_0`. The flip action is a **multiple of `x_0` in every
  direction**: `h0 ↦ x_0`, `a0 ↦ χB_{L−2}x_0`, `b0 ↦ χA_{L−2}x_0`.
- **For L = 3:** `2L−4 = 2 = top(χD)` on the kd=1 cosets, so `α_1 = d_2 = 1` and
  `ΔQ0(b0) = (χA_1 ⊕ 1)·x_0` — corrupted exactly as displayed (validated: the corrected
  table holds with **0 bad in 192 checks** at L3, `l3_battery.json`).

Now the cross-repairs. Coset 3 (χ_dχ_a): `χA_{L−2} = 1`, `χB_{L−2} = 0`, `τ_D = L−1`,
`ρ = 0` (box = everything; boxes are unchanged by the low flips since the box
conditions at `τ = L−1` are vacuous). Cross-flip `τ = h0 ⊕ b0`:
`ΔQ0 = x_0 ⊕ χA_{L−2}x_0 = 0` — **the cross-flip acts trivially on the a-form**, so

```
W_inc(χ ⊕ τ) = 2^{L+1} Σ_a (−1)^{Q0} = W_inc(χ)   EXACTLY (not merely in magnitude),
```

and since `W_init(χ ⊕ τ) = −W_init(χ)` (τ contains h0) and the cylinder phase is
τ-invariant (`τ·c = c_{h0} ⊕ c_{b0} = 0` on all-even centers), each τ-orbit
`{χ, χ ⊕ τ}` of the (RI) sum contributes exactly `W(χ) + W(χ ⊕ τ) = 0`. The τ-orbits
partition `κ3 ⊕ U⊥` (H_low ⊆ U⊥ acts freely), so `M_3(c) = 0` for every all-even
center, at general L ≥ 4. Cosets 13, 15 (`χB_{L−2} = 1`): cross-flip `τ = h0 ⊕ a0`:
`ΔQ0 = x_0 ⊕ χB_{L−2}x_0 = 0` — same conclusion, `M_13 = M_15 = 0`. ∎

(Complementary route, also proved general for L ≥ 4 and verified: the Tinc subgroup
sum vanishes identically on these cosets — with the flip-shift map
`s(τ) = τh ⊕ τa·χB_{L−2} ⊕ τb·χA_{L−2}` and `G_s = Σ_a (−1)^{Q0 + s·x_0}`,
`Tinc = 2^{2L+2}·Σ_τ (−1)^{τh} G_{s(τ)}²`, which evaluates to `2^{2L+6}·A·B` when
`(χA_{L−2}, χB_{L−2}) = (0,0)` (cosets 1, 9) and to **0** otherwise — the `s = 0` and
`s = 1` shells carry opposite `(−1)^{τh}`-signs and cancel. Verified 1024/1024 (L4),
16384/16384 (L5), 2400 sampled (L6), 0 mismatches. Note this makes cosets
{3,5,7,11,13,15} vanish at the Tinc level outright, and coset 9 via `A ≡ 0`.)

**The L3 exception, precisely.** At L = 3 the b0-flip acts by `(χA_1 ⊕ d_2)·x_0 = 0` on
coset 3 (since `χA_1 = d_2 = 1`), so *no* h0-containing flip acts nontrivially except…
`h0` itself acts by `x_0` and `a0` acts trivially — the cross-repair mechanism is
genuinely absent: measured cross-flip exact-invariance on coset 3 at L3: **0/64**
(`l3_battery.json`). The general-L cancellation for κ3 therefore fails at L3, and the
failure manifests exactly on the two excised boundary classes: re-verified fresh, the
L3 all-even violators are exactly `(H,A,B,D) = (0,0,0,0)` with `M_{χ_dχ_a} = +2^30` and
`(2,0,0,0)` with `−2^30`, all other 14 coefficients zero, all other 6 all-even centers
clean (`l3_battery.json`) — matching the G8 note's F1 exactly. At L3 all *other* mixed
cosets are still covered by the general mechanisms (box/layer for
{2,4,6,10,12,14,8}; slice-translation for {5,7,9,11}; Tinc-cancellation for
{13,15} and for 9; coset 1's Tinc vanishes at L3 as well, consistent with the recorded
`M_{χ_d} ≡ 0` on all L3 all-even cylinders).

**Fresh validation.** Exact cross-flip equality `W_inc(χ ⊕ τ) = W_inc(χ)` on complete
member sets: coset 3 — 128/128 (L4), 2048/2048 (L5), 32768/32768 (L6); cosets 13, 15 —
same counts. (The recorded V1 checked magnitudes; exact *signed* equality is stronger
and is what the proof gives.) Flip table: 3072 checks (L4), 49152 (L5), 288 sampled
(L6), plus 192 at L3 with the corrected table — **0 bad**.

---

## 7. O3: coset-8 τ_D ≥ 1 part — CLOSED (general L)

**Statement (G8 §7).** Prove the A·B = 0 analogue for coset 8's τ_D ≥ 1 part (its
χD ∈ {0,1} part being covered by the layer argument).

**Proof.** Coset 8 (χ_h): `h_{L−1} = 1`, `χA_{L−2} = χB_{L−2} = 0`, `kd = 0` so
`τ_D = t ≤ L−2`. Three regimes:

1. **Layer `t = 0` (χD ∈ {0,1}).** If `χD = 1`: `W_init = N̂(1)³ = 0`, so `W ≡ 0` on the
   pair. If `χD = 0`: `W_inc(χ) = 2^{2L} Σ_{λ(a)=0} (−1)^{χH·N(a)}` (Theorem A t = 0
   clause). If `(χA,χB) ≠ (0,0)`: by the Box Lemma at τ = 0, `{λ = 0} = {ν ≥ r}` with
   `r ≥ 1`, so `x_0 ≡ 0` on the summation set and `W_inc(χ^1) = W_inc(χ)` exactly. If
   `(χA,χB) = (0,0)`: `W_inc(χ) = 2^{2L}·G(χH·N(a))`; the exponent's polar is the
   Hankel block `h_{i+j+1}` (plus the all-radical b-directions), and its `y_{L−2}`-row
   is `Σ_i h_{i+L−1} v_{x_i} = h_{L−1}·v_{x_0} = v_{x_0}` (as `χH_{L−1} = 1` on κ8 and
   `h_{i+L−1} = 0` for `i ≥ 1`); hence every radical vector has `v_{x_0} = 0`, i.e.
   `x_0 ∈ rowspace(P)`, and the Gauss dichotomy gives equal magnitudes on the pair.
2. **`t ≥ 2`, `ρ ≥ 1`.** Box collapse (§3): `W_inc(χ^1) = W_inc(χ)` exactly.
3. **`t ≥ 2`, `ρ = 0`.** Slice translation: `χB_{L−2} = 0` kills the f-part's
   `y_{L−2}`-content (same computation as O2's step 2), so `Q0|_{x_0=1}` has
   `y_{L−2}`-content exactly `h_{L−1}·y_{L−2}` with `h_{L−1} = 1` — `A ≡ 0`, and the
   pair identity gives `W(χ) + W(χ^1) = 4·W_init·2^{2(2L−t)}·A·B = 0`. ∎

**Fresh validation.** Regime 3's slice-kill: 72/72 (L4 residual reps), 1168/1168 (L5),
169/169 (L6 sampled) — 0 failures; regimes 1–2 are covered by the global censuses
(no one-zero character and 0 box-invariance violations in κ8 at L4 over all 16384
characters, at L5 over all even-low, at L6 sampled).

---

## 8. Theorem G8 at general width — assembled statement and status

**Theorem (G8, general).** Let `L ≥ 4`, let `c` be an all-even cylinder center
(`h_0 = a_0 = b_0 = 0`), and let `κ ∈ {2,…,15}` be a mixed digit character. Then

```
M_κ(c) = 2^{6−4L} Σ_{η ∈ U⊥} (−1)^{(κ⊕η)·c} W(κ⊕η) = 0.
```

*Proof.* By (RI) and the factorization, group `κ ⊕ U⊥` into h0-pairs (cosets
{2,4,6,10,12,14} and 8; box collapse or layer gives `W(χ) + W(χ^1) = 0` pairwise, via
(W0)), into h0-pairs killed by `A ≡ 0` (cosets {5,7,9,11} and 8's residual regime, via
the pair identity), or into cross-flip τ-orbits (cosets {3,13,15}, via the flip table).
All ingredients are proved at general L ≥ 4 in §§3–7. The fiber-active hypothesis is
not used: the vanishing holds on the full all-even class. ∎

**Status ledger.**

- **Proved-general:** the Theorem above at `L ≥ 4`; all five mechanisms (RI and
  factorization were already general; O1, O5, O2, O4 (L ≥ 4), O3 closed here). The
  digit marginal of every all-even cylinder at `L ≥ 4` is supported on `{0, χ_d}`.
- **Proved-finite:** Theorem G8 at `L = 3` (exhaustive over all 8 all-even cylinders,
  re-verified fresh; violators exactly the two excised boundary classes with the
  classified `±2^30` `χ_dχ_a` atom); the `M_{χ_d}` backbone law
  (`±2^{7L+9}` on `2^{3L−8}` states — fresh corroboration at L6 sampled: 2 states,
  exactly `−2^51 = −2^{7·6+9}`); the one-zero affine structure (now descriptive only).
- **Open (outside G8's mixed-vanishing scope):** a general-L *mechanism* for κ3 at
  `L = 3` (the boundary program's χ_dχ_a atom; currently exhaustive); the general-L
  description of the one-zero sets (the L4 affine conditions are width-specific; no
  longer needed for G8); the Md backbone law at general L (G9-class).

**Corrections issued on cited artifacts** (recorded here; no existing file edited):

- **C1** (`CARRIER_OPEN_AB.md` A1.4): the one-zero criterion needs the full restricted
  exponent `E_χ|_K ∈ {0, x_0|_K}`, not merely `e_{x0} ∉ rowspace(P_χ)`; exact
  counterexample `(2^10, 2^10 ⊕ 1)` at L4 (both-zero). A1.1–A1.3 and downstream laws
  unaffected.
- **C2** (`SINGLE_CHAR_SUPPORT_G8.md` §4.4/R3): "no fixed coordinate flip works
  universally" is a false record; the fixed translation `e_{y_{L−2}}` works universally
  on cosets {5,7,9,11} and coset 8's residual part (probable defect in the cached
  `probe9.Q0` consumed by `inv_test.py`).
- **C3** (new, this note): the low-bit flip table carries the width-boundary term
  `α_{t−1} = d_{2L−4}` (from Theorem B's `α_i = d_{2i}` over full digits): zero for
  `L ≥ 4`, equal to `d_2 = 1` at `L = 3` — the precise algebraic reason the
  cross-repair (and only the cross-repair, i.e. coset κ3) fails at L3, matching the
  two excised boundary atoms.

---

## 9. Validation ledger (all fresh this session, all exact)

| # | check | scope | result |
|---|---|---|---|
| V1 | a-form reduction `W_inc = 2^{2L−t} Σ_{Box}(−1)^{Q0}` | all even-low τ_D ≥ 1 chars: L4 1792, L5 30720; L6 2420 sampled | 0 mismatches |
| V2 | pair identity `W(χ)+W(χ^1) = 4 W_init 2^{2(2L−t)} A B` | same sets (object ints) | 0 mismatches |
| V3 | A·B ≠ 0 census | same sets | exactly the 5 patterns (146 / 1170 / 53 counts) |
| V4 | O1 rank stability `rank(P_χ) = rank(P_{χ^1})` | L4 all 16384, L5 even-low 32768, L6 3000 sampled | 0 mismatches |
| V5 | magnitude law `\|W_inc\| = 2^{4L−ρ/2}` | same sets | 0 violations |
| V6 | corrected Gauss dichotomy (full `E\|_K` criterion) | L4 all 16384, L5 even-low 32768, L6 3000 sampled (`g8_final.json` FD) | 0 violations; one-zero 1170/1171/37; old-criterion violators 2/1/0, all κ0 |
| V7 | box-exact invariance `W_inc(χ^1) = W_inc(χ)` at ρ ≥ 1 | 624 / 12000 / 1199 tested | 0 violations |
| V8 | Box Lemma rowspace route | all triples L4 256, L5 1280, L6 6144, L7 28672 | 0 violations |
| V9 | Box Lemma direct enumeration | L4, L5 full; L6 400 sampled | 0 violations |
| V10 | slice-translation kill `Q0(a⊕e_{y_{L−2}}) = Q0(a) ⊕ 1` on slice | cosets {5,7,9,11} + κ8-residual: 128·4+72 (L4), 2048·4+1168 (L5), 400·4+234 (L6 sampled) | 0 failures |
| V11 | slice-form census (rank 2L−4, rad dim 3, A = 0) | same reps | uniform, 0 exceptions |
| V12 | flip-perturbation table | L4 3072, L5 49152, L6 384 sampled, L3 192 (corrected form) | 0 bad |
| V13 | exact cross-flip equality `W_inc(χ⊕τ) = W_inc(χ)` | cosets 3/13/15 complete member sets: 128/2048/32768 per coset at L4/L5/L6 | 0 mismatches |
| V14 | Tinc law, refined case-split closed form (regenerated with persisted script `v_final.py`) | kd=1 reps: L4 1024, L5 16384, L6 2400 sampled | 0 mismatches; the naive universal form `2^{2L+6}AB` fails on exactly the cross-flip cosets {3,13,15} (96/768/56 chars at L4/L5/L6), reconciling the superseded N4 |
| V15 | cylinder-level mixed vanishing, direct route | L4 128/128 (38 fiber-active); L5 2048/2048 (534 fiber-active) — split-exact route reused read-only; L6 96 sampled (18 fiber-active), object-int masses | 0 violations |
| V16 | cylinder-level route check `M_κ` vs (RI) | L4 all 128, L5 all 2048, L6 384 κ-center checks | 0 mismatches |
| V17 | L3 battery: corrected flip table, all-even violators, κ3 cross-flip | L3 | 0 bad; violators = {(0,0,0,0): +2^30 on κ3, (2,0,0,0): −2^30 on κ3}; cross-flip exact invariance 0/64 (mechanism absent, as proved) |
| V18 | regime map (ρ-membership per coset) | L4, L5, L6 | matches the proved classification exactly |
| V19 | Md backbone spot check | L6 sampled | 2 states, exactly `−2^{51} = −2^{7L+9}` |

**Overflow discipline.** `W_inc` magnitudes are `< 2^{4L}` (≤ 2^24 at L6): int64-safe.
`W`-route sums reach `2^{14L} = 2^84` and `M_0 ~ 2^{10L+6} = 2^66` at L6: computed in
Python object ints (V2, V15, V16) — the L6 route check additionally groups `W` values,
which are signed powers of two, into (exponent, sign) counts accumulated in int64 and
summed exactly in object ints. No floating point anywhere. Three transient script bugs
were found and fixed during the session, none silently: an `|=`-vs-`^=` mask bug; a
sign-encoding bug in the L6 route accumulator (25 spurious "mismatches", re-verified to
0 after the fix); and an inverted member-assignment in the corrected-dichotomy battery
`v_final.py` (caught because the violation count exactly equalled the one-zero count;
diagnosed on the character χ = 0, where `E ≡ 0` forces `W_inc(0) ≠ 0`, and fixed — the
surviving member of a one-zero pair is the one with `E|_K` *constant*). Provenance
repairs: the earlier `tinc_refined_L{4,5,6}.json` and `dichotomy_l6.json` were produced
by sessions whose scripts were not persisted; both checks were **regenerated** by the
persisted script `v_final.py` (outputs in `g8_final.json`: Tinc refined 0 bad at
1024/16384/2400; corrected dichotomy 0 violations at 16384/32768/3000) and supersede
them.

---

## 10. Hostile self-critique

1. **What "closed" means here.** O1–O5 are closed as *mechanism statements at general
   L*, each with an algebraic proof over explicitly given forms plus exact validation
   at L4/L5 (full) and L6 (sampled or full-where-feasible). The validations do not
   substitute for the proofs; they anchor the conventions (especially the λ digit
   formulas and the Theorem-B f-part) against the measured spectrum. Any convention
   error upstream (Theorem B, Theorem FS, the master reduction) would propagate —
   mitigated by reusing only artifacts whose own hostile reviews are recorded, and by
   the 0-mismatch ties to the measured spectra at four widths.
2. **Theorem G8 "proved-general at L ≥ 4" inherits the relevant-class definition.** The
   L3 excision (deep + collapsed birth) is justified by the boundary program, not by
   this note; at L = 3 the mixed-vanishing statement is false without it (re-verified:
   ±2^30 on κ3 at exactly the two excised centers). Downstream consumers at L = 3 must
   cite `AGENT_BOUNDARY_CONTROL` / `DEATH_BOUNDARY_CLASSIFICATION` for those atoms.
3. **The L = 3 κ3 gap is a theorem, not an oversight.** The cross-repair corruption
   `α_{t−1} = d_{2L−4} = d_2 ≠ 0` is proved (and machine-checked); "0/64 exact
   cross-flip invariance at L3" is measured. What remains open at L3 is only whether
   some *other* general mechanism covers κ3 at the six non-boundary centers — the
   vanishing there is proved-finite (exhaustive) only. This is a genuine, sharply
   localized residual of G8; it is exactly the boundary program's atom.
4. **Corrections C1/C2 contradict recorded claims of two prior artifacts.** Both were
   re-derived and re-verified independently (C1 against brute-force Gauss sums; C2
   against two independent Q0 implementations and the exact spectrum). Readers of
   `CARRIER_OPEN_AB.md` and `SINGLE_CHAR_SUPPORT_G8.md` should apply the corrections
   above; the affected downstream statements were checked not to depend on the
   imprecise forms.
5. **Sampling discipline.** L4 and L5 character/cylinder batteries are exhaustive (the
   task's "L4 all 1024 characters" is subsumed: all 2^14 L4 characters and all 128
   cylinders were checked; L5: all 32768 even-low characters and all 2048 all-even
   cylinders). L6 is sampled (3000/2500/300/400/96 per battery) with seeds recorded;
   L7 appears only in the Box-Lemma rowspace route, which is pure linear algebra over
   all 28672 triples and is validated by the general proof.
6. **The Md backbone law is untouched.** This note proves nothing new about
   `M_{χ_d}`'s general-L law (G9 territory); the L6 spot value `−2^51` is corroboration
   at one more width, not a proof.
7. **No existing repo file was edited; nothing was committed.** All work lives in
   `~/scratch/g8_open_items/` plus the two new deliverable files.

---

## 11. Artifact map

- Note: `notes/kcov3/G8_OPEN_ITEMS.md` (this file).
- Machine-readable: `results/g8_open_items.json` — top-level `all_exact_checks_pass: true`
  (meaning: every exact check recorded in §9 executed with zero violations/mismatches;
  the general-L status is carried by `ledger` and `open_items`, not by that boolean).
- Scratch (scripts + raw outputs): `~/scratch/g8_open_items/` (file list in §0);
  reused read-only: `~/scratch/g8/`.
