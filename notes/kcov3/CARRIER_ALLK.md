# CARRIER_ALLK — Open D closed at all k (E ≡ h0 by a general collapse argument); Open C reduced to three named identities, closed on the backbone slice

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-16.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/carrier_allk.json` are new files. Scratch (all scripts/logs/JSONs referenced
below): `~/scratch/carrier_allk/`.

Inputs read before writing: `notes/kcov3/AGENT_CARRIER_GENERAL_PROOF.md` (Lemmas 1–5,
backbone, Theorem BB, Open C/D statements, Lemma RED), `notes/kcov3/CARRIER_OPEN_CD.md`
(Theorems CD1–CD4, the recorded all-k strategy, §4 bug list), `notes/kcov3/CARRIER_OPEN_AB.md`,
`notes/kcov3/INNER_PROMOTION_G1G2.md` (Lemmas 0–7, Theorems A and B — read in full this
session to re-ground every statement used below), and the scratch artifacts of
`~/scratch/agent_carrier_general/`, `~/scratch/carrier_open_cd/`, `~/scratch/carrier_open_ab/`
(reused read-only).

## 0. Result summary and ledger (read this first)

| Item | Status | Scope |
|---|---|---|
| Master identity `E(a) ≡ h0` on the backbone | **PROVED-GENERAL** | all `k >= 1`, all `L >= k+2`, all parameters (Theorem ALLK-E below; five elementary algebraic steps, no induction on unproved hypotheses) |
| **Open D** (backbone magnitude, incl. sign) | **CLOSED (PROVED-GENERAL)** | `W_inc(chi) = (-1)^{h0} 2^{4L-k}` for every backbone character, all `k >= 1`, all `L >= k+2` (Theorem ALLK-D) |
| Constant identity `De^T Hinv Do = h0` | **PROVED-GENERAL** (corollary of E ≡ h0 at `a = 0`); independently re-certified numerically at 1 426 100 settings, 0 bad | all k |
| Gohberg–Semencul/Bézout form of `Hinv` | restated and used (Lemma 7 of INNER_PROMOTION_G1G2, proved-general); re-certified `k = 1..40` | all k |
| Uniqueness of `h*` (constant-maker) | **PROVED-GENERAL** (new, linear-part argument, §3.2) | all k, all cube points where `h*` exists |
| Backbone slice of the cube image (Open C's S2 piece) | **PROVED-GENERAL** (new, via Theorem ALLK-E) | all k: at every forced-top (backbone) cube point, `h*` exists, is unique, `Q ≡ h0`, `W_inc = (-1)^{h0} 2^{4L-k}` |
| Open C at general `(k, L)` | **OPEN**, reduced to three named identities (§3.4): `S2(b)` (h* existence + closed form at non-forced cube points), `CUBE` (the cube-sum identity), `EXCL` (survivor classification) | proved at k = 1,2 conditionally on EXCL; rank/radical corollaries verified to k = 7 |
| Open C closed form at L4–L7 | **PROVED-FINITE** (unchanged, Theorem CD4) | as recorded |
| Measured stratum law `Z_k(c) = 2^{14L-3k} c_k` | revalidated this session: L4 k=1,2 (all 128 centers each), L5 k=1,2,3 (all 2048 each), L6 k=1..4 (2048 sampled each): **0 bad in 12 608 comparisons** | L4–L6 |
| Backbone polar-rank law (`rank = 2k`, radical-OK) at new depths | **PROVED-FINITE (exhaustive/sampled certificates)**: k=11 exhaustive (2^22 settings), k=12 2M sampled, k=13..18 sampled (300k; 600k each at 17,18) — `gauss_ext` | k = 11..18 |
| Open A / Open B | unchanged | outside scope |

`all_exact_checks_pass = true` in `results/carrier_allk.json` means every exact checker
reported in this note completed with zero mismatches on exact arithmetic (Python `int` /
ANF over F2; no floating point anywhere).

**Headline.** The recorded all-k strategy (Bézout/Gohberg–Semencul collapse of the Hankel
inverse) is executed and *works*: the master identity `E(a) ≡ h0` — sharpened from CD1's
"constant with value `alphaD^T Hinv betaD`" to "constant equal to `h0` exactly" — is proved
at **all** `k` by a five-step argument whose every step is an elementary algebraic identity
(coefficient extraction + the anti-triangular support of `Hinv`). This closes Open D with
the explicit sign, supersedes the per-k certificates of Theorem CD2 (which are
corroborative only, and whose generating script `symbolic_master2.py` is **defective** —
§5), and proves the backbone slice of Open C's cube-image machinery at all k. What remains
of Open C is exactly three L-independent identities at general k (§3.4), each now precisely
stated and machine-verified at small k.

## 1. Setup (retained from the source notes; re-grounded this session)

Fix depth `k >= 1`, width `L >= k+2`, `m = ceil(k/2)`. Backbone characters `B_k`:

```text
chiH  = h0 + q                    (chi_h1 = 1, chi_hj = 0, j >= 2; h0 free)
chiD  = delta + h0 q^(k-1) + q^k  (delta digits 0..k-2 free; c_n = digit n of chiD)
k = 2m   even: chiA = alpha + q^m (alpha digits 0..m-1 free), chiB = beta (digits 0..m-1),
k = 2m-1 odd:  chiA = alpha (digits 0..m-1 free), chiB = beta + q^(m-1) (digits 0..m-2).
```

So `c_n` for `n <= k-2` are the free delta digits, `c_{k-1} = h0`, `c_k = 1`. Active
a-digits: `mx + my = k+1` many, `mx = m+1, my = m` (k even), `mx = my = m` (k odd).
Digit formulas (audited in the gap source, re-audited against the rebuilt spectra):

```text
N(a) = x^2 + q xy + q y^2,  digit n: N_n = w_n + XOR_{p+q=n-1} x_p y_q  (interlaced w)
X_p = sum_{i+j=p} x_i u_j + sum_{i+j=p-1} y_i u_j + sum_{i+j=p-1} y_i v_j
Y_p = sum_{i+j=p} x_i v_j + sum_{i+j=p}   y_i u_j     (the doubled q y v cancels in F2)
```

Theorem B of `INNER_PROMOTION_G1G2.md` (proved-general; re-read in full this session) at
`t = top(chiD) = k`, applied to the b-side of `W_inc(chi) = sum_z (-1)^{chi.nu(z)}`: the
lambda box condition holds automatically on the backbone (every `chiA`/`chiB` digit index
that could reach a position `>= k` exceeds the tops `m` resp. `m-1`), and

```text
W_inc(chi) = 2^(2L-k) * sum_a (-1)^{E(a)},       a = (x,y) in R_L x R_L,
E(a) = chiH.N(a) + (lamu + De)^T Hinv (lamv + Do),
De_i = c_{2i},  Do_i = c_{2i+1}   (i = 0..k-1; c_n = 0 for n > k),
Hinv[j][t] = r_{j+t-(k-1)}  if j+t >= k-1, else 0,   r(z)c(z) = 1 mod z^k,
c(z) = sum_{j=0}^{k-1} c_{k-j} z^j            (Lemma 7 there, proved-general),
lamu_j = sum_i cA_{i+j} x_i + sum_i (cA_{i+j+1} + cB_{i+j}) y_i,
lamv_j = sum_i cB_{i+j} x_i + sum_i cA_{i+j+1} y_i          (j = 0..k-1).
```

`chiH.N(a) = h0 x0 + y0 + x0 y0` (only norm digits 0,1 are hit). Lemma 3 of the gap
source (active set, proved-general) makes E L-independent: it depends on `a` only through
the `k+1` active digits, so

```text
W_inc(chi) = 2^(2L-k) * 2^(2L-(k+1)) * sum_{a active} (-1)^{E(a)}
           = 2^(4L-2k-1) * sum_active (-1)^{E(a)}.                    (*)
```

This is the factorization used in Theorem CD1's proof (outer factor
`2^(4L-k-(mx+my))`), with the numbers filled in (`mx + my = k+1`). Everything below is
exact F2 algebra on (*).

## 2. Open D at all k: the collapse theorem

### 2.1 Theorem ALLK-E (master identity at all k) — PROVED-GENERAL

> For every `k >= 1`, every backbone parameter setting `(h0, alpha, beta, delta)`, and
> every `L >= k+2`: `E(a) = h0` for all `a` — as an identity in the polynomial ring
> `F2[h0, delta_*, alpha_*, beta_*, x_0.., y_0..]`. Consequently
> `alphaD^T Hinv betaD = De^T Hinv Do = h0` and the linear part of E vanishes.

**Proof.** Write `A(z) = sum_p cA_p z^p`, `B(z) = sum_p cB_p z^p` (tops `cA_top = m` if
k even else `m-1`; `cB_top = m-1` always; the forced top digits `cA_m = 1` (even) /
`cB_{m-1} = 1` (odd) are part of the backbone definition), and Laurent series
`x~(z) = sum_i x_i z^{-i}`, `y~(z) = sum_i y_i z^{-i}`. Reading the digit formulas off,

```text
lamu_j = [z^j]( A(z)x~(z) + (B(z) + z^{-1}A(z)) y~(z) ),
lamv_j = [z^j]( B(z)x~(z) + z^{-1}A(z) y~(z) ).                     (dagger)
```

*Step 1 (degree bounds).* A Laurent coefficient `[z^j](A x~)` vanishes unless some index
`i + j` hits a nonzero `cA` digit, i.e. unless `j <= cA_top`; similarly
`[z^j]((B + z^{-1}A) y~)` vanishes unless `j <= max(cB_top, cA_top - 1)`. On the backbone:

```text
even k = 2m:    lamu_j = 0 for j > m,     lamv_j = 0 for j > m-1;
odd  k = 2m-1:  lamu_j = lamv_j = 0 for j > m-1.
```

With `mu = floor(k/2)`, `nu = floor((k-1)/2)` (so `mu + nu = k - 1` in both parities):
**`lamu_j = 0` for `j > mu` and `lamv_j = 0` for `j > nu`.**

*Step 2 (boundary-digit bounds).* `De_j = c_{2j}` is nonzero only if `2j <= k`, i.e.
`j <= floor(k/2) = mu`; `Do_t = c_{2t+1}` is nonzero only if `2t + 1 <= k`, i.e.
`t <= floor((k-1)/2) = nu`.

*Step 3 (collapse — the Gohberg–Semencul pinch).* `(lamu + De)_j = 0` for `j > mu` and
`(lamv + Do)_t = 0` for `t > nu`, while `Hinv[j][t] = 0` unless `j + t >= k-1` (Lemma 7's
anti-triangular support). But `j <= mu, t <= nu` forces `j + t <= mu + nu = k-1`. Hence
the only surviving index pair is `(mu, nu)`, where `Hinv[mu][nu] = r_0 = 1`, and the
entire inverse-Hankel block collapses to a single corner product:

```text
E(a) = h0 x0 + y0 + x0 y0 + (lamu_mu + De_mu)(lamv_nu + Do_nu).      (**)
```

*Step 4 (endpoint closed forms — one-line coefficient extractions from (dagger), using
the forced top digits and `c_{k-1} = h0`, `c_k = 1`):*

```text
k = 2m  even:  lamu_m     = cA_m x0                    = x0,
               lamv_{m-1} = cB_{m-1} x0 + cA_m y0       = beta_{m-1} x0 + y0,
               De_m = c_{2m}   = c_k   = 1,   Do_{m-1} = c_{2m-1} = c_{k-1} = h0;
k = 2m-1 odd:  lamu_{m-1} = cA_{m-1} x0 + cB_{m-1} y0   = alpha_{m-1} x0 + y0,
               lamv_{m-1} = cB_{m-1} x0                 = x0,
               De_{m-1} = c_{2m-2} = c_{k-1} = h0,  Do_{m-1} = c_{2m-1} = c_k = 1.
```

(e.g. even `lamv_{m-1}`: `[z^{m-1}](B x~) = cB_{m-1} x0` and `[z^m](A y~) = cA_m y0 = y0`;
odd `lamu_{m-1}`: `[z^{m-1}](A x~) = cA_{m-1} x0`, `[z^{m-1}](B y~) = cB_{m-1} y0 = y0`
because the odd backbone forces `cB_{m-1} = 1`, and `[z^m](A y~) = 0` since
`cA_top = m-1`.)

*Step 5 (substitution into (**); `x0^2 = x0` in F2; doubled terms cancel):*

```text
even: E = h0 x0 + y0 + x0 y0 + (x0 + 1)(beta_{m-1} x0 + y0 + h0)
        = h0 x0 + y0 + x0 y0 + [x0 y0 + h0 x0 + y0 + h0 + beta_{m-1} x0 + beta_{m-1} x0]
        = h0.
odd:  E = h0 x0 + y0 + x0 y0 + (alpha_{m-1} x0 + y0 + h0)(x0 + 1)
        = h0 x0 + y0 + x0 y0 + [x0 y0 + h0 x0 + y0 + h0 + alpha_{m-1} x0 + alpha_{m-1} x0]
        = h0.
```

Both parities give `E ≡ h0`. Evaluating (**) at `a = 0` gives
`De^T Hinv Do = E(0) = h0` (the constant identity), and E's linear part vanishes because
E is the constant `h0`. QED.

**Status honesty.** Steps 1–5 contain no induction and no finite extrapolation: each is a
coefficient extraction or a support argument valid verbatim at every `k`. The inputs are
Theorem B (proved-general; its own proof "has no induction and no finite-extrapolation
step"), Lemmas 2/7 there (the anti-triangular `A_t`, det 1, and its inverse —
proved-general, with the direct `A_t · B = I` F2 certificate), and Lemma 3 of the gap
source (active set, proved-general). The closed forms and the full identity were
nevertheless **machine-certified** as well (belt and braces):

- `opend_battery.py` / `opend_battery.json`: (A) pointwise numeric `E == h0`, parameters
  exhaustive for `k <= 8`, 400 random settings at `k = 9..24`, 8 points each — **0 bad in
  750 240 point evaluations**; (B) full correct-semantics symbolic ANF of E equals `{h0}`
  exactly (no x/y monomials; constant = the variable `h0`) at 6 settings per k,
  `k = 1..24` — **0 bad in 142 settings**; (C) collapse ingredients C1 (`Hinv` equals the
  series form; exhaustive `chiD` for `k <= 12`, random beyond; `k = 1..40`), C2
  (`lamu_j = 0` for `j > mu`, `lamv_j = 0` for `j > nu`, symbolic ANF emptiness), C3 (the
  four endpoint closed forms, symbolic), C4 (`mu + nu = k - 1`) — **all ok, k = 1..40**;
  (D) constant identity `De^T Hinv Do == h0`, exhaustive `k <= 10`, 2000 random settings
  `k = 11..24` — **0 bad in 1 426 100 settings**.
- Hostile controls (each applied perturbation breaks the identity at 33–58 of 144 test
  points): swapping `De`/`Do`, dropping the `h0 x0`/`y0` offsets, shifting the `r`-index
  by one, dropping the `q` digit of `chiH`. Every ingredient is load-bearing.

### 2.2 Theorem ALLK-D (Open D, all k) — PROVED-GENERAL

> For every `k >= 1`, every `L >= k+2`, every backbone character `chi in B_k`:
>
> ```text
> W_inc(chi) = (-1)^{h0} * 2^(4L-k)     (exact integer value: magnitude and sign).
> ```

**Proof.** By (*), `W_inc = 2^(4L-2k-1) * sum_active (-1)^{E(a)}`; by Theorem ALLK-E the
sum equals `2^(k+1) (-1)^{h0}`. QED. (This also settles the sign question Theorem CD3
could only measure: `(-1)^{alphaD^T Hinv betaD} = (-1)^{h0}`.)

**Corollaries.**

1. Theorem BB of the gap source (backbone stratum sum) extends from `k <= 10` to all
   `k`: its proof consumed exactly this per-character magnitude/sign law.
2. Lemma 4 of the gap source (polar rank `2k`, exponent vanishing on the radical, hence
   `|W_inc| = 2^(4L-k)`) is now a theorem at all `k`; §2.3 records the independent dual
   certificate at `k = 11..18`.
3. Theorem CD2's per-k symbolic certificates (`k <= 16`) are superseded — and must NOT
   be cited as independent confirmation, because their generating script is defective
   (§5.1).
4. On the backbone slice of Open C's cube (§3), `h*` exists, is unique, `Q ≡ h0`, and
   `W_inc = (-1)^{h0} 2^(4L-k)` at every forced-top cube point, all `k`.

### 2.3 Independent dual certificate at k = 11..18 (gauss_ext)

Dually to the master identity, Theorem B's exponent on the `3k+1`-bit active cube is a
quadratic form of polar rank exactly `2k` whose exponent vanishes on its radical (the
Lemma-4 formulation). `gauss_ext.py` (via the cross-validated `od_core.gauss_rank`;
exact F2 bitmask arithmetic; seeded RNG, documented) certifies, all-parameter:

```text
k=11:     4 194 304 settings (EXHAUSTIVE over all parameters)  rank_bad = 0, radical_bad = 0
k=12:     2 000 000 sampled                                    rank_bad = 0, radical_bad = 0
k=13..16:   300 000 sampled each                               rank_bad = 0, radical_bad = 0
k=17,18:    600 000 sampled each                               rank_bad = 0, radical_bad = 0
```

These are the requested **new depths beyond 16**; together with the symbolic/pointwise
master-identity battery (k <= 24) they validate the full all-k chain at `k = 17, 18`
through a *different decomposition* of the same exponent (whole active form vs. Theorem-B
factorization). Being L-independent computations on the Lemma-3 active form, each
certificate covers every `L >= k+2` simultaneously. Exact totals at write time are in
`gauss_ext.json` (written incrementally per k) and are transcribed into
`results/carrier_allk.json`.

## 3. Open C at general (k, L): what closes, what remains

### 3.1 The reduction chain (recorded pieces cited; new pieces proved here)

The depth-k stratum count satisfies `Z_k(c) = 2^(9L-2k-5) T_k(c)` (Lemma RED,
proved-general), and at even centers `Z_k(c) = sum_{chi in S_k} (-1)^{chi.c} W(chi)`
collapses to its nonvanishing members (Theorems A1/A2 of `CARRIER_OPEN_AB.md`,
proved-general: pair trichotomy; exactly one member of each `(h, h + e_(h,0))` pair has
`W != 0`, characterized by the onezero condition). The target closed form:

```text
T_k(c) = 2^(5L-k+5) (-1)^(h1 + E_k) prod_{j<k} [E_j = 0],   E = (1+H)D + N(A,B),
```

equivalently `Z_k(c) = 2^(14L-3k) c_k` with
`c_k = (-1)^{h1 + E_k} prod_{j<k} [E_j = 0]`.

The cube mechanism reduces the survivor sum further. Call a character of `S_k` of
**quadratic-cube form** if `top(chiA), top(chiB) <= k-1` and `h_p = h*_p` for `p = 1..k`,
`h_p = 0` for `p > k`, where for each cube point `(alpha, beta, delta)` there is at most
one `h*` making the active-box exponent `Q(a) = <h, N(a)> + (lamu + De)^T Hinv (lamv + Do)`
constant. The chain:

```text
survivors = cube image        [EXCL(k): onezero => quadratic-cube form]   (open, general k)
W(chi_surv) = (-1)^{h0 + delta_{k-1}} 2^(14L-5k)                          [S2(b)+(c)]
sum over cube image of (-1)^{Phi} = 2^(2k) c_k                            [CUBE(k)]
==> Z_k(c) = 2^(14L-3k) c_k,  hence T_k(c) = 2^(5L-k+5) c_k               [Lemma RED]
```

(`Phi = chi.c + h0 + delta_{k-1}`; `W_inc^2` is sign-free, so the survivor sign is the
`W_init` sign.)

### 3.2 What this session proves new, at all k

1. **Uniqueness of `h*` (new theorem, general k).** If `h` and `h'` both make `Q`
   constant on the active box, then `g = h + h'` gives `<g, N(a)> = 0` on the box. By
   `N_n = w_n + XOR_{p+q=n-1} x_p y_q` the linear part of `<g, N>` is `sum_n g_n w_n`;
   every `w_n` with `n <= k` is a bona fide active-box coordinate (even `k = 2m`:
   `w_k = x_m` with `mx = m + 1`; odd `k = 2m-1`: `w_k = y_{m-1}` with `my = m`), and for
   `n > k` every monomial of `N_n` dies on the box (`p + q = n - 1 >= k` forces an index
   outside). A function with a nonzero linear part on a box is not constant, so
   `g_n = 0` for `n <= k`, and higher digits are dead: **`h*` is unique**. (Certified
   constructively at `k = 1, 2`: exhaustive `h`-search over `[0, 2^(k+1))` finds exactly
   one live `h` at each of the `2^(3k)` cube points — `oc_cube12`.)
2. **Backbone slice of the cube image (new theorem, general k).** At every forced-top
   (backbone) cube point, Theorem ALLK-E *exhibits* `h*` = the backbone `h` (`Q ≡ h0`);
   by uniqueness it is the constant-maker. So the backbone characters are cube-image
   points with `W_inc = (-1)^{h0} 2^(4L-k)` — at **all** `k`, closing S2(b)+(c) on that
   slice. The residual Open C content lives entirely at the non-forced cube points.

### 3.3 Depths 1 and 2: the law for all L, conditional on EXCL

`oc_cube12.py` certifies, L-independently and all-parameter:

- **S2(b)+(c) at k = 1, 2.** Over all `2^(3k)` cube points: exactly one constant-maker
  `h*`; `Q ≡ C` with `C = De^T Hinv Do`; and the searched `h*` equals the closed form
  `F + sum_d Psi(d) q^(d+1)`. **0 bad in 72 cube points.** (The JSON's `hstar_closed`
  list is empty only because closed-form mismatches are folded into the `s2` bad count —
  cosmetic; the check ran.)
- **CUBE(k), k = 1, 2.** `sum over the cube of (-1)^{Phi} = 2^(2k) c_k` as an exact
  identity in the free center digits, exhaustive over all center settings: k = 1: 8
  settings; k = 2: 128 settings. **0 bad.**

Combined with the proved-general pieces (A1, A2, S1, Theorem B, Lemma RED):

> **Theorem OC-k (k = 1, 2; all `L >= 4`; all even centers).** *If* every onezero
> character of `S_k` has the quadratic-cube form (EXCL(k)), then
> `Z_k(c) = 2^(14L-3k) c_k` and `T_k(c) = 2^(5L-k+5) c_k` at every L.

**EXCL status (honest).** EXCL(1), EXCL(2) are *tested, not proved*: `exclusion_test.py`
— k = 1 exhaustive over tops `<= 3` (16 384 characters), k = 2 exhaustive over tops
`<= 2` (4 096) plus 30 000 random characters with tops `<= 9` each; **0 violations**;
plus the L4–L7 full-strata censuses of the prior session (k up to 5; all centers at
L4/L5/L6/L7 Route A), which exercise the law on the survivor classes actually occurring.
A discarded scratch experiment of this session (`k1_constructions.py`) attempted a hand
proof of EXCL(1) from a *truncated* active window and produced false violations; it was
dropped after cross-checking the stratum constraints (at k = 1 the `chiB` top digit is
forced to 1 and `chiD` has no free digits, so most of its "counterexamples" are not
stratum characters). The episode (§5) is evidence that EXCL is delicate and should be
attacked, if at all, on the full window with the exact stratum constraints.

### 3.4 The exact obstruction at general k

After Theorem ALLK-E, Open C at general `(k, L)` is equivalent to three L-independent
identities, now stated precisely:

1. **S2(b)(k) — h* existence + closed form at non-forced cube points.** For every cube
   point with tops below the forced backbone values there should exist an `h*` (then
   unique, by §3.2.1) making `Q` constant, given by `F + sum_d Psi(d) q^(d+1)`.
   Verified: k = 1, 2 exhaustive over all cube points; the *rank/radical corollaries*
   (`rho = 2k`, radical-OK, onezero-at-cube) at k = 3, 4, 5, 6 exhaustive (512 / 4 096 /
   32 768 / 262 144 cube points) and k = 7 60 000 sampled (`cube_sweep.py`, 0 bad) —
   these certify consequences of S2(b), not the linear-part closed form itself, beyond
   k = 2.
2. **CUBE(k) — the cube-sum identity.** `sum_cube (-1)^{Phi} = 2^(2k) c_k`. Verified
   exhaustively over center digits at k = 1 (8 settings), k = 2 (128); open at k >= 3.
3. **EXCL(k) — survivor classification.** onezero `=>` quadratic-cube form. Verified:
   exhaustive tops `<= 3` / `<= 2` at k = 1, 2; 30 000 random tops `<= 9` at each; the
   L4–L7 censuses. Open at general k.

**Why the backbone is the exactly-solvable corner.** At a forced-top cube point the
degree bounds of Step 1 pinch `lamu^T Hinv lamv` onto the single anti-diagonal corner
cell `(mu, nu)` whose entry is `r_0 = 1`; at a non-forced point the bound
`j + t <= k - 1` no longer pins `(j, t)`, the full Bézout series `r(z)` enters, and the
exponent acquires genuine higher monomials — the collapse has nothing to grip. This is an
obstruction to *this* method at non-forced points, not a proof of impossibility.

### 3.5 Measured validation of the stratum law (this session)

`oc_measured_z.py` revalidated `Z_k(c) = 2^(14L-3k) c_k` against the measured spectra
(prior pickles + fresh l6 spec), exact integers:

```text
L4: k = 1,2    all 128 centers each     0 bad
L5: k = 1,2,3  all 2048 centers each    0 bad
L6: k = 1..4   2048 stride-sampled each 0 bad        (12 608 comparisons total)
```

and `measured_xval.py` revalidated the (now theorem) closed form
`W_inc = (-1)^{h0} 2^(4L-k)` against the measured inc spectra at all backbone characters
of L4 (20), L5 (84), L6 (340): **0 mismatches in 444 comparisons** — now a *check of a
proved-general statement*, not its proof.

## 4. What would falsify this note

- A single point with `E(a) != h0` on a backbone at any `k` (the five-step proof and the
  750 240-point battery would both be wrong; reproducible in seconds via
  `opend_battery.py`).
- A `rank_bad`/`radical_bad` hit in `gauss_ext.py` at `k = 11..18`.
- A mismatch on rerun of `oc_cube12`, `exclusion_test`, `cube_sweep`, `oc_measured_z`,
  `measured_xval` (deterministic, seconds to minutes).
- An error in Lemma 7 / Theorem B / Lemma 3 of the cited notes — the proof consumes them
  as black boxes; their own certificates (`A_t · B = I`; measured spectra) are the attack
  surface.

## 5. Hostile self-critique (including prior-artifact defects)

1. **DEFECT IN PRIOR ARTIFACT (`symbolic_master2.py`, `~/scratch/carrier_open_cd/`).**
   The script behind Theorem CD2's "symbolic certificates k = 1..16" conflates XOR-sum
   with product when building `lamu`'s y-coefficient: `cA_{i+j+1} + cB_{i+j}` is
   constructed as the monomial *product* of the two coefficient variables instead of
   their *sum*. Demonstrated concretely at k = 4: the script evaluates a spurious
   monomial to 1 where the true coefficient is 0. Consequence: **Theorem CD2's symbolic
   pass is suspect and must not be cited.** This session's independent full-ANF
   certificates (correct sum-semantics, k <= 24), the 750 240 numeric points, and above
   all the algebraic proof of Theorem ALLK-E replace it; the final proof does not use
   CD2 at all.
2. **Defect in prior helper (`od_core.master_check`)**: a placeholder that ignores the
   coefficient matrices. Not used here; `master_anf.master_anf` is the working numeric
   checker (also unnecessary for the final proof).
3. **Bugs found and fixed in this session's own code** (each caught by disagreement,
   fixed, re-run): (a) `lam_eval` set bit `j` instead of bit 0 in each lambda entry;
   (b) symbolic `cA`/`cB` used set literals where ANF dicts were required; (c) the
   symbolic `E_anf` first built the `h0 x0` term conditionally instead of as the symbolic
   monomial `{h0, x0}` — the certificate must treat `h0` as a variable, not a context;
   (d) `k1_constructions.py` (discarded; §3.3) modeled the polar form on a truncated
   window and "refuted" EXCL(1) — the model, not EXCL, was wrong.
4. **Residual risks.** (a) Theorem ALLK-E is transcribed prose over formulas audited in
   earlier notes; a transcription slip in Steps 1–5 is conceivable — mitigated by the
   machine certificates (B: full symbolic ANF == {h0}, k <= 24; A: 750 240 points;
   C: ingredients k <= 40; D: constant identity, 1 426 100 settings) and the hostile
   controls. (b) The gauss certificates at k >= 12 are sampled (seeded, documented), not
   exhaustive; k = 11 is exhaustive over all 2^22 parameter settings. (c) The Open C
   chain's proved-general pieces are consumed from `CARRIER_OPEN_AB.md` /
   `CARRIER_OPEN_CD.md` without re-audit here. (d) `oc_cube12.json`'s `hstar_closed`
   list is empty because its result is folded into the `s2` bad count (cosmetic; the
   check ran — see the "HSTAR CLOSED-FORM MISMATCH" branch in the script).
5. **Scope honesty.** Open C is NOT closed at general (k, L): the three-identity
   reduction (§3.4) sharpens the target, it does not prove it. Open B and the CA boundary
   stratum (k = L-1) are untouched. Theorem OC-k's depth-1/2 laws are conditional on
   EXCL(k); they are stated with the condition visible.

## 6. Ledger

- **PROVED-GENERAL (new here).** Theorem ALLK-E (`E ≡ h0`; all k, all `L >= k+2`, all
  parameters; five elementary algebraic steps over proved-general inputs). Theorem ALLK-D
  (Open D closed: `W_inc = (-1)^{h0} 2^{4L-k}` on the backbone, all k, incl. sign). The
  constant identity `De^T Hinv Do = h0`. Uniqueness of `h*` (given existence) at all k.
  The backbone slice of Open C's cube image at all k. Theorem OC-k at k = 1, 2
  (conditional on EXCL(k)), all `L >= 4`.
- **PROVED-FINITE (exact certificates; all-parameter at the stated k).** Master-identity
  corroborations: symbolic ANF == {h0} (k <= 24); pointwise (750 240 points, k <= 24);
  collapse ingredients (k <= 40); constant identity numeric (1 426 100 settings, k <=
  24). Polar-rank law (rank = 2k, radical-OK): k = 11 exhaustive (2^22 settings), k = 12
  (2M sampled), k = 13..18 (300k; 600k at 17, 18). S2(b)+(c) at k = 1, 2 (all cube
  points). CUBE at k = 1, 2 (all center settings). Rank/radical corollaries at cube
  points k = 3..6 exhaustive, k = 7 sampled (60k). EXCL tested at k = 1, 2 (exhaustive
  tops <= 3 / <= 2; 30k random tops <= 9 each). Measured: W_inc closed form L4–L6 (444
  backbone characters); stratum law L4–L6 (12 608 comparisons); CD4's L4–L7 Open C
  tables (prior session, unchanged).
- **OPEN.** S2(b)(k), CUBE(k), EXCL(k) at general k (§3.4) — hence Open C at general
  (k, L). Open B. The CA boundary stratum (k = L-1). The h* linear-part closed form at
  general k beyond the backbone slice.
- **RETRACTED / SUPERSEDED.** Theorem CD2's symbolic certificates (defective generator,
  §5.1). Lemma 4's "proved for k <= 10" ceiling (now proved-general). The CD3 sign
  convention `(-1)^{alphaD^T Hinv betaD}` (sharpened to `(-1)^{h0}`).

## 7. Artifacts

`~/scratch/carrier_allk/`: `core_allk.py` (exact core), `opend_battery.py` + `.json`
(+ `battery.log`), `gauss_ext.py` + `.json` (+ `gauss_ext.log`), `measured_xval.py` +
`.json`, `oc_cube12.py` + `.json`, `cube_sweep.py` + `.json`, `exclusion_test.py` +
`.json`, `oc_measured_z.py` + `.json`, `polar_entries.py` (polar block-entry formula
checks), `k1_constructions.py` + `.json` (discarded experiment, kept for the record).
Reused read-only: `~/scratch/carrier_open_cd/` (`od_core.py`, `master_anf.py`,
`symbolic_master2.py` — defective, §5.1), `~/scratch/agent_carrier_general/` (`pyl4.pkl`,
`pyl5.pkl`, `step7_gauss.py`, fresh l6 spectra), `~/scratch/carrier_open_ab/`.
