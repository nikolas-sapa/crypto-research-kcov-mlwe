# The short-character interior of G4: `chiH != 0`, `rp = 0`, `p0 <= r-1`

**Status of this note.** This note attacks the last open regime of the G4
layer — the interior of OPEN-2 in `G4_OPEN_CLASSES.md` §5: short characters
(`rp = 0`, `r < 2t`, `t >= 2`) with `chiH != 0` and the staircase digit inside
the degenerate block (`1 <= p0 <= min(r-1, L-1)`). The outcome:

- The interior is **reduced to explicit F2 linear algebra at general
  (L, t, r, p0)** (Lemmas I1/I2 below, PROVED-GENERAL): the exact Gauss sum of
  one explicit even-x-odd coupling matrix `K` built from the `chiH` digits
  (a Hankel sheet) and the ladder-pulled inverse-Hankel `B` (the f-sheet),
  with an explicit linear part and constant. In particular
  `|SJ| in {0} ∪ {2^(2L-s)}`, `s = rank K`, with an exact zero criterion and
  an exact sign algorithm. This is the interior analog of the φ-block
  factorization (Lemma O1a) and it **strengthens the divisibility law S7**.
  The ranks of the two sheets are proved exactly: `rank H_h = p0`
  (Lemma I4) and `rank Bt = max(0, r-t)` (Lemma I5) — the two rigid scales
  of the value law.
- On top of the reduction, the **five-regime value law** (Law I3): away from
  the single critical line `r = t + p0` the value is rigid — equal to
  `(−1)^{f0}·SS(chiH)` on the staircase side, equal to the Theorem-S2 value on
  the f side, with a single sign flip on the line adjacent to the critical
  line on each side — and on the critical line itself the value set is
  `{0} ∪ {±2^(2L-s) : 0 <= s <= p0-1}` (complete at every exhaustively
  censused cell). The law is machine-verified per point against ground truth.
- The neighbouring rows `p0 = 0` (`chiH = 1`) and `chiH = 0` (Theorem S2) are
  closed as mirror laws (Law I6, Corollary S2').
- Everything is exact integer arithmetic (Python ints, XOR/parity; no C, no
  floats); scratch code in `~/scratch/g4int/` on top of the validated
  `~/scratch/g4open/` and `~/scratch/g4/` libraries. No repo file was
  modified. Machine-readable: `results/g4_short_interior.json`.

Conventions are identical to `JOINT_LAYER_G4.md` §0 and `G4_OPEN_CLASSES.md`
§0/§5 (`R_L`, `S_L`, `sigma`, `N`, interlacing `v_(2i)=ax_i`, `v_(2i+1)=ay_i`,
chi window digits `c_0..c_(2L-3)` of height `r`, `lambda`, `B = A_t^{-1}`,
`alpha/beta`, `f`, `f0`, `rp`, `Box`, `p0 = top0(chiH)`, `SJ`).

---

## 1. Lemma I1 (tail truncation; PROVED-GENERAL)

For `rp = 0`, any `t >= 1`, any chi of height `r`, any `chiH != 0` with
`p0 = top0(chiH)` (and also for `chiH = 0`), the exponent

```text
E(a) = par(chiH . N(a))  XOR  f(lambda(a))
```

depends only on the interlaced digits `v_0 .. v_D`, where

```text
D = max(r-1, 2*p0 - 1)        (D = r-1 for chiH = 0),
```

hence

```text
SJ = 2^(2L-1-D) . G,      G = sum over v in F2^(D+1) of (-1)^E.
```

*Proof.* (a) The f-part: `f = (lx XOR alpha)^T B (ly XOR beta)` reads the
slots `lambda_0 .. lambda_(2t-1)`. By Lemma J0,
`lambda_n = XOR_p v_p (c_(p+n) + [p odd][n even] c_(p+n+1))` with `c_k = 0`
for `k >= r` (height r); so `lambda_n = 0` for `n >= r`, and for `n <= 2t-1`
the row reads only `v_p` with `p <= r-1-n <= r-1`. So f depends only on
`v_0..v_(r-1)`. (b) The staircase part: `N(a) = x^2 + q.xy + q.y^2` has digits
`N_n = [n even] v_n  XOR  [n odd] v_n  XOR  (sum over pairs (2i, 2j+1),
i+j = n-1, of v_(2i) v_(2j+1))` — the first two from `x^2` resp. `q.y^2`
(each contributes `v_n`), the cross-pairs from `q.xy` with interlaced index
sum `2i + 2j+1 = 2n-1`. Hence `par(chiH.N) = XOR_n h_n N_n` involves the
linear monomials `v_n` (`n <= p0`) and the pair monomials `v_a v_b` with
`a + b = 2n-1 <= 2p0-1`: support `v_0..v_(2p0-1)`. (c) Union of supports and
factoring the `2L-1-D` free coordinates. QED.

(This re-derives the divisibility mechanism of Law S7; note it gives the
sharper statement `|SJ| in {0} ∪ {2^(2L-s)}` below, subsuming
`2^(2L-1-M) | SJ` with `M = max(r-1, 2p0-1)`.)

## 2. Lemma I2 (bipartite polar and exact evaluation; PROVED-GENERAL)

Work on `F2^(2L)` (the tail coordinates carry no exponent, so this is G
extended by free coordinates; all statements below are equivalent for the
truncated and full spaces). Write `E` for the even interlaced slots `v_(2i)`
and `O` for the odd slots `v_(2j+1)`.

**(a) Staircase sheet.** The quadratic ANF of `par(chiH.N)` is exactly

```text
{ v_n : h_n = 1 }  ∪  { v_a v_b : a+b odd, h_((a+b+1)/2) = 1 }
```

(each odd-sum pair `{a,b}` comes from the unique digit `n = (a+b+1)/2`; no
cancellations; `a != b` always). So its polar matrix is the Hankel-type
coupling `K_H[i][j] = h_(i+j+1)` (E-comp i, O-comp j), supported on the
anti-diagonals `i+j+1 <= p0` (with `h_(p0) = 1` on the top one), plus linear
monomials `v_n` (`n <= p0`).

**(b) f-sheet.** With `lambda_x = (lambda_(2i))_i`, `lambda_y = (lambda_(2j+1))_j`,

```text
f = lambda_x^T B lambda_y  +  lambda_x^T B beta  +  alpha^T B lambda_y  +  f0.
```

Over F2 a product of two linear forms is *not* purely quadratic (`v_p^2 = v_p`),
so the quadratic term contributes BOTH degree-2 monomials and linear
monomials. With the ladder rows `Lmd(n, p) = c_(p+n) + [p odd][n even] c_(p+n+1)`
and `M[p][q] = sum_(i,j) B_ij Lmd(2i,p) Lmd(2j+1,q)`:

```text
polar entry {p,q} (p != q) of f  =  M[p][q] XOR M[q][p];
linear coeff of v_p in f         =  M[p][p]                    (square collapse)
                                    + XOR_i (B beta)_i Lmd(2i,p)
                                    + XOR_j (B^T alpha)_j Lmd(2j+1,p).
```

**(c) Same-parity cancellation (the key structural lemma).** The total polar
matrix couples ONLY even-x-odd pairs — no same-parity entries. This is a
theorem, not an observation:

*Proof.* By INNER Lemma 7 (proved-general), `B[i][j] = rho_(i+j)` for
`i+j >= t-1` (and 0 below), where `rho_m = r_(m-(t-1))` and `r(z)c(z) = 1 mod
z^t`, `c(z) = 1 + d_(t-1) z + ... + d_1 z^(t-1)`. So B is a Hankel matrix and
for any two same-parity slots `p, q` the f-polar entry is

```text
b_f(e_p, e_q) = lambda_x(e_p)^T B lambda_y(e_q) + lambda_x(e_q)^T B lambda_y(e_p).
```

For `p = 2u, q = 2w` (both even): `lambda_x(e_(2u))_i = chiA_(u+i)`,
`lambda_y(e_(2w))_j = chiB_(w+j)`, so both summands equal
`sum_(i,j) rho_(i+j) chiA_(u+i) chiB_(w+j) = sum_k rho_k (chiA.chiB)_(u+w+k)`
(a shifted-convolution coefficient) — they XOR to 0. For `p = 2u+1, q = 2w+1`
(both odd): `lambda_x(e_(2u+1))_i = chiB_(u+i) XOR chiA_(u+i+1)`,
`lambda_y(e_(2u+1))_j = chiA_(u+j+1)`, and both summands equal
`sum_k rho_k (chiB.chiA)_(u+w+1+k)` — again 0. QED.

**(d) Exact evaluation.** Let `K` be the (E x O) coupling matrix
`K[i][j] = h_(i+j+1) [i+j+1 <= 2L-2] + M[2i]_(2j+1) XOR M(2j+1)_(2i)`, let
`ell` be the linear part (h-monomials + f-linear part above) and `f0` the
constant. Then, by two-sided elimination bringing `K` to `[[I_s,0],[0,0]]`
(row ops on E, column ops on O, carrying `ell`):

```text
SJ = 0                                          if ell is not orthogonal to
                                                rad K = ker K^T (E) x ker K (O),
SJ = (-1)^( f0 + sum_k a_k b_k ) . 2^(2L - s)   otherwise,
```

with `s = rank K` and `(a_k, b_k)` the transformed linear coefficients on the
`s` matched pairs. In particular **`|SJ| in {0} ∪ {2^(2L-s)}`** — the
strengthened magnitude law (PROVED-GENERAL; `s <= ceil(D/2)` since K is
E x O-bipartite with `|E| = |O| = L` and support `<= D`).

Machine: the closed-form `(K, ell, f0)` construction was compared entrywise
against the independently validated ANF-extraction path (`chiH_anf_on_box`,
`f_anf_on_box` + polar extraction) on **60,000 random valid interior points
(L3-L6): 0 mismatches**; the bipartite Gauss evaluator was validated against
the library Gray-code engine and brute force on 300 random bipartite forms
(d = 4..12): 0 mismatches; and the whole structural prediction against ground
truth (direct engine at L<=5, Gray-code engine above, engines cross-validated)
on **103,514 points over all interior cells L3-L7 (exhaustive L3-L5,
stratified L6-L7, seeded): 0 violations** (V2). The per-point law check
against ground truth (V6) is reported in §6.

## 3. Law I3 (the five-regime value law; PROVED-FINITE, machine)

For the interior (`rp = 0`, `r < 2t`, `t >= 2`, `chiH != 0`,
`1 <= p0 <= min(r-1, L-1)`), with `SS = SS(chiH; Box(0)) = (-1)^(h_(p0-1))
2^(2L-p0)` (the unified staircase at rp=0), `S2v = SJ|_(chiH=0)` (Theorem S2
value at the same `chiD, chi`), and `f0 = alpha^T B beta`:

```text
r <= t+p0-2   (staircase deep):   SJ = (-1)^f0 . SS
r = t+p0-1    (precritical):      SJ = (-1)^(f0 + 1) . SS
r = t+p0      (critical line):    SJ in {0} ∪ {(-1)^sig 2^(2L-s) :
                                                  0 <= s <= p0-1}
                                  (data-dependent; complete value set at
                                  every exhaustively censused cell)
r = t+p0+1    (postcritical):     SJ = -2^(2L-r+t)  =  -S2v
r >= t+p0+2   (f deep):           SJ = +2^(2L-r+t)  =  +S2v
```

Readings.

- Off the critical line the value is **rigid in the data**: on the staircase
  side SJ equals the pure-staircase value up to the global sign `(-1)^f0`
  (the same sign displacement as in the far law J3f — the f-part acts only
  through `f0`); on the f side SJ equals the `chiH = 0` value exactly (the
  staircase is invisible). The two neighbours of the critical line flip the
  sign once each.
- Magnitudes: `|SJ| = 2^(2L - max(p0, r-t))` off the critical line (both
  scales `2^(2L-p0)` and `2^(2L-(r-t))` — the staircase and Theorem-S2
  magnitudes — and the larger one wins), while **on the critical line both
  scales coincide** (`r - t = p0`) and the value **drops strictly below**
  them: `s <= p0-1`, plus zeros. The critical line is a genuine resonance
  band of the two sheets of Lemma I2.
- Never-zero off the critical line; zeros only on the line (and at `p0 = 0`,
  see §4).
- In particular the divisibility law S7 follows with room to spare:
  `2^(2L-1-max(r-1,2p0-1)) | SJ`.

Machine verification of Law I3 (all exact, per point against ground truth):
- value-set level: all 402 interior cells of the committed censuses
  `open2_all_chiH_per_p0_L3..L8` (exhaustive L3-L5, stratified L6-L8): every
  rigid cell a singleton with the predicted magnitude and sign, every
  critical cell inside the predicted range: 0 violations (`lawcheck`).
- per-point level: V6 (L3-L5 exhaustive, L6-L8 stratified; counts in §6 and
  `results/g4_short_interior.json`): 0 violations.
- invariance level: V8 (pointwise equality `SJ(chiH) = ±S2v` on the f side,
  `SJ(chiH) = ±(-1)^f0 SS` on the staircase side; 30,000-trial sweep): 0
  violations.
- structural level: V2 (above): 0 violations.

## 4. The two mirror rows: `chiH = 1` (`p0 = 0`) and `chiH = 0`

**Law I6 (`chiH = 1`; PROVED-FINITE, exhaustive L3-L5 + stratified L6-L8, all
cells).** With `p0 = 0`:

```text
r <  t:    SJ = 0                    (always; the v_0 linear bit kills the
                                      fully degenerate sum)
r =  t:    SJ in {+2^(2L), -2^(2L)}  (both signs occur; no zeros)
r =  t+1:  SJ = -2^(2L-1)
r >= t+2:  SJ = +2^(2L-r+t)
```

(the last two rows are the postcritical/f-deep rows of Law I3 at `p0 = 0`,
where they agree with the `-S2v`/`+S2v` pattern; the first two rows are the
degenerate low side, where the deep-low value `(-1)^f0 SS = 2^(2L)` collapses
to 0 — the only structural deviation of the `p0 = 0` row from the `p0 >= 1`
law).

**Corollary S2' (`chiH = 0`; refinement of Theorem S2; machine, exhaustive
L3-L6 all cells).** On the nonzero cells of Theorem S2 the data-dependent
sign bit `C XOR eta.w0` is constant:

```text
r >  t:    S2v = +2^(2L-r+t)   (rigid +, all chiD, all chi)
r =  t:    S2v = 0             (identically)
r <  t:    S2v = (-1)^sig 2^(2L),  sig data-dependent (50/50 over the cell)
```

So on `r > t` Theorem S2 collapses to the clean closed form above (no
conditions), and the Law-I3 f-deep rows `SJ(chiH) = S2v` become explicit.

## 5. The critical line `r = t + p0`

On the critical line the two rigid mechanisms resonate and the answer is
genuinely data-dependent. What is proved / known:

- **Range law (machine, all cells L3-L8 + L7-L9 census):**
  `SJ in {0} ∪ {(-1)^sig 2^(2L-s) : 0 <= s <= p0-1}` — in particular the value
  never reaches either rigid scale `2^(2L-p0) = 2^(2L-(r-t))`.
- **Completeness (machine, every exhaustively censused cell):** all `2*p0`
  nonzero values `±2^(2L-s)`, `0 <= s <= p0-1`, AND `0` occur in every
  exhaustive critical cell observed (e.g. `(t=4, r=7, p0=3)`:
  `{0, ±2^(2L), ±2^(2L-1), ±2^(2L-2)}`).
- **Exact evaluation:** per data point, `(s, sig)` is computed exactly by the
  Lemma-I2 algorithm (rank + kernel + elimination sign of the explicit `K`).
- **What resists a closed form.** The rank of `K = H_h + K_f` on the critical
  line is genuinely `c`-dependent (probe: varying the low chi digits at fixed
  `(chiD, chiH)` changes `K` in 61 of 400 trials), so the value depends on the
  chi digits and not only on `(t, r, p0, chiH, chiD)`. The promotion path is
  the two-sheet rank identity (§7, OPEN-2): off the critical line
  `rank(H_h + K_f) = max(p0, r-t)` with explicit kernel descriptions; on the
  line the h-sheet (top anti-diagonals `i+j+1 <= p0`) and the B-sheet
  (supported on `i+j >= t-1` by INNER Lemma 7) interleave, and the resonance
  analysis of the interleaved anti-diagonals is the missing algebraic step.

### 5b. The two sheet-rank laws (Lemmas I4, I5; PROVED-GENERAL)

Write `X = floor((r-1)/2)`, `Y = floor((r-2)/2)` (`|Ix| = X+1`, `|Iy| = Y+1`
slots on each side), and recall `D = max(r-1, 2p0-1)`, so `X+Y = D-1` and
`X+Y >= 2p0-2`, `X >= p0-1`, `Y >= p0-1`.

**Lemma I4 (h-sheet rank).** The `chiH`-sheet of `K`, `H_h[i][j] = h_(i+j+1)`
(`h_k` the digits of `chiH`, `h_k = 0` for `k > p0`, `h_(p0) = 1`), has

```text
rank H_h = p0        (p0 >= 1; the sheet vanishes at p0 = 0).
```

*Proof.* Upper bound: column `j` is `(h_(i+j+1))_(0<=i<=X)`, the fixed window
vector `(h_1, ..., h_(X+1))` — whose entries above index `p0` vanish —
down-shifted by `j`; hence all columns lie in the span of the `p0` down-shifts
of `(h_1, ..., h_(p0))`, so `rank <= p0`. Lower bound: since `p0-1 <= X` and
`p0-1 <= Y`, the index window `i in [p0-1-Y, min(X, p0-1)]` has exactly `p0`
rows; on these rows and the matching anti-diagonal columns `j = p0-1-i` the
submatrix has entries `h_(i+j+1) = h_(p0) = 1` on the anti-diagonal
`i+j+1 = p0` and `h_k = 0` for `k > p0` (all entries below the anti-diagonal
in the anti-diagonal ordering vanish). An anti-triangular matrix with 1s on
its anti-diagonal has determinant 1, so `rank >= p0`. ∎

**Lemma I5 (B-sheet rank).** The f-sheet kernel `Bt = (rho_(i+j))` on
`Ix x Iy` (`rho_m = r_(m-t+1)` for `m >= t-1`, `0` otherwise, where
`r(z)c(z) = 1 mod z^t`, `r_0 = 1`) has

```text
rank Bt = max(0, r-t).
```

*Proof.* If `r <= t` then `max i+j = X+Y = r-2 < t-1`, so every entry vanishes
and the rank is 0. Let `r >= t+1` and `w = r-t = X+Y-(t-1)+1 >= 1`. Upper
bound: column `j` is `(rho_(i+j))_(0<=i<=X)` = the window vector
`(rho_(t-1), ..., rho_(X+Y))` — of length exactly `w` — down-shifted by
`t-1-j >= 0` (note `j <= Y <= t-1`); so all columns lie in the span of `w`
down-shifts of a length-`w` vector and `rank <= w`. Lower bound: the corner
submatrix on rows `i in [t-1-Y, X]` and columns `j in [t-1-X, Y]` (both
windows of size `w`) has, in shifted coordinates `i' = i-(t-1-Y)`,
`j' = j-(t-1-X)`, entries `rho_(i'+j'+2(t-1)-(X+Y))` which vanish for
`i'+j' < w-1` and equal `rho_(t-1) = r_0 = 1` on `i'+j' = w-1`: again
anti-triangular with anti-diagonal 1s, determinant 1, `rank >= w`. ∎

**What these give and what they do not.** Lemma I4/I5 identify the two rigid
scales of Law I3 with the ranks of the two sheets (`s = p0` on the staircase
side, `s = r-t` on the f side). They do **not** by themselves give the
off-line law `rank(H_h + K_f) = max(p0, max(0, r-t))`: `K_f` is the
ladder-pulled, symmetrized f-sheet (its entries are `c`-weighted sums of
`B`-entries through the two-term `lambda`-functionals), so neither
`rank K_f = rank Bt` nor the rank of the sheet *sum* follows formally. Both
are machine laws (V12b/V12c: rank law 0 bad over 205,760 adversarial-grid
points, including windows `c = 1 + q^(r-1)`; critical-line range `s <= p0-1`:
V7 `crit_range_bad = 0` over 2.38M points); the algebraic composition step
remains OPEN-2 below.

## 6. Machine totals and the L7-L9 census

All numbers exact; scripts and logs in `~/scratch/g4int/` (session `g4int`),
engines cross-validated as in §2. Machine-readable mirror:
`results/g4_short_interior.json`.

**Engine validation (V1/V2, this session).** Comparator closed-form vs ANF
extraction: 60,000 random valid interior points (L3-L6), 0 mismatches;
bipartite Gauss evaluator vs Gray-code engine and brute force: 300 forms,
0 mismatches; structural prediction vs ground truth: 103,514 points over all
interior cells L3-L7 (exhaustive L3-L5, stratified L6-L7, seeded): 0
violations.

**Per-point law sweep (V6).** Law I3/I6/S2' vs ground truth per point,
L3-L5 exhaustive / L6-L8 stratified (seeded): **222,120 points, 0 law
violations, 0 range violations, 0 engine disagreements**.

**L7-L9 census (V7).** Seeded sweep with caps (`chiD <= 10` of `2^(L-1)`
sampled per `t` unless `<= 12`, `chi` exhaustive iff `2^(r-1) <= 64` else 12
samples, `chiH` exhaustive iff `2^p0 <= 64` else 16; GT subsample `1/16` at
`L < 9`, `1/32` at `L = 9`):

```text
L7: 503,648 points, 142 cells (19 exhaustive, 123 chiH-exhaustive)
L8: 770,552 points, 223 cells (19 exhaustive, 192 chiH-exhaustive, 12 stratified)
L9: 1,101,680 points, 330 cells (19 exhaustive, 275 chiH-exhaustive, 36 stratified)
total: 2,375,880 points; GT checks 113,870: gt_bad 0, law_bad 0,
       crit_range_bad 0.
```

Cell regimes: 392 I-low, 111 I-high, 128 p00, 64 I-crit (all L7-L9 combined).
**Critical-line completeness at L7-L9: all 64 critical cells show exactly the
full predicted value set `{0} ∪ {±2^(2L-s) : 0 <= s <= p0-1}`** (e.g.
`(t=2, r=3, p0=1, L=9)`, exhaustive: `{0, ±2^18}`; `(t=5, r=9, p0=4)`,
chiH-exhaustive: `{0, ±2^(2L), ±2^(2L-1), ±2^(2L-2), ±2^(2L-3)}`).

**Adversarial re-check at `L = 2t+2, 2t+3` (V12b/V12c).** Because cells
`(t, r)` exist at every `L >= ceil((r+2)/2)` but were exhaustively verified
only at small `L`, the law and the rank law were re-run at the FIRST large
`L` values with ALL `2^t` characters `chiD` and adversarial windows
(`c = 2^r - 1` all-ones; `c = 1 + q^(r-1)` maximally sparse; mid-sparse;
alternating; 2 random): cells `(3,5),(4,7),(5,8),(5,9),(6,10),(6,11),(7,12),
(7,13)` at `L = 2t+2, 2t+3`, all valid `p0`, `chiH = (1<<p0) | low` with
`low in {0, 1, 1<<(p0-1), (1<<(p0-1))+1}`:

```text
205,760 points; value law 0 violations; rank law (rank K = max(p0, max(0,r-t))
off the critical line, rank K <= p0-1 on it) 205,760 trials, 0 violations;
GT spot checks 12,979: 0 bad.
```

**Fixed-data L-stability.** For fixed `(chiH, chiD, chi)` the scans
`L = L0..12` show `SJ(L) = 4^(L-L0) . SJ(L0)` (magnitude `s` and sign
L-independent; the `2^(2L-1-D)` divisibility factor in action) — checked on
all probe points of the harness-bug investigation (§8 item 8).

**Invariances (V8).** 30,000-trial sweep: deep-side invariance
`SJ(chiH) = S2v` (6,429 pts, 0 bad), precritical invariance (5,269 pts, 0
bad), `chiH`-digit invariances (deep 474, boundary 966, 0 bad).

## 7. Ledger

**PROVED-GENERAL** (written proofs at general L, reducing to proved-general
inputs J0, INNER Lemma 7, INNER Theorems A/B):

1. Lemma I1 (tail truncation, `SJ = 2^(2L-1-D) G`, `D = max(r-1, 2p0-1)`).
2. Lemma I2(a,b) (exact ANF of the staircase sheet; exact polar/linear/const
   of the f-sheet including the square-collapse linear terms).
3. Lemma I2(c) (same-parity cancellation of the total polar — the new
   structural theorem; proof via the Hankel structure `B[i][j] = rho_(i+j)`
   and the shifted-convolution symmetry).
4. Lemma I2(d) (exact Gauss evaluation: zero criterion, `|SJ| in {0} ∪
   {2^(2L-s)}`, `s = rank K`, sign algorithm) and the strengthened magnitude
   bound `s <= ceil(D/2)` (subsumes divisibility law S7).
5. Lemma I4 (h-sheet rank: `rank H_h = p0`) and Lemma I5 (B-sheet rank:
   `rank Bt = max(0, r-t)`) — §5b, anti-triangular corner + shift-span
   arguments at general `(L, t, r, p0)`.

**PROVED-FINITE** (exact machine laws over all existing cells; the final
algebraic step open):

6. Law I3 (five-regime value law with both invariances, both flip lines, and
   the critical-line range; per-point ground-truth checks: V6 222,120 pts,
   V7 2,375,880 pts L7-L9, V12b/c 205,760 adversarial pts — all 0
   violations).
7. Critical-line completeness `{0} ∪ {±2^(2L-s), s <= p0-1}`: observed at
   EVERY exhaustively censused cell (committed L3-L6 censuses + V6 L3-L5)
   and at all 64 critical cells of the L7-L9 census (V7), stratified cells
   included.
8. Law I6 (`chiH = 1` row) and Corollary S2' (`chiH = 0` sign rigidity).
9. The off-line rank law `rank K = max(p0, max(0, r-t))` and the on-line
   bound `rank K <= p0-1` (205,760 adversarial trials + 2.38M census pts).

**OPEN:**

10. Algebraic proof of the off-line rigidity at general `(t, r, p0)`:
    `rank(H_h + K_f) = max(p0, max(0, r-t))` (Lemma I4/I5 prove each sheet's
    rank; the composition through the ladder pullback + symmetrization, and
    the exact sign displacement — the `(-1)^f0` / `±S2v` equalities — remain
    open). The two-sheet picture, the convolution symmetry of Lemma I2(c),
    and the resonance reading are written; the missing step is the rank
    identity for the sheet sum.
11. Closed form for `(s, sig)` on the critical line `r = t+p0` (exact
    algorithmic evaluation available; the data-dependence on the chi digits
    is real — `K` varies with the low chi digits in 61 of 400 probes — so
    the formula must involve them).
12. Items carried from `G4_OPEN_CLASSES.md` §6 (collapse-law invertibility,
    hybrid sign boundary at general t, `f0 = chiD_(t-1)`) and JOINT_LAYER_G4
    OPEN-3/OPEN-4.
13. The boundary row `p0 = r` at `rp = 0` (censused in the committed JSONs,
    not attacked here) and the far regime `p0 > r` (J3f, proved-general
    already).

## 8. Failed formulas (negative knowledge)

1. **K = Bt in v-coordinates.** The first closed-form guess took the f-sheet
   to be the rectangular block `B[Ix, Iy]` on the interlaced coordinates
   (the λ-coordinate picture of Theorem S2). Wrong: the ladder rows mix the
   coordinates, and in v-coordinates the f-sheet is the pulled form
   `M + M^T` (Lemma I2(b)). Detected by the V1c comparator (35/400 mismatches
   before the fix).
2. **Missing square-collapse linear terms.** `ell_f = (B beta).lambda_x +
   (B^T alpha).lambda_y` is incomplete: the `v_p^2 = v_p` collapses of
   `lambda_x^T B lambda_y` contribute `M[p][p]`. Detected by the same
   comparator (115/400 ell mismatches, e.g. the slot-0 bit differs by `f0`).
3. **`par(sum(...))` vs `sum(...) % 2`.** The `(B^T alpha)_j` extraction used
   the popcount-parity of the integer SUM of 0/1 terms (`par(2) = 1`) instead
   of the parity of the count (`2 % 2 = 0`) — a silent wrong bit on every even
   count. Detected by the V1b/V1c double path (6 residual mismatches); this
   is exactly the failure class the session protocol warns about.
4. **`p0 > L-1` cells.** A comparator run allowed `p0 = 5` at `L = 5` (chiH
   width L), where the library silently truncates digits `>= L`; 705 spurious
   "mismatches". All sweeps now enforce `p0 <= min(r-1, L-1)`.
5. **J3f sign on the interior.** The guess `sgn = (-1)^(f0 + h_(p0-1))` (the
   J3f form) is correct on the staircase-deep band but fails on the
   precritical line (needs the extra flip) and says nothing on the f side.
6. **Global S2 sign rigidity.** First formulation ("the S2 sign is rigid per
   (t,r)") is false at `r < t` (50/50 variation, 1486 probe violations in the
   first V8 run); the correct statement (Corollary S2') restricts rigidity to
   `r > t` and was re-verified exhaustively at L3-L6.
7. **Cross-type property of the truncated ladder.** The pushed staircase
   through the TRUNCATED ladder has same-parity monomials (33 pure-parity
   monomials over 200 random cells) — item 11 of `G4_OPEN_CLASSES.md` (no
   pure-lx/pure-ly monomials) is a FULL-ladder fact and does not extend; the
   v-coordinate (bipartite) framework is the correct one.
8. **The `p0`-off-by-one phantom cascade (test-harness, not math).** Three
   successive waves of apparent counterexamples to Law I3 and to the rank
   law — "sparse-window `c = 1 + q^(r-1)` breaks the deep/precritical sign
   and magnitude laws" (with `gt` values confirmed by the ANF engine), then
   "dense windows break them at `r - t >= 4`" (V9), "every window violates at
   `(t=5, r=9)`" (V10), "`r-t = 3` fails at large `L`" (V11), then V12's
   576 violations — ALL had one cause: the probe scripts built
   `chiH = 1 << (p0-1)` (or `(1 << p0) | low` with `low >= 2^p0`), whose ACTUAL
   top digit is `p0-1` (resp. higher), so every "law prediction" was made at
   the wrong `p0`. The ground-truth values were correct; the labels were not.
   E.g. the flagship "violation" `(t=5, r=9, p0=3, c = 1+q^8, gt = +2^(2L-4))`
   is the LAW-CONFORMING `p0 = 2` deep value. Correct-by-construction reruns
   (V12b/V12c, `assert top0(chiH) == p0`): 205,760 points, 0 violations.
   Lesson recorded: in this layer `p0` is DERIVED (`p0 = top0(chiH)`); any
   script that constructs `chiH` from a desired `p0` must assert the derived
   value back. The committed sweeps (V6/V7) were immune (they iterate `chiH`
   and derive `p0`).

## 9. Hostile self-critique

1. **Double-path discipline.** Every structural object (ANF, polar, linear
   part, constant) exists twice: closed-form construction and pointwise ANF
   extraction from the validated library primitives; they were compared
   entrywise on 60,000 random points, and the Gauss evaluator separately
   against brute force and the library engine. The three real bugs found
   (items 1-3 of §8) were all caught by path disagreement, not by ground-truth
   failure — the ground truth would have absorbed two of them silently on
   small cells.
2. **Cells appear as L grows.** The five-regime law is per-point checked
   against ground truth at L3-L5 exhaustively; L6-L8 and the L7-L9 census are
   stratified (seeded, caps recorded). The critical-line completeness is only
   claimed at exhaustively censused cells. The t >= 5 critical cells at
   p0 = t-1 first exist at L >= 2t-2... (cells `(L, t, r = 2t-1, p0 = t-1)`
   need `L >= t+1`); the largest census cells are stratified, not exhaustive.
3. **Library trust chain.** The ground truth chains to the prior sessions'
   cross-validation against the repo composition semantics
   (`lam_gt` vs composition, `W_gt` vs two-engine inner sums); this session
   added engine-disagreement spot checks (direct vs Gray-code) inside every
   sweep (0 disagreements). No C was used; no floating point anywhere.
4. **Honesty boundary of "rigid".** "Rigid in the data" means: the value
   (magnitude and sign) is the predicted function of `(L, t, r, p0, f0,
   h_(p0-1))` (staircase side) resp. of `(L, t, r)` alone (f side) — checked
   per point; the f-side rigidity includes independence from `chiD, chi,
   chiH` digits (V7 law checks re-verify this at L7-L9 per swept point).
5. **What would falsify this note.** One counterexample point at any
   `(L, t, r, p0)` against Law I3/I6/S2' or against the Lemma-I2 evaluation;
   all point-level data are reproducible from the seeds in the result JSON.
6. **The session's own false alarms are part of the record.** The phantom
   cascade (§8 item 8) consumed a large fraction of the session and produced
   THREE draft conclusions ("the rigid law fails for sparse windows", "...for
   `r - t >= 4`", "...beyond `r - t = 3` at large `L`") that were all wrong
   and are retracted here; they are kept in §8 because the failure pattern
   (a harness labelling bug that survives GT cross-checks, since GT labels
   the same point correctly) is exactly the kind of error that poisons
   downstream sessions if silently dropped. The positive content of this
   note was re-established only after the correct-by-construction reruns.
7. **Coverage honesty.** Exhaustive point coverage holds at L3-L5 (V6) and
   for 19 small cells per L in V7; everything at `L >= 6` beyond those is
   seeded stratified sampling with recorded caps — the laws are verified ON
   the sampled points, not proved over unsampled ones (that is what the
   ledger's PROVED-FINITE vs OPEN split records).
