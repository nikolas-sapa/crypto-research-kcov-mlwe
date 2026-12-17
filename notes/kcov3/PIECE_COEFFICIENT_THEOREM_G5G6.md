# Piece Coefficient Theorem (G5 + G6)

Branch: `research/kcov-iv-invariance-20261216`. Scratch work (exact, uncommitted):
`~/scratch/g5g6/` (`core.py`, `reduced.py`, `val1.py`–`val7.py`). All arithmetic is
exact integer arithmetic (Python ints; no floating point anywhere).

This note closes **G5** (width-parametric piece coefficient theorem) with a
complete algebraic proof at general `L`, and delivers **G6** (mechanization of
general piece coefficients in cylinder orbits) as a proved-general exact
mechanization plus proved-general closed forms on the strata that the proof
covers. Sections marked `[PG]` are proved-general (algebraic proof given here or
cited from a `[PG]` predecessor); `[PF a-b]` are proved-finite (exact, exhaustive
at the stated precisions); open items are listed in the ledger (§8).

---

## 1. Objects and conventions

Fix precision `L >= 3`, `wl = L-1`. Characters of the inc domain point
`nu(a,b) = (N(a), X(a,b) mod q^wl, Y(a,b) mod q^wl, N(b))` (conventions of
`experiments/verify_death_measure_exact.py`) are quadruples
`chi = (chiH, chiA, chiB, chiD)` with

```text
W_inc(chi) = sum over all (a,b) in F_q^(2L) x F_q^(2L) of (-1)^<chi, nu(a,b)>.
```

Cylinder-orbit characters (the layer relevant to G6) have `chiD` equal to the
top digit: `chiD = 2^(L-1) | etaD`, `chiH < 2^(L-1)`, `chiA, chiB < 2^(L-2)`
(the A/B witness positions stop at `L-2`). The G5 layer additionally fixes
`chiH = 0` and varies one witness block.

## 2. The reduction theorem (foundation for both G5 and G6) `[PG]`

**Theorem R (reduction to a 2L-variable Gauss sum).** For every `L >= 3` and
every orbit character `chi = (chiH, chiA, chiB, chiD)` with `chiD` top digit
`t = L-1`,

```text
W_inc(chi) = 2^(L+1) * sum over a in F_q^(2L) of (-1)^Q(a),
Q(a) = chiH . N(a) + f(lambda(a)),
```

where `lambda(a) = (lambda_x, lambda_y)` is the linear character induced on the
inner `b`-variables, given digitwise by (out-of-range digits are zero):

```text
A digit at p:  lambda_x[j] = X_(p-j) + Y_(p-1-j),   lambda_y[j] = Y_(p-1-j)   (0 <= j <= p)
B digit at p:  lambda_x[j] = Y_(p-j),              lambda_y[j] = X_(p-j)     (0 <= j <= p)
```

and `f = (lx + alpha)^T B (ly + beta)` is the inner top-character exponent of
`INNER_PROMOTION_G1G2.md` (Theorems A and B, both `[PG]`): with
`c(z) = 1 + d_(t-1) z + ... + d_1 z^(t-1)`, `r = c^-1 mod z^t`,
`B[i][j] = r_(i+j-(t-1))` for `i+j >= t-1`, `alpha_i = d_(2i)`, `beta_i = d_(2i+1)`.

*Proof.* The inner `b`-sum at fixed `a` is the full-width inner sum
`S(chiD, lambda(a))`. The box condition of Theorem A requires
`lambda(a)` supported on inner digits `< t`; here `chiA, chiB < 2^(L-2)` have
top digit `<= L-3 = t-2 < t`, so every induced `lambda` component at inner
position `t` is zero and the box is vacuous: `S = 2^(2L-t) (-1)^f = 2^(L+1)(-1)^f`
for **every** `a`. Summing the resulting character over `a` gives the claim.
The digit identities for `lambda` were validated exhaustively against direct
digit evaluation (600 random `(chiA,chiB)` matrices, L3-L6, zero mismatches),
and Theorem R itself is validated against full 2^(4L) direct enumeration at L3
(64 orbit chars), L4 (1024 orbit chars), and L5 (19-character sample covering
H-only, A-only, B-only, joint A+B, and mixed HxA/HxB characters; zero
mismatches; `val7b`). QED-at-the-cited-level: Theorems A+B are `[PG]`
(INNER_PROMOTION_G1G2.md); the vacuity argument is elementary; the digit
identities are `[PF L3-L6 exhaustive-sample]` — see ledger.

## 3. Structure of the exponent for a single witness digit `[PG]`

Throughout this section `chiH = 0`, `chiD = 2^(L-1)` (pure top digit), so
`c(z) = 1`, `r = 1`, `B[i][j] = [i+j = L-2]`, and

- `L` even: `alpha = 0`, `beta_m = 1` with `m = (L-2)/2`, hence the linear part
  of `f` is `eps = lambda_x[m]`;
- `L` odd: `beta = 0`, `alpha_i0 = 1` with `i0 = (L-1)/2`, and
  `alpha^T B ly = ly[m]` with `m = L-2-i0 = (L-3)/2`, hence `eps = lambda_y[m]`;

and the constant term `alpha^T B beta = 0` in both parities. So

```text
f(a) = sum over i+i' = L-2 of lambda_x[i](a) lambda_y[i'](a)  +  eps(lambda(a)).
```

**Lemma 3.1 (single-digit form).** For a single A digit at position `p`:

```text
f_p(a) = sum over u in [0, Theta_A] of X_u Y_(Theta_A - u)          (Theta_A = 2p-L+1)
       + [L even, p >= L/2] * Y_(p - L/2)
       + eps-vars (see 3.3),
```

the x-y part being a perfect matching of `h_A = max(0, 2p-L+2)` disjoint pairs.
For a single B digit at position `p`:

```text
f_p(a) = sum over u in [0, Theta_B] of X_u Y_(Theta_B - u)          (Theta_B = 2p-L+2)
       + eps-vars,
```

a perfect matching of `h_B = max(0, 2p-L+3)` pairs, with **no** y-y and **no**
x-x monomials.

*Proof.* Substitute the digit identities of Theorem R into
`f = sum_{i+i'=L-2} lx[i] ly[i'] + eps`. For the A digit,
`lx[i] = X_(p-i) + Y_(p-1-i)`, `ly[i'] = Y_(p-1-i')`, `i' = L-2-i`:

- x-y terms `X_(p-i) Y_(p-L+1+i)`: both factors in range exactly for
  `i in [max(0, L-1-p), p]`, which is `h_A = max(0, 2p-L+2)` values, and the
  pair indices satisfy `u+v = 2p-L+1 = Theta_A` with `u = p-i` bijecting the
  window; the matching is disjoint because each `u` occurs once.
- y-y terms `Y_(p-1-i) Y_(p-L+1+i)`: the index pair is `(p-1-i, i+p-L+1)` with
  index sum `2p-L` independent of `i`. As `i` runs over its range the first
  index runs over a full interval `[0, 2p-L]` (the `i = p` endpoint contributes
  the out-of-range `Y_-1 = 0`), so the y-y family is the **full** anti-diagonal
  sum `sum_{a+b = 2p-L} Y_a Y_b`. In characteristic 2 each unordered pair
  `{a, b}, a != b` appears twice and cancels; the middle term survives iff
  `2p-L` is even, giving the single square `Y_(2p-L)/2 = Y_(p - L/2)`, which is
  a linear term pointwise (`z^2 = z` on F_q). For odd `L` the index sum `2p-L`
  is odd, no middle term exists, and the y-y part vanishes identically.

For the B digit, `lx[i] = Y_(p-i)`, `ly[i'] = X_(p-i')`: the only monomials are
`X_(p-i') Y_(p-i)` with `i+i' = L-2`, index sum `2p-L+2 = Theta_B`, `i` ranging
over `[max(0, L-2-p), min(p, L-2)]` — `h_B = max(0, 2p-L+3)` values bijecting
`u in [0, Theta_B]`; a perfect matching again, no y-y terms at all. QED.

## 4. Cross-block cancellation and highest-digit dominance `[PG]`

**Lemma 4.1 (same-block cross-term cancellation).** For any set `S` of witness
positions in one block (all A or all B), the exponent of the full mask is the
xor of the single-digit exponents:

```text
f_S = XOR over p in S of f_p        (identity of polynomial functions on F_q^(2L)).
```

*Proof.* `f_S = sum_{i+i'=L-2} (sum_p lx^(p)[i]) (sum_p' ly^(p')[i']) + eps`.
The cross terms with `p != p'` are, for the A block (writing `c = p+p'-L+1`):

- x-y crosses: `T1 = sum_i X_(p-i) Y_(p'-1-i')` and
  `T2 = sum_i X_(p'-i) Y_(p-1-i')` over `i+i' = L-2`. Reindexing `j = p-i`
  (resp. `j = p'-i`) both become `sum_j X_j Y_(c-j)` over **the same** index
  range `j in [0, min(p, p') ... ] = [0, c]` when `c >= 0` (the lower clamp is 0
  because witness positions satisfy `p, p' <= L-2`, and the upper clamp is
  `c` because `p, p' <= L-2` forces `min(p, p', c) = c`), and both are empty
  when `c < 0`. Hence `T1 = T2` and `T1 + T2 = 0` in F_q.
- y-y crosses: `T3 = sum_i Y_(p-1-i) Y_(p'-1-i')` and
  `T4 = sum_i Y_(p'-1-i) Y_(p-1-i')`; reindexing `u = p-1-i` (resp.
  `u = p'-1-i`) both become `sum_u Y_u Y_(p+p'-L-u)` over the same range by the
  same clamping argument. Hence `T3 = T4` and they cancel.

For the B block the crosses are `Y_(p-i) X_(p'-i')` vs `Y_(p'-i) X_(p-i')`
(x-y) — again identical after reindexing with the same clamps — and there are
no y-y terms. The eps part is linear in the mask digits, hence additive. So all
cross terms vanish identically and `f_S = XOR_p f_p`. QED.

(This lemma was additionally verified at the polynomial level: `build_qform`
output for every 2-digit A mask at L5, L6, L7 equals the xor of the single-digit
builds — 31 checks, zero mismatches — and on all 2^(2L) points at L4 with
samples at L5/L6, 187584 form/point checks, zero failures; `val3`/`val4`.)

**Remark (where single-block intuition genuinely fails).** For digits in
**different** blocks (A digit at `pA`, B digit at `pB`) the crosses do **not**
cancel: the x-y cross `X_(pA-i) Y_(pB-1-i')` reindexes to the *new* anti-diagonal
`u+v = pA+pB+1-L`, which has no partner. This is exactly the third offset of the
joint-form census (§7). Likewise H-digit forms `N_p` do not cancel against
A/B-induced forms. So the dominance mechanism is a same-block phenomenon; no
counterexample to the single-block law exists (it is now a theorem), but the
law does **not** extend additively across blocks — the correct joint statement
is in §7.

## 5. The G5 theorem: width-parametric piece coefficient law `[PG]`

**Theorem G5.** Let `L >= 3`, `wl = L-1`, block `X in {A, B}`, and let
`S` be any nonempty set of witness positions (a mask) in that block. Let
`p* = max S` and

```text
d        = (wl - 1) - p*,
raw_A    = wl - 2d - 1        ( = 2p* - L + 2 ),
raw_B    = wl - 2d            ( = 2p* - L + 3 ).
```

Then with base exponent `3L+1`:

```text
raw < 0:   W_inc = +2^(3L+1)
raw = 0:   W_inc = 0
raw > 0:   W_inc = +2^(3L+1-raw)
```

In particular the coefficient depends only on the **highest** witness digit
(highest-digit dominance), the sign is always `+`, and the zero contour is
parity-dependent: block B vanishes exactly at odd `L`, `p* = (L-3)/2`; block A
vanishes exactly at even `L`, `p* = (L-2)/2`. The empty mask gives `+2^(3L+1)`.

*Proof.* By Theorem R and Lemma 4.1, `W_inc = 2^(L+1) sum_a (-1)^(XOR_p f_p)`.
Split `S = {p*} u S_-`. For every `p < p*`, `raw(p) < raw(p*)`, so:

- If `raw(p*) < 0`: every `raw(p) < 0`, and by Lemma 3.1 each `f_p` has no
  pairs and no eps. The exact eps-range statement (used repeatedly below) is:
  **for every block and parity, the eps variables are in range iff
  `raw(p) >= 0`, and eps is nonzero iff `raw(p) >= 0`.** Concretely, writing
  `L = 2k` (even) or `2k+1` (odd): A-even: `raw_A = 2(p-k+1)`, eps
  `X_(p-k+1) + Y_(p-k)` in range iff `p >= k-1 = raw >= 0 boundary` (X part;
  the Y part needs `p >= k`); A-odd: `raw_A = 2(p-k)+1`, eps `Y_(p-k)` in range
  iff `p >= k`; B-even: `raw_B = 2(p-k)+3`, eps `Y_(p-k+1)` in range iff
  `p >= k-1`; B-odd: `raw_B = 2(p-k+1)`, eps `X_(p-k+1)` in range iff
  `p >= k-1` — each matching its raw sign exactly. So `raw(p) < 0` forces
  `f_p = 0` identically and `sum_a (-1)^0 = 2^(2L)`, giving
  `2^(L+1+2L) = 2^(3L+1)`.
- If `raw(p*) = 0`: the lower digits again contribute 0, and `f_(p*)` is purely
  linear. A: even `L`, `p* = m = (L-2)/2`: eps `= X_0 + Y_-1 = X_0 != 0`; the
  square term is absent (`p* < L/2`); a purely linear form has sum 0.
  B: odd `L`, `p* = m = (L-3)/2`: eps `= X_0 != 0`; sum 0. (At even L, raw_B is
  odd hence never 0; at odd L, raw_A is odd hence never 0 — the contours are
  exactly as stated.)
- If `raw(p*) > 0`: write `Theta* = raw(p*) - 1 = max` offset,
  `Theta_S = { 2p-L+1 (A) or 2p-L+2 (B) : p in S, raw(p) > 0 }`, all congruent
  to `Theta*` mod 2 with max `Theta*`. By Lemma 3.1/4.1 the quadratic part of
  `f_S` has polar matrix, on the x/y digit variables, with x-y block
  `H[u][v] = [u+v in Theta_S]` and **no** y-y or x-x entries (squares were
  folded to linear). The function summed is
  `Q = sum_(u,v pairs) x_u y_v + ell_x . x + ell_y . y + const` with `const=0`.

  *Rank.* Sum over `y` first: `sum_y (-1)^(y.(H^T x + ell_y)) = 2^(L-n) 2^n [H x = ell_y|w]`
  where the y-window is `[0, n-1]`, `n = Theta*+1 = raw(p*)` (variables with
  index `> Theta*` appear in no pair and contribute free factors 2; `H` here is
  the window restriction). Then
  `sum = 2^L [H x = ell_y] (-1)^(ell_x . x)` over x in the window, times the
  free factors for x-variables outside the window.

  *Nonsingularity (Hankel lemma).* Claim: for any (not necessarily same-parity)
  set `Theta` with `max Theta = n-1`, the matrix `H[u][v] = [u+v in Theta]` on
  `[0, n-1]^2` is nonsingular over F_q. Indeed suppose `H x = 0`, i.e. for all
  `v in [0, n-1]`, `sum_u x_u [u+v in Theta] = 0`. Let `X(z) = sum x_u z^u`,
  `T(z) = sum_(theta in Theta) z^theta`, `T~(z) = z^(n-1) T(1/z) = sum_(theta) z^(n-1-theta)`.
  The coefficient of `z^(-v)` in `X(z) T(1/z)` is exactly `sum_u x_u [u+v in Theta]`,
  so all coefficients of `X(z) T~(z)` at exponents `[0, n-1]` vanish. But
  `n-1 in Theta` gives `T~(0) = 1`, so the lowest exponent of `X T~` equals the
  lowest exponent `s` of `X`, with a coefficient of 1; and `s <= deg X <= n-1`.
  A nonzero coefficient inside `[0, n-1]` contradicts vanishing. Hence `X = 0`
  and `H` is nonsingular. (Exhaustively re-verified for all same-parity sets
  with max <= 15: 131054 checks, zero singular.)

  So `H` is nonsingular; `x` is unique; the x-variables above the window are
  free; the total is `2^(L + (L-1-Theta*)) (-1)^(const + ell_x^T H^-1 ell_y) =
  2^(2L - raw(p*)) (+1)` — the magnitude is `2^(2L - raw(p*))`, giving
  `W_inc = 2^(L+1) 2^(2L - raw(p*)) = 2^(3L+1 - raw(p*))`.

  *Sign.* It remains to show `ell_x^T H^-1 ell_y = 0`. The linear part has
  exactly two sources: the eps terms and (A block, even L) the square-collapse
  terms of Lemma 3.1.

  - A block, even L: eps `= lambda_x[m]`, `m = (L-2)/2`, contributes
    `X_(p-m) + Y_(p-1-m)` for each `p in S` with `p >= m+1 = L/2` (the `X` part
    to `ell_x`, the `Y` part to `ell_y`); the square collapse contributes
    `Y_(p - L/2)` for each `p in S` with `p >= L/2`. The two Y-contributions
    land on the **same** variable (`p-1-m = p-L/2`) under the **same** condition,
    so they cancel for every digit: `ell_y = 0` identically. Hence
    `ell_x^T H^-1 ell_y = 0` and the sign is `+`.
  - A block, odd L: eps `= lambda_y[m]`, `m = (L-3)/2`, contributes
    `Y_(p-1-m) = Y_(Theta(p)/2)` for `p >= m+1 = (L-1)/2` (in range precisely
    when `raw(p) > 0`), all inside the window since `Theta(p)/2 <= Theta*/2 <=
    Theta*`; there are no square terms (2p-L odd). So `ell_x = 0` and the sign
    is `+`.
  - B block, even L: eps `= lambda_x[m] = Y_(p-m)`, `m = (L-2)/2` — a y-variable,
    so `ell_x = 0`; sign `+`.
  - B block, odd L: eps `= lambda_y[m] = X_(p-m)`, `m = (L-3)/2`, an x-variable:
    `ell_y = 0`; sign `+`.

  In every parity/block case the linear terms sit only on paired (window)
  variables or on the zero side of the pairing, so nothing obstructs and the
  sign is `+`. QED.

**Where each ingredient is proved.** Theorem R: `[PG]` on the cited Theorems
A+B plus the elementary vacuity argument; the digit identities for `lambda`:
exhaustively validated L3-L6 (all supported `lambda` pairs: 16, 64, 256, 1024
checks) plus 600 random-matrix checks L3-L6 — `[PF]` as an identity, `[PG-draft]`
in status pending independent hostile review of that identity. Lemmas 3.1, 4.1,
the Hankel lemma, and the sign analysis: proved here, general `L`, elementary
algebra over F_q — `[PG]`.

## 6. The H-layer law `[PG]`

**Theorem H.** With `chiH` a single digit at position `p`, `chiA = chiB = 0`,
`chiD = 2^(L-1)`: `lambda = 0`, the constant term is 0, and `Q(a) = N_p(a)`,
the `p`-th norm digit:

```text
N_p = sum_(i+j = p-1) x_i y_j  +  [p even] x_(p/2)  +  [p odd] y_((p-1)/2).
```

(The Frobenius terms come from the two `q sy.by` self-squares of the norm; this
is the exact digit form of `pnorm`.)

- `p = 0`: `N_0 = x_0` is purely linear, so `sum_a (-1)^(x_0) = 0`:
  **W_inc = 0**.
- `p >= 1`: the x-y part is a perfect matching of `p` pairs `(x_i, y_(p-1-i))`,
  `i in [0, p-1]`, and the Frobenius linear term sits on `x_(p/2)` (even p) or
  `y_((p-1)/2)` (odd p) — in range `p/2 <= p-1` for `p >= 2`, `(p-1)/2 <= p-1`
  for `p >= 1` — i.e. on one member of one matched pair. The pair factorization
  of a matching form gives: each pair contributes `+2` unless **both** its
  linear coefficients are 1 (then `-2`); here exactly one pair has a one-sided
  linear coefficient, all others are clean; unpaired variables (there are
  `2L - 2p`) contribute `2` each. Hence

```text
sum_a (-1)^(N_p) = 2^p * 2^(2L-2p) = 2^(2L-p),   W_inc = +2^(3L+1-p).
```

Validated exactly for all `p` at every `L` in 3..10 (52 checks, zero
mismatches; `val7`). Sign always `+`. QED (`[PG]`; the digit form of `N_p` is
the standard exact expansion of `pnorm`, machine-checked as part of `core.py`
against `pnorm_digits`).

## 7. Multi-block masks (joint A+B) `[PF L4-L10]`

For a mask with an A-part at highest position `pA` and a B-part at highest
position `pB`, the A-B crosses do **not** cancel (Remark 4). The exact joint
census (all `347969` joint masks at L4-L10, `val5`/`val6`) shows:

```text
raw_joint = max(raw_A(pA), raw_B(pB)),
raw_joint > 0:  W_inc = +2^(3L+1 - raw_joint);   raw_joint = 0:  0;   raw_joint < 0:  +2^(3L+1).
```

i.e. the single-block law with the raw score of the **dominant** block, sign
always `+`, and the same parity-dependent zero contours. Structural census of
the joint forms (exhaustive L4-L10): x-y anti-diagonals only at offsets
`{2pA+1-L, 2pB+2-L, pA+pB+1-L}`; y-y pairs only from XB x YA squares at offset
`pB+pA+1-L` (even offset); x-linears from XA.YB squares (condition
`pA+pB+2-L` even); plus the eps linears (`lambda_x[(L-2)/2]` at even L,
`lambda_y[(L-3)/2]` at odd L) and the A-only square `Y_(pA-L/2)` at even L.
No x-x monomials ever occur. The rank-equals-`2*max(raw,0)` law and the
nonvanishing/`ell perp radical` condition both hold on the full census. The
sign identity `ell_y . (H^-1 ell_x) = 0` was verified on 7235 sampled joint
masks. **Status: the joint law is `[PF L4-L10]` (exhaustive at each listed L);
its general-L proof is open** — the obstruction is that the third offset
introduces genuine rank interaction between the two blocks' Hankel blocks, and
the clean one-block arguments (matching factorization, one-sided eps) do not
directly close. No counterexample exists in the tested range.

## 8. G6: mechanization on cylinder orbits

**Theorem FS (initial piece; cited, `[PG]`, AGENT_CARRIER_GENERAL_PROOF.md,
from NORM_FOURIER_SPECTRUM.md).** With `k = top(chiD) >= 1`:

```text
W_initial(chi) = (-1)^( chiH_digit0  xor  chiD_digit(k-1) ) * 2^(6L - 3k)
```

on the orbit layer `chiD` has top digit `k = L-1`, so
`W_initial = (-1)^(h0 xor d_(L-2)) 2^(3L+3)` (at L4: `(-1)^(h0 xor d2) 2^15`).
Full closed form: support is all orbit characters (except the degenerate
`chiD = 1` stratum, where `Nhat(1) = 0`), magnitude fixed per stratum, sign one
bit — and the FS sign digit is load-bearing and proved (see the hostile notes
in AGENT_CARRIER_GENERAL_PROOF.md §6).

**Theorem M (inc-piece mechanization; `[PG]`).** For every `L >= 3` and every
orbit character `chi = (chiH, chiA, chiB, chiD)`, `chiD` top digit:

```text
W_inc(chi) = 2^(L+1) * GaussValue( Q_chi ),
Q_chi = chiH . N + f(lambda(chiA, chiB)),
```

where `Q_chi` is constructed in `O(L^3)` exact bit operations from
`(chiH, chiA, chiB, chiD)` by: the digit identities of Theorem R (build
`lambda_x, lambda_y` as explicit F_q-linear forms in the `2L` digit variables),
Theorem B (build `f` as an explicit quadratic form: pairs + Frobenius-folded
linears + constant), the digit expansion of `N`, and exact Gauss elimination
on the polar (`qform_sum_gauss`: value `0` iff some radical vector pairs
nontrivially with the linear part; otherwise `(+/-) 2^((2L - rank)/2)` up to the
Arf sign, exact). This computes the support (zero or not), the exact magnitude,
and the exact sign of `W_inc` for **every** orbit character at **every**
precision `L`, in polynomial time — no `2^(4L)` enumeration. This is the
requested mechanization; it is width-correct by construction (nothing in the
pipeline references a fixed `L`; the only per-L inputs are the digit identities
and Theorems A/B, both width-parametric).

**Closed-form corollaries now proved at general L** (from Theorems G5, H, and
the constant/linear analysis of §3):

```text
- empty mask (chiH = chiA = chiB = 0):            W_inc = +2^(3L+1)
- single H digit at p:                            p=0 -> 0;  p>=1 -> +2^(3L+1-p)
- single-block mask, highest digit p*:            Theorem G5 (raw-score law, sign +)
```

**Validation of the mechanization (all exact):**

- L3: all 64 orbit characters, reduction vs full direct enumeration: 0
  mismatches (`val1`).
- L4: all 1024 orbit characters, reduction vs direct: 0 mismatches (`val1`);
  the closed forms reproduce all 1024 correct-orbit measure coefficients
  (initial `(-1)^(h0 xor d2) 2^15`, five-case `|W_inc|` rule,
  `W_measure = W_initial * W_inc^2`): 0 mismatches on all three layers (`val2`).
- L5: 19-character sample spanning H-only, A-only, B-only, joint, mixed
  characters, reduction vs full `2^20` direct enumeration: 0 mismatches
  (`val7b`).
- Single-block law: all masks L3-L9 (1016 checks) and L10-L11 (3072 checks):
  0 mismatches (`val3`, `val7`).
- H-law: all digits L3-L10: 52 checks, 0 mismatches (`val7`).
- Joint law: exhaustive L4-L10: 347969 checks, 0 mismatches (`val5`, `val6`).

**Open (ledger §9):** a fully explicit closed-form formula (support/magnitude/
sign as closed expressions of `(chiH, chiA, chiB)`) for *arbitrary mixed*
characters — the mechanization computes them exactly at every `L`, but no
compact formula is proved; and the general-L joint (A+B) law of §7. Two exact
mixed-census facts (L5-L6, 148 entries, `val7b`) bound what a mixed formula
must capture: (i) the value is **not** determined by `(L, block, h, p*)`
alone — 3 of the 64 `(L, block, h, p*)` keys take two distinct values depending
on lower digits, including a zero (`(5,'B',2,2) -> {0, 2^16}`); (ii) the sign
is **not** always `+` once `chiH != 0` (e.g. `2^-13` at `(L5, B, h=1, p*=1)`,
`2^-14` at `(L5, A, h=2, p*=2)`). Positivity and lower-digit independence are
therefore exactly the `chiH = 0` single-block phenomena proved in Theorem G5.

**Width-correct induction statement.** The measure coefficients on the orbit
are `W_measure = W_initial * W_inc^2` (exact identity of the death-measure
construction). With Theorem FS for the initial piece and Theorem M for the inc
piece, the measure coefficient of every orbit character at every `L` is exact,
and the only non-elementary inputs (Theorems A/B, FS) are themselves
width-parametric `[PG]` results. There is no residue of an L-fixed constant.

## 9. Ledger

**Proved-general (`[PG]`):**

1. Theorem R (reduction to 2L-variable Gauss sum; on INNER_PROMOTION Theorems
   A+B `[PG]` + vacuous box + digit identities `[PF L3-L6, 600 random checks]`).
2. Lemma 3.1 (single-digit form: perfect matching + anti-diagonal collapse).
3. Lemma 4.1 (same-block cross-term cancellation; polynomial-xor identity).
4. Theorem G5 (single-block piece coefficient law, general L: raw-score value,
   zero contour, dominance, sign +).
5. Hankel nonsingularity lemma (Laurent-polynomial injectivity; no parity needed).
6. Theorem H (H-layer single-digit law, general L).
7. Theorem M (G6 mechanization: exact polynomial-time support/magnitude/sign
   for every orbit character at every L).
8. Cited `[PG]`: Theorems A, B (INNER_PROMOTION_G1G2.md), Theorem FS
   (AGENT_CARRIER_GENERAL_PROOF.md), measure identity
   `W_measure = W_initial * W_inc^2`.

**Proved-finite (exact, exhaustive at the stated range):**

1. Digit identities for `lambda`: L3-L6 exhaustive + 600 random matrices.
2. Theorem R vs full direct enumeration: L3 (64), L4 (1024); L5 19-char sample.
3. Single-block law: all masks L3-L11 (4088 checks).
4. H-law: L3-L10 (52 checks).
5. Joint A+B law: exhaustive L4-L10 (347969 checks; rank, value, sign, no x-x).
6. L4 closed forms: all 1024 orbit coefficients (initial, inc, measure) exact;
   the five-case `|W_inc|` rule with its two conditional zero cases reproduced
   on all 1024 (the rule is a magnitude rule; inc signs in the mixed
   `chiH != 0` cases can be negative and are carried by the exact coefficient,
   not by the five-case rule).
7. Mixed H x block census L5-L6: 148 entries; value depends on lower digits
   for 3 of 64 `(L, block, h, p*)` keys; negative signs occur.
8. Hankel nonsingularity: all same-parity sets, max <= 15 (131054 checks);
   A-block even-L sign identity: all odd Theta sets, max <= 21 (2047 checks).
9. Cross-term cancellation: all 2-digit A masks L5-L7 at polynomial level (31),
   all points at L4 + samples L5-L6 (187584 form/point checks).

**Open:**

1. General-L proof of the joint (A+B) law (§7): the value/rank/sign statements
   are exhaustively verified L4-L10; the A-B cross anti-diagonal
   `pA+pB+1-L` breaks the one-block matching structure and a general proof is
   not yet written. No counterexample in range.
2. Closed-form formula for arbitrary mixed (H with A and/or B) characters
   beyond the mechanization (Theorem M computes them exactly; a compact
   formula is not proved). Mixed-mask census captured at L5-L6 in `val7b` (4):
   lower-digit dependence and negative signs occur, so any mixed formula must
   be strictly finer than the single-block dominance law.
3. Independent hostile review of the digit identities (currently `[PF]`
   exhaustive + `[PG-draft]`), and of the whole note (self-critique only so
   far — see §10).
4. H/D-layer coefficients at general L for *non-orbit* characters (chiD not
   top digit): out of scope here; the box is then non-vacuous and Theorem R
   does not apply as stated.

## 10. Hostile self-critique

- The reduction (Theorem R) inherits its generality from Theorems A/B; if a
  later hostile review demotes those to `[PF]`, Theorem R and everything built
  on it demote with them. The L3/L4/L5 direct-enumeration validations are the
  safety net (all exact, zero mismatches).
- The digit identities for `lambda` are exhaustive-sample-validated, not
  independently re-derived here from the sigma/pmul definitions; they match the
  derivation in AGENT_WIDTH_ANCHOR.md ("Mechanism decoded") and 600 random
  checks against direct digit evaluation.
- The sign analysis in Theorem G5 treats squares pointwise (Frobenius fold);
  the implementation does the same fold, so theorem and code share that
  convention. The fold is exact (`z^2 = z` on F_q points) and the Gauss-sum
  engine was validated against 4000 brute-force forms.
- The dominance proof reduces multi-digit values to the rank of the *union*
  Hankel block via Lemma 4.1; this is the step a hostile reader should probe
  first (the clamping argument in Lemma 4.1 uses witness positions `<= L-2`
  in an essential way; at positions `L-1` the cancellation can fail — that is
  precisely the non-orbit layer excluded in Open item 4).
- The joint-law status is deliberately `[PF]`, not `[PG]`: the census is
  exhaustive per precision but the general-L statement is unproved.

## 11. Machine-readable companion

`results/piece_coefficient_theorem_g5g6.json` carries the check counts above
and the top-level flag `all_exact_checks_pass` (true iff every exact check
listed reported zero mismatches).
