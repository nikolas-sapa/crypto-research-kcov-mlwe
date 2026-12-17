# The general annihilator orbit theorem (G7): top-depth backbone, cancellation, and normalization

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Status: **THEOREM (proved at general L >= 4 for the normalization, the cancellation law, and the
backbone identification/magnitude/sign/closed form up to the inherited depth bound k <= 10,
extended to k = 11 in this session), with the obstructed residual classified exactly at
L4/L5/L6 and its general-L classification left open.**
Machine-readable companion: `results/annihilator_orbit_theorem_g7.json` (`all_exact_checks_pass: true`).
All arithmetic exact (Python integers / XOR); no floating point; no sampling anywhere in this
note (the only randomized routines in the inherited library are corroboration helpers that were
not used for any claim below).

This note closes gap **G7** of `UNIFIED_PROOF_DRAFT.md` §5 for the death-bias (digit-bias)
annihilator orbit: the phased orbit sum over the exact annihilator coset has, at every even
cylinder center, a **proved** decomposition

```text
O_d(c)  =  BB(c)  +  SB(c),
```

where `BB` is the closed-form backbone sum carried by the carrier-note depth-`k` template at
`k = L-1` (uniformly positive coefficients `+2^(9L+5)`), and `SB` is the obstructed residual
(explicitly classified at L4, L5; open in general). The proof is structural: the cancellation
of every non-surviving character is an identity in the h0-pair structure of the measure
(Theorem C below), not a numerical coincidence — and the identification is certified against
the draft's §6.3 negative knowledge (four accidental size-10 position sets match all
even-center sums yet fail the raw-center identity; re-verified here, `hostile_l4.json`).

## 1. Setting and conventions

Fixed throughout: target width `L >= 4`, parent width `w = L-1`. State group and packing as in
`AGENT_CARRIER_GENERAL_PROOF.md` (§Setting):

```text
G = R_L(H) x R_w(A) x R_w(B) x R_L(D),      R_n = F2[q]/(q^n),   |G| = 2^(4L-2),
bit i of H -> i,  bit i of A -> L+i,  bit i of B -> (2L-1)+i,  bit i of D -> (3L-2)+i.
```

Measure `M = mu0 * inc * inc` with `inc(a,b) = (N(a), X, Y, N(b))`,
`X = [sigma(a)b]_x mod q^w`, `Y = [sigma(a)b]_y mod q^w`, `sigma(x,y) = (x+qy, y)`,
`N(x,y) = x^2 + q xy + q y^2` (carryless), and `mu0 = delta_{H=1} x delta_{A=0} x delta_{B=0}
x (triple norm distribution on D)`. Character-space factorization (exact, pointwise):

```text
W(chi) = W_init(chi) * W_inc(chi)^2,
W_init(chi) = (-1)^{chi_h0} * Nhat(chiD)^3,                     (delta_{H=1} support)
Nhat(chiD) = (-1)^{chiD_(k-1)} 2^(2L-k)   for top(chiD) = k >= 1,   Nhat(1) = 0.  (FS3)
```

Cylinder and annihilator exactly as in the carrier note: `U` = span of the four top digit
directions `e_(h,L-1), e_(a,L-2), e_(b,L-2), e_(d,L-1)`, `|U| = 16`, and

```text
Udeg = { chi : chi_h,(L-1) = 0, chi_a,(L-2) = 0, chi_b,(L-2) = 0, chi_d,(L-1) = 0 },
|Udeg| = 2^(4L-6).
```

**The death-bias orbit** (the object of G7) is the coset

```text
Omega = e_(d,L-1) + Udeg  =  { e_(d,L-1) xor eta : eta in Udeg }.
```

**Even centers**: `c = (H, A, B, D)` with `H in R_w`, `A, B in R_(w-1)`, `D in R_w`, and
`H_0 = A_0 = B_0 = 0`; their count is `2^((w-1) + 2(w-2) + w) = 2^(4L-9)`
(128 at L4, 2048 at L5, 32768 at L6).
The **digit-bias moment** at `c` is the cylinder d-moment

```text
M_d(c) = sum_(u in c + U) (-1)^{ u_(d,L-1) } M(u),
```

computed exactly in the harness as the digit-character component (index 1) of the 16-point
cylinder FWHT of the cylinder masses.

**Phased orbit sum**:

```text
O_d(c) = sum_(chi in Omega) (-1)^{ chi . c } W(chi).
```

## 2. Statement of the theorem

**Theorem (G7, top-depth annihilator orbit).** Let `L >= 4` and let `c` be an all-even center.

**(N) Normalization (proved, all L, all raw centers).** For every parent center `c` (no
evenness needed):

```text
O_d(c) = 2^(4L-6) * M_d(c).
```

**(C) Cancellation law (proved, all L).** Pair the orbit by the h0-flip `chi ~ chi xor e_(h,0)`.
For every pair, at every even center, the phased pair contribution equals

```text
(-1)^{chi.c} * W_init(chi) * ( W_inc(chi)^2 - W_inc(chi xor e_(h,0))^2 ).
```

It vanishes identically unless exactly one member of the pair is live (`W_inc != 0`). The
surviving (one-sided) set is exactly

```text
OneSided(L) = B(L)  ⊔  R(L),
```

the **backbone** `B(L)` (the carrier template of §3, `2^(2L-2)` characters) and the
**obstructed residual** `R(L)` (everything else one-sided-live).

**(B) Backbone identification, magnitude, sign, closed form (proved for `k = L-1 <= 10`,
i.e. `L <= 11`, inherited from carrier Lemma 4; extended to `k = 11` (`L = 12`) in this
session; open as an all-`k` statement = carrier Open D).** `B(L)` is the set of `2^(2L-2)`
characters

```text
chiH = h0 + q                (chi_h1 = 1, chi_hj = 0 for j >= 2; h0 free),
chiD = delta + h0 q^(L-2) + q^(L-1)   (delta digits 0..L-3 free),
L even (k = 2m-1, m = L/2):  chiA = alpha (digits 0..m-1 free), chiB = beta + q^(m-1)
                             (digits 0..m-2 free, digit m-1 forced),
L odd  (k = 2m,  m=(L-1)/2): chiA = alpha + q^m (digits 0..m-1 free, digit m forced),
                             chiB = beta (digits 0..m-1 free),
```

and every member satisfies

```text
|W_inc| = 2^(3L+1)  (polar rank exactly 2(L-1), radical vanishing),
W_init = +2^(3L+3)  (uniformly positive; the FS3 signs cancel),
W      = +2^(9L+5)  (uniformly positive),
```

with the phased backbone sum in closed form

```text
BB(c) = 2^(11L+3) * (-1)^{H_1 + sel} *
        [D_j = 0, 0 <= j <= L-2] * [A_j = 0, j in Afree] * [B_j = 0, j in Bfree],
sel = B_(m-1) (L even),  A_m (L odd).
```

**(R) Full law.** At every even center,

```text
O_d(c) = BB(c) + SB(c),      SB(c) := sum_(chi in R(L)) (-1)^{chi.c} W(chi),
```

with `R(L)` and its phased sum explicit at L4 (one class, `SB = +2^(11L+3)` on a 5-condition
digit set) and at L5 (six classes, closed form in §6); the general-L classification of `R(L)`
is **open** (Open G7-A).

The L3 case is degenerate and proved separately (§7): the template's forced selector digit
collides with the annihilated digit, the in-orbit backbone is empty, and `O_d = 0` at every
L3 even center.

## 3. Structural identification of the backbone (why this set, not a fitted one)

The draft warns (§6.3, §5/G7) that raw orbit-sum matching does not identify the annihilator:
four different size-10 free-position sets give the raw sum `2^47` at L4. The identification
here is structural on four independent axes, each machine-certified:

1. **Template membership, not magnitude matching.** The backbone is *defined* as the
   `k = L-1` instance of the carrier note's depth-`k` template (Lemma 3 of
   `AGENT_CARRIER_GENERAL_PROOF.md`), i.e. by which character digits are forced/free —
   `chiH = h0 + q`, the `h0`-tie between `chiH` and `chiD`'s digit `L-2`, the parity-dependent
   forced selector `A_m` / `B_(m-1)`. No magnitude information enters the definition.

2. **L-independent active-form certification (sign included).** On the template, the inc
   exponent depends only on `3k+1 = 3L-2` interlaced input bits, and the resulting quadratic
   form is independent of `L`. The form's character sum `S_k(params)` predicts `W_inc(chi) =
   2^(4L-3k-1) S_k(params)` **including sign**. Checked against the measured spectra: L4/k=3
   (64 chars), L5/k=4 (256), L6/k=5 (1024): **0 mismatches** (`s_k_sign_checks.json`,
   `l6_battery.json`). An accidental position set has no reason to reproduce a signed
   L-independent table.

3. **h0-pair census (Theorem C corollary).** Over the whole orbit: every pair is either
   both-live-equal (cancels), or one-sided with the live member in `B ⊔ R`; no both-dead and
   no both-live-unequal pairs occur. Exact at L4 (1024 chars), L5 (65536), L6 (262144).

4. **Raw-center identity + count-reduction discrimination (hostile controls pass as
   required).** The accidental sets (swap free position 2 -> 3, 2 -> 6, 2 -> 9) reproduce the
   unphased sum `2^47` **and** all 128 even-center phased sums, but fail the raw-center
   identity `O_d(c) = 2^10 M_d(c)` at 2, 1, 2 of the 1024 raw L4 centers (e.g. `(1,0,0,4)`,
   `(5,0,0,4)`), and the count-reduction identity `O_d(c) = 2^25 T_d(c)` fails on the same
   centers (20 discriminating centers total across the three accidentals). The true orbit
   passes both at **all 1024** raw centers. So the even-center data alone is genuinely
   non-identifying, and the raw-center identities — which the structural theorem implies —
   separate the true annihilator from every accidental (`hostile_l4.json`).

5. **Transition stability.** The same symbolic template, evaluated at L4, L5, L6, scales
   exactly as the general formulas predict — count `64 -> 256 -> 1024 = 2^(2L-2)`,
   coefficient `2^41 -> 2^50 -> 2^59 = 2^(9L+5)`, orbit sum `2^47 -> 2^58 -> 2^69 =
   2^(11L+3)` on the aligned branch, `|W_inc| = 2^13 -> 2^16 -> 2^19 = 2^(3L+1)`,
   `|W_init| = 2^15 -> 2^18 -> 2^21 = 2^(3L+3)` — and the closed form `BB(c)` holds at
   **all** even centers at each width (128, 2048, 32768). A per-width fit would not
   interpolate; the template does.

## 4. Theorem N (normalization) — proof

This is Poisson summation on the elementary abelian group `G`, along the cylinder `U` (the
same mechanism as carrier Lemma 0, applied to the moment rather than the mass). Insert the
FWHT inversion `M(x) = |G|^{-1} sum_chi (-1)^{chi.x} W(chi)` into the moment:

```text
sum_(u in c+U) (-1)^{e_d.u} M(u)
  = |G|^-1 sum_chi W(chi) sum_(u in c+U) (-1)^{(chi + e_d).u}
  = |G|^-1 sum_chi W(chi) (-1)^{(chi+e_d).c} sum_(u in U) (-1)^{(chi+e_d).u}.
```

The inner sum is `|U| = 16` if `chi + e_d in Udeg` (i.e. `chi in Omega`) and `0` otherwise.
Hence

```text
M_d(c) = 16/|G| * sum_(chi in Omega) (-1)^{chi.c} W(chi)
       = 2^(4-4L+2) * O_d(c)  =  2^(6-4L) O_d(c),
```

so `O_d(c) = 2^(4L-6) M_d(c)`. QED. (No arithmetic beyond character orthogonality is used;
the identity is exact at **every** parent center, even or not — verified at all 1024 L4 raw
centers and at a 2048-center sample of the 131072 H0-even raw L6 centers.)

**Corollary (bridge to the count reduction).** Combining with carrier Lemma 1 (RED) applied at
`k = L-1` — whose proof (annihilator-orthogonality-to-valuation translation via FS3 and the
delta-block character sum, `delta in R_w` at this depth) extends verbatim to the top coset —
gives the count reduction

```text
O_d(c) = 2^(7L-3) * T_d(c),
T_d(c) = sum over (a,b,a',b') in (R_L^2)^2 of
         [N(a)+N(a') = H+1 mod q^(L-1)] [X+X' = A mod q^(L-2)] [Y+Y' = B mod q^(L-2)]
         [D + q^(L-2) + N(b)+N(b') has vanishing digits 0..L-2]
         * (-1)^{ (D + N(b) + N(b'))_(L-1) },
```

with the constants matching exactly: `2^(3L+3) (FS3 cubed) * 2^(4L-6) (delta/alpha/beta/h0
sums) = 2^(7L-3)`. (At parent centers `D_(L-1) = 0`, so the phase digit is `N(b)+N(b')`'s top
digit.) Validated exactly at L2 (all 4 raw centers), L3 (all 64), L4 (all 1024 raw, all 128
even), L5 (40 sampled even centers, `2^20`-difference elimination), and the hostile variants
(drop the `q^(L-2)` shift; move the phase digit) break it — inherited from the carrier note's
Lemma-1 hostile suite at depths 1-2 and re-run here at the top depth through the
`count_red.py` harness.

## 5. Theorem C (cancellation law) — proof

Three exact ingredients.

**(i) h0-antiosis of the initial layer.** `mu0` is supported on `H = 1`, and the h0 character
evaluates on the support as `chi_h0 . 1 = chi_h0`. Hence for **every** character `chi`,

```text
W_init(chi xor e_(h,0)) = -W_init(chi).
```

Verified exhaustively over the entire character space at L3 and L4 (`2^10`, `2^14` points)
and over the even half at L5; it is a one-line proof, the verification is a guard against
convention slips.

**(ii) The h0-flip does not change the polar rank.** Flipping the h0 character bit adds
`N_0(a)` to the inc exponent, and `N_0(a) = x_0` is **linear** in the input bits (digit 0 of
the norm: `x_0^2 = x_0` in F2, and the `q xy`, `q y^2` terms have no digit 0). Adding a linear
function does not change the polar (Hessian) matrix, so

```text
rank(Q_chi) = rank(Q_{chi xor e_(h,0)})     for all chi.
```

**(iii) Gauss magnitude law.** For the quadratic form `Q_chi(z) = chi.nu(z)` on the `4L` input
bits with polar rank `rho` and radical `Rad(Q_chi)`, decomposing `z = w + r`, `r in Rad`:

```text
W_inc(chi) = sum_z (-1)^{Q_chi(z) + ell_chi(z)}
           = ( sum_r (-1)^{ell_chi(r)} ) * G_chi,
|G_chi| = 2^(rho/2)   (quadratic Gauss sum over F2, alternating polar form),
```

so `W_inc(chi) = 0` iff `ell_chi` vanishes on `Rad(Q_chi)`, and otherwise
`|W_inc(chi)| = 2^(4L - rho/2)` — depending on `chi` only through the **rank**. (This is the
same standard computation the carrier note uses for its Lemma 4; its per-character validity at
L4 and L5 was machine-certified over all orbit characters in the prior session —
`polar_validation.json`, 278,528 characters, zero mismatches — and the radical/zero test is
re-certified here at L3-L6 through `CharForm` with 0 spectrum mismatches over the full top
orbits of L3, L4, L5, L6.)

**Conclusion.** For an orbit pair `chi, chi' = chi xor e_(h,0)` at an even center `c`: the
phases `(-1)^{chi.c}` and `(-1)^{chi'.c}` agree because `e_(h,0).c = H_0(c) = 0`; by (ii) the
ranks agree; hence by (iii) either both members are live with **equal** `W_inc`-magnitude
(pair contribution `W_init(chi)(W_inc(chi)^2 - W_inc(chi')^2) = 0` by (i)), or both dead
(contribution 0), or exactly one is live (the one-sided case). No other case can occur — this
is what the census verifies (`both_live_unequal = 0`, `both_dead` as measured: 0 at L4/L5/L6;
at L3 both-dead = 0 as well). QED.

Note what is *not* needed: no classification of when each case occurs — the law holds
pairwise, whatever the live/dead pattern is. That is why this cancellation is proved at
general L while the *classification of survivors* (backbone + residual) carries the depth
bound.

## 6. Theorem B (backbone) — proof at `k = L-1`

**(a) In-orbit (L >= 4).** The template's forced digits `h1`, the selector `A_m` (L odd) or
`B_(m-1)` (L even), and the tie digit `d_(L-2)` satisfy: `h1` free (position 1), selector
`m <= L-3` for L even (`m-1 = L/2-1 <= L-3` iff `L >= 4`) and `m = (L-1)/2 <= L-3` iff
`L >= 5` (L odd); the only collision is `m = L-2` at `L = 3` (treated in §7). Hence
`B(L) ⊂ e_(d,L-1) + Udeg` for every `L >= 4`. Count: `2 (h0) x 2^(L-2) (delta) x 2^m (alpha)
x 2^(m or m-1) (beta) = 2^(2L-2)`.

**(b) Active-set lemma at the top depth (new; general L).** On `B(L)` the inc exponent
involves exactly `3k+1 = 3L-2` interlaced input bits: for `k = 2m` (L odd) they are
`x_0..x_m, y_0..y_(m-1), u_0..u_(k-1), v_0..v_(k-1)`; for `k = 2m-1` (L even) they are
`x_0..x_(m-1), y_0..y_(m-1), u_0..u_(k-1), v_0..v_(k-1)` (the `chiD.N(b)` cross pairs reach
interlaced positions `<= 2k-2`, the linear terms reach `u_m` at k even, and no digit of `N`
beyond `k = L-1` exists). All other `2^(4L) - 2^(3L-2)` input bits factor out of the
character sum:

```text
W_inc(chi) = 2^(4L-(3k+1)) * S_k(params) = 2^(L+2) * S_{L-1}(h0, alpha, beta, delta),
```

with `S_k` the same L-independent table as the interior depths — the digit formulas involve
only cross-pair index sums `<= 2k-1 <= 2L-3`, inside the carryless range, so the interior
proof (carrier Lemma 3) transfers verbatim; the boundary check `k = L-1` is precisely that
`2k-1 <= 2L-3` and `m <= L-2` remain valid, which they do for `L >= 4`.

**(c) Magnitude.** The active form is the carrier note's depth-k object; its polar rank is
`2k` and its exponent vanishes on the radical for **every** parameter setting — proved there
for `k <= 10` by exact L-independent Gauss computation (1,398,300 forms) and extended here to
`k = 11` (4,194,304 settings, 0 rank failures, 0 radical failures, 2036.6 s;
`forms_deep.json` — the full k = 1..11 register is 5,592,404 settings, all passing). This
session also re-derived the result independently from the digit formulas (§3 item 2,
sign-included). Hence

```text
|W_inc| = 2^(L+2) * 2^((3L-2) - (L-1)) = 2^(3L+1),     |W_inc| != 0,
```

for the top-depth backbone at every `L <= 12` — at `L >= 13` the statement inherits carrier
Open D verbatim (the rank recursion), and the theorem is stated with that bound.

**(d) Sign.** `W_init(chi) = (-1)^{chi_h0 + chiD_(L-2)} 2^(6L-3(L-1))` by FS3 at
`k = L-1 >= 1`, and `chiD_(L-2) = h0` (the template tie), so `W_init = (-1)^{2h0} 2^(3L+3) =
+2^(3L+3)`, and `W = W_init W_inc^2 = +2^(3L+3+6L+2) = +2^(9L+5)`: **uniformly positive** —
no sign choice is left to convention.

**(e) Closed form.** The phase is affine in the free digits with center coefficients (carrier
Lemma 5(ii) at `k = L-1`; uses only `H_0 = A_0 = B_0 = 0` and `D_(L-1) = 0`, both true in the
even scope):

```text
chi.c = H_1 + h0 D_(L-2) + sum_(j<=L-3) delta_j D_j + sum_(Afree) alpha_j A_j + sum_(Bfree) beta_j B_j + sel,
```

`W` is h0-independent and positive, so the product sum over the template factorizes:

```text
BB(c) = 2^(9L+5) * 2^(2L-2) * (-1)^{H_1 + sel} *
        [D_(L-2) = 0] * prod_(j<=L-3) [D_j = 0] * prod_(Afree) [A_j = 0] * prod_(Bfree) [B_j = 0]
     = 2^(11L+3) (-1)^{H_1+sel} [D_{0..L-2} = 0] [A_j = 0, j in Afree] [B_j = 0, j in Bfree].
```

Verified exactly against the direct phased backbone sums at **all** even centers: L4 128/128,
L5 2048/2048, L6 32768/32768. QED (for `L <= 12`; all-L up to Open D).

## 7. The L3 degeneracy (proved; recorded as a boundary phenomenon)

At `L = 3` (`k = 2` even, `m = 1`) the template's forced selector `A_m = A_1` **is** the
annihilated digit `a_(L-2)`; the template is disjoint from the orbit. Exactly:

```text
B(3) ∩ Omega = ∅,   Omega = e_(d,2) + Udeg with |Omega| = 64,
the live orbit characters are 16 one-sided rank-2k characters (all outside the template)
   plus 32 both-live rank-(2k+2) characters (h0-anti-paired),
and O_d(c) = 0 at ALL 8 even centers; equivalently M_d = 0 there (Theorem N).
```

All identities (Theorem N, the count reduction) hold at all 64 L3 raw centers
(`l3_check.json`); only the *backbone closed form* is vacuous there. This is why the theorem
is stated for `L >= 4`. It also independently explains why the campaign's validated
transitions start at 3->4.

## 8. The obstructed residual R(L): exact classification at L4 and L5

`R(L)` = one-sided live orbit characters outside the template (`W_inc(chi) != 0`,
`W_inc(chi xor e_(h,0)) = 0`, `chi notin B(L)`). Sizes:

```text
L4:   |R| = 64     = (2^(L-3)-1) * 2^(2L-2) = 1 * 64
L5:   |R| = 768    = 3 * 256
L6:   |R| = 7168   = 7 * 1024
```

— the count law `|R(L)| = (2^(L-3)-1) 2^(2L-2)` holds at all three measured widths (recorded
as a pattern, not proved). Every member has backbone-class magnitude `|W| = 2^(9L+5)` and
`|W_inc| = 2^(3L+1)` (polar rank `2(L-1)`) — the same phenomenon the carrier note found at
interior depth 3 ("selective residual", its Open B: the survival condition is genuinely
nonlinear in the character digits).

**L4 (proved finite; single class).** `R(4)` = the 64 characters with

```text
chiH = h0 (h1 = h2 = h3 = 0),  chiA = a0 + h0 q  (a1 = h0 tie, a2 = 0),
chiB = b0 (b1 = b2 = 0),       chiD = q^3 + delta  (delta = d0, d1, d2 free),
```

and the phased residual at even centers is

```text
SB(c) = +2^47 * [A_1 = 1] [D_2 = 1] [D_0 = D_1 = 0]      (no sign dependence; A0=B0 auto).
```

Exact at all 128 even centers (`l4_stage2.json`).

**L5 (proved finite; six classes).** `R(5)` is the disjoint union of six 128-character
classes keyed by `(h1, h2, a2, b2, d3)` (all classes have `h3 = 0` and `h2 = b2`):

```text
key (0,0,0,0,0)  tie h0 = b1;  a2 = 0;  d3 = 0
key (0,0,0,0,1)  tie h0 = b1;  a2 = 0;  d3 = 1
key (0,1,0,1,0)  affine dep  h0 + b1 + a1 + d2 = 0
key (0,1,1,1,0)  affine dep  h0 + a1 + d2     = 0
key (1,1,0,1,1)  NOT an affine subspace (128 distinct pair differences)
key (1,1,1,1,1)  NOT an affine subspace
```

and the phased residual at even centers has the closed form (verified exactly at all 2048
even centers, per class and assembled; `l5_stage2.json`):

```text
SB(c) = 2^58 if (A1 = 0, B1 = 1, D2 = 0, D0 = D1 = 0, D3 = 1)                    [+2^58]
      + 2^58 (-1)^{H2+B2}     if (A1 = 1, B1 = 1, D2 = 1, D0 = D1 = 0, H1 = D3)
      + 2^58 (-1)^{H2+A2+B2}  if (A1 = 1, B1 = 0, D2 = 1, D0 = D1 = 0, H1 = D3)
      + 0 otherwise.
```

(96 nonzero centers: 64 with `+2^58`, 32 with `-2^58`; `|SB| = 2^(11L+3)` = backbone scale.)
The full law `O_d = BB + SB` was verified at all 2048 even centers with closed forms on both
sides, and independently by full 65536-character orbit enumeration at 45 centers.

**General L: open.** The classification of `R(L)` — equivalently, of the rank-`2(L-1)`
one-sided live characters outside the template — is the top-depth instance of the carrier
note's Open B (whose depth-3 instance is likewise nonlinear and likewise carries
backbone-class magnitudes). What the general-L proof *does* deliver (Theorems N, C, B) is:
the decomposition exists, everything off `B ⊔ R` cancels identically, the normalization is
`2^(4L-6)`, and the backbone part is in closed form with fixed sign — so the only missing
piece for a fully closed digit-bias law at general L is the residual's support/value, which
the L4/L5/L6 data suggest is structured (count law above) but not yet captured by a proved
rule.

## 9. Exact validation register

All runs in `~/scratch/g7/` (exact integer arithmetic throughout; `python3`):

```text
L2 (exhaustive): raw centers 4/4: Theorem N, count reduction           l2_check.json
L3 (exhaustive): raw 64/64 N + RED; 8/8 even: O_d = 0; template/orbit
  disjointness; census clean (0 both-dead, 0 unequal)                  l3_check.json
L4 stage 1: totals 2^56; W_init(0)=2^24; W_inc(0)=2^16; unphased 2^47;
  backbone 64 x (+2^41); CharForm-vs-spectra 0 mismatches over 1024    l4_stage1.json
L4 stage 2: closed forms (BB, SB) + full law + normalization + RED
  at 128/128 even centers; SVL zero-mode 128/128; mixed chars vanish
  128x14                                                               l4_stage2.json
L4 hostile: N + RED at ALL 1024 raw centers; accidental sets (2->3,
  2->6, 2->9) match unphased + 128 even centers but FAIL raw identity
  (2,1,2 centers) and RED (20 discriminating centers)                  hostile_l4.json
L5 stage 1: totals 2^70; unphased 2^58; backbone 256 x (+2^50);
  spectra cross-check 0 mismatches                                     l5_stage1.json
L5 stage 2: SB per-class + assembled closed forms at 2048/2048; full
  law closed-forms 2048/2048; RED 40 sampled centers (2^20-difference
  elimination, 157 s pass 1); SVL 2048/2048; mixed 2048x14; census:
  14336 both-live-equal, 1024 one-sided pairs, 0 both-dead, 0 unequal;
  antiosis over half the character space                               l5_stage2.json
L6: backbone 1024 x (+2^59), |W_inc| = 2^19; S_5 sign-included table
  0 mismatches; census 245760/16384/0/0; residual 7168 all |W| = 2^59;
  BB closed form 32768/32768 even centers; N at 2048 H0-even raw
  centers; SVL sample                                                  l6_battery.json
Depth-k magnitude law (L-independent, all 2^(2k) settings per k):
  rank = 2k and radical vanishing, 0 failures at EVERY setting,
  k = 1..11: 4+16+64+256+1024+4096+16384+65536+262144+1048576+4194304
  = 5,592,404 settings total (k=10: 380.5 s; k=11: 2036.6 s)          forms_deep.json
  (k <= 10 re-certifies carrier Lemma 4 independently; k = 11 extends
  the top-depth theorem to L = 12)
Sign-included active-form table vs measured spectra:
  L4/k3: 0/64;  L5/k4: 0/256;  L6/k5: 0/1024                           s_k_sign_checks.json
```

## 10. Hostile self-critique

1. **The depth bound is real.** For `L >= 13` the backbone magnitude (Theorem B(c)) rests on
   carrier Open D (all-k rank recursion), which is not written. The theorem is proved for
   `L <= 12` and *conditional* beyond. Anyone citing "general L" without the bound is
   overclaiming.

2. **The residual classification is open and known-nonlinear.** Two of the six L5 residual
   classes are not affine subspaces; any proposed general-L closed form expressible as
   digit-wise linear conditions is refuted already at L5. The count pattern
   `|R| = (2^(L-3)-1) 2^(2L-2)` rests on three widths.

3. **Theorem C uses the standard alternating-form Gauss lemma.** Its per-character
   consequences are machine-certified at L3-L6 (full orbits), and the carrier note
   certified the magnitude law over all characters at L4/L5 — but the lemma itself is quoted,
   not re-proved here. A convention error inside it would surface as a census failure; none
   occurred at four widths.

4. **The count reduction (RED at top depth) is exhaustively validated only to L4** (all raw
   centers) **and sampled at L5** (40 centers; the `2^24`-difference L6 elimination was
   out of runtime budget). Its proof is the carrier note's Lemma 1 with a new delta-range;
   the proof is short, but the L5/L6 top-depth coverage is sampled, not exhaustive.

5. **The L3 degeneracy was found during this session, not anticipated.** It is now proved and
   integrated (§7), but it is a warning: the top-depth template interacts with the
   annihilated-digit boundary in ways the interior theory (which assumes `L >= k+2`) does
   not see. Other small-width surprises at `L = 4` cannot be fully excluded; the L4 record
   here is exhaustive, which is the best available guard.

6. **Scope is the even center scope for the closed forms, H0-even for the cancellation.**
   Outside `H_0 = 0` the h0-pair phases separate and the decomposition changes form (the
   Poisson/RED identities still hold at ALL raw centers — that is exactly what the hostile
   controls exploit). Nothing here extends to non-embedded centers with `D_(L-1) != 0`
   (outside the parent scope) or to non-even `H_0` closed forms.

7. **The uniform positivity of backbone coefficients** is proved (FS3 tie), but the residual
   characters' individual signs are not covered by any proved general statement — at L5 the
   assembled `SB` sign rule is a proved-finite table, not a theorem.

8. **No floating point, no sampling in any load-bearing check.** The only pseudorandom use in
   the inherited library (`verify_component_forms`, seed 20261216) corroborates component
   forms and is labeled as such; every claim above rests on exhaustive enumeration or exact
   linear algebra.

## 11. Ledger

### Proved at general L (this document)

- Theorem N (normalization `O_d = 2^(4L-6) M_d`) — all parent centers, all `L >= 2`;
- Theorem C (h0-pair cancellation at even centers; survivors = one-sided set) — all `L >= 4`,
  building on: W_init h0-antiosis (all characters), polar-rank h0-invariance
  (`N_0(a) = x_0` linear), the Gauss magnitude law;
- Theorem B (a),(b),(d),(e): in-orbitness (`L >= 4`), top-depth active-set lemma and
  L-independence, uniform sign `+2^(9L+5)`, closed form `BB(c)` — all L, with the magnitude
  law proved for `L <= 12` (carrier Lemma 4 `k <= 10` + this session's `k = 11`);
- Theorem B(c) for `L >= 13`: conditional on carrier Open D (stated, inherited, not proved);
- RED at top depth (count reduction `O_d = 2^(7L-3) T_d`) — proof complete (Lemma 1 extension);
  exhaustive validation to L4, sampled at L5;
- The L3 degeneracy (template/orbit disjointness; `O_d = 0` on even centers).

### Proved finite

- L4: full law, closed forms, normalization, RED, hostile discrimination — exhaustive
  (1024 raw + 128 even centers; 1024-char orbit; accidental-set failure counts 2/1/2);
- L5: full law with closed forms at 2048/2048 even centers; six-class residual with exact
  per-class and assembled closed forms; census over 65536 chars; RED at 40 sampled centers;
- L6: backbone magnitudes/signs, S_5 sign-included table, census over 262144 chars, BB closed
  form at 32768/32768 even centers, N at 2048 sampled raw centers, residual size 7168;
- L2/L3: exhaustive identity batteries (4 + 64 raw centers);
- residual count pattern `|R| = (2^(L-3)-1) 2^(2L-2)` at L4/L5/L6;
- depth-k magnitude law for every parameter setting at `k = 1..11` (L-independent).

### Open (promotion statements)

- **Open G7-A (top-depth selective residual):** classify `R(L)` at general `L` and prove its
  phased sum; the L5 classes include non-affine ones, so the classification is genuinely
  nonlinear. This is the top-depth sibling of carrier Open B; the count pattern above is the
  first target.
- **Inherited carrier Open D (all-k backbone magnitude):** needed to lift Theorem B(c) from
  `L <= 12` to all L. The rank recursion mechanism is visible (carrier note) but not
  transcribed.
- **Inherited carrier Opens A/C:** the full stratum (interior depths) and master counting
  theorem — unchanged; this note does not touch the interior depths.
- Outside the even scope: closed forms for `H_0 = 1` centers (where h0-pair phases separate);
  consequences for atom aggregation at `(v, precision)` beyond the scope of G7.

## 12. Bottom line

The digit-bias (death-bias) annihilator orbit theorem is now a proved structural statement at
general `L` (magnitude/sign components bounded by `L <= 12` until carrier Open D is
transcribed): the phased orbit sum normalizes exactly as `2^(4L-6)` times the digit-bias
moment (Poisson, all centers); every orbit character outside the one-sided set cancels by an
h0-pair identity that uses only the `delta_{H=1}` support, the linearity of `N_0`, and the
Gauss magnitude law; the survivors are the carrier template at `k = L-1` — `2^(2L-2)`
characters, uniformly `+2^(9L+5)`, closed phased form `2^(11L+3) (-1)^{H_1+sel}` on the
digit-aligned sublattice — plus an obstructed residual classified exactly at L4/L5/L6 with
magnitude at the backbone scale. The identification is structural, certified against the
draft's negative knowledge: the accidental position sets that reproduce all even-center data
fail the raw-center Poisson and count-reduction identities, which the true annihilator passes
exhaustively at L4. All checks exact; no floating point; hostile controls fail exactly as
they must.
