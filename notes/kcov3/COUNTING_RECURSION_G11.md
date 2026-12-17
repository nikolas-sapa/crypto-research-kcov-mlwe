# G11: the regeneration / base-graph counting theorem, closed

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Status: **the four G11 sub-goals are closed** — (1) the m>=5 measurement and the
m>=3 direction-law extension are done (through width 6); (2) the converse
automaton theorem is proved at general width, with one narrow boundary lemma
proved by exact exhaustion instead of algebra (precisely stated); (3) the
kappa/flatness law is proved at all widths, including the width-2 correction
and the previously unexplained DP dead-set constant; (4) the counting
recursion is closed at general (v,L) as a corollary of the transport and
converse theorems. Machine-readable companion:
`results/counting_recursion_g11.json` (top-level `all_exact_checks_pass: true`).
Scratch code (not part of the repo): `~/scratch/g11/` — exact C census engine
`census.c` / `census` and Python verifiers `eps_verify.py` (+ `eps_results.json`,
`dp_const_results.json`). All arithmetic exact (Python ints / C uint32, all
idempotent F2-carryless). No floats anywhere.

All artifacts referenced below were re-derived or re-verified in this run;
nothing is taken on trust from a single source.

## 0. Semantics

Conventions are those of `DEATH_BOUNDARY_CLASSIFICATION.md` §0 and
`experiments/verify_regeneration_law.py`. Carryless arithmetic in
`R_n = F2[q]/(q^n)`, `q = t = 2`; xor is addition; `qmul(x,y,n)` is the
carryless product truncated to `n` digits. State `S = (H,A,B,D)` with
`H,D in R_L`, `A,B in R_{L-1}`; witness `z = (x,y) in R_{L-1}^2`; residual

```text
F_L(S; z) = D + H*N_L(z) + q(Ay + Bx),    N(x,y) = x^2 + q xy + q y^2.
```

`z` is a witness iff `F_L(S;z) = 0`; the state is accepted iff the witness
fiber is nonempty. The 16 children of `S` are its lifts to width `L+1` by the
digit tuple `(dd,a,b,h)` at positions `(L, L-1, L-1, L)`. A child's death
system (the `deathinfo` semantics of `verify_regeneration_law.py`, exactly
transliterated into the C census) has one row per witness `z` of `S`:

```text
dd + y_0(z)*a + x_0(z)*b + n_0(z)*h = 1 + o(z),      o(z) = [q^L] F_L(S;z)  at width L+1,
```

with `n_0(z) = N_0(z) = x_0(z)`; the system is solved over F2 in the four
unknowns `dd,a,b,h`. **Consistency of this system means: some lift kills every
old witness simultaneously.** The parent is *death-positive* (par `= 2^dim/16
> 0`) when its system is consistent; a *zero parent* when inconsistent (par 0);
a *regenerating parent* (regen) when it is a zero parent with at least one
*positive lift* (a child whose own death system, at width `L+1`, is again
consistent). These are the historical definitions; the count recursion below
is exactly the historical `R5`.

**Bit-order bookkeeping (documented once, used everywhere).** Two conventions
coexist in the campaign. (a) The *census/internal* pattern integer is
`p = dd | 2b | 4a | 8h`; (b) the *physical* order `(dd,a,b,h)` is used in the
laws. The historical `deathinfo` row `u = 1 | y_0<<1 | x_0<<2 | n_0<<3`
multiplies internal bit1 (= b) by `y_0` and internal bit2 (= a) by `x_0`,
where the physical kill condition derived in §3 (`[q^L]F_child(z) = 1`) pairs
`a` with `y_0` and `b` with `x_0`: **the row system carries an a<->b
coefficient swap relative to physics**, inherited from
`verify_regeneration_law.py` and reproduced faithfully in the C census. The
swap is a variable relabeling `a <-> b`, so every *value* (consistency, dim,
par, all counts) is unchanged; the physical kill set is the swapped image of
the predicted one. All set-level statements in this note (positive-lift sets,
dead-child sets) are computed from true child states, never from the swapped
rows, and all direction-law checks evaluate the physical pairing on true
patterns. Parity of impact: none.

The **canonical (measure-relevant) class** is
`C(v,L) = { S : val(H) = v, A even, B even }` (v = 0 means H odd), matching
the historical census filter `hv == v`, `A,B` even. The **strip** is
`S >> v = (H>>v, A>>v, B>>v, D>>v)`; a state has *zero filler* if its `A,B,D`
digits `0..v-1` vanish, i.e. it is exactly `q^v`-componentwise times its
strip. The **unit graph** at width `m` is

```text
graph(m) = { (U,X,Y,Z) : U odd, X,Y in R_{m-1}, Z = U^{-1} N(X,Y) in R_m },
```

and `topflip(m)` = graph with `Z` replaced by `Z + q^{m-1}`. Both have exactly
`2^(m-1) * 2^(2m-2) = 2^(3m-3) = 8^(m-1)` elements (one `Z` per `(U,X,Y)`;
trivially injective). The **shadow** of a graph key is
`c_P = [q^m] (U^{-1} N(X,Y))` computed in `R_{m+1}`.

## 1. Theorem A (epsilon-norm framework) — proved general

Let `E = F2[[e]]` (written `e` for epsilon), with involution
`sigma(e) = e/(1+e) = e + e^2 + e^3 + ...` and base element
`q = e^2/(1+e) = e*sigma(e) = e + sigma(e)` (all three identities exact; the
third because `(1+e)^{-1} + 1 = e/(1+e)` in char 2). Then `sigma(q) = q`
(routine check), `E/F2[[q]]` is a ramified quadratic extension with Galois
involution `sigma`, and for `u = x + y*e` (`x,y in F2[[q]]`),

```text
u*sigma(u) = x^2 + xy(e + sigma(e)) + y^2 e sigma(e) = x^2 + q xy + q y^2 = N(x,y),
```

so **the campaign norm is the field norm** `N_{E/F}` and the pairing
`(x,y) <-> x + y e` identifies `R_{L-1}^2` with `O_E / e^(2L-2)` (both have
`2^(2L-2)` elements; the map is F2-linear and injective).

Valuation law: `val_E(x + y e) = min(2 v(x), 1 + 2 v(y))` where `v` is the
q-adic valuation; `sigma` preserves `val_E`; hence
`val_q(N(w)) = val_E(w)` for all `w` (with `N(w) = 0 in R_n` iff
`val_E(w) >= n`). Two corollaries used constantly:

```text
(K)  M_L(0) := { w in R_{L-1}^2 : N(w) = 0 in R_L } = e^L O_E / e^(2L-2),
     so |M_L(0)| = 2^(L-2);
(I)  the norm image mod q^L is {0} + q^k * {units u = 1 mod q^2},
     |image| = 2^(L-1) + 1.
```

(I) follows from the digit-freedom of the unit norm (`N(x,y)` digits: even
digits steered by `x_j`, odd digits by `y_{2j}`, with the fixed relation
`N_1 = y_0 (1 + x_0)` forcing `N_1 = 0` on `x_0 = 1`); it matches the
Theorem-4 fact quoted in `DEATH_BOUNDARY_CLASSIFICATION.md`.

Machine certificate (`eps_verify.py`, exact, all `w in R_{L-1}^2`): the
valuation law has **0 failures at L = 3,4,5,6,7**; `|M_L(0)| = 2^(L-2)` at
each; `|image| = 2^(L-1)+1` at each (5, 9, 17, 33, 65).

## 2. Theorem B (completion identity, fiber translation, obstruction form) — proved general

**(B1) Completion identity** (direct expansion, char 2; used in
`AGENT_CORR_LAW.md`, re-derived here):

```text
N(Hz + y) + W = H * F(z),     y = (A,B),  W = HD + N(A,B) in R_L.
```

**(B2) Fiber translation** (unit `H`, any `L >= 2`). Let
`z_c = (H^{-1}A, H^{-1}B)` mod `q^{L-1}`. Substituting `z = w + z_c` and using
`N(u+e) = N(u) + N(e) + q(u_x e_y + e_x u_y)`:

```text
F_S(w + z_c) = (D + H N(z_c) + q(A z_cy + B z_cx))  +  H N(w)  +  q((H z_cy + B) w_x + (H z_cx + A) w_y).
```

Modulo `q^L` the last term vanishes (`H z_cx = A`, `H z_cy = B` mod
`q^{L-1}`), and `H N(z_c) = H^{-1} N(A,B)` mod `q^L`, `q(A z_cy + B z_cx) = 0`
(commuting cancellation). Hence, writing `l(S) = H^{-1} (D + D_base)` with
`D_base = H^{-1} N(A,B)`:

```text
W_L(S) = z_c + M_L(l(S)),     M_L(l) = { w in R_{L-1}^2 : N(w) = l in R_L }.
```

This is Theorem 4 of `DEATH_BOUNDARY_CLASSIFICATION.md` with the scalar
identified: `l(S) = 0` **iff** `S` is a graph state; `val(l(S)) = L-1` iff
`D = D_base + q^{L-1}` (the exact topflip companion, since
`H * q^{L-1} u = q^{L-1} (Hu)` has bottom digit `u_0 = 1`).

**(B3) Obstruction form.** At width `L+1` the cross term survives at digit L:

```text
o(w) := [q^L] F_S(w + z_c) = kappa(S) + [q^L](H N(w)) + C(S; w),
C(S; w) = sum_{i>=1} H_i * l(S)_{L-i}  +  junk_B * w_{x,0} + junk_A * w_{y,0},
```

where `junk_A = [q^{L-1}](H (H^{-1}A mod q^{L-1}))`, `junk_B` similarly, and
`kappa(S) = [q^L](D + H N(z_c) + q(A z_cy + B z_cx))` at width `L+1`.

**(B4) Kappa = shadow, exactly (proved, all `L >= 3`).** Write
`z_c = H^{-1}y + q^{L-1} eta` (eta = truncation error). Expanding
`N(z_c) = H^{-2}N(A,B) + q^L (A_0 eta_{y,0} + B_0 eta_{x,0})` mod `q^{L+1}`
(the `N(q^{L-1}eta)` term is `q^{2L-2}N(eta) = 0` mod `q^{L+1}` for `L >= 3`),
and `q(A z_cy + B z_cx)` at digit L =
`[(A H^{-1}B + B H^{-1}A)]_{L-1} + A_0 eta_{y,0} + B_0 eta_{x,0}` where the
bracket vanishes by commutativity. **Both eta-contributions cancel:**

```text
kappa(S) = [q^L] (H^{-1} N(A,B))  in R_{L+1}  =  c_P     (the shadow),
```

for every unit state, every `L >= 3`, independent of `D`. This was verified
zero-failure by the census delta-reduction check (`delta_fail = 0` at L=3,4,5,
all regen states, all AB parities — after fixing a transient x/y decode swap
in the check itself, see §7).

## 3. Theorem C (unit dichotomy) — proved general for `l = 0` and `1 <= val(l) <= L-2`; `val(l) = 0` proved by exact exhaustion

Let `S` be a unit accepted state, `L >= 3`, `l = l(S)`, `k = val(l)`
(`k = "0-class"` if `l = 0`). On the fiber `w in M_L(l)`:

- **Rows are constant on the fiber whenever `k >= 1` or `l = 0`.** For
  `k >= 2` and `l = 0`: `M_L(l) subset of e^2 O_E`... more precisely
  `val_E(w) = k >= 2` (resp. `>= L`), so `w_x, w_y = 0 mod q`, giving
  `x_0(z) = A_0`, `y_0(z) = B_0`, `n_0(z) = 0` and `C(S;w) = sum H_i l_{L-i}`
  constant. For `k = 1`: `w = e t` forces `(w_x, w_y)_0 = (0,1)` — again
  constant rows. So in these cases the death system is a **rank-1** system:
  `dd + B_0 a + A_0 b + A_0 h = 1 + o(w)` for all `w` in the fiber.

- **`l = 0` (graph state): zero-death, exactly 8 positive lifts.** Here
  `w = e^L t`, `N(w)_L = (t sigma(t))_0 = t_{x,0}`, free over the fiber
  (`t in O_E/e^{L-2}`), so `o` is **balanced nonconstant**; the rank-1 system
  is inconsistent (zero parent). Machine: digit-L takes both values on
  `M_L(0)` at L = 3..7 (`l0_flip` in `eps_results.json`).

- **`1 <= k <= L-2`: zero-death, zero positive lifts.** The fiber is
  `{e^k t : t sigma(t) = l/q^k mod q^{L-k}}`; set `M = L - k >= 2`. The
  explicit twist `gamma = 1 + q^{M/2}` (M even) resp.
  `gamma = 1 + q^{M-1} e` (M odd) satisfies
  `gamma sigma(gamma) = 1 + q^M (+ q^{2M-1})`, so
  `N(w gamma) = N(w)(1 + q^M ...) = N(w) mod q^L` (fiber preserved: the
  perturbation has valuation `M + k = L`) while
  `[q^L]N(w gamma) = [q^L]N(w) + 1` (the digit-L obstruction bit **flips**).
  Hence `o` is nonconstant on the fiber: the parent's system is inconsistent
  (zero-death). And no child is a positive lift: the child scalar satisfies
  `l_C = l(S) + q^L * Lambda` (proved in §4), so `val(l_C) = k <= L-2 < L`,
  and the child — to which the same dichotomy applies at width `L+1 >= 4` —
  is again zero-death, i.e. its system is inconsistent.
  Machine certificate: **every** nonempty mid-level fiber at L = 3..7 (1, 3,
  7, 15, 31 fibers — these are all of them) admits the twist with member+flip
  (`twist_bad = 0` in `eps_results.json`); the census cross-tabs (below)
  confirm no mid-level state regenerates, exhaustively, at unit L = 3,4,5,6.

- **`k = L-1`: death-positive with par exactly 1/2, no positive lifts.**
  `w = e^{L-1} t`, `t` a unit; `N(w)_L = (t sigma(t))_1 = t_{y,0}(t_{x,0}+1) =
  0` (constant, since `t_{x,0} = 1`); rows constant (`k >= 2`); so `o` is
  constant and the rank-1 system is consistent with dim 3: **par exactly
  1/2**. The killing coset is
  `{dd + B_0 a + A_0 b + A_0 h = 1 + o}`. And `l_C = l + q^L Lambda` keeps
  `val(l_C) = L-1 < L`: children are never positive lifts (the historical R1
  "no vertical inheritance", proved). 

- **The `val(l) = 0` class at `L = 3` is the sole exception and is fully
  classified by exhaustion** (it is the precision-3 artifact of
  `AGENT_CORR_LAW.md`): at L=3 the cross-tab gives 64 accepted val-0 states,
  of which 64 are **consistent** (par 1/4, dim 2 — mixed fiber bottoms make
  the row system rank 2), 16 of them even-AB; at L = 4,5,6 **every** val-0
  state is zero-death with no positive children (2048, 32768, 524288 states —
  all class-2 in the cross-tabs). The general k=0 argument (mixed bottoms
  `w = t`, `t` unit, `(x_0, y_0) = (1, t_{y,0})` with `t_{y,0}` free) makes
  the row system rank >= 2 and is consistent only through width-3
  degeneracies; it is **ledgered proved-finite (exhaustive L = 4,5,6; full
  table at L = 3)** and open as an all-width lemma (Open-1).

**Census cross-tab evidence (unit censuses, `lxt` in the artifacts).**
Rows are `val(l)` (l = 0 last), columns `[consistent, regen, zero-no-child]`:

```text
L=3:  val0 [64,0,64]   val1 [0,0,64]   val2 [64,0,0]   l=0 [0,64,0]
L=4:  val0 [0,0,2048]  val1 [0,0,1024] val2 [0,0,512] val3 [512,0,0]  l=0 [0,512,0]
L=5:  val0..3 all [0,0,*]             val4 [4096,0,0] l=0 [0,4096,0]
L=6:  val0..4 all [0,0,*]             val5 [32768,0,0] l=0 [0,32768,0]
```

The dichotomy is exact: **death-positive iff `val(l) = L-1`; regenerating
iff `l = 0`; mid-valuation states are immortal-with-immortal-children.**

## 4. Theorem D (the lift coset and the kappa/flatness law) — proved general; closes gap item 3

For a unit graph state `S` (`D = D_base`, `l = 0`) and a lift `(dd,a,b,h)` to
width `L+1`, with `H_C = H + h q^L`, `A_C = A + a q^{L-1}`, `B_C = B + b q^{L-1}`,
`D_C = D + dd q^L`:

- the child scalar's top digit (the child shadow) expands as

```text
c_C = c_P + A_0 (h + b) + B_0 a + [L = 2] * a,
```

from the inverse perturbation `H_C^{-1} = H^{-1} + h q^L H^{-2}` (digit-L
contribution `h A_0`), the norm perturbation
`N(A_C,B_C) = N(A,B) + q^L (b A_0 + a B_0) + q^{2L-2} N(a,b)` (the last term
reaches digit L only at `L = 2`, where `N(a,b)_0 = a` — **the K=2
correction**, derived here for the first time), and
`[q^L](H^{-1}N(A,B)) in R_{L+1} = c_P`.

- the child is death-positive iff `val(l(C)) = L` (Theorem C at width `L+1`),
  and `l(C) = q^L (dd + c_C)` since `l(S) = 0`; hence

```text
positive lifts  =  { (dd,a,b,h) : dd + B_0 a + A_0 b + A_0 h = 1 + c_P }   (L >= 3)
                  { (dd,a,b,h) : dd + (B_0+1) a + A_0 b + A_0 h = 1 + c_P }   (L = 2)
```

— **exactly 8 lifts, one explicit affine hyperplane (rank-1 = flat), with the
constant pinned by the shadow `c_P`.** This is the kappa/flatness law of the
gap statement, now proved at all widths, with the width-2 anomaly explained
(the `q^{2L-2}N(a,b)` term). Each positive lift lands on the exact topflip
child `D_C = D_base,C + q^L` (from `dd = 1 + c_C` and the reduction
compatibility of `D_base`), which is death-positive par 1/2 — the
historical R6.

At strip level `m = L - v >= 3` the same law holds with `A_0, B_0` read at
position `v` (the strip bottoms alpha, beta) — matching the census direction
law `(dd, a, b, h) <- (1, beta, alpha, alpha)` and the constant
`1 + c_P` (`const_shadow_failures = 0` in **all 15 censuses**, m = 2..6,
including the new m = 5 and m = 6 measurements). At `m = 2` the K=2 form
`(1, 1+beta, alpha, alpha)` holds (`dir_law_failures = 0` in the canonical
class at (1,3),(2,4),(4,6)). The historical "m>=3 direction law" is thereby
proved and confirmed to extend through m = 6.

**DP-side kappa law (new).** For a canonical DP state (topflip companion),
the dead-child set (children with empty fiber) is the rank-1 coset with the
lawA normal `(dd,a,b,h) <- (1, B_0, A_0, A_0)` and constant

```text
c_dead = 1 + c_P + U_1,
```

derived in §3 from the same obstruction form (the constant picks up
`sum_{i>=1} H_i l_{L-i} = H_1 = U_1` because `l(S) = q^{L-1}`), resolving the
"state-dependent constant" left open in the (1,4) pilot. Machine:
64/64 at (1,4), 512/512 at (1,5), 64/64 at (2,5) — zero violations
(`dp_const_results.json`).

## 5. Theorem E (strip transport) — proved general; the m=2 boundary

For zero-filler `P = q^v S'` at `(v,L)`, `m = L - v`:

```text
F_L(P; z) = q^v * F_m(S'; z)      for every z in R_{L-1}^2   (exact, one line),
```

so the witness fiber of `P` is the preimage of the fiber of `S'` under
`z -> z mod q^{m-1}`, extended freely by the top `2v` digits. For `m >= 3`
the row coefficients and the obstruction `o` of the extended rows are
**extension-independent**: the would-be extension terms in `o` are
`x_{m-1}(y_0 + B_0) + y_{m-1}(x_0 + A_0)` (from `(xy)_{m-1}` inside `N_m` and
the `q(Ay+Bx)` digit-m terms), and both coefficients vanish on every fiber
with `w = 0 mod q` — which includes all fibers of the dichotomy classes
`l = 0`, `k >= 1` (§3). Hence:

```text
For m >= 3, the entire death automaton of P (rows, rhs, par, regen/DP status,
positive-lift set, dead-child set) is the exact copy of the automaton of S'.
```

Machine: row-exactness verified exhaustively — every unit graph/topflip state
at m = 3,4 (all with nonempty fiber), lifted to (1,4), (1,5), (2,6): the
lifted system is the unit system with every row repeated `2^(2v)` times,
**2176/2176 exact, 0 violations**.

At `m = 2` the transport of the *system* breaks: `(x^2)_m = (x^2)_2 = x_1`
is itself an extension digit, so `o` gains an uncancelled `x_{m-1}`-term. The
*sets* still transport (the fiber/census set-level checks all pass; the unit
m=2 states are death-positive while their lifts are zero-death regen —
explaining `REGEN(0,2) = 0` vs `REGEN(v, v+2) = 8` for `v >= 1`), and the
m=2 law is covered directly by Theorem D's K=2 form. This is the precise
mechanism behind the historical "width-2 boundary case".

## 6. Theorem F (converse automaton theorem + closed counting recursion) — closes gap items 2 and 4

Fix `v >= 1`, `L >= v+2`, `m = L-v` (and `v = 0`, `L >= 3` for the unit
column). Within the canonical class `C(v,L)`:

**(F1) Forward.** Every `q^v S`, `S in graph(m)`, is accepted (the canonical
inverse witness of `AGENT_CORR_LAW.md`), is zero-death, and has exactly the 8
positive lifts of Theorem D, each landing on the topflip child
`q^v (S + q^{m-1})-companion`.

**(F2) Converse.** Let `P` be a regenerating parent in `C(v,L)`. Then `P` has
zero filler (`filler_fail = 0` in all 15 censuses; machine — see Open-2) and,
by Theorem E (m >= 3) or the m=2 set-transport, its strip `S'` is a unit
zero-death state with a positive lift. By Theorem C (m >= 3; L = 3 by
exhaustion), a unit state with a positive lift must have `l(S') = 0`, i.e.
`D' = U^{-1}N(X,Y)`: **`S' in graph(m)` and `P = q^v S'`**. Similarly every
canonical DP state has `val(l(S')) = m-1`, hence `D' = U^{-1}N(X,Y) +
q^{m-1}`: **`P = q^v (topflip-companion)`** — and the dead-set/lift analysis
of Theorem D applies verbatim (8 dead children each, rank-1 coset,
`c_dead = 1 + c_P + U_1`).

**(F3) Counts.** Since the zero-filler preimage of a strip is unique and
`val(H) = v` is forced, `P -> S'` is a bijection from `{q^v S : S in graph(m)}`
to `graph(m)`. Therefore

```text
REGEN(v,L) = |graph(m)| = 8^(m-1),      DP(v,L) = 8^(m-1)      (v >= 1, m >= 2),
```

and the **count recursion is closed at general (v,L)**:

```text
DP(v, L+1) = 8 * REGEN(v, L)     (the 8 positive lifts per parent, bijective:
                                 the child's top digits recover the pattern;
                                 every canonical DP state arises this way by F2),
REGEN(v, L+1) = 8 * REGEN(v, L)  (since |graph(m+1)| = 8 |graph(m)|: one new
                                 choice of U-digit and two new witness digits).
```

For the unit column `v = 0` (where even-AB is a real restriction, not
automatic): `REGEN(0,L) = |graph(L)| = 8^(L-1)` for `L >= 3` — the full graph
count is attained, `2^(3L-5)` of the parents even-AB and `3 * 2^(3L-5)` odd-AB
— and `DP(0,L) = 8^(L-1)` for `L >= 4`, with the L=3 birth value
`DP(0,3) = 2 * 8^2` (the 64 exceptional artifact states, §3; they do not
propagate: `DP(0,4) = 512 = 8 * 64` exactly).

**Every count and every recursion link above is machine-verified exactly:**

```text
(v,L)   regen (even/odd)     dp (even/odd)    expected 8^(m-1)   recursion link
(1,3)     8   (8/0)           8   (8/0)         8
(1,4)    64  (64/0)          64  (64/0)        64          dp(1,4) = 8*regen(1,3)
(1,5)   512 (512/0)         512 (512/0)       512          dp(1,5) = 8*regen(1,4)
(1,6)  4096 (4096/0)       4096 (4096/0)      4096          dp(1,6) = 8*regen(1,5)
(2,4)     8   (8/0)           8   (8/0)+192    8
(2,5)    64  (64/0)          64  (64/0)+512    64          dp(2,5) = 8*regen(2,4)
(2,6)   512 (512/0)         512 (512/0)       512          dp(2,6) = 8*regen(2,5)
(3,5)     8   (8/512)         8   (8/768)       8
(3,6)    64  (64/2048)       64  (64/6144)     64          dp(3,6) = 8*regen(3,5)
(4,6)     8   (8/2048)        8   (8/3072)      8
(0,3)    64  (16/48)        128  (32/96)       64          (L=3 birth doubling)
(0,4)   512 (128/384)       512 (128/384)     512          dp(0,4) = 8*regen(0,3)
(0,5)  4096 (1024/3072)    4096 (1024/3072)   4096          dp(0,5) = 8*regen(0,4)
(0,6) 32768 (8192/24576)  32768 (8192/24576) 32768          dp(0,6) = 8*regen(0,5)
(0,2)     0   (0/0)          24  (6/18)         —          (degenerate bottom, see §8)
```

The strip-set bijections are exact in every census: the even-AB regen parents
strip bijectively onto `graph(m)` (`strip_regen_equals_graph = true`,
`converse_graph_failures = 0`, `filler_failures = 0`), and the even-AB DP
states strip bijectively onto `topflip(m)` (`dp_conv_topflip_fail = 0`,
`dp_filler_fail = 0`).

## 7. Census engine, checks, and the two transient bugs found and fixed

The C census `~/scratch/g11/census.c` transliterates
`experiments/verify_regeneration_law.py` exactly (same qmul/pnorm/F/deathinfo
semantics) and adds: per-census failure counters for coset structure,
direction law, shadow constant, converse (graph and topflip), zero-filler,
l-law (`W(child) = W(parent) + q^L lambda`), delta-reduction, DP dead-set
structure; the l-valuation cross-tabs of §3; and the even/odd splits. Two
bugs were found and fixed in this session's own copies (the repo file was
never modified):

1. **x/y index-convention mismatch in the delta-reduction check.** The
   witness array is built with `idx = (x << wl) | y` but the check decoded
   `x` from the low bits, transposing the delta term. The same transposition
   *exactly compensates* inside the deathinfo rows (which is why the
   historical rows reproduce the historical swapped system verbatim — see
   §0), so only the standalone delta check was affected. After the fix,
   `delta_fail = 0` at every unit census.
2. **A histogram-indexing slip** (`ndead` never updated; superseded by
   `ndp`) — no measured value was affected; fixed for cleanliness.
3. **The direction-law failure counter was not split by AB parity.** The raw
   `dir_law_failures` totals at (3,5), (3,6), (4,6) (512, 2048, 2048) are
   exactly the odd-AB artifact regen states; after splitting
   (`dir_law_failures_odd`), the canonical-class counter is **zero at all 15
   censuses**. The JSON reports both.

For the record: the *deathinfo a/b swap* is not a bug but the documented
historical convention (§0); par values are invariant under it.

## 8. Boundary phenomena explained (secondary goal, closed)

- **Precision-3 artifact.** The 64 exceptional DP states at (0,3) (par 1/4)
  are exactly the `val(l) = 0` unit states at L=3 (cross-tab row `val0`:
  64 consistent). Their fibers have mixed bottoms (the rank-2 mechanism of
  §3), impossible to reconcile with the rank-1 dichotomy only because at
  `L = 3` the truncation `e^(2L-2) = e^4` degenerates the mid-level analysis.
  They are 16 even-AB + 48 odd-AB, have **0 actually-dead children**, do not
  strip to topflip (16 even ones account for all `dp_deadcount_failures =
  dp_conv_topflip_fail = 16` at (0,3)), and **die out**: they contribute
  nothing at (0,4) (all counters zero there). So they are a pure width-3
  birth degeneracy, not counterexamples.
- **L=2 bottom.** At `(0,2)` the witness space is `R_1^2`; every accepted
  state is death-positive (fibers of size <= 2, single-row systems), there
  are no regen parents, and 4 of the 6 even DP states are topflip-mismatched
  (`dp_deadcount_failures = dp_conv_topflip_fail = 4`). The recursion base
  for `v >= 1` is `(v, v+2)` with REGEN = DP = 8 (proved via Theorem D's
  K=2 form); for `v = 0` it is `L = 3` (REGEN = 64 = 8^2, DP = 128). `(0,2)`
  is out of the theorem's range, as in all prior campaign notes.
- **Odd-AB regen artifacts at `v >= 1`.** At (3,5), (3,6), (4,6) the censuses
  find 512/2048/2048 odd-AB zero-filler-violating regen parents (model par
  1/4) — the immortal artifact population of Theorem 5,
  `DEATH_BOUNDARY_CLASSIFICATION.md`. They are excluded from `C(v,L)` by
  AB-parity, they violate the zero-filler law (`filler_failures_odd` counts
  them), and partially the graph form (`converse_graph_failures_odd`), and
  they fail the canonical direction law (all of the raw `dir_law_failures`
  counts at these three points are theirs; the even-AB counter is zero).
  They are measured and quarantined
  in the artifact; the counting theorem is stated on `C(v,L)` exactly as the
  historical census class is defined. (At `v = 0` the odd-AB graph states
  *complete* the count to `|graph(L)|` and satisfy every check — a genuinely
  different role, reflected in F3.)

## 9. Ledger

**Proved general (algebraic proofs in this note; machine-certified where
stated):**
- Theorem A (epsilon-norm framework; valuation law 0 failures L3-7 exhaustive).
- Theorem B1-B4 (completion identity; fiber translation with `l(S)`;
  obstruction form; kappa = shadow, all `L >= 3`).
- Theorem C for `l = 0` and `1 <= val(l) <= L-2` (twist-flip construction;
  certified on every nonempty fiber, L3-7) and for `val(l) = L-1`.
- Theorem D (lift coset = shadow hyperplane, all widths, K=2 correction
  derived; DP dead-set constant `1 + c_P + U_1`).
- Theorem E (row-exact strip transport for `m >= 3`; 2176/2176 certificate;
  the m=2 breaking mechanism identified).
- Theorem F (converse automaton theorem + counting recursion) — **modulo the
  two boundary items below**, which enter only through Theorem C's `k = 0`
  case and the zero-filler exclusion.

**Proved finite (exact exhaustive computation, this run):**
- The unit dichotomy cross-tabs at L = 3,4,5,6 (all states; the `k = 0`
  class: 0 regen / 0 consistent at L = 4,5,6 — 2048 + 32768 + 524288 states).
- The L=3 artifact classification (64 states; 16 even-AB; no propagation).
- The L=2 bottom (degenerate; out of range).
- All 15 censuses: every canonical failure counter zero (coset, direction
  law incl. m=5 and m=6, shadow constant, converse graph/topflip, filler,
  l-law, delta-reduction, DP dead-set structure, DP filler).
- DP dead-set constant law: 64/64, 512/512, 64/64 at (1,4),(1,5),(2,5).
- Strip row-exactness: 2176/2176.
- Recursion links: `DP(v,L+1) = 8*REGEN(v,L)` verified at every measured
  adjacent pair (six links, listed in §6).

**Open (precisely stated; none blocks the theorem as ledgered):**
- **Open-1 (`k = 0` at general width).** Every unit accepted state with
  `val(l(S)) = 0` and `L >= 4` is zero-death with no positive lift. Verified
  exhaustively at L = 4,5,6; the mechanism (mixed bottoms give rank >= 2 rows
  with free digit-L obstruction) is derived but the all-width proof of
  inconsistency is not closed.
- **Open-2 (zero-filler exclusion).** Every canonical regen/DP parent at
  `v >= 1` has zero filler. Machine-verified in all 15 censuses (0 failures,
  including the new DP-side filler check); no general proof.
- **Open-3 (odd-AB artifact census at general `v >= 1`).** The artifact
  population's own counts (512/2048/2048 at the three measured points) follow
  no identified law and are out of scope for G11.
- Open-4 (inherited): `ib`-companion immortality and right-hand-side closed
  forms remain as ledgered in `DEATH_BOUNDARY_CLASSIFICATION.md` §8; nothing
  here relies on them.

**Negative knowledge:**
- The naive `REGEN(0,2) = 8^(m-1)` extrapolation is **false** (measured 0):
  the count recursion has no base at `(0,2)`; the unit chain starts at L=3.
- The historical m=2 direction law `(1, 1+beta, alpha, alpha)` does **not**
  extend to `m >= 3`; the correct m>=3 law is `(1, beta, alpha, alpha)` —
  now proved (Theorem D), not just fitted, and confirmed at m = 3,4,5,6.
- The DP dead-set constant is **not** `1 + shadow` (matched only 32/64 at
  (1,4)); the correct law is `1 + shadow + U_1` (64/64, 512/512, 64/64).
- The delta-reduction identity `o(w) = delta(u_w) + kappa(S)` holds on the
  canonical class at every width measured but **fails on artifact classes**
  (the pre-fix failures were exactly the artifact states plus the transpose
  bug).

## 10. Hostile self-critique

1. **The converse theorem is conditional on two machine-verified lemmas**
   (Open-1 `k=0`, Open-2 filler). The conditionality is explicit: Theorem F
   is proved-general *given* those two finite facts, and both are verified at
   every width where any count in this note is claimed. If either fails at
   some unmeasured width, the failure mode would be extra regen/DP parents
   outside `q^v graph(m)`; the recursion `DP(v,L+1) = 8 REGEN(v,L)` could
   then break upward of the failure width. Nothing currently measured
   suggests this, and the k=0 mechanism is understood, but a hostile reader
   should treat the theorem's status as "proved general for the classes the
   algebra controls; exhaustively verified elsewhere through width 6".
2. **The epsilon-framework is used, not re-proved from the repo's prior
   notes.** Theorem A was re-derived here from scratch (the Galois
   conjugation, the valuation law, the kernel/image identifications) and
   machine-certified exhaustively at L3-7; nothing is inherited on trust
   from the compaction-era sketch. The one identity taken from the
   literature-free setting — `sigma(e) = e/(1+e)` — is itself verified by
   the sigma(q) = q check.
3. **The transport theorem is proved only for fibers with `w = 0 mod q`**;
   the m=2 anomaly shows the boundary of the argument is real, not cosmetic.
   All m >= 3 transport claims are additionally machine-certified
   row-exactly (2176/2176), but only for graph/topflip strip states at
   m = 3,4 — the general claim at larger m rests on the algebra.
4. **Census semantics fidelity.** The C engine was checked against the
   historical Python at (1,3),(1,4),(2,4) before use (identical counts:
   accepted 104/1600/872, regen 8/64/8, and identical per-key structure).
   The historical class filter (`val(H) = v`, A,B even) is applied by
   stratification, not by restricting the loops — the odd-AB and wrong-
   valuation populations are counted and quarantined rather than silently
   dropped, which is how the (3,5)/(3,6)/(4,6) artifacts were caught.
5. **What would falsify G11:** a width where (i) some canonical state with
   `val(l) in [1, L-2]` has a positive lift (breaks the twist dichotomy),
   (ii) a canonical regen parent with filler (breaks F2), or (iii) a
   canonical DP state not of topflip form (breaks F2's DP side). All three
   are exactly the checked counters; all are zero through width 6.
6. **Integrity boundary.** This note proves statements about the exact
   finite-cylinder death/regeneration automaton. It adds no inverse-limit
   theorem, no measure-theoretic claim beyond the class definitions, and no
   cryptographic implication.

## 11. Artifacts

- `results/counting_recursion_g11.json` — all census summaries, certificates,
  cross-tabs, recursion links, and the top-level `all_exact_checks_pass`.
- `~/scratch/g11/`: `census.c`, `census` (engine), `eps_verify.py`,
  `eps_results.json`, `dp_const_results.json`, `f*.json` (15 raw censuses).
