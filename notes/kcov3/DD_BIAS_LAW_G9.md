# DD_BIAS_LAW_G9 — The general (v,L) zero/sign/magnitude law for the dd digit bias

**Gap target:** G9 (general digit-bias zero/sign law); also serves G12's open
"general dd-bias law".
**Status: structured law derived and exact-exhaustion-verified at L ∈ {3,4,5,6};
nothing G9-specific is proved-general.** The ledger below is explicit about this.
**Machine-readable companion:** `results/dd_bias_law_g9.json`
(top-level `all_exact_checks_pass: true`; every failure list empty; every number
in this note is reproduced by `~/scratch/g9/deliverable_data.py` from the
certified measures).

---

## 0. Conventions, inputs, and certification basis

All conventions follow SINGLE_CHAR_SUPPORT_G8.md and REGEN_ORTHOGONALITY_G12.md:

- `R_L = F2[q]/q^L`, `q = 2`. State `S = (H,A,B,D)`: `H,D ∈ R_L`, `A,B ∈ R_{L−1}`.
  Packing `pack(H,A,B,D,L) = H | A<<L | B<<(2L−1) | D<<(3L−2)`; `|G| = 2^(4L−2)`.
- Measure `M = mu0∗ν∗ν`; `W = W_init·W_inc²`, `W_init = (−1)^{h0}·N̂(χD)³`.
- Digit characters `κ` indexed by bits `(d,a,b,h) = (0,1,2,3)`;
  **`κ = 1` is `χ_d` (the dd digit bias)**; `Md = M_{κ=1}(c)` for a cylinder
  center `c`. Digits are `x = Σ x_i 2^i` (`h1 = (H>>1)&1`, etc.).
- `v = v2(H)` (2-valuation; `v = L` for `H = 0`).
- **Fiber-active** (`fa`): ∃ `z ∈ R_{L−2}²`: `D ⊕ H·N(z) ⊕ q(Ay ⊕ Bx) = 0` at
  precision `L−1` (G8/G12 definition, used verbatim).

**Exactness and certification** (all arithmetic exact; Python ints; the L6
measure built in C with `__int128`):

| L | measure | certification |
|---|---------|---------------|
| 3 | `measure3.pkl` | total exactly `2^42` (checked this session) |
| 4 | `measure4.pkl` | entry-exact vs repo cached `work/dist4_measure.pkl` (0/16384 mismatches), total `2^56` |
| 5 | `measure5.pkl` | entry-exact vs G12's `~/scratch/g12_regen/measure5.pkl` (0/262144), total `2^70`; 4-way certified (G12 §9) |
| 6 | `measure6.pkl` | fresh C `__int128` build: total exactly `2^84`, div_ok, 0 negatives, projection 6→5 exact over all `2^18` states (uniform ratio `2^14`), 40 random-char W checks vs the direct double-sum definition (0 mismatches), route identity vs direct marginals (25 trials, 0 mismatches) |

**Census status:**

| L | census |
|---|--------|
| 3, 4, 5 | exhaustive over **all** `2^(4L−2)` states |
| 6 | exhaustive over all 65536 **canonical** centers (`H < 2^5`, `A,B < 2^3`, `D < 2^5`), all states of each center; full-L6 coverage is conditional on the digit-support law (O6 below), which is exactly verified at L4/L5 (full censuses) and within L6-canonical |

The task's "sampled L6 with justification" is exceeded: L6 is a full canonical
census, not a sample.

Inputs read first, as required: `UNIFIED_PROOF_DRAFT.md` §§2.4–2.5, 4.7, 5.G9/G12;
`SINGLE_CHAR_SUPPORT_G8.md`; `REGEN_ORTHOGONALITY_G12.md`; `CARRIER_OPEN_AB.md`.

---

## 1. Main law (L ≥ 4, canonical centers)

The support splits into an **even-H backbone law** (Theorem G9.1 — the law) and
**odd-H exceptional families** (Theorem G9.3 — exact tables, no closed form).

### Theorem G9.1 (even-H law). *proved-finite L4/L5/L6; conjectured-general.*

Let `S = (H,A,B,D)` with `H` even, at width `L ≥ 4`, canonical center.

**(a) Zero law.** `Md(S) ≠ 0` requires
- `A, B ∈ {0, 2, 4, 6}` — i.e. the (A,B)-support digits sit **only at positions 1 and 2** (no `a0, b0`, nothing at positions ≥ 3), and
- `D = 4·D′` with `D′ ∈ R_{L−2}` and top cascade digit `d_{L−1}(D′) = 0`
  (observed `D ∈ {0, 4, 8, 16, 20, 24, 28}` at L6; `{0,4,8,12}` at L5; `{0,4}` at L4).

**(b) D-cascade (exact closed form through digit 4).** Writing `D = 4D′` with
digits `d2, d3, d4, …`:
- `d2 = a1` (L-stable across L4/L5/L6);
- `d3 = h1·a1 ⊕ b1 ⊕ a1·b1` (L-stable across L4/L5/L6);
- `d4 = h1·a1 ⊕ h2·a1 ⊕ a2 ⊕ h1·b1 ⊕ h1·a1·b1 ⊕ a2·b1 ⊕ a1·b2` (deg-3 ANF in
  `h1,h2,a1,a2,b1,b2`; exact at L6);
- `d_i` for `i ≥ 5`: **OPEN** (O3).

**(c) Magnitude law.** `|Md(S)| = 2^(7L+9)` for **every** even-H support state —
no dependence on `H`, `A`, `B`, or `D` beyond support membership. Exact at
`L = 3, 4, 5, 6` (`2^30, 2^37, 2^44, 2^51`), zero exceptions across all
`16 + 128 + 256 + 16` even-H support states (L3 included). This is the
G8 backbone magnitude `±2^(7L+9)`; what fails at L6 is G8's backbone *count*
`2^(3L−8)` (§5), not the magnitude.

**(d) Ĥ-function property.** The table `(A,B,D) ↦ (sign(Md), |Md|)` on even-H
support is a **function of `Ĥ = H mod 2^(L−2)` alone** (verified L4/L5/L6 with 2,
4, 8 Ĥ-classes, 0 violations). This is what makes the canonical L6 census
representative and is the precise sense in which "the law does not see high H
digits" — up to `H mod 2^(L−2)`.

**(e) Sign law.** On the support, `sign(Md) = (−1)^{σ_L}` with exact ANFs:

| L | variables | σ_L |
|---|-----------|-----|
| 4 | `h1,a1,b1` | `h1 ⊕ h1a1 ⊕ b1 ⊕ a1b1`  `= (1⊕a1)(h1⊕b1)` |
| 5 | `h1,h2,a1,a2,b1,b2` | `h1 ⊕ h1a1 ⊕ h2a1 ⊕ a2 ⊕ h1b1 ⊕ h1a1b1 ⊕ a2b1 ⊕ a1b2`  `= a2(1⊕b1) ⊕ h1(1⊕a1)(1⊕b1) ⊕ h2a1 ⊕ a1b2` |
| 6 | `h1,h2,h3,a1,a2,b1,b2` | `h1 ⊕ h1a1 ⊕ h3a1 ⊕ h1a2 ⊕ h1b1 ⊕ h2b1 ⊕ h1a1b1 ⊕ h2a1b1 ⊕ h1a2b1 ⊕ b2 ⊕ h1a1b2 ⊕ a2b2` |

The L5→L6 sign **increment** `σ6 ⊕ σ5` has ANF degree 4 and depends on all seven
low digits — there is **no low-complexity recursion for `σ_L` itself** (O2).

**(f) Cascade recursion (new structural law).** The top D-cascade digit at width
`L` is the previous width's sign law flipped by `h1`:

```
f_L := d_{L−2}  =  σ_{L−1} ⊕ h1
```

Verified exactly: `d3 = σ4 ⊕ h1` (L5, 0 violations on the L5 support) and
`d4 = σ5 ⊕ h1` (L6, 0 violations on the L6 support). General proof OPEN (O4).

**(g) Fiber-active refinement.** On the even-H support:

```
fa(S)  ⟺  ( D = 0  or  v ≥ 2 )
```

0 violations at L4/L5/L6. Count split on the even-H support (`fa(D=0)`,
`fa(D≠0)`, not-fa):

| L | fa(D=0) | fa(D≠0) ("phantoms") | not-fa |
|---|---------|----------------------|--------|
| 4 | 8 | 4 | 4 |
| 5 | 32 | 48 | 48 |
| 6 | 32 | 112 | 112 |

The not-fa supported states (`D ≠ 0, v ≤ 1`) include G8's raw `(A,D) = (2,4)`
survivor: support does **not** imply fiber-activity, and fiber-activity does
**not** imply support (fa-but-zero states exist). At L3 the fa law **fails**
(32 violations) — the `L ≥ 4` scope is real, see G9.4.

### Theorem G9.2 (W-profile level law on `χ_d ⊕ U^⊥`). *proved-finite L4/L5/L6.*

On the boundary stratum `χ_d ⊕ U^⊥` (`U = span{e_{h,L−1}, e_{a,L−2}, e_{b,L−2},
e_{d,L−1}}`):

- **Zeros:** exactly `2^(3L−5)` (`2^7, 2^10, 2^13` at L4/L5/L6).
- **Levels:** for `j = 0..L−2`, exactly `2^(3L−5+j)` characters carry
  `|W| = 2^(9L+5−2j)`; no other levels occur.
  (L4: `2^37/2^39/2^41` × `512/256/128`; L5: `2^44/2^46/2^48/2^50` ×
  `8192/4096/2048/1024`; L6: levels `j = 0..4` × `8192/16384/32768/65536/131072`.)
- **Symmetries:** the profile is **exactly even** under `a0, b0, d0, d1` flips
  (0 exceptions at all three widths) and **exactly odd under the `h0` flip**
  wherever the anti-partner exists (`W(χ ⊕ e_{h0}) = −W(χ)`; absent partners
  form the onezero set; no value-changing partners at any tested digit; deeper
  digit flips have exactly the absent-partner structure predicted by the level
  law). The `h0`-oddness has an evident mechanism — `W_init = (−1)^{h0}·N̂(χD)³`
  is odd in `h0` and `χD`, `W_inc` do not involve `h0` — but we have not
  rederived `W_inc`'s `h0`-independence from scratch here; label it
  *mechanism-plausible, verified-finite*.

### Theorem G9.3 (odd-H exceptional families). *proved-finite tables; general form OPEN.*

Odd-H support exists in every audited width and does **not** obey a single
closed law. Exact, measure-verified values (canonical centers):

**Clean subsequences:**
- `H = 1` unit parent `(1, 0, 0, 2^(L−2))`: `Md = +(2^(L−1) − 1)·2^(7L+8)` —
  exact at `L = 3, 4, 5, 6` (`3·2^29, 7·2^36, 15·2^43, 31·2^50`).
- `H = 1 + 2^(L−2)` unit parent `(H, 0, 0, 2^(L−2))` (H = 5, 9, 17 at L4, 5, 6):
  `Md = +(2^(L−1) − 3)·2^(7L+8)` — exact at `L = 4, 5, 6` (`5·2^36, 13·2^43, 29·2^50`).
  At L3 the two unit parents merge to the `(2^(L−1) − 1)` value (`H = 5 = 1 + 2^1` there).
- `H ≡ 5 (mod 8)` flat family: `|Md| = 5·2^(7L+9)`. At L6, states
  `(H,0,0,0)`, `H ∈ {5,13,21,29}`, with `sign = (−1)^{(H−5)/8}` (i.e. `+,−,+,−`,
  direct-verified). At L5, states `(H,0,4,8)`, `H ∈ {5,13}`, both `+`.
  **Warning:** the L5 pattern (constant `+`) and L6 pattern (`h3`-alternating)
  differ — sign subsequences must not be extrapolated across widths.

**Per-width odd-H support census:** L4: 4 states (all `H ≡ 1 mod 4` at
`(·,0,0,4)`); L5: 16 (4 at `H≡1`, 12 at `H≡3 mod 4`); L6: 38 (6 at `H≡1`, 32 at
`H≡3`). Fiber-activity: at L4/L5 **all** odd-H support states are fa; at L6
exactly 8 are not — `(H, 4, B, 24)`, `H ∈ {7,15,23,31}`, `B ∈ {0,4}`, sign
`(−1)^{(H−7)/8}`, magnitude `2^51`. The L6 `H≡3 mod 4` rows sit at
`(0,0,0)`, `(0,4,16)`, `(4,0,8)`, `(4,0,24)`, `(4,4,8)`, `(4,4,24)` — the
L5 Theorem-D pattern generalized by one cascade digit. General odd-H law: **OPEN** (O5).

### Theorem G9.4 (L3 degenerate regime). *proved-finite L3 (full census).*

At `L = 3` the law takes a different shape and **G9.1(g) fails**:
support is `A ∈ {0,2}, B ∈ {1,3}, D ∈ {2,6}` (B sits one digit lower than the
`L ≥ 4` law predicts), and

```
Md = (−1)^{d2} · c(H mod 4),   c = 2^30 (H even), 3·2^29 (H ≡ 1 mod 4), 2^29 (H ≡ 3 mod 4)
```

— the sign carries **no h-dependence at all** at L3. The L≥4 digit architecture
(cylinder digit separation, fa refinement) does not exist yet at L3; all G9
laws are therefore scoped `L ≥ 4`, with G9.4 recorded as the degenerate case.
The even-H magnitude law `2^(7L+9)` and the `H = 1` subsequence above *do*
extend through L3.

---

## 2. G12 handoff — integrated exactly

**(i) The 16-row L5 failure anatomy (G12 Theorem D).** Reproduced exactly from
the certified L5 measure: `v = 1` rows `(H,0,B,0)`, `H ∈ {2,6,10,14}`, `B ∈ {0,4}`
all carry `Md = −2^44`; `v = 0` rows `(H,0,B,0)`, `H ∈ {3,7,11,15}`, `B ∈ {0,4}`
carry `Md = 2^44·(−1)^{H2 ⊕ B2}`. All 16 rows match G12's table (spot-verified
directly against `measure5.pkl` this session: `(3,0,0,0) → +2^44`,
`(3,0,4,0) → −2^44`, `(15,0,0,0) → −2^44`, `(15,0,4,0) → +2^44`, …).
The G9 law predicts these: at `v ∈ {0,1}`, fa requires `D = 0` (G9.1(g)), and the
rows are exactly the supported `(A,B,D) = (0,B,0)` states of the `Ĥ = 2, 3`
classes.

**(ii) Unit parents and G8's scope exclusion (G12 §4/H1, §8/NK4).** NK4 states
that at 4→5 the in-scope unit parents `(5,0,0,0)`, `(13,0,0,0)` (`H ≡ 1 mod 4`,
low-flat) carry the single character `χ_dd ⊕ χ_a` at `±5·2^44`, and `(1,0,·,·)`,
`(9,·,·,·)`-types carry single `χ_h` — so G8's scope must exclude these classes
or weaken `χ_d` to "the unique biased digit character". G9 verifies this exactly
and extends it:

| state | κ=1 (`Md`) | κ=3 (`χ_dd⊕χ_a`) | κ=8 (`χ_h`) |
|-------|-----------|------------------|-------------|
| L5 `(5,0,0,0)` | **0** | `+5·2^44` | 0 |
| L5 `(13,0,0,0)` | **0** | `−5·2^44` | 0 |
| L6 `(5,0,0,0)` | `+5·2^51` | 0 | 0 |
| L6 `(13,0,0,0)` | `−5·2^51` | 0 | 0 |
| L6 `(21,0,0,0)` | `+5·2^51` | 0 | 0 |
| L6 `(29,0,0,0)` | `−5·2^51` | 0 | 0 |
| L6 `(1,0,0,16)` | `+31·2^50` | `+31·2^50` | `15·2^62` (raw) |
| L6 `(17,0,0,16)` | `+29·2^50` | `−29·2^50` | `77·2^57` (raw) |

All values direct-verified against the certified measures. Two consequences:
1. **The κ=1 law and NK4 are consistent**: at L5 the κ=1 bias at `(5,0,0,0)`/
   `(13,0,0,0)` is exactly 0 while κ=3 carries `±5·2^44` (NK4's claim — the χ_d
   support claim of G8-H1 fails there if read as κ=1, exactly as G12 warns).
2. **The biased character migrates with width**: at L6 the same centers carry
   κ=1 `= ±5·2^51` (the odd-H flat family of G9.3) with κ=3 = 0. So G8's scope
   exclusion is transition-specific, and any G8-style statement must be scoped
   per width, not promoted generally.
3. At the `D = 2^(L−2)` unit parents, `κ1 = ±κ3` at L6 (equal for `H = 1`,
   opposite for `H = 17`) — the "χ_dd⊕χ_a" and "χ_d" descriptions coincide up to
   sign there.
4. **Normalization caveat (O7):** raw κ=8 marginals at the L6 `D = 2^(L−2)`
   parents are `~2^62–2^66`, far above NK4's quoted `2^50…2^55` range — most
   likely a per-coset/normalized-vs-raw difference. Flagged, not resolved.

**(iii) Theorem A (transversality)** is inherited, not reproved; G9 is
downstream of it and consistent with it (the `χ_d ∈ V^⊥` failure class
`(α,β) ∈ Exc(m)` is exactly where the G9 support lives).

---

## 3. The precision-4 v1 law as a special case

UNIFIED_PROOF_DRAFT §4.7's fiber-active v1 rule — *nonzero requires `A = 0`,
`D = 0`; `sign = −(−1)^{B/2}`; no H dependence* — is reproduced exactly. At L4,
the `v = 1` fiber-active supported states are precisely
`(H,A,B,D) ∈ {2,6} × {0} × {0,2} × {0}` (4 states):
`(2,0,0,0) → −2^37`, `(2,0,2,0) → +2^37`, `(6,0,0,0) → −2^37`, `(6,0,2,0) → +2^37`
— i.e. `Md = −(−1)^{B/2}·2^37`, H-independent on the class, 0 violations.
The raw `(A,D) = (2,4)` survivor rows are supported but **not** fiber-active
(`D ≠ 0, v = 1`), exactly G8's identification.

Two v1 clauses are **L4-finite** and must not be promoted: at L5+, supported
`v = 1` states with `A ∈ {2,4,6}` exist (all not-fa), and fa `v = 1` states with
`A = 2, D = 0` become phantoms (`Md = 0`, e.g. `(2,0,0,0)` at L5). The general
law (G9.1) supersedes both clauses; the v1 law survives as the L4 shadow of
G9.1(a)+(g).

---

## 4. What is proved, at what strength

### Proved-general
- **Nothing G9-specific.** The only general statements used are inherited:
  G12 Theorem A (transversality), G12 Theorem C (under its labeled hypotheses
  H1/H2), the route identity and measure construction/normalization of
  UNIFIED_PROOF_DRAFT §§2.4–2.5, and CARRIER_OPEN_AB's h0-pair law / even-center
  collapse (cited, not reproved).

### Proved-finite (exact exhaustion or direct exact verification)
1. G9.1(a) zero law, at L4, L5 (full `2^(4L−2)` censuses) and L6 (canonical).
2. G9.1(b) cascade digits `d2, d3` (L-stable across L4/L5/L6) and `d4` (L6).
3. G9.1(c) magnitude law `|Md| = 2^(7L+9)`, L3–L6, zero exceptions.
4. G9.1(d) Ĥ-function property, L4/L5/L6.
5. G9.1(e) sign ANFs `σ4, σ5, σ6` on their supports.
6. G9.1(f) cascade recursion `f_L = σ_{L−1} ⊕ h1` at L5 and L6.
7. G9.1(g) fa refinement `fa ⟺ (D = 0 or v ≥ 2)` on even-H support, L4/L5/L6.
8. G9.2 profile zero law and level law, L4/L5/L6; symmetry laws (a0,b0,d0,d1
   even; h0 odd), L4/L5/L6.
9. G9.3 odd-H tables (L3–L6), unit-parent values direct-verified against the
   certified measures.
10. G9.4 L3 regime law (full census).
11. The precision-4 v1 law (special case, 0 violations).
12. G12's L5 16-row failure anatomy (Theorem D), row-exact.

### Open (with labeled hypotheses)
- **O1 (core): the general pairing theorem.** Why does the even-H transport
  pairing force `|Md| = 2^(7L+9)` uniformly and the G9.2 level law at all L?
  Without it, G9.1(c) and G9.2 are finite-width facts. This is the same
  pairing-theorem gap G8 §8 flagged.
- **O2:** closed form for `σ_L` at general L. `σ_4..σ_6` are recorded; the
  L5→L6 increment has ANF degree 4 on all 7 low digits; the cascade recursion
  determines the top D digit from `σ_{L−1}` but not `σ_L` itself.
- **O3:** general cascade digits `d_i, i ≥ 5`.
- **O4:** algebraic proof of `f_L = σ_{L−1} ⊕ h1` (verified L5, L6 only).
- **O5:** general odd-H law (unit parents; `H ≡ 3 mod 4` rows). Only the three
  clean subsequences of G9.3 and the finite tables are known.
- **O6:** digit-support conjecture at general L (support digits only at
  positions {1,2}; `D = 4D′`, `d_{L−1} = 0`) — exactly verified L4/L5/L6-canonical.
- **O7:** κ=8 normalization reconciliation with NK4's `2^50…2^55` range.

---

## 5. G8 backbone reconciliation

G8's backbone law "`2^(3L−8)` states at `±2^(7L+9)`" fits the even-H support at
L4 (16 = `2^4`) and L5 (128 = `2^7`) but **fails at L6** (observed even-H
support 256 ≠ `2^10 = 1024`). G8's own §8.6 critique anticipated exactly this.
The correct general shape is the decomposition used here: **profile-level
decomposition (G9.2) + fiber-active refinement (G9.1(g)) + the Ĥ-function
property (G9.1(d))**, with the magnitude `2^(7L+9)` (which does hold at L6) and
the count left to the pairing theorem (O1). Note the count gap is not noise: at
L6 the even-H support splits by `Ĥ`-class (`(A,B) ∈ {0,4}²` rows carry 8 `Ĥ`
values, `A ∈ {2,6}` rows only 4), which no single `2^(3L−8)` count captures.

---

## 6. Hostile self-critique

1. **"Your L6 data is a sample, so the 'exhaustive' claims are inflated."**
   The L6 census is exhaustive over canonical centers only; full-L6 generality
   rides on the digit-support law (O6). We say so, and we do not claim L7.
2. **"The magnitude law is a coincidence of small L."** Possible. It holds at
   four widths with zero exceptions, but the mechanism (O1) is missing; the
   sign patterns demonstrably shift between L5 and L6, so magnitude stability
   could equally break at larger L. This is why `all_exact_checks_pass` claims
   finite verification, not general truth.
3. **"You misread G12's unit parents."** We did initially (working memory had
   `2^53/2^54` magnitudes and mixed signs at L6); the published values here were
   all re-derived directly from the certified measures this session, and the
   L5 κ=3 values match NK4 exactly (`±5·2^44`).
4. **"fa is doing no work."** It is a refinement, not an implication: supported-
   but-not-fa states exist ((A,D) = (2,4) survivor) and fa-but-zero states
   exist. The law is only `fa ⟺ (D=0 or v≥2)` *on the even-H support*; reading
   it as "fa ⟺ supported" would be wrong and we do not.
5. **"The symmetry laws might be artifacts of the profile route."** The profile
   was cross-checked against direct double-sum W at 40 random characters (L6)
   and the route identity at 25 trials; the symmetry counts have 0 'differ'
   events, only clean even/odd/absent partitions.
6. **"The L3 'regime' is just your code breaking."** No: the L3 measure is
   exact, its total is `2^42`, and its support/magnitude/sign structure is
   internally consistent and perfectly tabulated; it genuinely differs
   architecturally (B at digit 0, fa failures, no h-dependent sign).
7. **"σ4 = d3 ⊕ h1 is numerology."** It is an exact pointwise identity on the
   full L5 support (0/128 violations) and again at L6 (0/256), i.e. a
   proved-finite recursion; we claim it only at those widths (O4).
8. **Scope:** κ=1 is one of 16 digit characters. Everything here is about the
   dd digit bias; the κ=2,3,4 marginals are touched only in the handoff spot
   checks.

---

## 7. Artifact map

- `~/scratch/g9/g9lib.py` — exact library (certified).
- `~/scratch/g9/measure{3,4,5,6}.pkl` — certified measures; L6 built by
  `build6.c`/`build6w` (`__int128`), certifications in-session.
- `~/scratch/g9/census_l{4,5}.pkl` (full), `census_l6_canonical.pkl`.
- `~/scratch/g9/deliverable_data.py` — regenerates every number in
  `results/dd_bias_law_g9.json` from the certified measures; failure lists are
  named per-check and merged once at the end (never shadowed).
- `~/scratch/g9/g9_law_data.json`, `~/scratch/g9/dd_bias_law_g9_final.json`.
- Caveat: `~/scratch/g9/build5c.c` contains an invalid div-shift bug — do not
  reuse (L5 certification used G12's measure, not this file).
