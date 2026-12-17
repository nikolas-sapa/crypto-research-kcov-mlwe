# PAIRING_THEOREM_G9 — the dd digit-bias pairing theorem: reduction proved-general, magnitude/Ĥ layer conditional, promotion gap precisely stated

**Gap target:** O1 of `DD_BIAS_LAW_G9.md` — the general pairing theorem explaining
why the dd digit bias obeys `|Md| = 2^(7L+9)` uniformly on its support and why the
`(sign, magnitude)` table is a function of `Ĥ = H mod 2^(L−2)` alone. Also the last
blocker on G15's H3 hypothesis.

**Status.** The pairing **reduction** is proved-general and unconditional: at every
`L ≥ 4` and every even canonical center, `Md` collapses exactly to a ±1 Gauss-type
sum over the `(a,b,d)`-cube, `Md(c) = 2^(5L+11)·ν̂(c)`, with all bookkeeping signs
closed in form. The **magnitude law** `|Md| = 2^(7L+9)` and the **Ĥ-only table**
follow from that reduction plus two bounded structural hypotheses on the
constant-maker graph `[E]+[W2]`, `[R]`, `[W3]` (§3) — each of which is now exactly
verified at L = 4, 5, 6 (full) and L = 7 (sampled, 13 312 centers / 208 support
states), but is **not** proved at general L. **O1 is therefore partially closed:**
the mechanism is reduced to four precisely stated L-independent identities in the
boundary stratum `k = L−1` — the exact stratum where CARRIER_ALLK's hypothesis
`L ≥ k+2` fails (§3). Everything is exact integer arithmetic; 47/47 checks pass
(`results/pairing_theorem_g9.json`, top-level `all_exact_checks_pass: true`).

**Machine-readable companion:** `results/pairing_theorem_g9.json` (generated from
`~/scratch/pairing_g9/pairing_g9_data.json` by `~/scratch/pairing_g9/make_results.py`).

---

## 0. Conventions, inputs, certification basis

All conventions follow `SINGLE_CHAR_SUPPORT_G8.md`, `DD_BIAS_LAW_G9.md`,
`REGEN_ORTHOGONALITY_G12.md`: `R_L = F2[q]/q^L`, `q = 2`; state `S = (H,A,B,D)`,
`H,D ∈ R_L`, `A,B ∈ R_{L−1}`; `pack(H,A,B,D,L) = H | A<<L | B<<(2L−1) | D<<(3L−2)`;
`|G| = 2^(4L−2)`; inner product `⟨χ, x⟩ = parity(χ & x)`; `M = mu0∗ν∗ν`,
`W = W_init·W_inc²`, `W_init = (−1)^{h0}·N̂(χD)³`, `N̂(r) = (−1)^{r_{t−1}}·2^(2L−t)`
for `t = top(r) ≥ 1`, `N̂(0) = 2^(2L)`, `N̂(1) = 0`. Digit character `κ = 1` is `χ_d`;
`Md = M_{κ=1}(c)` = the 16-element digit-marginal average over
`U = span{e_{h,L−1}, e_{a,L−2}, e_{b,L−2}, e_{d,L−1}}`:

```text
Md(c) = Σ_{j<16} (−1)^{parity(j·1)} · M[c ⊕ u_pack(j)].
```

The **κ1 coset** `K1 = {χ : χD_{L−1} = 1, χH_{L−1} = 0, χA_{L−2} = 0, χB_{L−2} = 0}`,
`|K1| = 2^(4L−6)`; its free coordinates are `h0..h_{L−2}, a0..a_{L−3}, b0..b_{L−3},
d0..d_{L−2}`. `h0`-pairs `{χ, χ^1}` with `χ^1 = χ ⊕ e_{h0}` partition `K1`.
Even canonical center: `h0 = a0 = b0 = 0`, `H < 2^(L−1)`, `A,B < 2^(L−2)`,
`D < 2^(L−1)` (the **corrected** L6 census box of §4.1; G9's published L6 census
used `A,B < 2^3` and silently excluded digit `L−3`).

**Certified inputs (reused read-only):** `~/scratch/g9/measure{4,5,6}.pkl`
(certification table in `DD_BIAS_LAW_G9.md` §0), `~/scratch/g9/w6.bin` (full L6
W-spectrum, interleaved lo/hi int64 pairs — lo read unsigned, hi signed),
`~/scratch/g9/g9lib.py`. L7 never had a certified full measure; it is validated
through the exact C probe `~/scratch/pairing_g9/l7probe.c` (`gcc -O2`; separate
ASan build clean; double-run determinism confirmed by `diff` of two full runs;
all arithmetic `int32`/`int64`/`__int128` with explicit overflow guards — the
`acc` bound `2^22·2^86 < 2^126` is checked by divisibility and range assertions).

**Scope: `L ≥ 4`.** The L3 degenerate regime (`DD_BIAS_LAW_G9.md` Theorem G9.4) is
untouched here.

---

## 1. The pairing reduction — proved-general, unconditional unless flagged

Throughout, `c = (H,A,B,D)` is an even canonical center and `L ≥ 4`.

### PT-1 (digit-marginal reduction to K1). *PROVED-GENERAL.*

```text
Md(c) = 2^(6−4L) · Σ_{χ ∈ K1} (−1)^{⟨χ,c⟩} · W(χ).                     (PT-1)
```

*Proof.* Insert the Fourier inversion `M(x) = 2^{−(4L−2)} Σ_χ W(χ)(−1)^{⟨χ,x⟩}`
into the 16-term digit marginal. The inner factor is
`Σ_{u∈U}(−1)^{⟨u, e_{d,L−1}⟩}·(−1)^{⟨χ,u⟩}` — a product of four two-term sums over
the generators of `U`, equal to `16·[χ ∈ K1]` (the `e_{d,L−1}` generator forces
`χ_{d,L−1} = 1`, the other three force `χ_{h,L−1} = χ_{a,L−2} = χ_{b,L−2} = 0`).
So `Md(c) = 2^{−(4L−2)}·16·Σ_{χ∈K1}(−1)^{⟨χ,c⟩}W(χ)`. ∎

### PT-2 (W_init on K1). *PROVED-GENERAL, unconditional.*

On `K1`, `top(χD) = L−1` and `χD_{t−1} = χD_{L−2} =: d_{L−2}(χ)`, so

```text
W_init(χ) = (−1)^{h0(χ) ⊕ d_{L−2}(χ)} · 2^(3L+3)      (pointwise, exact).
```

*Proof.* `N̂(χD) = (−1)^{χD_{L−2}}·2^(2L−(L−1)) = (−1)^{d_{L−2}}·2^(L+1)`; cube. ∎

### PT-3 (h0-pair cancellation). *PROVED-GENERAL on K1 (cited mechanism); verified full-space L4–L7.*

For every `h0`-pair `{χ, χ^1} ⊂ K1` with **both** members alive (`W_inc ≠ 0`):
`W(χ) + W(χ^1) = 0`.

*Proof.* `W_init` is exactly `h0`-odd (PT-2). For `W_inc`: by `G8_OPEN_ITEMS.md` §3
(O1, closed at general L), flipping `h0` perturbs the inc exponent by the **purely
linear** term `x_0(a) = a_0` (Lemma 0 of `INNER_PROMOTION_G1G2.md`: digit 0 of
`x²` is `x_0`), leaving the polar matrix `P_χ` bit-identical. For pairs of polar
rank `ρ ≥ 1`, the box strengthening (same section, proved-general for even-low
`χ` with `τ_D ≥ 1` — and every `χ ∈ K1` has `τ_D = L−1 ≥ 1`) gives
`Q0(χ^1; a) = Q0(χ; a)` **identically on the box** (because `x_0 ≡ 0` on the box),
whence `W_inc(χ^1) = W_inc(χ)` **exactly**, and the pair sum is
`W_init(χ)W_inc(χ)²·(1 + (−1)) = 0`. At `ρ = 0` the corrected dichotomy (Correction
C1 there) leaves only the one-zero case (one member alive) and the both-zero case
(both sums vanish, since a nonconstant `E` at `ρ = 0` is affine-nonconstant and its
`h0`-shift stays affine); both-zero pairs contribute 0. ∎

*Finite verification:* explicit enumeration of **all** `h0`-pairs on K1 — L4:
384/384 both-alive pairs cancel (0 bad); L5: 7168/7168; L6: 122 880/122 880
(`L{5,6}_h0pair_cancellation`); L7: structurally, via the C probe's pair-summed
`Md` route + exact zero count `2^(3L−5)` (§4.5).

### PT-4 (survivor sign; magnitude modulo one constant). *PROVED-GENERAL (sign), conditional ([W2]) for the magnitude.*

Let `S ⊂ K1` be the **one-zero survivor set**: for each `h0`-pair with exactly one
alive member, its alive member. Then, unconditionally:

```text
sign(W(χ)) = (−1)^{h0(χ) ⊕ d_{L−2}(χ)}   for χ ∈ S        (W_inc² > 0),
|W(χ)| = 2^(3L+3)·|W_inc(χ)|².
```

**[W2] (boundary magnitude).** `|W_inc(χ)| = 2^(3L+1)` for every `χ ∈ S` — i.e.
`|W| = 2^(9L+5)` on `S`. Exactly verified: L4 (128/128), L5 (1024/1024),
L6 (8192/8192, from `w6.bin`), L7 (65 536/65 536, hard-asserted in the C probe,
`rc = 2` abort on any violation). Not proved at general L (§3).

### PT-5 (the pairing assembly). *PROVED-GENERAL given PT-3.*

Combining PT-1–PT-4: both-alive pairs cancel (PT-3), both-zero pairs contribute
nothing, so for every even canonical center `c`:

```text
Md(c) = 2^(6−4L) · Σ_{χ∈S} (−1)^{⟨χ,c⟩} W(χ)
      = 2^(5L+11) · ν̂(c),
ν̂(c) := Σ_{χ∈S} (−1)^{⟨χ,c⟩} · (−1)^{h0(χ) ⊕ d_{L−2}(χ)}.               (PT-5)
```

`S` is **c-independent** (it is a property of `W` on `K1`). Verified exactly: L4
all 512 even canonical centers, L5 all 8192, L6 all 131 072 corrected-box centers
(0 mismatches each; `L{4,5,6}_assembly`).

### PT-6 (J closed form). *PROVED-GENERAL, unconditional.*

```text
J(y) := Σ_{χ∈K1} (−1)^{⟨χ,y⟩} W_init(χ)
      = 2^(7L−3) · (−1)^{y_{d,L−1}} · [y ∈ Ê],
Ê := { y : y_{h,0}=1; y_{h,i}=0 (1≤i≤L−2); y_{a,i}=y_{b,i}=0 (0≤i≤L−3);
       y_{d,i}=0 (0≤i≤L−3); y_{d,L−2}=1 },
|Ê| = 16;  free coordinates y_{h,L−1}, y_{a,L−2}, y_{b,L−2}, y_{d,L−1}.
```

*Proof.* The sum factorizes over K1's `4L−6` free coordinates: each contributes
`0` or `2`; the fixed bits contribute `(−1)^{y_{d,L−1}}` (from `χD_{L−1} = 1`) and
the phase `(−1)^{h0 ⊕ d_{L−2}}` contributes the constraints `y_{h,0} = 1`,
`y_{d,L−2} = 1`. Nonvanishing iff all `4L−10` remaining linear coefficients vanish,
which is exactly `y ∈ Ê`; magnitude `2^(3L+3)·2^(4L−6) = 2^(7L−3)`. ∎ Verified
over the **full** `2^(4L−2)`-element space at L4 and L5 (0 mismatches; the `Ê`
support is exactly 16 points with the stated values).

---

## 2. The two laws as corollaries — the conditional layer

### PT-7 (cube graph and the phase). *Graph: uniqueness proved-general, existence [E] verified-finite; phase formula general given the graph.*

The **constant-maker classification**: `χ ∈ S` iff the a-form `Q0(χ; ·)` is constant
on its box (rank 0 and zero linear part; corrected criterion C1 of
`G8_OPEN_ITEMS.md` §3). Writing each survivor as `χ(u) = (u; Ψ(u))` with
`u = (a_{0..L−3}, b_{0..L−3}, d_{0..L−2}) ∈ F2^(3L−5)` the cube coordinates:

- **Uniqueness — PROVED-GENERAL** (mechanism of `G8_OPEN_ITEMS`/`CARRIER_ALLK`
  §3.2): if `χ, χ′` are both constant-makers at the same cube point, then
  `g = χ ⊕ χ′` satisfies `⟨g, N⟩ = 0` identically, forcing `g = 0`. Hence `S` is a
  graph over the cube wherever it is defined.
- **[E] (existence) — verified-finite L4–L7:** `S` contains exactly one survivor
  for **every** cube point: `|S| = 2^(3L−5)` with all `2^(3L−5)` cube points hit
  (L4: 128, L5: 1024, L6: 8192, L7: 65 536 — 0 exceptions,
  `L{4,5,6,7}_survivor_cube_graph`).
- Given the graph, PT-5 becomes a cube sum:

```text
ν̂(c) = Σ_{u ∈ F2^(3L−5)} (−1)^{Φ_c(u)},
Φ_c(u) = ⟨u, (A, B, D ⊕ e_{d,L−2})⟩ ⊕ ⟨Ψ_h(u), H ⊕ e_{h,0}⟩,             (Φ)
```

  where `Ψ_h(u)` is Ψ's h-field part and `Ψ(u)_0 ⊕ ⟨u_d, e_{d,L−2}⟩` has been
  folded into the displayed linear terms (`h0(χ) = Ψ(u)_0`).

### PT-8 (Ĥ-only table). *Conditional on [W3]; [W3] verified-finite L4–L7.*

**[W3] (top-bit vanishing).** `Ψ(u)_{h,L−2} = 0` for every cube point `u` (and
`Ψ(u)_{h,L−1} = 0` automatically, K1). Verified: **zero exceptions** across all
cube points at L4, L5, L6, L7 (the `cube_graph` checks count these bits: 0).

Given [W3], `⟨Ψ_h(u), H ⊕ e_{h,0}⟩` depends on `H` only through
`Ĥ = H mod 2^(L−2)`, so `Φ_c` — hence `ν̂(c)`, hence the entire `(sign, magnitude)`
table over `(A,B,D)` — **is a function of `Ĥ` alone**. This proves
`DD_BIAS_LAW_G9.md` Theorem G9.1(d) conditional on [W3]. Finite verification of
the table property itself (independently of [W3]): L4: 8/8, L5: 64/64, L6: 512/512
(all Ĥ-pairs in the full canonical boxes), L7: 48/48 (sampled) — value-exact,
`L{4,5,6,7}_Hhat_invariance`.

### PT-9 (magnitude law). *Proved-finite L4–L7; general form conditional on [E]+[W2]+[R].*

**[R] (Gauss-rank law).** At every even canonical center `c`, the cube sum has the
Gauss evaluation shape `|ν̂(c)| ∈ {0, 2^(2L−2)}`.

Exactly verified on every supported even canonical center: L4 16/16, L5 128/128,
L6 1024/1024, L7 208/208 (sampled) — and the assembly identity (PT-5) additionally
verified at **all** L4/L5/L6 canonical centers including zeros. The measured
mechanism at those widths: `Φ_c` has ANF degree exactly 2 at L4 and **exactly 3**
at L5 and L6 (so it is *not* a quadratic form for `L ≥ 5` — see §7.4), yet its
base-0 second-difference (polar) matrix has rank **exactly `2L−6`**
(2, 4, 6 at L4/L5/L6; 100% of supported centers), giving

```text
|ν̂(c)| = 2^((3L−5) − (L−3)) = 2^(2L−2)     on the support,
```

the magnitude `2^(n − r/2)` of a rank-`r` Gauss sum over `n = 3L−5` variables. The
support criterion (when the sum vanishes) is **not** identified — only the
magnitude on the support is.

Given [E], [W2], [R]: `|Md(c)| = 2^(5L+11)·2^(2L−2) = 2^(7L+9)` on the support —
`DD_BIAS_LAW_G9.md` Theorem G9.1(c). As a finite fact: zero exceptions at L4–L7
(`L{4,5,6}_magnitude_law`, `L7_magnitude_law`).

---

## 3. The promotion statement (exact residual gap for O1)

The pairing theorem at general `(v, L)` closes if the following four
L-independent identities are proved (each is exactly verified at L = 4, 5, 6, 7;
none is proved at general L):

- **[E]** (existence): for every cube point `u ∈ F2^(3L−5)` the constant-maker
  `χ*(u)` exists — equivalently, the one-zero survivor set `S ⊂ K1` is a graph over
  the full cube. (Uniqueness is already proved-general.)
- **[W2]** (boundary magnitude): `|W_inc(χ)| = 2^(3L+1)` for every survivor `χ ∈ S`.
- **[R]** (rank law): `|Σ_u (−1)^{Φ_c(u)}| ∈ {0, 2^(2L−2)}` at every even canonical
  center; empirically via polar rank `2L−6` of the (possibly cubic) phase.
- **[W3]** (top-bit vanishing): `Ψ(u)_{h,L−2} = 0` for all `u`.

**Positioning inside CARRIER_ALLK.** The survivor stratum is the `k = L−1` depth:
`|W_inc(surv)| = 2^(3L+1) = 2^(4L−k)` matches Theorem ALLK-D's closed form exactly
at `k = L−1` — but ALLK-D's hypothesis `L ≥ k+2` **fails precisely at `k = L−1`**,
and the ALLK backbone `B_k` additionally fixes `χH = h0 + q`, while `K1` carries
**general** `χH` (this is CARRIER_ALLK's Open C territory: the S2-type identity
"h\* existence + closed form at non-forced cube points", reduced there to three
named identities at general `k`). So O1's residual gap is exactly CARRIER_ALLK's
Open C instantiated at the boundary depth `k = L−1` on the κ1 coset, plus the two
phenomenological laws [R], [W3] which the ALLK framework does not currently state.
No smaller formulation is claimed: [E] alone does not give the constant (that is
[W2]), and [E]+[W2] alone do not give the Gauss evaluation (that is [R]).

---

## 4. New finite laws recorded this session (all exact; feeds O2–O6)

### 4.1 Corrected support law (corrects G9.1(a)'s L6 census box)

G9's published L6 census used `A,B < 2^3`, silently excluding digit `L−3` of `A,B`.
On the corrected box (`A,B < 2^(L−2)`) the even-H L6 support is **1024 = 2^(3L−8)
exactly** — restoring G8's backbone count at L6 (the "count gap" of `DD_BIAS_LAW_G9.md`
§5 was a census-box artifact, not a law failure). Digit law, verified L4/L5 (full
censuses), L6 (full corrected box), L7 (sampled 208/208):

```text
a0 = b0 = 0;  A, B < 2^(L−2)   (support digits at positions 1..L−3 only);
D = 4·D′ with d_{L−1} = 0;
(D, sign) is a function of (Ĥ, A, B)   — 0 multi-D classes
(L4: 8 classes, L5: 64, L6: 512, L7: 160 sampled).
```

### 4.2 Corrected σ6 (corrects G9.1(e)'s L6 row)

On the corrected box, the L6 sign law needs two new degree-2 terms in digit `L−3`:

```text
σ6c = σ6 ⊕ a3·b1 ⊕ a1·b3
```

with `σ6` the recorded 12-term ANF. Verified 1024/1024 at L6 (`L6_sigma6_corrected_anf`);
σ4, σ5 re-verified on their (uncorrected = correct) boxes, 0 bad. The correction is
**load-bearing**: at L7, the O4 recursion `d5 = σ6 ⊕ h1` fails on exactly the `a3/b3`
states if the old σ6 is used, and passes with σ6c (§4.4).

### 4.3 Ψ width recursion (new structural law; feeds O2)

The constant-maker's h-components `h_i^L = Ψ(u)_i` satisfy, for **every** `i ≥ 1`
and every audited transition:

```text
h_i^L = shift(h_{i−1}^{L−1})     (each variable index +1 in the (a,b,d)-cube)
```

— verified exactly at L4→L5 (4/4), L5→L6 (5/5), L6→L7 (6/6)
(`psi_width_recursion_L4toL6_bits>=1`, `L7_width_recursion_bits>=1`).
The `i = 0` recursion **fails**: `h0^L ≠ shift(h0^{L−1})` at L5→L6 and L6→L7
(recorded exactly in the JSON: `L7_h0_recursion_fails`, with full missing/extra
monomial lists; e.g. at L7 the shift of `h0^6` misses `b2`-type terms and carries
7 spurious monomials). `h0^L` ANF term counts: 3, 7, 13, 23 at L4, L5, L6, L7 —
no closed form claimed (O2 open); `h0^4 = a1 ⊕ a1b1 ⊕ b1d2`,
`h1^4 = a0`, `h2^4 = 0`, and `Ψ(u)_{h,i} = 0` for `i ≥ L−2` at all four widths
([W3] finite side).

### 4.4 Cascade digits and O4 at the new width (feeds O3/O4)

```text
d2 = a1;   d3 = h1a1 ⊕ b1 ⊕ a1b1;   d4 = σ5 ⊕ h1   (recorded deg-3 ANF);
d5 = σ6c ⊕ h1      (NEW: verified 0/208 supported states at L7)
```

(`L7_cascade_d2_d3_d4`, `L7_O4_recursion_d5=sigma6c^h1`, `L6_cascade_d2_d3`,
`L6_O4_recursion_d4=sigma5^h1`.) The recursion `f_L = d_{L−2} = σ_{L−1} ⊕ h1` is
now exact at L5, L6, L7 — still no general algebraic proof (O4 open).

### 4.5 G9.2 level law at L7 (new width for the profile law)

Over the full κ1 coset at L7 (`2^22` characters, exact C census): levels
`|W_inc| = 2^(3L+1−j)` with counts `2^(3L−5+j)` for `j = 0..L−2`
(`2^22 × 65536, 2^21 × 131072, …, 2^17 × 2097152`), zeros exactly `2^(3L−5) = 65536`
— one per one-zero pair. Consistent with G9.2's W-levels
`2^(9L+5−2j)` via `|W| = 2^(3L+3)|W_inc|²` (`L7_level_law_G9.2`).

### 4.6 Odd-H subsequences at L7 (feeds O5)

Exact values at L7 (`l7probe`, deterministic; `L7_odd_*` checks):

- Unit parents: `(1,0,0,2^(L−2)) ↦ +(2^(L−1)−1)·2^(7L+8)` = `63·2^57`;
  `(33,0,0,2^(L−2)) ↦ +(2^(L−1)−3)·2^(7L+8)` = `61·2^57` — both extend.
- Flat family `H ≡ 5 (mod 8)` at `(H,0,0,0)`, `H ∈ {5,13,21,29}`:
  `Md = 5·2^(7L+9)·(−1)^{(H−5)/8}` (signs `+,−,+,−`) — extends.
- `H ≡ 3 (mod 4)` rows: `(3,0,0,0) ↦ +2^(7L+9)`, `(7,0,0,0) ↦ −2^(7L+9)`,
  `(3,0,4,16) ↦ +2^(7L+9)`, `(3,4,0,8) ↦ +2^(7L+9)`, and **`(7,4,0,24) ↦ 0`**.
  Two corrections to any small-width extrapolation: at L7 the `H≡3` magnitudes are
  exactly `2^(7L+9)` (coefficient 1 — the `·2^(7L+8)` scaling seen at L5/L6 does
  not persist; note `(3,0,0,0)` at L7 is a plain `2^(7L+9)` value, not `2^(7L+8)`-scaled),
  and the L6 non-fa class `(H,4,B,24)`, `H ∈ {7,15,23,31}`, does **not** persist.
  General odd-H law remains open (O5).

### 4.7 O7 resolved (κ=8 vs NK4) — normalization/width mismatch, not an error

Raw κ=8 marginals re-verified exactly: at L5 they sit inside NK4's quoted
`2^50..2^55` range (e.g. `(1,0,0,8) ↦ 7·2^52·… = 63050394783186944 = 1.75·2^55`,
`(9,0,0,8) ↦ 1.125·2^53`, `(1,0,4,8) ↦ 1.25·2^55`, `(1,0,0,0) ↦ 1.75·2^55`,
`(5,0,0,0) ↦ 0`); the G9 note's L6 values `15·2^62` at `(1,0,0,16)` and `77·2^57`
at `(17,0,0,16)` are **width-6** values. NK4 quoted width-5 numbers; there is no
normalization discrepancy. O7 **closed** (as a mis-scoped comparison).

---

## 5. Ledger (O1–O7 after this note)

**Proved-general (new this note).**
1. PT-1, PT-2, PT-6: reduction to K1, `W_init` closed form on K1, `J` closed form
   with `|Ê| = 16` — unconditional, two-line exact algebra.
2. PT-3: `h0`-pair cancellation on K1 — general via `G8_OPEN_ITEMS` O1 (linear
   perturbation + box strengthening), full-space finite verification L4–L6.
3. PT-4 sign half: `sign(W) = (−1)^{h0⊕d_{L−2}}` on survivors — unconditional.
4. PT-7 uniqueness half: the constant-maker is unique wherever it exists —
   unconditional (inherited mechanism, re-derived).
5. PT-5: the assembly `Md = 2^(5L+11)·ν̂` — general given PT-3 (cited).

**Proved-finite (exact, this session; widths as stated).**
1. [E] existence of the constant-maker at all cube points: L4–L7 (128, 1024, 8192,
   65 536; graph checks 0 bad).
2. [W2] `|W_inc| = 2^(3L+1)` on survivors: L4–L7 (hard C assertion at L7).
3. [R] Gauss evaluation `|ν̂| ∈ {0, 2^(2L−2)}` with polar rank `2L−6`: every
   supported even canonical center at L4 (16), L5 (128), L6 (1024), L7 (208).
4. [W3] `Ψ(u)_{h,L−2} = 0`: all cube points L4–L7.
5. Magnitude law `|Md| = 2^(7L+9)`: L4–L7 (L4: 16, L5: 128, L6: 1024, L7: 208).
6. Ĥ-table property: L4–L7 (8, 64, 512, 48 pairs).
7. Corrected support law incl. `2^(3L−8)` count at L6; corrected σ6c; Ψ width
   recursion (bits ≥ 1) at all three transitions; `d5 = σ6c ⊕ h1`; L7 level law;
   odd-H L7 table; O7 values.

**Open.**
- **O1 residual** = the promotion statement §3 ([E], [W2], [R], [W3] at general L);
  equivalently CARRIER_ALLK Open C at the boundary depth `k = L−1` on the κ1 coset
  plus [R], [W3].
- **O2** (closed `σ_L`): advanced — the σ-complexity is localized in `h0^L` (bits
  ≥ 1 of Ψ recurse cleanly); `h0^L` has no closed form and no clean recursion
  (term counts 3, 7, 13, 23; exact ANFs recorded at L4–L7). Still open.
- **O3** (cascade digits `i ≥ 6`): `d5` now closed; `d_i, i ≥ 6` open.
- **O4** (algebraic proof of `f_L = σ_{L−1} ⊕ h1`): verified L5–L7 (with corrected
  σ6); no general proof. Open.
- **O5** (general odd-H law): extended to L7 (§4.6) with two extrapolation
  corrections recorded; general form open.
- **O6** (digit-support generality): strengthened — exact at L4/L5/L6-corrected
  (count `2^(3L−8)` restored) and L7-sampled. General proof still open (it is
  implied by [E]+[W3]-type statements but not by anything proved-general here).
- **O7**: **closed** — width-5 vs width-6 values; no normalization discrepancy.

---

## 6. Validation ledger (47 checks, all exact, 0 failures)

Generated by `~/scratch/pairing_g9/stageW.py` (single script; writes
`pairing_g9_data.json`). Highlights (bad/tested):

| check | bad/tested | scope |
|---|---|---|
| `L5_h0pair_cancellation` | 0/7168 | all both-alive h0-pairs, full space |
| `L6_h0pair_cancellation` | 0/122880 | all both-alive h0-pairs, full space (w6.bin) |
| `L4_survivor_magnitude/sign/cube_graph` | 0/128 each | full K1, measure4 |
| `L4_assembly` | 0/512 | all even canonical centers |
| `L4_magnitude_law` / `_support_law` / `_sigma_anf` | 0/16 each | support |
| `L4_J_closed_form` | 0/16384 | full space |
| `L4_phase_magnitude` | 0/16 | Φ_c deg-2, rank 2, \|ν̂\| = 2^6 |
| `L4_Hhat_invariance` | 0/8 | value-exact pairs |
| `L5_*` (same battery) | 0 (1024 surv / 8192 assembly / 128 support / 262144 J / rank 4 / 64 pairs) | |
| `L6_survivor_*` (from w6.bin) | 0/8192 | full K1 at L6 |
| `L6_assembly` | 0/131072 | corrected box, FWHT ν̂ (int64-safe: \|ν̂\| ≤ 2^13) |
| `L6_magnitude_law` / `_support_law` | 0/1024 | support = exactly `2^(3L−8)` = 1024 |
| `L6_sigma6_corrected_anf` | 0/1024 | σ6c (14-term ANF) |
| `L6_cascade_d2_d3`, `L6_O4_recursion_d4` | 0/1024 | |
| `L6_phase_magnitude` | 0/1024 | Φ_c deg-3, rank 6, \|ν̂\| = 2^10 |
| `L6_Hhat_invariance` | 0/512 | |
| `psi_width_recursion_L4toL6_bits>=1` | 0/9 | all i ≥ 1, both transitions |
| `L7_survivors` | 0/65536 | graph + sign(W_inc) = (−1)^{d_{L−2}} |
| `L7_width_recursion_bits>=1` | 0/6 | vs recomputed L6 ANFs |
| `L7_magnitude_law` | 0/208 | 13312 sampled centers |
| `L7_cascade_d2_d3_d4`, `L7_O4_recursion_d5` | 0/208 | with corrected σ6c |
| `L7_support_law_sampled` | 0/208 | incl. bounds A,B < 2^(L−2) |
| `L7_Hhat_invariance` | 0/48 | |
| `L7_level_law_G9.2` | 0/6 | levels + zero count exact |
| `L7_odd_unit_parents` / `_flat_family` / `_H3_rows` | 0/2, 0/4, 0/5 | §4.6 values |
| `O7_kappa8_L5_raw_in_NK4_range`, `_L6_recorded_values` | 0/5, 0/2 | §4.7 |

Determinism/exactness controls: the L7 C probe was run twice on identical inputs
with `diff`-identical outputs; a separate ASan build is clean; all Python
arithmetic is arbitrary-precision integers; the only `numpy` use (L6 FWHT and
w6.bin decoding) carries explicit `< 2^62` bounds (|ν̂| ≤ 2^13). The earlier
session's stageF normalization bug (double shift) and this session's stageV/stageW
sign double-count were both caught by the checks above and fixed before the final
run; the recorded L4/L5/L6 assembly figures come from the **fixed** pipeline.

---

## 7. Hostile self-critique

1. **"You did not prove the pairing theorem — you relabeled it."** Partly true and
   stated as such: O1 is *partially* closed. What is genuinely new and general is
   the reduction chain PT-1..PT-6 (which was not written down anywhere before: G9
   had only the factorization `W = W_init·W_inc²` and finite censuses) and the
   precise localization of the remainder to four L-independent identities in the
   `k = L−1` boundary stratum. The magnitude law itself remains proved-finite.
2. **"PT-3 leans on a citation you did not re-derive."** The box strengthening and
   the linear-perturbation argument are cited from `G8_OPEN_ITEMS.md` §3 (closed
   general-L there, with its own validation ledger V1–V14). I verified the
   *consequence* (full pair cancellation) exhaustively at L4–L6 and structurally at
   L7. If that citation is defective, PT-5 inherits the defect — but the finite
   verification would then be the only support, and it is exhaustive at L4–L6.
3. **"[R] is measured, not proved — the 'Gauss' language is decorative."** At L5
   and L6 the phase is genuinely **cubic** (ANF degree 3), so the evaluation is
   *not* a textbook quadratic Gauss sum; the recorded rank `2L−6` is the rank of
   the base-0 second-difference matrix, and the identity `|ν̂| = 2^(n−r/2)` at that
   rank is an empirical regularity (100% of 1168 supported centers across L4–L6,
   208 at L7). I flag this as the weakest link: the general mechanism could involve
   a cubic-Gauss or derivative-localization argument not yet formulated.
4. **"The h0^L recursion failure undermines the Ψ story."** It is recorded, not
   hidden (§4.3, full monomial lists in the JSON). The bits ≥ 1 recursion is exact
   at all three transitions; the h0-component carries the σ_L complexity (O2). Any
   future "closed σ_L" must explain why bits ≥ 1 recurse but bit 0 does not.
5. **"L7 is a sample; your support-law claims at L7 are extrapolated."** Yes: 208
   supported states out of 13 312 sampled canonical centers (208 (H,A,B)-classes ×
   all 64 D values, `Ĥ ∈ {0,2,6,10}` × {0,32} blocks). All L7 law statements are
   labeled sampled. No L7 generality is claimed anywhere.
6. **"Your 'corrected box' rewrite of G9's L6 census changes published numbers."**
   It does, and §4.1 says so explicitly: G9's L6 support count 256 was an artifact
   of `A,B < 2^3`; the corrected count is `2^(3L−8)` = 1024, which *restores* G8's
   backbone count. G9's magnitude/sign/law statements are unaffected (they were
   verified within the smaller box, and re-verified here on the full box).
7. **"sign(W_inc) = (−1)^{d_{L−2}} on survivors is used but never proved."** It is
   not used in any proved-general chain — it is recorded as a finite observation
   (L7, 65 536/65 536). The proved-general sign statement is `sign(W) =
   (−1)^{h0⊕d_{L−2}}` (PT-4), which needs only `W_inc² > 0`.
8. **Scope:** everything here is about `κ = 1` (`χ_d`) at `L ≥ 4`, even canonical
   centers, with the odd-H families recorded as data (§4.6). No claim is made for
   mixed digit characters `κ ≥ 2` (those are G8's closed territory), for `v`-dependence
   beyond the recorded odd-H tables, or for L3.

---

## 8. Artifact map

- `~/scratch/pairing_g9/stageW.py` — single-script generator of every number in
  `results/pairing_theorem_g9.json` (writes `pairing_g9_data.json` first).
- `~/scratch/pairing_g9/l7probe.c` (+ `l7probe`, `l7probe_asan`) — exact L7 probe
  (`gcc -O2`; ASan clean; double-run `diff`-identical; `__int128` guards).
- `~/scratch/pairing_g9/surv_L{4,5,6}.pkl`, `surv7.bin`, `psi7_anf.pkl` — survivor
  sets and Ψ ANFs (L4–L7).
- `~/scratch/pairing_g9/l7_out{1,2,B,C}.txt`, `l7_odd.txt`, `centers7*.txt`,
  `odd_centers7.txt` — L7 raw outputs and center lists (provenance §6.5).
- Certified read-only inputs: `~/scratch/g9/measure{4,5,6}.pkl`, `w6.bin`,
  `g9lib.py`.
- `~/scratch/pairing_g9/make_results.py` — assembles
  `results/pairing_theorem_g9.json` from `pairing_g9_data.json`.
