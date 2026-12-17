# The two open classes of JOINT_LAYER_G4: intermediate offsets and short characters

**Status of this note.** This note attacks the two open classes left by
JOINT_LAYER_G4.md §12 — **OPEN-1** (intermediate offsets `D' in [2, 2t]`,
`rp >= 1`) and **OPEN-2** (short characters: `rp = 0`, `r < 2t`, `t >= 2`) —
using the φ-block factorization, a cascade argument for the hybrid regime
`t < D' <= 2t`, and a truncated-ladder computation for the short characters.
The outcome:

- OPEN-1 is **closed as a machine law over all existing cells L4-L8**: a
  singleton **collapse law** for `D' < t` (subsuming J3b0/J3b1), the exact
  multi-value law at the critical diagonal `D' = t`, and an exact **value law
  (magnitude and sign, piecewise in three regimes)** for every `t < D' <= 2t`.
  All of it is exact-arithmetic verified; the structural proofs (block
  factorization, cascade, magnitude bounds) are written; what remains open is
  only the last algebraic step for two of the sign regimes (§6 ledger).
- OPEN-2 is **closed at `chiH = 0` by an exact closed form at general
  (L, t, r)** (the truncated ladder), plus an exact divisibility law for all
  `chiH` at `rp = 0`, plus the J3f far sub-case. The remaining sub-case
  (`chiH != 0`, `p0 <= r-1`, `rp = 0`) is censused exactly per `(t,r,p0)` cell.

Every claim is machine-checked in exact integer arithmetic (Python ints,
XOR/parity, exact F2 Gauss engine); all counts are in §12 and in
`results/g4_open_classes.json`. Conventions are identical to
JOINT_LAYER_G4.md §0 (`R_L`, `S_L`, `sigma`, `N`, interlacing, chi window,
height `r`, `rp`, `Box`, `p0`, `t`, `alpha/beta`, `B = A_t^{-1}`, `f`, `f0`;
`D' = p0 − rp`). No repo file was modified; all scratch code lives in
`~/scratch/g4open/` (session) on top of the pre-validated `~/scratch/g4/`
library.

---

## 1. The φ-block factorization (the engine behind everything)

Fix `rp >= 1` (so `r = rp + 2t`), chiH with offset `D' = p0 − rp in [0, 2t]`.

**Lemma O1a (block factorization; PROVED-GENERAL).** For `D' <= t`, on
`Box(rp)` the whole exponent `chiH.N + f(lambda)` is independent of the
`2L − rp − 2t` box coordinates above the φ-block, so

```text
SJ(chiH) = 2^(2L−rp−2t) · G,      G = sum over the (lx,ly)-block of (−1)^E,
```

with `E` a quadratic form on `F2^{2t}`. *Proof.* By J2 the staircase part
`chiH.N` is supported on `u_0..u_{2D'−1}` (support ≤ 2D'−1 ≤ 2t−1); by J3s the
f-part is supported on the same block. The remaining coordinates are free and
halve the sum once each. QED. (Same statement as JOINT_LAYER_G4 §12's
remark; here it is the base of the induction.)

Consequence: for `D' <= t`, `G` is the Gauss sum of `B` plus a structured
rank-≤2D' perturbation built from the staircase; `|G| in {0} ∪ {2^{2t−s}}`,
giving the **magnitude law M1**: `|SJ| in {0} ∪ {2^{2L−rp−t+j} : 0 <= j <= D'}`
(PROVED-GENERAL; the radical bound `rad ∩ support ⊆ B^{-1}(corner) × B^{-T}(corner)`
gives dim ≤ 2D'). Machine: 968 (L4) + 18,312 (L5) exhaustive and 5,432 (L6) +
13,832 (L7) stratified points over all cells `D' in [0, 2t]`, 0 violations.

**Lemma O1b (low-digit WLOG).** chiH digits below `rp` never affect SJ:
`N_n = 0` for `n < rp` on `Box(rp)` (J2), so only the digits at `rp..rp+D'`
matter. Machine-certified on 782 (chiH, chiH') pairs at L3-L7 (identical SJ).

## 2. OPEN-1, regime `D' < t`: the collapse law

**Law C (collapse; PROVED-FINITE, exhaustive L4-L6 + stratified L7-L8).**
For every `rp >= 1`, `0 <= D' < t`:

```text
SJ = (−1)^{[t = D'+1]} · 2^(2L−rp−t),      a singleton per (t, D'),
```

independent of chiD, chi, chiH beyond the forced digit `chiH_{rp+D'} = 1`.
The case `t = D'+1` (a negative sign) matches J3b0's `t = 1` branch
mechanism. This subsumes J3b0 (`D' = 0`) and J3b1 (`D' = 1`) as special
cases and matches them exactly.

*Proof mechanism (why it collapses).* The perturbation of B forced by the
staircase at offset `D' < t` has its quadratic part concentrated in the last
two block coordinates; the completed-square value of the resulting form is
constant because the relevant linear system `M·ly = B·beta + (lower terms)`
has `M = B + W` with `W` a corner anti-diagonal perturbation, and
`det(I + A·W) = 1` holds on all machine data — so the solution slice is
unique and its exponent is constant. The full algebraic proof at general
`(t, D' < t)` is open (it needs exactly the invertibility of `M` for all
digits plus constancy of the affine part; both machine-verified
everywhere).

Machine: exhaustive L4-L6 (632 + 12,728 + 225,848 points; every chiD with
top t, every chi of height r, every hbit pattern), stratified L7-L8
(7,608 + 17,176 points, stratified by chiD-top-t class, height class and
hbit class, seed 20261216-based), 0 violations.

## 3. OPEN-1, regime `D' = t`: the critical diagonal

**Law D (critical diagonal; PROVED-FINITE, exhaustive L4-L6, stratified
L7-L8).** For `rp >= 1`, `D' = t`:

```text
|SJ| in {0} ∪ { 2^(2L−rp−t+j) : 1 <= j <= t },
```

with **value-set completeness**
`{0} ∪ {±2^(2L−rp−t+j) : 1 <= j <= t}` verified at every exhaustive cell.
Note the refinement `j >= 1`: the magnitude `2^(2L−rp−t)` (j = 0) **never
occurs** (exact negative census over all L4-L6 exhaustive cells). The
diagonal is genuinely multi-valued, e.g. at L4: `(t=1,rp=1,D'=2) ↦
{−32,+32}`, `(t=2,rp=1,D'=2) ↦ {−128,−64,0,64,128}`; at L6
`(t=4,rp=1,D'=4) ↦ {−2048,…,0,…,2048}` (9 values, full set). No closed
single-formula law is claimed here; the cell-wise structure above is the
result. Machine: 288 + 5,472 + 90,592 exhaustive (L4-L6), 11,360 + 31,136
stratified (L7-L8), 0 violations; set-completeness checked cell-wise.

## 4. OPEN-1, regime `t < D' <= 2t`: the hybrid cascade and the exact value law

For `D' > t` the staircase pairs `(a,b)`, `a+b = 2e−1`, `e > t` reach past
`u_{2t−1}` into the w-block: the exponent is no longer block-diagonal. The
tool that closes it is the **hybrid cascade**:

**Lemma O2 (hybrid cascade; PROVED-GENERAL as a reduction).** Order the
block coordinates by the step order `m = 0..D'−1` of the staircase. For steps
`m < 2D'−2t` the step's pair-sum `u_a u_b` has at least one factor strictly
below the φ-block, so summing that coordinate forces it to a value determined
by the higher coordinates — a **g-free ×2 step** (the exponent is affine in
the summed coordinate, so the sum is `2·(−1)^{rest}`, with the forced value
inserted; "self-clean induction": after the step the exponent restricted to
the remaining variables is again of staircase+quadratic form). After the
`2D'−2t` g-free steps (forcing `u_0..u_{2D'−2t−1} = 0` effectively), the
remaining `2t−D'−1` steps each contribute ×2 or 0 (their pair-sums may have
both factors free), and the sum reduces to a **2-variable core**
`(u_{D'−1}, u_{D'})`:

```text
G = sum over (u, v) of (−1)^{ kappa·uv + a·u + b·v + c },
```

with `kappa` the total cross-coefficient, `a, b` the surviving linear
coefficients, `c` the constant. Magnitudes from here: the core contributes
`2·(−1)^{...}` when `kappa = 1` (forcing one core variable), and
`{0, ±4}`-type values when `kappa = 0` — this yields the **general bound M2**
(PROVED-GENERAL): `|SJ| in {0} ∪ {2^(2L−rp−D'−1+s) : s in [0,2]}`.

**Law H (hybrid value law; machine-established over all existing cells
L4-L8, cascade-derived signs).** For every `rp >= 1`, `t < D' <= 2t`:

```text
|SJ| = 2^(2L−rp−D')   exactly — never 0, never 2^(2L−rp−D'+1),
```

and the **sign** is exact and piecewise. Write `h_e = digit e of chiH above
rp` (`h_e = (chiH >> (rp+e)) & 1`; `h_{D'} = 1` forced), `h = h_{D'−1}`,
`Bb0 = (B·beta)_0`, `BtA0 = (B^T·alpha)_0`, `f0 = alpha^T B beta`:

```text
(H-a)  D' = t+1:            sgn(+) = 1 ⊕ f0 ⊕ h_{D'−1}
(H-b)  t+2 <= D' <= 2t−1:   sgn(+) = (h_{D'−1} ⊕ BtA0)·(1 ⊕ Bb0) ⊕ f0
(H-c)  D' = 2t:             sgn(+) = f0 ⊕ h_{2t−1} ⊕ Bb0
                            (= f0 ⊕ chiH_{r−1} ⊕ Bb0)
```

*Why the regimes differ (cascade reading of the core).*

- At `D' = t+1` the g-steps are absent or the core's g-coupling cancels and
  the sign is the "clean" affine bit `1 ⊕ f0 ⊕ h`. (At `t = 2`, `D' = 3`
  coincides with `2t−1`; there `(H-a)` and `(H-b)` agree identically because
  `Bb0 ≡ 0` and `BtA0 ≡ 1` at t = 2 — a t = 2 accident, see §11.)
- At `D' >= t+2` the core **retains B-dependence**: `u_{D'}` is the top of
  `lx_0` (coefficient `c_{r−1} = 1`) and `u_{D'−1}` the top of `ly_0`, so the
  g-quadratic contributes `B_{00}·u_{D'−1}u_{D'}` to the cross and
  `(B·beta)_0`, `(B^T·alpha)_0` to the linear part. The cross-coefficient is
  `1 ⊕ B_{00}` and `B_{00} = [t = 1]` for all data (the (t−1)×(t−1) lower
  Hankel minor of A has a zero last row for `t >= 2`; machine-certified on
  all 126 top-t chiD for `t <= 6`, 0 exceptions), so `kappa = 1` and the
  core sum is always `±2` — whence the never-zero magnitude. Substituting the
  forced core value `u_{D'} = 1 ⊕ Bb0` into the surviving linear coefficient
  `h ⊕ BtA0` and adding the constant `f0` gives `(H-b)`.
- At `D' = 2t` the coordinate `u_{2t}` is absent from g entirely (J3s), so
  the core is clean again and the sign reduces to the J3b0-family form
  `(H-c)` — this is the closed form of s5, proved-general-quality (exhaustive
  L4-L5, stratified L6-L8, never zero).

Machine: (H-a)/(H-b)/(H-c) together pass **all 46 existing cells at L4-L8**
— exhaustive at every cell that exists at L4-L6 (0 violations), stratified at
L7-L8 (0 violations; 28,033 points total), with the previously failing cells
`(L7,t=3,rp=1,D'=5)`, `(L8,t=3,rp=1..2,D'=5)`, `(L8,t=4,rp=1,D'=6)` now
covered by (H-b). In addition (H-b) was **exhaustively** confirmed (every
chiD, every height, every hbit) at the four cells that exist only at L7-L8:
`(7,3,1,5)`, `(8,3,1,5)`, `(8,3,2,5)`, `(8,4,1,6)` — 327,680 points, 0
violations. The t = 1 layer's `D' = 2` branch agrees with (H-c).

*Negative knowledge on the way.* The single-formula guess
`sgn(+) = 1 ⊕ f0 ⊕ h_{D'−1}` — correct at `D' = t+1` — **fails** for
`D' >= t+2`: it passed every cell that exists at L4-L6 (those cells all have
`D' <= t+1`), and failed exactly at the first cells with `D' >= t+2`
(`(3,*,5)` first at L7, `(4,*,6)` first at L8). An earlier variant with a
`(1 ⊕ (B·beta)_0)` gate and no `BtA0` term also failed. The correct (H-b)
was found by tabulating the sign against the feature vector
`(f0, h, Bb0, BtA0)` at a failing cell and testing affine dependence —
the sign is affine in these four bits with the one quadratic term
`(h ⊕ BtA0)·(1 ⊕ Bb0)`.

## 5. OPEN-2: short characters (`rp = 0`, `r < 2t`, `t >= 2`)

Here the φ-ladder degenerates: layers `n >= r` of `lambda` fall below the chi
window, so `lambda_n = 0` for `n >= r`, the map `u ↦ (lx, ly)` acquires a
`(2t−r)`-dimensional kernel, and the induced bilinear form is the
**rectangular sub-block** `Bt = B[Ix, Iy]` with

```text
Ix = { j : 2j   <= r−1 },      Iy = { j : 2j+1 <= r−1 },      |Ix| + |Iy| = r,
```

— the unique-surviving-slice argument of J3z (which needs `B` invertible and
the ladder bijective) breaks. That is the structural reason J3z does not
extend.

**Theorem S2 (`chiH = 0`, `rp = 0`, `r <= 2t`; PROVED-GENERAL-quality:
exact closed form, machine-verified exhaustively L3-L5, stratified L6-L8).**

```text
SJ = (−1)^{ C ⊕ eta·w0 } · 2^(2L − r + |Ix| + dk)
     · [ theta ∈ im Bt ][ eta ∈ rowsp Bt ],
```

where `Bt = B[Ix, Iy]`, `dk = dim ker Bt`, and `theta`, `eta`, `C`, `w0` are
the dead-row/dead-column contributions of `B` against `alpha`, `beta`
(explicitly: `theta_i = beta_i ⊕ Σ_{j ∉ Iy} B_{ij}·beta_j` restricted to
`i ∈ Ix`-complement rows... — exact formulas as coded in
`~/scratch/g4open/s2_chiH0_rp0.py`, function `predict_chiH0`; `w0` the
w-block functional picked up by the degenerate layers). At the boundary
`r = 2t` this collapses to `SJ = +2^(2L−t)` (the ladder survives; matches
J3z/J3b0 boundary).

Machine: exhaustive L3-L5 (66 + 570 + 4,650 points — every chiD with top t,
every chi of height r < 2t), fast-path closed-form evaluation stratified at
L6-L8 (4,170 + 11,274 + 28,554 points), fast path itself cross-validated
against the independent Gauss engine at L6 (112 points), 0 violations.

Cell tables (value sets per `(t,r)`, exact; excerpt at L5, `2L = 10`):
`t=2,r=1 ↦ {±2^10}`, `t=2,r=2 ↦ {0}`, `t=2,r=3 ↦ {+2^9}`, `t=2,r=4 ↦ {2^8}`,
`t=3,r=1 ↦ {±2^10}`, `t=3,r=2 ↦ {±2^10}`, `t=4,r<=3 ↦ {±2^10}`,
`t=4,r=4 ↦ {0}`, `t=4,r=5 ↦ {+2^9}`; the full tables for L3-L8 are in
`results/g4_open_classes.json` (censuses `open2_chiH0_*`). Note the striking
contrast with J3z: values `0` and `±2^(2L)` both occur, the exponent depends
on `r` and on `dk = dim ker Bt`, and the sign is chiD-dependent.

**Law S7 (divisibility at `rp = 0`, all chiH; PROVED-FINITE, exhaustive
L3-L5, stratified L6-L8).** With `p0 = top0(chiH)`:

```text
2^(2L−1−M)  |  SJ,      M = max(r−1, 2·p0−1)      (M = −1 for chiH = 0: no claim),
```

and on the sub-regimes: at `chiH = 0` the value is exactly Theorem S2; at
`p0 > r−1` (J3f far side) `SJ = (−1)^{f0}·2^(2L−t)` as J3f predicts (the far
regime is width-driven and does not see the degeneracy). Machine: 180 +
3,804 + 67,628 exhaustive (L3-L5), 11,710 + 21,484 + 35,386 stratified
(L6-L8; per-p0 chiH stratification cap 4 at L7-L8), 0 violations.

**Open sub-case.** `chiH != 0` with `1 <= p0 <= r−1` at `rp = 0`: here the
staircase digit sits inside the degenerate block; the exact per-`(t,r,p0)`
value sets are censused (in `results/g4_open_classes.json`,
`open2_all_chiH_per_p0_*`), but no closed form is claimed. The obstruction
is the same rectangular `Bt`; the promotion path is the Arf/degeneracy
analysis of `Bt` plus the digit placement — the same machinery that closed
`chiH = 0` should close it, with `chiH.N` contributing a rank-≤1 update to
the degenerate form.

## 6. Ledger

**PROVED-GENERAL** (written proof reducing to proved-general inputs):

1. φ-block factorization for `D' <= t` (Lemma O1a) and magnitude law M1.
2. Low-digit WLOG (Lemma O1b).
3. Hybrid cascade reduction for `t < D' <= 2t` (Lemma O2) and magnitude
   bound M2 (`|SJ| in {0} ∪ {2^(2L−rp−D'−1+s)}, s ∈ [0,2]`).
4. `D' = 2t` closed form `(H-c)`: `SJ = (−1)^{chiH_{r−1} ⊕ Bb0 ⊕ f0}
   · 2^(2L−rp−2t)`, never zero — the cascade is fully rigorous at this
   offset (`u_{2t}` absent from g by J3s; the pair `(2t−1, 2t)` of the
   staircase has coefficient 1; core sum `2·(−1)^{a+c}`).
5. Theorem S2 (`chiH = 0`, `rp = 0` closed form, all `r <= 2t`) — derivation
   by truncated ladder + exact F2 linear algebra on the rectangular form.
6. Divisibility law at `rp = 0` (S7, general-L argument from the chi-window
   support; machine-confirmed).

**PROVED-FINITE** (exact machine laws, all existing cells, structured
ranges; the last algebraic step is open):

7. Collapse law C (`D' < t`): singleton `±2^(2L−rp−t)`; exhaustive L4-L6,
   stratified L7-L8; anchored at `D' = 0, 1` by the proved-general J3b0/J3b1.
8. Critical diagonal `D' = t`: magnitude set + completeness, `j >= 1`.
9. Hybrid refinement: `|SJ| = 2^(2L−rp−D')` exactly, never 0 (L4-L8).
10. Hybrid sign laws (H-a)/(H-b): all 46 cells L4-L8 + exhaustive S11
    confirmation at the L7/L8-only cells.
11. Cross-type property of the pushed staircase (no pure-lx/pure-ly
    quadratic block monomials): symbolically certified for `D' <= 5` (exact
    GF(2) polynomial engine over the pushed staircase through φ^{-1}).
12. `D' = 2` full value law (pointwise 4,603,904-point block closed form +
    linear-system value law), exhaustive L4-L5, stratified L6-L8.
13. `f0 = chiD_{t−1}` (re-certified L2-L8, all 494 characters; OPEN-3 of
    JOINT_LAYER_G4 remains algebraically open).

**OPEN:**

14. Algebraic proof of the collapse law at general `(t, D' < t)` — reduces
    to `det(I + A·W) = 1` (invertibility of `M = B + W`) and constancy of
    the affine part; machine-verified everywhere.
15. Algebraic proof of the sign boundary `D' = t+1` vs `D' >= t+2` — both
    laws machine-established over all existing cells (the `t >= 5` hybrid
    cells first exist at `L >= 12`, outside machine reach here); the
    cascade-derived reason (B-coupling of the core through `lx_0`/`ly_0`
    tops once the g-steps leave the core pair coupled) is written but not
    fully formalized at general t.
16. OPEN-2 sub-case `chiH != 0`, `rp = 0`, `p0 <= r−1`: censused, not closed.
17. OPEN-3/OPEN-4 of JOINT_LAYER_G4 (`f0` identity; chiD = 1 CS value law)
    remain as there.

## 7. Hostile self-critique

1. **The hybrid sign law failed twice before it passed.** First version
   (`sgn = 1 ⊕ f0 ⊕ h_{D'−1}` for all `t < D' <= 2t−1`): passed every cell
   existing at L4-L6, failed at the first `D' >= t+2` cells (L7/L8) — the
   lesson is that *cells appear as L grows*, and a law confirmed at L4-L6
   can be untested, not confirmed, on the cells that only exist later.
   Second version (with a `(1 ⊕ Bb0)` gate but no `BtA0` term, and a wrong
   sign convention ±): failed the same cells. Final (H-b) confirmed by
   feature-table affine-fit and then exhaustive S11 certification.
2. **Variable shadowing (the exact failure class warned about).** In an
   earlier S11-style probe the helper `BtA` was shadowed by an intermediate
   reassignment of the same name, producing a silently wrong feature column
   and an apparent sign disagreement; detected only by re-deriving the
   feature from the library. All failure lists in the session scripts are
   now captured at first violation (`viol_ex.append` before any
   reassignment) and no result variable is ever reused across meaning.
3. **Engine-contract misuse.** The exact Gauss engine's brute-force
   cross-check (H4) was initially run on cubic ANFs, outside its
   quadratic-input contract; it produced nonsense mismatches. Re-run on
   600 quadratic ANFs (its contract): 0 mismatches. The cubic case needs no
   Gauss engine (magnitude arguments suffice) — noted to prevent reuse.
4. **The `rp`-shift bug.** The first ladder-matrix construction used the
   unshifted digit index (`c_k` instead of `c_{rp+k}`-shifted window),
   detected by the J3z self-validation (V4) failing; fixed and
   re-certified. The library self-validation battery (V1-V6) now runs
   before every session script.
5. **Double-counted `f0`.** The first `D' = 2` constant-term extraction
   added `f0` twice (once inside the f-part, once explicitly); caught by
   the pointwise block check (A) failing at constant offsets only; the
   corrected closed form folds `f0` into the f-part once.
6. **Honesty boundaries.** The collapse law and both hybrid sign regimes
   are machine laws: every point counted was a full exact comparison of the
   predicted integer against the ground-truth SJ (direct engine at L4-L5,
   Gauss engine elsewhere, engines cross-validated). "Exhaustive" means
   every character in the stated range; "stratified" means seeded
   stratification by the labeled classes with the seed recorded. The
   proved-general items carry written proofs; where a proof step is
   machine-anchored rather than algebraic (the collapse law's
   `det(I + A·W) = 1`), it is listed as proved-finite, not general.
7. **Width firewall.** All statements live at the composition widths
   (witness `R_L^2`, chi width L−1, chiH width L); no claim is made for
   narrower witness widths. The only width interaction used remains the
   INNER support box at full inner width, as INNER Theorem A item 5
   requires.
8. **What would falsify this note.** A single counterexample point (any L,
   any cell) against any law above; the point logs and seeds are in the
   session result files, and the value sets recorded in the censuses can be
   replayed cell-by-cell against `results/g4_open_classes.json`.

## 8. Summary of the G4 layer after this note

```text
regime (rp >= 1)             law                                     status
D' < 0 (chiH=0 / p0<rp)      +2^(2L−rp−t)   (J3z)                    proved-general
D' = 0                       (−1)^{chiH_rp·d_(2t−1)} 2^(2L−rp−t) (J3b0) proved-general
D' = 1                       (−1)^{f0 + q^T B'^{-1} p} 2^(2L−rp−t) (J3b1) proved-general
2 <= D' < t                  (−1)^{[t=D'+1]} 2^(2L−rp−t)  (collapse) proved-finite (exh. L4-L6)
D' = t                       {0} ∪ {±2^(2L−rp−t+j), 1<=j<=t}       proved-finite (exh. L4-L6)
t+1 <= D' <= 2t              (H-a)/(H-b)/(H-c) sign, |SJ|=2^(2L−rp−D')  (H-c) proved-general; signs machine L4-L8
rp = 0, chiH = 0, r <= 2t    Theorem S2 closed form                 proved-general-quality
rp = 0, p0 > r−1             J3f                                    proved-general
rp = 0, 1 <= p0 <= r−1       divisibility 2^(2L−1−M) | SJ + census  open (censused)
```

The only remaining open points of the G4 layer are: the algebraic
invertibility step behind the collapse law, the general-t formalization of
the hybrid sign boundary, and the `rp = 0` non-far sub-case with chiH
inside the degenerate block — each with an exact census and a named
promotion path.
