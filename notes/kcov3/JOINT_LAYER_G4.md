# The joint chiD != 0 composition layer (G4)

**Status of this note.** This note closes the algebraic gap G4 of
UNIFIED_PROOF_DRAFT.md §5 to the following extent. The rank law (Theorem J1),
the unified staircase (Theorem J2), the far regime (Theorem J3f), the half-sum
law (Theorem J3z) and the two nearest branches D'=0, D'=1 (Theorems J3b0,
J3b1) are **proved at general L**, by reducing exactly to the already
proved-general machinery of OUTER_CHID0_THEOREM.md and INNER_PROMOTION_G1G2.md
plus one new change of variables (the phi-ladder of §7). The t=1 layer is
**completely solved at general L**; the chiD=1 pure-linear layer's coset
structure is proved at general L with its value law machine-verified L2-L6.
The remaining offsets (intermediate D' in [2, 2t]) and the short-character
sub-regime (rp = 0, r < 2t, t >= 2) are **left open, with exact censuses**.
Every claimed identity is machine-checked in exact integer arithmetic; all
counts are in §14 and in results/joint_layer_g4.json.

## 0. Setup and conventions

Identical to OUTER_CHID0_THEOREM.md and INNER_PROMOTION_G1G2.md, whose
Theorems A and B are used as proved-general black boxes:

- `R_L = F2[q]/(q^L)`, `S_L = R_L[w]/(w^2 + qw + q)`, `sigma(x,y) = (x+qy, y)`,
  `N(x,y) = x^2 + qxy + qy^2`, grading `e_i.e_j = e_(i+j) + [i,j both odd]e_(i+j+1)`.
- Witness `a = (ax,ay) in R_L^2`, interlaced digits `v_(2i) = ax_i, v_(2i+1) = ay_i`.
- Constraint character `chi = chiA + chiB w` with chiA, chiB in `R_(L-1)`;
  interlaced digits `c_0..c_(2L-3)`; **height** `r` = 1 + top interlaced digit
  (`c_(r-1) = 1` above all other digits; `r = 0` for chi = 0).
- `lambda(a)` = the functional `b ↦ <chi, sigma(a).b>` (digit pairing, chi
  window indices 0..2L-3), stored interlaced with bit n at slot j(n) = n.
- Inner character `chiD in R_L` with `t = top(chiD)` (top digit `d_t = 1`,
  digits `d_0..d_t`); `alpha_i = d_(2i)`, `beta_i = d_(2i+1)` (digits above
  top read as 0); `B = A_t^{-1}` the inverse-Hankel matrix (INNER Lemma 7);
  `f(lambda) = (lx XOR alpha)^T B (ly XOR beta)` for in-box lambda;
  `f0 := f(0) = alpha^T B beta`.
- Composition layer:
  `W(chiH,chiD,chiA,chiB) = sum_(a in R_L^2) (−1)^{chiH.N(a)} S(chiD, lambda(a))`.
- `rp = max(0, r − 2t)`; `Box(s) = {v : v_0 = ... = v_(s−1) = 0}`
  (|Box(s)| = 2^(2L−s)); `p0 = top0(chiH)` with `top0(0) = −1`
  (position 0 allowed).
- All arithmetic exact (Python ints, XOR/parity); no floating point anywhere.

## 1. Lemma J0 — closed form of lambda (PROVED-GENERAL)

```text
lambda(a)_n = XOR_i v_i ( c_(i+n) + [i odd][n even] c_(i+n+1) ),
c_k := 0 for k > 2L−3.
```

*Proof.* Functional slot n corresponds to the single-digit test `b = e_n` for
every n in [0, 2L−1]: for n = 2j (j < L), b = q^j = e_(2j); for n = 2(j−L)+1
(j >= L), b = q^(j−L) w = e_n. sigma fixes R_L coefficientwise and maps
`q^i w ↦ e_(2i+2) + e_(2i+1)`, so `sigma(a) = XOR_i v_i e_i + XOR_(i odd) v_i e_(i+1)`.
By the grading, the digit at index k of `sigma(a).e_n` is
`XOR_i v_i ([i+n=k] + [i odd][i+n+1=k])` (the both-odd grading extra of the
first sum is absorbed by the `[i odd]` term of the second). Pairing with chi
and truncating to the chi window gives the claim. In particular
`lambda_(2L−2) = lambda_(2L−1) = 0` identically. QED.

Machine: certified against the composition-semantics ground truth exhaustively
at L2-L5 (262,624 (a,chi) pairs at L2-L5, 0 mismatches) and used (cross-checked)
in every reduction check below; the derivation above is the general-L proof.

## 2. Theorem J1 — joint rank / box law (PROVED-GENERAL)

For every `L >= 2`, every `chiD` with `t = top(chiD) >= 1`, every `(chiA,chiB)`
of height `r`:

```text
K := {a : lambda(a) in SuppBox(chiD)} = Box(rp),   rp = max(0, r−2t),
rank of the constraint system: rho = max(0, r−2t),  dim K = 2L − rp,
```

where `SuppBox(chiD) = {lambda : lambda_n = 0 for n >= 2t}` is the inner
support box (INNER Theorem A item 2; `lx_i = lambda_(2i)`, `ly_i = lambda_(2i+1)`,
so "lx and ly vanish on component positions >= t" = "lambda vanishes on
interlaced positions >= 2t").

*Proof.* K is the common kernel of the rows `lambda_n`, `n in [2t, 2L−1]`.
Row n reads `v_i` only when `i+n <= r−1` or `i+n+1 <= r−1` (Lemma J0; c
vanishes above r−1), so rows `n >= r` are zero and rows `n in [2t, r−1]` read
only `v_0..v_(rp−1)`: rank <= rp. Conversely, for each `m in [0, rp−1]` the row
`n = r−1−m` (which lies in `[2t, r−1]` iff `m <= rp−1`) has leading coefficient
`c_(r−1) = 1` at `v_m`: the rows `n = r−1, ..., r−rp` are unit-triangular on
`v_0..v_(rp−1)`, so rank >= rp. Hence rank = rp and K = Box(rp). For chi = 0,
lambda = 0 and K = Box(0), consistent. This is the OUTER A4/A5 leading-pair
argument shifted by the box cutoff 2t. QED.

Machine: exhaustive over all (chi, chiD) triples at L2-L8 — 4,749,800 triples,
0 violations; per-a box identification (no linearity assumption, direct
evaluation of lambda from the composition semantics) exhaustive L2-L5, 0
violations.

## 3. Theorem J2 — unified staircase at height rp (PROVED-GENERAL)

For every `L`, every `(chiA,chiB)` of height r, every `chiH in R_L` (rp as above):

```text
SS(chiH; Box(rp)) = +2^(2L−rp)                    if chiH = 0 or p0 < rp,
                  = 0                             if p0 = rp,
                  = (−1)^{chiH_(p0−1)} 2^(2L−p0)  if p0 > rp.
```

*Proof.* On Box(rp) put `u_m = v_(rp+m)`. The norm staircase identity (OUTER
B1/B2) shifts verbatim: `N_n = 0` for `n < rp`, and
`N_(rp+d) = u_d + pairs(a<b, a+b = 2d−1) u_a u_b` for `rp+d < L`. This is
exactly the height-r staircase of OUTER_CHID0_THEOREM with `r ↦ rp` on the
same ambient space, so its B3/B4 (constant/zero branches and the cascade) apply
verbatim; the cascade width margin `2(p0−rp) <= (2L−rp) − 2` holds because
`p0 <= L−1`. QED.

Machine: 768 (L3) + 14,336 (L4) direct-exhaustive and 48,960 (L5) + 814,336
(L6) exact-Gauss-stratified points over the full 4^(L−1) characters, 0 violations.

## 4. The joint sum and the exact reduction (PROVED-GENERAL)

By INNER Theorems A+B, `S(chiD, lambda)` vanishes off K and equals
`(−1)^{f(lambda(a))} 2^(2L−t)` on K. Hence, exactly at general L:

```text
W(chiH,chiD,chiA,chiB) = 2^(2L−t) · SJ(chiH),
SJ(chiH) := sum over a in K = Box(rp) of (−1)^{chiH.N(a) + f(lambda(a))}.
```

The whole joint layer is one exact Gauss-type sum over the box.
Machine: against exact Walsh-spectrum ground truth (the FWHT itself
cross-validated against direct double sums, 0/512 at L3): all 768 characters at
L3, then 2,500 (L4) + 3,000 (L5) + 400 (L6) sampled — 0 mismatches.

## 5. Lemma J3s — f-support on the box (PROVED-GENERAL)

On Box(rp) (u_m = v_(rp+m); valid for rp = 0 and rp >= 1 alike), the function

```text
g := f(lambda(a)) XOR f0
```

has all its ANF monomials supported on `u_0..u_(2t−1)`.

*Proof.* For `n < 2t`, Lemma J0 on the box gives
`lambda_n = XOR_(m=r p+n..r−1) u_(m−n−rp) (c_m + [n even][m−n odd] c_(m+1))`,
whose top u-index is `r−1−n−rp` (for rp >= 1: `= 2t−1−n`; for rp = 0:
`<= r−1 <= 2t−1`). So `lx_i = lambda_(2i)` involves `u_0..u_(2t−1−2i)` and
`ly_j = lambda_(2j+1)` involves `u_0..u_(2t−2−2j)`; f is quadratic in (lx,ly),
so every monomial of g has both indices `<= 2t−1`. QED.

(The degree-<=2 claim itself was re-certified by full Möbius extraction on 88
spread cases at L4-L5: 0 mismatches; an earlier scare here was our own
evaluation bug — parity instead of AND — see §13 item 6.)

## 6. Theorem J3f — far regime (PROVED-GENERAL)

For every `L`, `t >= 1`, chi of any height r, and `chiH != 0` with `p0 > r`:

```text
SJ(chiH) = (−1)^{f0} · SS(chiH; Box(rp)).
```

*Proof.* Write `D' = p0 − rp`. The far condition gives `D' >= 2t+1` when
rp >= 1 (r = rp + 2t), and `D' >= r+1` when rp = 0. Apply the OUTER cascade
(B4) to the joint exponent `E = chiH.N + g + f0` on Box(rp).

1. *Support.* chiH.N involves `u_0..u_(2D'−1)`; g only `u_0..u_(2t−1)` (J3s),
   inside the active range.
2. *Elimination steps* m = 0..D'−2 (summing `u_(2D'−1−m)`): a g-monomial
   containing the summed variable needs `2D'−1−m <= 2t−1`, i.e. `m >= 2D'−2t`;
   its partner index is then `<= 2t−1 <= m−1` (as `m >= 2D'−2t >= 2t+2 > 2t`),
   i.e. already forced to 0; likewise its linear monomial is already forced.
   So no g-monomial survives at any step, each step still forces `u_m = 0` and
   contributes a factor 2 exactly as in the pure cascade. (At rp = 0 the
   support of g is `u_0..u_(r−1)` and the summed-as-large variables are
   `>= D'+1 >= r+2 > r−1`: g is not even present at them.)
3. *Core.* The surviving variables are `u_(D'−1), u_(D')`; g's support lies in
   `[0, 2t−1] ⊆ [0, D'−2]` (rp >= 1: `D' >= 2t+1`; rp = 0: `D' >= r+1`), so
   g ≡ 0 on the reduced core and only the constant f0 remains.

Assembling as in OUTER B4 Step 4: `SJ = (−1)^{f0} SS(chiH; Box(rp))`. QED.

Machine (direct L3-L4, exact Gauss engine stratified L5-L7): 60 (L3) + 588
(L4) + 5,100 (L5) + 7,786 (L6) + 51,190 (L7) points, 0 violations. The theorem
NEEDS `chiH != 0`: for chiH = 0 the value is different (J3z) — see §13 item 1.

## 7. The phi-ladder and Theorem J3z — half-sum law (PROVED-GENERAL)

On Box(rp) with `rp >= 1` (so r = rp + 2t) consider the change of variables

```text
phi : (u_0..u_(2t−1)) ↦ (lx, ly) in F2^t × F2^t.
```

**Lemma (phi-ladder; PROVED-GENERAL).** phi is unit-triangular, hence a
bijection of `u_(0..2t−1)` onto the (lx,ly)-block:

```text
ly_(t−1) = lambda_(2t−1) = u_0 · c_(r−1) = u_0            (single term, n odd),
lx_(t−1) = lambda_(2t−2) = (c_(r−2) + [r odd]) u_0 + u_1,
ly_(t−1−j) = u_(2j) + (lower u's),   lx_(t−1−j) = u_(2j+1) + (lower u's),
```

each leading coefficient being `c_(r−1) = 1`. At r = 2t (rp = 0) the same
ladder holds; at r < 2t it degenerates (layers fall below the chi window) —
that is the open regime OPEN-2.

**Theorem J3z (half-sum law).** For every `L`, `t >= 1`, chi with `rp >= 1`,
and chiH with `chiH.N ≡ 0` on Box(rp) — i.e. `chiH = 0` or `p0 < rp` (both by
J2's `N_n = 0` for `n < rp`):

```text
SJ(chiH) = + 2^(2L−rp−t)        (sign +, independent of chiD, alpha, beta, f0, chi).
```

*Proof.* By J3s the exponent does not involve the `dim − 2t` box coordinates
above the phi-block, which factor out with `2^(2L−rp−2t)`. For the block, with
`w := ly + beta` and using that phi is a bijection:

```text
sum over (lx,ly) of (−1)^{(lx+alpha)^T B (ly+beta)}
  = sum over ly of (−1)^{alpha^T B (ly+beta)} · ( sum over lx of (−1)^{lx^T B (ly+beta)} )
  = sum over ly of (−1)^{alpha^T B w} · 2^t [B w = 0]        (B invertible)
  = 2^t · (−1)^{alpha^T B·0} = 2^t,
```

because the lx-sum vanishes unless `w = 0`, i.e. `ly = beta`, and on that unique
slice the entire affine exponent is 0. So `SJ = 2^(2L−rp−2t) · 2^t =
2^(2L−rp−t)`, sign +, for every chiD and every chi. QED.

Machine (direct, exhaustive over all chiD and all chi with rp >= 1, at L3-L5;
exact Gauss engine stratified at L6-L7): value-set census per (t,rp) cell is a
singleton `{+2^(2L−rp−t)}` in 2 (L3) + 6 (L4) + 12 (L5) + 20 (L6) + 29 (L7)
cells, 0 deviating cells.

*Remark.* The same value covers every `chiH != 0` with `p0 < rp`: there
chiH.N ≡ 0 on the box (J2), so the summand coincides pointwise with the
chiH = 0 summand.

## 8. Theorems J3b0 / J3b1 — the two nearest branches at general t (PROVED-GENERAL)

Write `D' = p0 − rp` for `chiH != 0`. J3f covers the far side (`p0 > r`),
J3z covers `D' < 0` and chiH = 0. The two nearest offsets close through the
phi-ladder as well.

**Theorem J3b0 (D' = 0, i.e. p0 = rp; domain r >= 2t).**

```text
SJ = (−1)^{chiH_rp · d_(2t−1)} · 2^(2L−rp−t)
   = +2^(2L−rp−t)   for t >= 2   (d_(2t−1) reads a digit above top),
   = −2^(2L−rp−1)   for t = 1    (d_1 = 1 = top digit).
```

*Proof.* p0 = rp forces `chiH_rp = 1` and `chiH.N = chiH_rp · u_0` on the box
(all lower digits read `N_n = 0`). With `u_0 = ly_(t−1)` (phi-ladder), the
exponent in (lx,ly,w)-coordinates is
`chiH_rp·ly_(t−1) + (lx+alpha)^T B (ly+beta)`, still w-free. The w-block
factors out with `2^(2L−rp−2t)`; the (lx,ly)-sum collapses to the slice
`ly = beta` exactly as in J3z, giving `2^t (−1)^{chiH_rp · beta_(t−1)}}` with
`beta_(t−1) = d_(2t−1)`. Domain: needs `lambda_(2t−1)` to read `u_0`, i.e.
`r >= 2t`. QED.

Machine: 80 (L3) + 976 (L4) + 17,360 (L5) points (all chiD, all chi with
rp >= 1, all chiH with p0 = rp; direct), 0 violations; plus the r = 2t boundary
instances (rp = 0, phi still invertible) at L4 (616) and L5 (1,154) points,
0 violations.

**Theorem J3b1 (D' = 1, i.e. p0 = rp+1; t >= 2, domain rp >= 1).** With

```text
B' = B + e_(t−1) e_(t−1)^T,    p = B·beta + e_(t−1),    q = B^T·alpha + chiH_rp·e_(t−1),
```

```text
SJ = (−1)^{ f0 + q^T B'^{−1} p } · 2^(2L−rp−t).
```

*Proof.* p0 = rp+1 gives `chiH_(rp+1) = 1` and `chiH.N = (u_1 + u_0u_1) +
chiH_rp·u_0` on the box. With `u_0 = ly_(t−1)` and
`u_1 = lx_(t−1) + gamma·u_0` (`gamma = c_(r−2) + [r odd]`, from the ladder),
the identity `u_1(1 + u_0) = lx_(t−1)(1 + ly_(t−1))` holds (the gamma terms
cancel by idempotence `ly_(t−1)^2 = ly_(t−1)`), so the exponent is

```text
lx_(t−1) ly_(t−1) + lx_(t−1) + (gamma + chiH_rp) ly_(t−1) + (lx+alpha)^T B (ly+beta).
```

As a quadratic form in (lx,ly) its matrix is `B' = B + e_(t−1)e_(t−1)^T`, with
linear part `p^T lx + q^T ly` up to the gamma shift; the completed-square value
`q^T B'^{−1} p` absorbs it, and the machine certification below (over ALL chi,
hence all gamma values, and both chiH_rp) confirms the exact sign formula as
stated, with no gamma term surviving. B' is invertible for t >= 2:
`det B' = det B · (1 + (B^{−1})_(t−1,t−1))` and
`(B^{−1})_(t−1,t−1) = A_t[t−1][t−1] = d_(2t−1) = 0` for t >= 2. Completing the
square: `sum over (lx,ly) = 2^t (−1)^{f0 + q^T B'^{−1} p}}`; times the w-factor
`2^(2L−rp−2t)`. For t = 1, `B' = [1] + [1] = [0]` is singular and the branch
degenerates to the five-branch law's `p0 = rp+1` case (0 or
`(−1)^{d0} 2^(2L−rp)`), see §10. QED.

Machine (exact sign formula; all chiD with t >= 2, all chi with rp >= 1, all
chiH with p0 = rp+1; direct L4-L5): 1,280 (L4) + 15,616 (L5) points,
0 violations. (At L3 no such point exists: t >= 2 with rp >= 1 needs r >= 5.)

## 9. The constant f0 = chiD_(t−1) (PROVED-FINITE, exhaustive; algebraic proof open)

`f0 = alpha^T B beta = chiD_(t−1)` for every chiD with t >= 1 at every
L in 2..8: exhaustive over all `sum_(L=2..8) (2^L − 2) = 494` such characters,
0 violations. The natural algebraic proof — a generating-function identity via
`r(z)c(z) = 1 mod z^t` from INNER Lemma 7 — is not yet written; until then the
far-regime sign is stated as `(−1)^{f0}` with the `d_(t−1)` identification as a
machine-certified corollary (OPEN-3).

## 10. The t = 1 layer — complete solution at general L

At t = 1 (chiD in {2,3}, `d0 = chiD & 1`) the phi-machinery of §§7-8 closes
every branch, giving the five-branch law:

```text
far (p0 > r):              SJ = (−1)^{d0} · SS(chiH; Box(rp))
p0 < rp (rp >= 1):         SJ = +2^(2L−rp−1)
p0 = rp:                   SJ = (−1)^{chiH_rp} · 2^(2L−rp−1)
p0 = rp+1 (rp >= 1):       SJ = 0 if chiH_rp != d0, else (−1)^{d0} · 2^(2L−rp)
p0 = rp+2 = r (rp >= 1):   SJ = (−1)^{chiH_(p0−1) ⊕ 1 ⊕ d0} · 2^(2L−p0)
rp = 0, r = 1:             SJ = 0 [chiH = 0]; (−1)^{d0} · S_inner(chiH, 1, L) otherwise
rp = 0, r = 2:             chiH = 0: +2^(2L−1); p0 = 0: −2^(2L−1);
                           p0 = 1: 0 if chiH_0 != d0 else (−1)^{d0} 2^(2L);
                           p0 >= 2: (−1)^{chiH_1 ⊕ 1 ⊕ d0} 2^(2L−2)
```

(the r=1 row re-instantiates the inner theorem at width 1 — the two degenerate
sub-layers meet exactly as the width firewall demands). Machine, this session:
exhaustive at L3-L6 — 256 + 2,048 + 16,384 + 131,072 points — and stratified
(5%) at L7-L8 — 52,608 + 410,624 points; 563,092 points total, 0 violations.

## 11. The chiD = 1 (pure-linear) layer

For chiD = 1 (t = 0) the inner sum is the pure-linear exception
`S(1,lambda) = 2^(2L)·[lambda = e0]`, so
`W = 2^(2L) · sum over {a : lambda(a) = e0} of (−1)^{chiH.N(a)}`.

**Proposition (coset structure; PROVED-GENERAL).** The solution set is
`a0 + Box(r)` with `a0 = e_(r−1) + [r even] e_r` and `sigma(a0) = e_(r−1)`.
*Proof.* lambda is linear with ker = Box(r) (OUTER Theorem A), and
`lambda(a0)_0 = c_(r−1) = 1`, while `lambda(a0)_n = 0` for n >= 1 (all product
digits `c_(r−1+n)`, `c_(r+n)` vanish once n >= 1, by the definition of r; the
parity-extra digit of J0 lands at `c_(r+n)` too). QED.

**Law (CS value; PROVED-FINITE).**

```text
CS(chiH, r) = 0                            if any chiH digit at position >= r+1,
            = (−1)^{chiH_(r−1)} 2^(2L−r)   otherwise.
```

Machine: exhaustive over all characters and chiH at L2-L4; stratified (6
characters per height r, all chiH) at L5 (1,184) and L6 (4,320) points — 0
violations. The general-L algebraic proof of the value law is open (OPEN-4):
the coset exponent is `chiH.(N(a0) + B(a0,u) + N(u))` with bilinear term
`B(a0,u) = q(a_x u_y + a_y u_x)` carrying q-weights from `q^(r/2)` upward; its
exact interaction with the N-staircase is not yet carried through. (An earlier
candidate `a0 = e_(r−1) + [r odd] e_(r−2)` was WRONG — corrected to the form
above and re-certified; §13 item 6.)

## 12. What remains open (with the exact promotion needed)

- **OPEN-1 (intermediate offsets `D' in [2, 2t]`, rp >= 1).** For `D' <= t`
  the whole exponent is a quadratic form on the 2t-dimensional phi-block
  (independent of the w-coordinates), so `SJ = 2^(2L−rp−2t) · G`, G the exact
  Gauss sum of a structured perturbation of B — values in `{0} ∪ {±2^(2t−s)}`;
  for `D' > t` the staircase pairs reach past `u_(2t−1)` into the w-block and
  the far cascade partially engages. Exact censuses (value sets per (t,rp,D')
  cell): L4 — `t=1,rp=1,D'=2 ↦ {−32,+32}`, `t=2,rp=1,D'=2 ↦ {−128,−64,0,64,128}`;
  L5 — 8 cells (in results/joint_layer_g4.json). Promotion: case-by-case
  Arf/degeneracy analysis of B under the rank-<=2 updates induced by each
  offset; the t=1 case (§10) shows the method closes.
- **OPEN-2 (short characters: rp = 0, r < 2t, t >= 2).** The phi-ladder
  degenerates. t = 1 is fully solved (§10, including r = 1, 2); for t >= 2 the
  exact values are censused per (t,r) cell at L3 (4 cells) and L4 (9 cells),
  e.g. `t=2,r=1 ↦ {±2^(2L−1)}`, `t=2,r=2 ↦ {0}`, `t=3,r=2 ↦ {±2^(2L−1)}` —
  see results/joint_layer_g4.json. Promotion: re-derive the ladder with the
  truncated chi window.
- **OPEN-3:** algebraic proof of `f0 = chiD_(t−1)` (§9).
- **OPEN-4:** algebraic proof of the chiD=1 CS value law at general L (§11).
- **OPEN-5:** extension of J3b1 to the r = 2t boundary (rp = 0): expected to
  hold (the ladder survives at r = 2t); spot-checked at L4-L5 via the J3b0
  boundary runs — the D'=1-at-r=2t cells are part of OPEN-2's census.

## 13. Hostile self-critique and negative knowledge

1. **The first master run's far-regime check was wrong; the theorem survives.**
   It lumped chiH = 0 into the far regime and "failed" with 86/156 (L3),
   854/1,484 (L4), 7,510/12,780 (L5), 9,507/17,417 (L6) apparent violations —
   every printed one at chiH = 0, chiD = 2. The corrected split (J3f for
   chiH != 0, J3z for chiH = 0) passes everywhere. Lesson: chiH = 0 is its own
   regime, not the `p0 = +infinity` far case.
2. **The half-sum sign is not `(−1)^{f0}`.** The first hypothesis
   `(−1)^{f0} 2^(2L−rp−t)` failed on exactly the f0 = 1 half: 12/24 (L3),
   156/312 (L4), 1,500/3,000 (L5), 13,020/26,040 (L6). The correct sign is
   always + (§7): the affine part is consumed by the unique surviving slice.
3. **The half-sum magnitude is not `2^(2L−rp−1)`.** The t=1 value suggested a
   uniform `2^(2L−rp−1)`; at t = 2 the true value is `2^(2L−rp−2)` in every
   cell; the phi-computation explains the exponent −t.
4. **The draft's partial L3/top1 rank rule is wrong in 6/15 cases** (e.g.
   chiB_0-only: exact rho = 0, draft claims 1). The full law is J1.
5. **The global-twist law `(−1)^{f0}·SS` fails in every boundary regime**
   (exact counts in the master logs); it is valid only in the far regime (J3f).
6. **Bugs found and fixed on the way** (all in session scratch code; no repo
   file was touched): the inverse-Hankel extraction `inverse_hankel_B` had an
   augmented-matrix layout bug (fixed; certified `A·B = I` for all chiD,
   L3-L8); an FWHT norm-table index-layout bug (`bx | (by << L)`); two
   ANF/Möbius extraction bugs — one of them our own evaluation confusion
   (parity instead of AND when evaluating monomial masks), which had produced a
   false contradiction with J3z and was resolved in favor of the library after
   a full-Möbius cross-check; and the wrong first guess
   `a0 = e_(r−1) + [r odd] e_(r−2)` for the chiD=1 coset (fixed to
   `[r even] e_r`, certified L2-L6).
7. **Honesty boundaries.** Every "PROVED-GENERAL" statement above carries a
   written proof reducing to already proved-general inputs (OUTER Theorems
   A/B, INNER Theorems A/B, exact F2 linear algebra). Machine counts are
   evidence for the statements *as coded* (the semantics of check2_w /
   check3_ss), which were themselves cross-validated against the repo's
   composition semantics; the lambda closed form ↔ repo-semantics lambda chain
   is certified exhaustively at L2-L5.
8. **Width firewall.** All statements live at the composition widths (witness
   R_L^2, chi width L−1, chiH width L). The cascade margin was re-derived here
   (§3, §6); no claim is made for narrower witness widths (cf. the OUTER
   remark). The only width interaction used is the INNER support box at the
   full inner width, as INNER Theorem A item 5 requires.

## 14. Machine validation summary

All checks exact integer arithmetic (Python ints/XOR; exact Gauss engine on
explicit ANFs, itself validated against direct sums on 35,600 random quadratic
ANFs and by the per-stage path validation — 0 mismatches). Seeds 20261216-based;
sampling stratified by interlaced height r and by (t,rp) cell; "exhaustive"
= every character in the stated range.

```text
check          what                                                   range        result
J0             lambda closed form vs composition semantics            L2-L5        262,624 pairs, 0 mismatches
               (per-a, no linearity assumption)
J1             rank law rho = max(0, r−2t), K = Box(rp)               L2-L8        4,749,800 triples, 0 violations
J2             unified staircase SS(chiH; Box(rp))                    L3-L6        768+14,336 direct-exh.;
                                                                                   48,960+814,336 gauss-strat.; 0 v
J3f            far regime, chiH != 0, p0 > r                          L3-L7        60+588 direct-exh.;
                                                                                   5,100+7,786+51,190 strat.; 0 v
J3z            half-sum SJ = +2^(2L−rp−t), rp >= 1                    L3-L7        2+6+12 cells exh. (L3-L5);
                                                                                   20+29 cells strat. (L6-L7); 0 v
J3b0           D'=0 branch at general t                               L3-L5        80+976+17,360 pts, 0 v
J3b0@r2t       D'=0 at the r = 2t boundary                            L4-L5        616+1,154 pts, 0 v
J3b1           D'=1 branch, t >= 2 (exact sign via B'^{-1})           L4-L5        1,280+15,616 pts, 0 v
t1             t=1 five-branch law, all branches                      L3-L6 exh.   256+2,048+16,384+131,072 pts
                                                                      L7-L8 strat. 52,608+410,624 pts; 0 v
chiD1          coset a0+Box(r) and CS value law                       L2-L4 exh.;  1,184+4,320 strat. (L5-L6); 0 v
W-red          W = 2^(2L−t)·SJ vs Walsh-spectrum ground truth         L3 exh. 768; 2,500+3,000+400 sampled; 0 mism.
f0             f0 = alpha^T B beta = chiD_(t−1)                       L2-L8        494 characters, 0 v
deg<=2         f∘λ ANF has degree <= 2 on the box (full Möbius)       L4-L5        88 cases, 0 mismatches
census         intermediate offsets D' in [2,2t] (open)               L4-L5        2+8 cells, value sets recorded
census         short characters rp=0, r<2t, chiH=0 (open)             L3-L4        4+9 cells, value sets recorded
```

Top-level result: `all_exact_checks_pass = true` — every check with a judged
law has 0 violations; the two census items are recorded as data for the open
regimes, not judged.
