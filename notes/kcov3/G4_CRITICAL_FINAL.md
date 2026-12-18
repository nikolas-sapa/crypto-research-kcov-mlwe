# G4_CRITICAL_FINAL — the critical-line residue closed: rank composition, head invertibility, and the (s, sig) closed form

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-18.
Branch: `research/kcov-iv-invariance-20261216`. No existing repo file was
edited; this note and `results/g4_critical_final.json` are new files. Scratch
(all scripts/logs/JSONs, this session's own): `~/scratch/g4_final/`
(`g4core.py` — the self-contained exact core; `smoke1.py`; `probe1–4.py`;
`battery_g4final.py`; `battery_run1.json`, `battery_run2.json`), with
**read-only** reuse of the certified prior engines
`~/scratch/g4int/engine.py`, `~/scratch/g4open/lib.py`,
`~/scratch/g4crit/e4_sign.py`/`e6blib.py` (engine cross-checks and ground
truth only).

Inputs read in full before writing: `notes/kcov3/G4_CRITICAL_LINE.md` (the
residue's definition; Theorems C1–C5), `notes/kcov3/G4_SHORT_INTERIOR.md`
(Lemmas I1/I2/I4/I5, Law I3), `notes/kcov3/O4_R_LAWS.md` and
`notes/kcov3/O1_COLLAPSE_LEMMA.md` (the invlim(2) blocker list state),
`notes/kcov3/UNIFIED_PROOF_DRAFT.md` §5 G18 entry,
`notes/kcov3/G4_OPEN_CLASSES.md` §4 (the hybrid cascade and the (H-a)/(H-b)/(H-c)
sign forms — the displacement-form precedent),
`notes/kcov3/G18_SUMMATION.md` §4 (blocker authority).

---

## 0. Result summary and ledger (read this first)

The G4 critical-line residue — the **last item** on the invlim(2) blocker
list — consisted of four sub-items (`G4_CRITICAL_LINE.md` §7 item 12, §9;
`G18_SUMMATION.md` §4 item 2): (i) the rank-composition law
`rank K = max(p0, max(0, r-t))` off the line; (ii) head invertibility
`s = tau+1` on the line; (iii) the sign-displacement proofs; (iv) a
non-algorithmic closed form for `(s, sig)` on the line. Status now:

| sub-item | status before | status now |
|---|---|---|
| (i) rank composition off-line | machine law (V12b/c, V7, R4) | **CLOSED — PROVED-GENERAL** (Theorem G2, §2) |
| (ii) head invertibility `s = tau+1` | machine law | **CLOSED — PROVED-GENERAL** (Theorems G1+G5, §1/§5) |
| (iv) non-algorithmic `(s, sig)` closed form | open (C4 algorithmic only; `degprobe` never ran) | **CLOSED — explicit digit formulas** (Theorems G3, G5, G6, §3/§5/§6); `degprobe` answered (§8/S5) |
| (iii) sign displacements | machine laws | **mostly closed** (Theorem G8a PROVED-GENERAL; the two auxiliary piece-identities G8b carried at exact-symbolic + machine grade — §7, stated honestly) |
| `p0 = 1` residual (the `(2,1,3)` zero locus) | open | **CLOSED — PROVED-GENERAL** (Theorem G7: the exponent collapses to `f0 ⊕ (h_0 ⊕ chiD_(t-1)) v_0`; zero ⟺ `h_0 != chiD_(t-1)`) |
| the second law / top laws C2 | proved via two-parity computations | re-derived in one line each from the new profile identity (§3 corollaries) |

**Headline mechanism.** Everything follows from one observation the
predecessor's corner analysis missed: for a **Hankel** matrix, the
anti-triangular corner read off the **profile's own top anti-diagonal**
`T = max{m : g_m = 1}` has determinant 1 — the "junk band" that corrupts the
deeper sheet's corner sits strictly on the *harmless side* of that
anti-diagonal in the triangular ordering. The correct corner set is not the
h-sheet's corner (anti-diagonal `p0-1`) nor the B-sheet's corner
(anti-diagonal `t-1`) — it is the **profile top** `T`, which the committed
top laws (C2) already pin to 1 in every regime: `T = p0-1` off-line on the
staircase side, `T = w-1` off-line on the f side, `T = tau <= p0-2` on the
line (the resonance). The recorded obstruction ("the junk band corrupts the
deeper sheet's corner") is thereby dissolved: the junk band occupies
anti-diagonals strictly *below* the profile top, and below-top entries land
strictly above the diagonal of the anti-triangular corner matrix, where they
cannot affect the determinant.

**Headline (for the campaign ledger).** With the rank-composition law and the
`(s, sig)` closed form proved at general `(t, r, p0)`, the G4 critical-line
residue no longer blocks anything in the G18 algebra; the exact status of the
conclusion is stated in §10, with the complete lemma-consumption list and the
honest grading of the one residual piece (G8b).

All arithmetic is exact (Python ints, XOR/parity; no floats; no C — no total
here approaches fixed-width register limits, and the layer's established
discipline is seeded double runs instead of compilation, per
`G4_CRITICAL_LINE.md` §8 item 7). The battery ran twice with identical
configuration; the JSONs are compared modulo timing fields.

---

## 1. Theorem G1 (Hankel top-corner lemma; PROVED-GENERAL)

**Setting.** An interior point `(L, t, r, chiD, c, chiH)` (all conventions as
in `G4_CRITICAL_LINE.md` §0). By Theorem C1 (PROVED-GENERAL, committed) the
coupling matrix is Hankel on the full `L x L` block: `K[i][j] = g_(i+j)` with
the explicit profile `g_m = h_(m+1) XOR Psi_m` (`0 <= m <= 2L-2`).

**Theorem G1.** Suppose the profile has a top: `T = max{m : g_m = 1}` exists
with `0 <= T <= L-1` (and `g_m = 0` for `T < m <= 2L-2`). Then the head

```text
K_T = ( g_(i+j) )_{0 <= i, j <= T}          ((T+1) x (T+1))
```

has determinant 1 over F2. Consequently `T+1 <= rank K`; and if
`supp g <= [0, T]` (so that the C1 span bound gives `rank K <= T+1`), then

```text
rank K = T + 1   exactly,   with K_T the invertible head.
```

*Proof.* Order the head's rows by ascending `i` and its columns by
**descending** `j`; write the entry at position `(a, b)` (`a, b in [0, T]`) as
`S[a][b] = g_(T + a - b)` (rows `i = a`, columns `j = T - b`). Then:

- `a > b`: `T + a - b > T` ⟹ `g = 0` (top-of-profile hypothesis);
- `a = b`: `g_T = 1`;
- `a < b`: unrestricted — **this is where the junk band lives, and it is
  strictly above the diagonal of this ordering**.

So `S` is upper triangular with unit diagonal; `det S = 1` over F2 regardless
of the strictly-upper entries. The span bound is C1's (columns of a Hankel
matrix with profile supported on `[0, T]` lie in the span of the `T+1`
windows of `e_0, ..., e_T`). QED.

**Why this dissolves the recorded obstruction.** `G4_CRITICAL_LINE.md` §7
item 12 localized the failure of the Lemmas-I4/I5 corner arguments: the two
sheets' bands are nested (`f` on `[0, w-1]`, `h` on `[0, p0-1]`), so each
sheet's own corner submatrix has entries *below its corner anti-diagonal*
dirtied by the shallower sheet. The two attempted corners were the h-sheet's
(anti-diagonal `p0-1`, dirty when `w >= 1`) and the B-sheet's (anti-diagonal
`t-1`, dirty when `2w >= t+1` or `p0 + w >= t+1`). Both attempts peel a corner
whose anti-diagonal is *not* the profile top — and both fail only because
entries on their *vanishing side* get dirtied. The profile top `T` is the
unique anti-diagonal with the two required properties simultaneously:
`g_T = 1` (a corner anti-diagonal of 1s) and `g = 0` strictly above it (a
clean vanishing side). G1's ordering puts every dirty anti-diagonal `< T`
strictly above the corner diagonal, where dirt is determinant-invisible. The
shifted-corner attempt recorded in item 12 ("any `p0`-window of anti-diagonals
contains indices below the junk-free zone; the would-be anti-diagonal carries
`h`-digits, not 1s — so it is not anti-triangular") fails precisely because it
looks for 1s at `h`-digit positions; the profile top is where the 1s actually
are (C2's top laws).

## 2. Theorem G2 (rank composition off the line; PROVED-GENERAL)

At every interior point with `r != t + p0`:

```text
rank K = max(p0, max(0, r-t))       (never zero)
```

*Proof.* Three regimes; in each we identify the profile top `T` and apply G1
(the span bound `supp g <= [0, T]` holds by construction of `T`):

1. **`r <= t`** (`w = r-t <= 0`). Corollary C1.1 gives `Psi = 0` identically,
   so `g_m = h_(m+1)`: `supp g = [0, p0-1]` with `g_(p0-1) = h_(p0) = 1`.
   Top `T = p0-1 <= L-1` (as `p0 <= L-1`). G1: `rank K = p0 = max(p0, 0)`.
2. **Staircase side** `t < r < t+p0` (`1 <= w <= p0-1`). By C1.1,
   `supp Psi <= [0, w-1] ⊆ [0, p0-2]`; and `h_(m+1) = 0` for `m >= p0`.
   Hence `g_m = 0` for `m >= p0`, while `g_(p0-1) = h_(p0) XOR Psi_(p0-1) =
   1 XOR 0 = 1` (also C2.ii directly). Top `T = p0-1`. G1:
   `rank K = p0 = max(p0, w)` (as `w <= p0-1 < p0`).
3. **f side** `r > t+p0` (`w >= p0+1`). `h_(m+1) = 0` for `m >= w > p0`, and
   `Psi_m = 0` for `m >= w` (C1.1): `g_m = 0` for `m >= w`, while
   `g_(w-1) = h_w XOR Psi_(w-1) = 0 XOR 1 = 1` (C2.iii). Top `T = w-1`
   (`w-1 <= L-1`: `w = r-t < t <= ...`; explicitly `w <= min(t-1, 2L-2-t) <=
   L` — from `r < 2t` and `r <= 2L-2`). G1: `rank K = w = max(p0, w)` (as
   `w >= p0+1 > p0`).

In all three regimes `rank >= 1` (as `p0 >= 1` resp. `w >= 1`): the rank never
vanishes off the line. QED.

This closes the composition step at the smallest recorded dirty cells —
`(t, p0, r) = (3, 2, 4)` (staircase side, `w = 1`) and `(3, 1, 5)` (f side,
`w = 2`) — and at **all** off-line points at once. The obstruction analysis
of `G4_CRITICAL_LINE.md` §7 item 12 is thereby resolved by corner
*replacement*, not by a new estimate: the naive corners fail, the profile-top
corner cannot fail.

## 3. Theorem G3 (the profile S-reduction; PROVED-GENERAL) — and C2 re-derived

**Theorem G3.** For every interior point, with `S_n := c_n XOR (chiA star
chiB)_n` (the **S-series**: window digit XOR interlaced product; note
`supp S <= [0, r-1]` since `supp c = [0, r-1]` and `supp(chiA star chiB) <=
X+Y = r-2`), the f-sheet profile is

```text
Psi_m =  XOR_{j=0}^{t-1} rD_j . S_(m+t+j)          (every m >= 0),
```

where `rD = (rD_0, rD_1, ...)` are the digits of the chiD-inverse series
`rD(z) cD(z) = 1 mod z^t` (`rD_0 = 1`, `cD(z) = 1 + d_(t-1) z + ... +
d_1 z^(t-1)`; this is the `r`-series of `G4_CRITICAL_LINE.md` §0, the
`rho`-source of C1).

*Proof.* In C1's formula, apply the F2 Frobenius identity to the
self-convolutions: for any F2 vector `u`, `(u star u)_n = u_(n/2) . [2 | n]`
(the polynomial `u(z)^2 = u(z^2)` over F2 — cross terms cancel pairwise). So

```text
(chiA star chiA)_(m+k+1) = [m+k+1 even] . chiA_((m+k+1)/2) = [m+k+1 even] . c_(m+k+1),
(chiB star chiB)_(m+k)   = [m+k even]   . chiB_((m+k)/2)   = [m+k even]   . c_(m+k+1),
```

(using `chiA_u = c_(2u)`, `chiB_v = c_(2v+1)`); exactly one of the two
indicators is 1, so their XOR is `c_(m+k+1)`. Hence the C1 bracket is
`c_(m+k+1) XOR (chiA star chiB)_(m+k+1) = S_(m+k+1)`, and with `k = t-1+j`
(`rho_(t-1+j) = rD_j`) the claim follows. QED.

**Corollaries (each one line; C2 re-derived).**

- **C1.1** (`Psi_m = 0` for `m >= w`): every index `m+t+j >= w+t = r` exceeds
  `supp S = [0, r-1]`. ∎
- **C2.iii** (f-side top): `Psi_(w-1) = XOR_j rD_j S_(r-1+j) = rD_0 . S_(r-1)
  = c_(r-1) XOR (chiA star chiB)_(r-1) = 1 XOR 0 = 1`. ∎
- **C2.i** (resonance): on the line `w = p0`: `g_(p0-1) = h_(p0) XOR
  Psi_(p0-1) = 1 XOR 1 = 0`. ∎
- **C2.ii** (staircase top **and** the second law, with the flip explained):
  `g_(p0-1) = h_(p0) XOR Psi_(p0-1) = 1 XOR 0 = 1` (stair side: `p0-1 >= w`).
  For the second anti-diagonal, `Psi_(p0-2) = XOR_{j <= w-p0+1} rD_j S_(r-2+j)`
  (indices `<= r-1` force `j <= w-p0+1`): on the staircase side `w <= p0-1`
  the range is empty **unless `w = p0-1` (precritical)**, where it is exactly
  `{0}` and contributes `rD_0 . S_(r-1) = 1`. So
  `g_(p0-2) = h_(p0-1) XOR [r = t+p0-1]` — the second law, with the
  mysterious one-line flip now identified: **the precritical flip is the
  window's top digit `c_(r-1) = 1` entering the `j = 0` term of the
  S-correlation.** ∎
- **C2.iv** (monomial window): `c = z^(r-1)` ⟹ `chiA, chiB` monomial or 0
  ⟹ `chiA star chiB = 0`, `S = z^(r-1)`: `Psi_m = XOR_j rD_j [m+t+j = r-1] =
  rD_(w-1-m) . [m <= w-1]`. ∎

So the entire top-anti-diagonal machinery of the committed note (C1.1, C2,
proved there by two-parity computations) becomes consequences of the single
identity `Psi = corr(rD, S)`. The profile itself is explicit:

```text
g_m = h_(m+1) XOR XOR_{j=0}^{min(t-1, w-2-m)} rD_j S_(m+t+j)   (m <= w-2),
g_(w-1) = 1,   g_m = 0   (m >= w)        [off the line; on the line w = p0]
```

and on the critical line, for `0 <= m <= p0-2`:

```text
g_m = h_(m+1) XOR XOR_{j=0}^{p0-1-m} rD_j . (c XOR chiA.star.chiB)_(m+t+j).
```

(The `j`-truncation on the line: `S_n = 0` for `n > r-1 = t+p0-1` gives
`j <= p0-1-m`.)

## 4. Theorem G4 (the radical; never-zero off the line; PROVED-GENERAL)

**Theorem G4(a) (radical law).** At every interior point (any regime), with
`T` the profile top:

```text
ker K^T = span{ delta^E_i : i > T },     ker K = span{ delta^O_j : j > T },
```

so the zero criterion of Lemma I2(d) is exactly: **`SJ = 0` iff some `e_i`
(`i > T`) or `o_j` (`j > T`) is nonzero**, where `e, o` are the linear parts
in even/odd slot coordinates.

*Proof.* Row `i > T` of `K` is zero (`K[i][j] = g_(i+j) = 0` for `i+j > T`),
so those basis vectors lie in `ker K^T`; the dimension count
`dim ker K^T = L - rank K = L - (T+1)` (rank `= T+1` by G1's hypotheses)
matches `|{i > T}|`. Same for columns. The criterion is Lemma I2(d)
(PROWED-GENERAL, committed) with the radical now explicit. QED.

**Theorem G4(b) (never-zero off the line; PROVED-GENERAL).** Off the critical
line, `e_i = 0` for all `i > T` and `o_j = 0` for all `j > T`; hence `SJ != 0`
at every off-line interior point, with magnitude `2^(2L - max(p0, max(0,r-t)))`.

*Proof.* Read the linear parts off Lemma I2(b) (committed; the closed forms
realized in `e4`/`g4core.ell_f_parts`), in slot coordinates `p = 2i` (even)
and `p = 2j+1` (odd). Each linear coefficient has four channels; their
support bounds (component indices) are:

- **h-monomials** (I2(a)): `e_i` live only for `2i <= p0` (i.e. `i <=
  floor(p0/2)`); `o_j` live only for `2j+1 <= p0` (`j <= floor((p0-1)/2)`).
- **f-quadratic square-collapse** (`M[p][p] = XOR_k rD_k (chiA star chiB)_(p+k)`
  at even `p`; the odd-`p` analogue with the extra `(chiA star chiA)` channel):
  live only for `2i <= w-1` resp. `2j <= w-2` — the convolution support ends
  at `r-2` while `k >= t-1`.
- **Bb channel** `XOR_m (B beta)_m . chiA_(i+m)` (and the odd-slot variant):
  `(B beta)_m != 0` requires some `j` with `t-1-m <= j` and `2j+1 <= t`, i.e.
  `m >= ceil((t-1)/2)`; `chiA_(i+m) != 0` requires `i+m <= X`; together
  `i <= X - ceil((t-1)/2) <= floor(w/2)` (and `j <= floor((w-1)/2)` on the odd
  side, via `chiB_(m+j)`/`chiA_(m+j+1)` against `Y`/`X`).
- **BtA channel** `XOR_n (B^T alpha)_n . chiB_(i+n)` (odd variant with
  `chiA_(j+n+1)`): `(B^T alpha)_n != 0` requires `n >= t-1-floor(t/2)`;
  combined with `i+n <= Y` resp. `j+1+n <= X`: `i, j <= floor(w/2)`.

Every bound is `<` the off-line top `T`:

- staircase side (`T = p0-1`, `w <= p0-1`, `p0 >= 1`): the four bounds are
  `<= floor(p0/2)`, `<= floor((p0-2)/2)`, `<= floor((p0-1)/2)`, `<=
  floor((p0-1)/2)`, all `< p0` — these are the **component** bounds, and
  the radical lives at components `>= p0` (since `T + 1 = p0`): all four
  component bounds are `< p0`. ✓
- f side (`T = w-1`, `w >= p0+1 >= 2`): the bounds are `<= floor(p0/2) <=
  floor((w-1)/2)`, `<= floor((w-1)/2)`, `<= floor(w/2)`, `<= floor(w/2)` — all
  `< w = T+1`. ✓
- `r <= t` (`Psi = 0`; the f-quad channel is absent, `w <= 0`): h-monomial
  bound `< p0`, and the Bb/BtA bounds are `<= floor(w/2) <= 0 <= p0-1`. ✓

So no live linear coefficient sits beyond the top `T` off the line; by G4(a)
the zero criterion never fires off the line. (The machine law "0 zero-criterion
triggers in every off-line sweep" — V12b/c 205,760 adversarial points, R4
2,579 fresh off-line points, this note's S1/S2/S2b — is hereby a theorem.)
On the line the criterion does NOT vanish: the live bounds `~p0/2` exceed
`tau <= p0-2` whenever `tau < p0/2`, which is the source of the genuine zeros
on the line. QED.

## 5. Theorem G5 (the closed form of `s` on the critical line; PROVED-GENERAL)

On the critical line `r = t + p0`, define for `0 <= m <= p0-2` the explicit
bit

```text
G_m := h_(m+1)  XOR  XOR_{j=0}^{p0-1-m} rD_j . (c XOR chiA star chiB)_(m+t+j)
```

(`G_m = g_m` by G3; no linear algebra involved). Then

```text
tau = max{ m in [0, p0-2] : G_m = 1 }     (tau = -1 if the set is empty),
s   = tau + 1          (s = 0 at tau = -1),        s <= p0 - 1.
```

*Proof.* On the line, `g_(p0-1) = 0` (C2.i = G3 corollary) and `g_m = 0` for
`m >= p0` (G3 + C1.1), so the profile top is `T = tau` with `tau <= p0-2`;
G1 gives `rank K = tau + 1` (and the head invertibility instance `s = tau+1`
of C4 is exactly G1's `det K_tau = 1`). The `j`-truncation is the support
statement of §3. QED.

**The tau-multiplicity law (the `(4,3,7)` structure, explained).** The
committed R3 data at the smallest multi-scale cell `(t, p0, r) = (4, 3, 7)`
(`L = 5`; 8192 points) is `tau in {-1, 0, 1}` with multiplicities
`{2048, 2048, 4096}`. G5 makes this exact: the top relevant bit is

```text
G_1 = h_2 XOR rD_1            (S_5 = 0 and S_6 = 1 at this cell:
                               (chiA star chiB)_5 = c_6 c_5 = c_5 = 1's
                               cancel; (chiA star chiB)_6 = 0),
G_0 = h_1 XOR c_3 XOR c_4 XOR c_4 c_5 XOR rD_2.
```

So `tau = 1 iff h_2 != rD_1` — for each `(chiD, c)` exactly half the `chiH`
block (`h_2` free, fair): `4 . 64 . 16 = 4096` points. Given `h_2 = rD_1`, the
bit `G_0 = h_1 XOR (data)`: `h_1` free over the remaining half-block ⟹ exactly
half again: 2048 each for `tau = 0, -1`. The "structured multiplicity"
2048/2048/4096 is thereby a theorem, not an observation: **the tau-law is
`tau = max{m : G_m = 1}` with the explicit bits `G_m` of G5** — a function of
`(t, p0)` and the low digit patterns (`h_(m+1)`, the low window digits
entering `S` at indices `m+t..r-1`, and the low chiD-inverse digits `rD_j`),
exactly as the blocker anticipated.

**The `p0 = 2` one-bit formula (the §4-remark of C4, promoted).** At
`p0 = 2` on the line: `s = 1 iff G_0 = h_1 XOR S_t XOR rD_1 . S_(t+1)`, `s = 0`
otherwise (with the G4(a) zero criterion deciding `SJ = 0` when the bit is 0
and some live linear coefficient is nonzero) — the rank selection is the
explicit one-bit formula that `G4_CRITICAL_LINE.md` §4's remark demanded.

## 6. Theorem G6 (the complete `(s, sig)` closed form on the line; PROVED-GENERAL) and Theorem G7 (`p0 = 1`)

**Theorem G6.** At a critical-line point, with `tau, s` as in G5, `e_i, o_j`
the explicit linear parts (Lemma I2(b) closed forms: h-monomials + the
`ell_f` vector `M[p][p] + (B beta).Lmd_x(p) + (B^T alpha).Lmd_y(p)`), and
`f0 = alpha^T B beta`:

```text
SJ = 0                                   if some e_i (i > tau) or o_j (j > tau) != 0;
SJ = (-1)^sig . 2^(2L - s),   otherwise,  with
sig = f0 XOR dp,
dp  = XOR_{k=0}^{tau} e_k x_k,
x_0 = o_tau,   x_k = o_(tau-k) XOR XOR_{j<k} g_(tau-k+j) . x_j   (explicit).
```

*Proof.* G4(a) gives the zero criterion (the radical is the span beyond
`tau`). For the value: with all live linear coefficients inside the head
range, the bipartite Gauss sum factors as `2^(2(L-1-tau))` (free slots beyond
the head, each contributing a factor 2) times the head sum over
`e, o in F2^(tau+1)` with the invertible head `K_tau = M` (G1). Substituting
`o' = M o` (`M` invertible), the head sum is

```text
sum_(e, o') (-1)^(e.o' + le.e + lo.(M^-1 o') + f0)
  = 2^(tau+1) . (-1)^( f0 + lo.(M^-1 le) )      (o' = le forced),
```

and `lo.(M^-1 le) = le.(M^-1 lo) = dp` (M, hence `M^-1`, symmetric — Hankel).
The linear system `M x = lo_h` solved by the displayed anti-triangular
substitution is exactly `x = M^-1 lo` restricted to the head (top row first:
`x_0 = o_tau` from row `i = tau`; each row `i = tau-k` determines `x_k` since
`g_tau = 1` and `g_(>tau) = 0`), so `dp = le . x` with `x` as displayed. QED.

**Non-algorithmicity.** G5+G6 compute `(zero?, s, sig)` from the digits with:
no matrix construction, no rank computation, no pivot search, no matrix
inversion — only XOR/parity of explicit digit products (G3's S-correlation;
I2(b)'s linear parts), one maximum over `p0-1` explicit bits (the definition
of `tau`), and the `O(tau^2)` explicit back-substitution above. This is the
"non-algorithmic closed form" the blocker asked for, in the same sense the
hybrid sign laws (H-a)/(H-b)/(H-c) are closed forms: a straight-line F2
expression in the digits.

**How dependent on the digits is `sig`? (the degprobe answer).** The value
map's ANF degree over the free digits is genuinely > 1 from `p0 = 2` on and
grows: exact full-cube ANF at `(t,p0,r) = (3,2,5)` (`9` free digits): zero
indicator degree 3 (16 monomials), `dp` degree 3 (12 monomials); at `(4,3,7)` (`13` free
digits): zero indicator degree 5 (92 monomials), `dp` degree 5 (94 monomials)
— §8/S5 records the exact ANFs. So no low-degree "hand formula" exists at
these cells (the maps are genuinely nonlinear in the low digits); the
explicit-solve form of G6 is the closed form, and the long-open `degprobe`
question is answered with exact numbers.

**Theorem G7 (`p0 = 1`; the `(2,1,3)` zero locus closed; PROVED-GENERAL).**
On the critical line at `p0 = 1` (`r = t+1`), the total exponent
`E(a) = par(chiH . N(a)) XOR f(lambda(a))` on `F2^(2L)` is the affine function

```text
E(a) = f0  XOR  ( h_0 XOR chiD_(t-1) ) . v_0 ,
```

hence

```text
SJ = 0                     iff  h_0 != chiD_(t-1),
SJ = (-1)^f0 . 2^(2L)      otherwise.
```

*Proof.* (i) *The quadratic part cancels.* The h-sheet's degree-2 ANF at
`p0 = 1` is the single monomial `v_0 v_1` (I2(a): pairs `a+b = 2p0-1 = 1`,
coefficient `h_1 = 1`). The f-sheet's polar on the line at `w = 1` is the
single entry `K_f[0][0] = Psi_0 = 1` (C2.iii at `w = 1`), i.e. the monomial
`v_0 v_1`; all other f-polar entries vanish (`Psi_m = 0` for `m >= 1`, and
same-parity f-polar entries vanish unconditionally — I2(c)). Total
degree-2 ANF: `v_0v_1 XOR v_0v_1 = 0` — E is affine (no off-diagonal
monomials; diagonal collapses are part of the linear part). This also
re-derives C5's `g = 0`.

(ii) *The affine part.* The h-linear monomials are `h_0 v_0` and `h_1 v_1 =
v_1`. The f-affine part is `ell_f`; at `r = t+1` it collapses:

```text
ell_f(p) = 0                    for p >= 2,
ell_f(1) = 1,
ell_f(0) = chiD_(t-1),
```

Proof of the collapse (write `a = floor(t/2)`; `d_k = digit k of chiD`,
`d_t = 1`; recall `B[i][j] = rD_(i+j)` for `i+j >= t-1` (INNER Lemma 7),
`Lmd(n, p) = c_(p+n) + [p odd][n even] c_(p+n+1)`, `c_(r-1) = c_t = 1`,
`c_k = 0` for `k > t`, `alpha_i = d_(2i)`, `beta_i = d_(2i+1)`):

- *`p >= 2`.* `Lmd(2i, p) != 0` forces `i <= (t-p)/2` (all surviving `c`-indices
  are `<= t`); `Lmd(2j+1, p) != 0` forces `j <= (t-p-1)/2`. So every surviving
  `B`-index pair has `i + j <= t-p-1 < t-1`, below `B`'s support:
  `M[p][p] = 0`. The Bb channel needs some `m` with `(B beta)_m != 0`, which
  forces `m >= ceil((t-1)/2)`, while `Lmd(2m, p) != 0` forces `m <= (t-p)/2 <
  ceil((t-1)/2)` for `p >= 2`: empty. The BtA channel needs
  `n >= t-1-floor(t/2)`, while `Lmd(2n+1, p) != 0` forces `n <= (t-p-1)/2`,
  and `t-p-1 < 2(t-1) - 2*floor(t/2)` at `p >= 2` (check `t` even:
  `t-p-1 < t-2 <= t-p-1` fails, i.e. empty; `t` odd: `t-p-1 < t-1`): empty.
  So `ell_f(p) = 0`.
- *`p = 1`.* `M[1][1] = 0`: `Lmd(2i,1) = c_(2i+1) + c_(2i+2)` is nonzero only
  for `i <= floor((t-1)/2)` and `Lmd(2j+1,1) = c_(2j+2)` only for
  `j <= t/2 - 1`, so every surviving pair has `i+j <= t-2 < t-1`. Bb channel:
  `m` must satisfy both `m >= ceil((t-1)/2)` and `Lmd(2m,1) != 0` (i.e.
  `2m+1 <= t` or `2m+2 <= t`, so `m <= floor((t-1)/2)`): at even `t` empty;
  at odd `t` the single `m = (t-1)/2` contributes
  `(B beta)_((t-1)/2) . Lmd(t-1, 1) = (rD_(t-1) . beta_((t-1)/2)) . (c_t +
  c_(t+1)) = (1 . d_t) . 1 = 1` (since `beta_((t-1)/2) = d_t = 1` at odd `t`).
  BtA channel: `n` must satisfy both `n >= t-1-floor(t/2)` and
  `Lmd(2n+1,1) != 0` (i.e. `2n+2 <= t`): at odd `t` empty; at even `t` the
  single `n = t/2 - 1` contributes `(B^T alpha)_(t/2-1) . Lmd(t-1, 1) =
  (rD_(t-1) . alpha_(t/2)) . c_t = (1 . d_t) . 1 = 1` (since
  `alpha_(t/2) = d_t = 1` at even `t`). Total: `ell_f(1) = 1` (each parity
  through exactly one channel).
- *`p = 0`.* Three terms, each pinned to a single surviving index:
  `M[0][0] = XOR_k rD_k (chiA star chiB)_k`: the convolution support ends at
  `r-2 = t-1`, so only `k = t-1` survives, and the top pair is unique:
  `(chiA star chiB)_(t-1) = chiA_(floor(t/2)) . chiB_(ceil((t-1)/2)) =
  c_t . c_(t-1) = c_(t-1)` (the pairing window `u <= floor(t/2)`,
  `v <= floor((t-1)/2)` leaves exactly `u+v = t-1` one pair). So
  `M[0][0] = c_(t-1)`. Bb channel: `m` must satisfy `m >= ceil((t-1)/2)` and
  `Lmd(2m, 0) = c_(2m) != 0` (i.e. `2m <= t`): the single `m = floor(t/2)`;
  at even `t`: `(B beta)_(t/2) = rD_(t-1) . beta_(t/2-1) = d_(t-1)` (the
  `j`-window `j >= t/2-1` meets `2j+1 <= t` at `j = t/2-1` exactly) times
  `Lmd(t, 0) = c_t = 1`: term `d_(t-1)`; at odd `t`:
  `(B beta)_((t-1)/2) = rD_(t-1) . beta_((t-1)/2) = d_t = 1` times
  `Lmd(t-1, 0) = c_(t-1)`: term `c_(t-1)`. BtA channel: `n` must satisfy
  `n >= t-1-floor(t/2)` and `Lmd(2n+1, 0) = c_(2n+1) != 0` (i.e. `2n+1 <= t`):
  at even `t` the single `n = t/2-1`: `(B^T alpha)_(t/2-1) = rD_(t-1) .
  alpha_(t/2) = d_t = 1` times `Lmd(t-1, 0) = c_(t-1)`: term `c_(t-1)`; at odd
  `t` the single `n = (t-1)/2`: `(B^T alpha)_((t-1)/2) = rD_(t-1) .
  alpha_((t-1)/2) = d_(t-1)` times `Lmd(t, 0) = c_t = 1`: term `d_(t-1)`.
  Totals: even `t`: `c_(t-1) XOR d_(t-1) XOR c_(t-1) = d_(t-1)`; odd `t`:
  `c_(t-1) XOR c_(t-1) XOR d_(t-1) = d_(t-1)`.

Summing: `E = h_0 v_0 XOR v_1 XOR ell_f XOR f0 = (h_0 XOR chiD_(t-1)) v_0 XOR
f0`. (The collapse is additionally verified symbolically over full free-digit
cubes at `t = 2..6` and per point in every sweep — §8/S5.)

(iii) An affine sum over `F2^(2L)` is `0` if any coefficient is 1 and
`(-1)^const . 2^(2L)` if the function is constant. QED.

So the residual open object of `G4_CRITICAL_LINE.md` §9 (the vanishing locus
of the f-linear part at `(t, p0, r) = (2, 1, 3)`; the observed 16/16 split) is
**closed**: the zero locus is `h_0 != chiD_(t-1)` — one bit, independent of
the window `c` (as the exact zero-locus ANF `= chiD_(t-1) XOR h_0` at the
censused cells confirms symbolically, §8/S5). The machine law
`f0 = chiD_(t-1)` (400/400 fresh checks, committed; still open as an
identity) would rewrite the value row as `(-1)^(chiD_(t-1)) 2^(2L)`; G7's
statement keeps `f0 = alpha^T B beta` by definition and consumes the machine
law only if one wants the sign displayed as a digit.

## 7. Theorem G8 (the off-line displacement; the honest grading)

Off the critical line, G2+G4 give magnitude and never-zero. The remaining
content of Law I3's rigid rows is the SIGN. With `sig = f0 XOR dp` and
`dp = le . (M^-1 lo)` on the `T+1` head (`T = p0-1` stair side, `T = w-1` f
side — G2), the machine laws are

```text
staircase side:  dp = h_(p0-1) XOR [r = t+p0-1]        (precritical flip)
f side:          dp = f0     XOR [r = t+p0+1]          (postcritical flip)
```

i.e. the total signs `SJ = (-1)^(f0 XOR [precritical]) . SS` and
`SJ = (-1)^([postcritical]) . 2^(2L-w)`.

**Theorem G8(a) (PROVED-GENERAL).** Split the linear parts into h/f pieces
(`le^h_i = h_(2i) [2i <= p0]`, `lo^h_j = h_(2j+1) [2j+1 <= p0]`; `le^f, lo^f`
the f-linear parts). Then the pure-h piece of the displacement is

```text
le^h . (M^-1 lo^h) = h_(p0-1)      on the staircase side,
le^h . (M^-1 lo^h) = 0             on the f side.
```

*Proof.* Let `x = M^-1 lo^h` from the anti-triangular recursion
`x_k = lo^h_(T-k) XOR XOR_{j<k} g_(T-k+j) x_j`. The h-odd bits
`lo^h_(T-k) != 0` only when `2(T-k)+1 <= p0`, i.e. `k >= T - (p0-1)/2`;
the h-even bits `le^h_k != 0` only when `2k <= p0`, i.e. `k <= floor(p0/2)`.
By induction `x_k = 0` for all `k < T - (p0-1)/2` (its recursion has a zero
constant term and only zero predecessors). On the staircase side
(`T = p0-1`) the two windows meet in exactly one component: at even `p0`,
`k = p0/2`: `x_(p0/2) = lo^h_(p0/2-1) = h_(p0-1)` and `le^h_(p0/2) = h_(p0) =
1`, product `h_(p0-1)`; at odd `p0`, `k = (p0-1)/2`: `x_k = lo^h_((p0-1)/2) =
h_(p0) = 1` and `le^h_k = h_(p0-1)`, product `h_(p0-1)`. All other products
vanish. On the f side (`T = w-1 >= p0`) the windows are disjoint
(`T - (p0-1)/2 >= (p0+1) - 1 - (p0-1)/2 = (p0+1)/2 > floor(p0/2)`), so every
product is 0. Note the argument never used the profile's low digits — the
dirt is invisible to this piece, as in G1. QED.

**Theorem G8(b) (the two auxiliary piece-identities; exact-symbolic + machine
grade, NOT proved-general here).** The remaining pieces satisfy, at every
off-line point,

```text
staircase side:  le^f.(M^-1 lo^f) = 0      and   le^h.(M^-1 lo^f) XOR le^f.(M^-1 lo^h) = [r = t+p0-1];
f side:          le^f.(M^-1 lo^f) = f0     and   le^h.(M^-1 lo^f) XOR le^f.(M^-1 lo^h) = [r = t+p0+1].
```

Grading (stated honestly): these two identities are verified
- **symbolically, exactly, over the FULL free-digit cube** (all `chiD, c,
  chiH` combinations) at 17 off-line cells with `t <= 5` (including both
  smallest dirty cells `(3,2,4)` and `(3,1,5)`; S5 in §8) — i.e. as exact F2
  function identities on those cubes, `0` mismatches; and
- **per point** in every sweep of §8 (S1 random all-regime 3000 points; S2
  exhaustive theorem cells; S2b fresh `t = 8, 9` cells; all census
  reproductions): `0` violations, on top of the committed sweeps (V12b/c,
  V7, R4).

The per-cell ANFs of the pieces are constant or single-monomial at every
probed cell (e.g. `A_hh = h_(p0-1)`, `A_ff = 0`/`f0`-digit, the mixed flip a
constant) — the identities are rigid, and their general-`(t, r, p0)` proof is
the one residual algebraic step this note leaves open, clearly flagged. It is
**not** needed for the `(s, sig)` closed form (G6 computes `dp` exactly), nor
for rank/never-zero/head (G2/G4); it upgrades only the *display form* of the
off-line signs from "explicit solve" to "one-line rigid formula".

## 8. Machine verification (all exact; fresh seeds; double-run determinism)

Everything below is exact integer arithmetic (Python ints, XOR/parity; no
floats anywhere; no C — per the layer's discipline, determinism is established
by a seeded double run; scripts and JSONs in `~/scratch/g4_final/`, mirror
`results/g4_critical_final.json`). The battery `battery_g4final.py` runs the
sections S1–S5 and writes a single JSON with `all_exact_checks_pass` and an
append-only failure list; two runs (`battery_run1.json`, `battery_run2.json`)
are compared modulo timing fields (determinism).

- **S1 (identities, 3000 random all-regime points, seed 20261218):** per
  point: profile identity vs engine `K_matrix`; `psi_star` (G3) vs the C1
  profile; `ell_f_parts/ell_total` vs engine `ell_vector`; head det `= 1` at
  the top `T`; engine rank `= T+1`; `eval_closed` (G5+G6, engine-free) vs
  engine evaluation; zero criterion; regime laws (off-line rank composition,
  never-zero, on-line `s <= p0-1`, resonance); GT (direct enumeration over
  `F2^(2L)`) at `L <= 7` (prob 1/8). 0 failures.
- **S2 (exhaustive theorem cells):** all `(t, r, p0, L)` with `t = 2, 3` (all
  `chiD, c, chiH`), all valid `(r, p0)` at `t = 4` (`L = Lmin(r)`), and the
  four named cells `(3,2,4)`, `(3,1,5)`, `(2,1,3)`, `(4,3,7)` at both adjacent
  `L` — every theorem of §§1–7 asserted per point; GT full at `2L <= 11`,
  1/8 spot above; value-set completeness at every critical cell. 0 failures.
- **S2b (fresh cells `t = 8, 9`; the task's fresh-width requirement):** cells
  `(t, r, p0, L)` = (8,10,2,9), (8,11,3,9), (8,12,4,10), (8,13,5,10),
  (9,11,2,10), (9,12,3,10), (9,13,4,11), (9,14,5,11) — `chiD` EXHAUSTIVE
  (256/512), 12 seeded `c`-windows (monomial + all-ones + 10 random), all
  `chiH` at `p0 <= 3` and 8 seeded `chiH` at `p0 >= 4`; every assertion of
  §§1–7 per point (engine + closed form);
  GT not reachable at these widths (the engine path is the validated
  comparator, cross-checked against GT at all smaller widths). 0 failures.
- **S3 (committed-census reproduction, as controls):**
  - **e6**: all 48 exhaustive critical cells of
    `~/scratch/g4crit/e6_census.json` (2,134,656 points) re-censused with the
    engine-free closed-form path (itself engine-validated in S1/S2), value
    multisets compared EXACTLY against the committed JSON: all 48 match;
    engine spot-checks 40/cell at `2L <= 14` (the certified structural
    engine; beyond that width the spot path is the closed form itself,
    engine-validated at all smaller widths); GT spot 1/16 via the committed
    e6b protocol's own GT (the ANF engine `anf_Q` + `gauss_sum`, itself
    GT-validated against `direct_SJ` at smaller widths and re-validated
    60/60 vs `direct_SJ` here before use).
  - **R3**: the smallest multi-scale cell `(L,t,p0) = (5,4,3)` re-censused
    exhaustively (8192 points) with FULL ground truth (8192/8192
    `direct_SJ` enumerations, the committed R3 protocol's GT engine): value
    multiset and tau distribution
    `{(2,0): 2048, (2,1): 2048, (1,0): 1024, (1,1): 1024, (0,0): 1024, Z: 1024}`;
    `tau in {-1: 2048, 0: 2048, 1: 4096}` — exactly the committed
    `r3_cell_L5_t4_p0_3.json`.
  - **R1-C**: cells `(5,2,5)`, `(5,3,5)` (exhaustive), `(6,3,6)` (32 seeded
    windows, seed 7 protocol), `(7,4,7)` (24 windows) — value multisets match
    `r1_salvage_results.json` exactly; GT draws 1/16 via the committed
    protocol's `direct_SJ` engine.
  - **R1-D**: the two `t = 7` cells (`L6_t7_p0_2`, `L7_t7_p0_4`) re-censused
    under the committed seed-88 protocol (24 windows, 1/16 GT draws via
    `direct_SJ`, interleaved in the same rng order): multisets match exactly.
- **S4 (value-set completeness):** every exhaustively censused critical cell
  in S2/S3 shows the complete set `{0} ∪ {+-2^(2L-s) : 0 <= s <= p0-1}`.
- **S5 (symbolic full-cube checks):** (a) the off-line displacement laws as
  exact F2 function identities over the full free-digit cube at 17 off-line
  cells (`t <= 5`, both dirty cells included; an 18th listed cell is on-line
  and excluded by the generator's own validity filter): 0 mismatches, and `0` zeros
  (never-zero at the symbolic level too); (b) the `p0 = 1` law G7 (zero bit
  `= chiD_(t-1) XOR h_0`; value sign `f0`; and the `ell_f` collapse
  `ell_f = f0 v_0 XOR v_1`) over full cubes at `t = 2..6`: 0 mismatches;
  (c) the G3 S-reduction as an exact F2 identity over full cubes at 8 cells
  incl. `(4,3,7)`: 0 mismatches; (d) the degprobe ANFs (§6): at `(3,2,5)`
  (`9` free digits) zero-ANF degree 3 (16 monomials) and dp-ANF degree 3
  (12 monomials); at `(4,3,7)` (`13` free digits) zero-ANF degree 5
  (92 monomials) and dp-ANF degree 5 (94 monomials) — exact monomial lists
  in the JSON (`degprobe_3_2_5`, `degprobe_4_3_7`).

**Determinism.** Two full battery runs from the same seeds produce identical
JSONs modulo the wall-time field (the comparison is computed by the results
builder and recorded in the mirror JSON's `determinism` block).

## 9. Hostile self-critique

1. **What is and is not proved-general here.** G1–G7 are written proofs at
   general `(L, t, r, p0)`, reducing to committed proved-general inputs
   (C1, I2(a–d), INNER Lemma 7, height truncation) plus the Frobenius
   self-convolution identity (elementary). G8(a) is a written general proof.
   G8(b) is NOT proved-general: it is exact-symbolic (full cubes, `t <= 5`)
   + per-point machine everywhere. Nothing else in the conclusion consumes
   G8(b) — the `(s, sig)` closed form G6 computes `dp` from scratch.
2. **The `p0 = 1` parity-split appendix.** G7's `ell_f` collapse is proved by
   a parity-split computation (t even / t odd) that must be read line by
   line; it is additionally verified symbolically over full free-digit cubes
   at `t = 2..6` (S5b) and per point in every sweep. The endgame uses the
   machine law `f0 = chiD_(t-1)` ONLY if the value row is displayed as a
   digit; the theorem as stated consumes `f0 = alpha^T B beta` (definition)
   and `chiD_(t-1)` (a digit).
3. **Engine trust chain.** Ground truth (GT) chains to `lib.direct_SJ`
   (direct enumeration) and the engine path to `engine.sj_structural` — both
   certified in prior sessions and re-cross-validated here per point (S1)
   and against GT (S1/S2/S3). The engine-free closed-form path
   (`g4core.eval_closed`) was validated against the engine at 1500 random
   points + all battery cells before being used for the heavy e6
   reproduction; the e6 multisets then matched the committed JSONs exactly —
   an independent confirmation of both paths.
4. **What would falsify this note.** One interior point where the profile
   top is not `max(p0, max(0, r-t)) - 1` off the line or exceeds `p0-2` on
   the line; one head with det `!= 1`; one off-line zero; one `(s, sig)`
   disagreement between `eval_closed` and the engine/GT; one e6/R1/R3
   multiset mismatch; one full-cube symbolic mismatch in S5. All data are
   reproducible from the seeds recorded in the mirror JSON.
5. **The obstruction literature was right about its own corners.** The
   recorded failure of the I4/I5 corner adaptation is correct as stated —
   those corners fail. The resolution is a third corner (the profile top),
   which the predecessor's own top laws (C2) had already pinned to 1 in every
   regime; the missing step was only the ordering observation of G1.
6. **No modification of existing files; no C; no floats.** The two new repo
   files are this note and `results/g4_critical_final.json`. Scratch lives in
   `~/scratch/g4_final/`; prior scratch was used read-only.

## 10. Conclusion (with the exact consumption list)

**With this result, the G18 blocker list is empty — the conditional candidate
`invlim(2) = 9088/19685` is unconditional within the campaign model, pending
hostile review of this note.**

Exactly which lemmas this conclusion consumes (all proved-general unless
graded):

- **This note:** G1 (Hankel top-corner lemma), G2 (rank composition off the
  line), G3 (profile S-reduction `Psi = corr(rD, S)`), G4 (radical law +
  never-zero off the line), G5 (the `s` closed form on the line; head
  invertibility `s = tau+1`), G6 (the complete `(s, sig)` closed form on the
  line, engine-free), G7 (`p0 = 1` full closure incl. the `(2,1,3)` zero
  locus), G8(a) (the pure-h displacement piece) — all PROVED-GENERAL here.
- **Committed, consumed as proved-general:** Theorem C1 (Hankel profile law,
  `K[i][j] = g_(i+j)`) and the span bound — `G4_CRITICAL_LINE.md` §1; Lemma
  I2(a,b,d) (staircase ANF; f-sheet polar/linear/constant; exact Gauss
  evaluation) and Lemma I1 (tail truncation) — `G4_SHORT_INTERIOR.md` §1–2;
  INNER Lemma 7 (`B[i][j] = rho_(i+j)`) — `INNER_PROMOTION_G1G2.md`; the
  height truncation of the window digits.
- **Carried at exact-symbolic + machine grade (flagged, not consumed by the
  closed form):** G8(b) — the two auxiliary off-line displacement
  piece-identities (full-cube symbolic at `t <= 5` incl. both dirty cells;
  per-point in every sweep and every committed adversarial sweep). Consuming
  G8(b) as proved would upgrade Law I3's off-line sign rows from
  "explicit-solve form" to the classical one-line rigid display; it changes
  no value, magnitude, rank, or zero statement used anywhere in the G18
  algebra.
- **Machine laws consumed elsewhere in the campaign, unchanged here:**
  `f0 = chiD_(t-1)` (display convenience only), critical-line value-set
  completeness at censused cells (re-verified, S4).

Residual honesty note: the phrase "unconditional within the campaign model"
means: every statement the invlim(2) blocker list names is either
proved-general here or carried at the grade stated above; the campaign's
standing requirement of hostile review applies to this note as to every
predecessor.
