# Countable additivity for G17: reduction compatibility, strata partition, no hidden residue, width degeneracies, and the Dsum telescoping

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: the **countable-additivity half of G17** in
`UNIFIED_PROOF_DRAFT.md` §5 (G17). Boundary control proper is *not* redone
here: it is `AGENT_BOUNDARY_CONTROL.md` (Theorems B1/B2) as independently
confirmed by `B1_HOSTILE_REVIEW.md`. Machine-readable companion:
`results/countable_additivity_g17.json` (top-level `all_exact_checks_pass`;
every number below is an exact integer or exact fraction). All computation in
this note is exact (Python `int`/`fractions`; independent re-implementation in
`~/scratch/countable_additivity_g17/`; no floating point).

## 0. What this note proves and what it consumes

**Proved here, at general `(v,L)` (draft grade, machine-verified at every
reachable width):**

```text
RC   finite inverse-limit cylinders are reduction-compatible: the digit
     truncation maps commute with the state maps, push the exact measures
     forward onto each other, fibrate the valuation strata, and make the
     acceptance events decrease, with the all-z low-bit congruence at
     general L >= 2 (Theorems C4-C7);
SM   the stratum-mass law P_L(v_q(H)=v) = 2^-(v+1), P_L(H=0) = 2^-L at every
     width, and P(H=0) = 0 in the inverse limit (Theorem SM; leans on the
     proved-general inner support theorem, G1 = Theorem A of
     INNER_PROMOTION_G1G2.md, plus one new full-rank edge lemma);
PA   the valuation strata partition all mass, the infinite-valuation boundary
     {H=0} has exactly zero mass and contributes exactly zero to the total
     (no hidden residue), the acceptance events are measurable cylinders with
     acc_inf = intersection of the finite acceptance events (Konig), and
     invlim = sum_v 2^-(v+1) A_{v,inf} + 0 (Theorem PA);
FL   the flow lemmas: A_{v,L+1} = A_{v,L} - d(v,L) with d(v,L) >= 0 exactly
     the dead-children conditional at general (v,L) for L >= 2 (pure and
     diagonal forms), plus the branch-halving lemma for the collapsed-tail
     split (Theorem FL);
W12  width-1/2 degeneracies do not alter any positive-precision transition
     used in the summation; the K=1 exclusion is explicit and structurally
     justified, with a NEW exact negative fact: acceptance monotonicity
     itself fails at the 1->2 transition (re-acceptance), and the failure is
     confined to the unit row (Theorem W12);
DS   the Dsum telescoping identity at general (v,L): the finite telescope,
     the limit, the aggregation B_2/4 - Dsum - Tsum, the diagonal
     double-entry weight 2^-j, and the closure of the newborn deep-stratum
     ledger (Theorem DS).
```

**Consumed as inputs (not re-proved):** the split identity
`A_{L,L} = A_{L-1,L}` and the transport lemmas (Corollary E, Lemma A) of
`COLLAPSED_BIRTH_LEMMA.md` (proved-general there); the death-region theorems
2, 3, 5 of `DEATH_BOUNDARY_CLASSIFICATION.md` (general width); the unit row
`A_{0,inf} = 16/31`; and — clearly labeled as conditional campaign debt
G10/G11/G13 — the closed-form ladder law `d(v,L)` used only to evaluate the
converged sums and to cross-check the exact finite tables.

**Not proved here:** the closed-form ladder law itself; the general census
classification of death-positive classes; the terminality law at all widths;
independent hostile line review of this note's new digit lemmas (§9). The
total `invlim(2) = 9088/19685` is re-derived here only conditionally on the
law inputs, as an exact identity.

## 1. Setting (exact inverse-limit model)

`R_L = F2[q]/(q^L)`, `q = 2`; carryless arithmetic; `E_L = R_L^2`. At width
`L >= 1` a configuration is `c = (a1,a2,b1,b2,c1,c2,c3) in E_L^7` (uniform:
`2^{14L}` configs), and the state map is

```text
St_L(c) = (H, A, B, D),
H = 1 + N(a1) + N(a2),          N(x,y) = x^2 + q xy + q y^2  in R_L,
(A,B) = coords of sigma(a1) b1 + sigma(a2) b2  reduced mod q^{L-1},
D = N(b1) + N(b2) + N(c1) + N(c2) + N(c3),
sigma(x,y) = (x + q y, y).
```

Acceptance at width `L`: witnesses `z = (x,y) in R_{L-1}^2`, residual
`F_L(S;z) = D + H N_L(z) + q(Ay + Bx)` in `R_L`; `S` accepted iff the witness
fiber `W_L(S)` is nonempty. Strata at width `L`: `sigma^L_v = {v_q(H) = v}`
for `0 <= v < L`, and the collapsed tail `sigma^L_L = {H = 0}`;
`A_{v,L} = P_L(acc | sigma^L_v)` and `B_v := A_{v,v}` (the hybrid convention
of the draft §1: at `v = L` the conditioning is the collapsed tail).

The **inverse-limit space** is `Omega = (F2[[q]]^2)^7` with the product of
fair-bit measures (Kolmogorov); `pi_L: Omega -> E_L^7` is digit truncation and
`mu_L := (St_L)_*(pi_{L,*} P)` is the exact finite-cylinder measure — the
same object the campaign code computes by config counts (control below). All
statements about "the measure at width L" are marginal statements about `P`.

## 2. Theorem RC: reduction compatibility at general L

**Lemma C1 (norm truncation; `L >= 2`).** For all `x,y in R_{L+1}`:
`N_{L+1}(x,y) mod q^L = N_L(x mod q^{L-1}, y mod q^{L-1})`.

*Proof.* By Frobenius (`x^2 = sum_i x_i q^{2i}`) and the convolution digits
`c_k = sum_{i+j=k} x_i y_j`, digit `p <= L-1` of `N` is: even `p = 2i`:
`x_i + c_{p-1}` with `2i <= L-1` so `i <= (L-1)/2 <= L-2` (at `L = 2`:
`i = 0 = L-2`), and `c_{p-1}` over `i+j = p-1 <= L-2`; odd `p = 2i+1`:
`y_i + c_{p-1} +` (the `q y^2` share `y^2_{p-1} = y_i`) with
`i <= (L-2)/2 <= L-2`. Every input index is `<= L-2`; both sides read the same
digits of the same truncated inputs. ∎

(At `L = 1` this fails — `N_2(z) mod 2 = x_0` reads a digit the truncation to
`R_0` kills — which is exactly the width-1 degeneracy of Theorem W12.)

**Lemma C2 (polar truncation; `L >= 2`).** For all `A',B',x,y in R_L`:
`q(A'y + B'x) mod q^L` depends only on `A',B',x,y mod q^{L-1}`.
*Proof.* Digits `m <= L-2` of `A'y` involve `A'_i y_j` with `i+j <= L-2`, so
`i,j <= L-2`; the `q`-shift raises them to `<= L-1`. ∎

**Lemma C3 (sigma-product truncation; `L >= 2`).** For `a,b in E_{L+1}`:
`[sigma_{L+1}(a) b] mod q^{L-1} = [sigma_L(a mod q^{L-1})(b mod q^{L-1})] mod q^{L-1}`.
*Proof.* `sigma` is digitwise; digits `<= L-2` of the product involve factor
digits `<= L-2`. ∎

**Theorem C4 (state commutation; `L >= 2`).** `St_{L+1}(c)` truncated to
width `L` equals `St_L(c truncated)`.
*Proof.* `H`: Lemma C1 on `a1, a2`; `(A,B)`: Lemma C3; `D`: Lemma C1 on the
five norm draws. ∎ (Also true at `L = 1`; verified exhaustively over all
`2^{14}` configs — machine check V8.)

**Theorem C5 (pushforward; `L >= 1`).** With `pi` the state truncation
`St -> St_L`: `pi_*(mu_{L+1}) = mu_L`; i.e. for every state `S` at width `L`,
the masses of its 16 state-children sum to `mu_L(S)`.

*Proof.* Each coordinate truncation `E_{L+1} -> E_L` frees exactly digit `L`
of each of the two components: 2 free bits, uniform; over 7 coordinates every
width-`L` config has exactly `2^{14}` full preimages. By C4 these preimages
map onto the π-fiber of `St_L(c)`. Hence
`mu_{L+1}(pi^{-1}(S)) = 2^{14} #{c : St_L(c) = S} / 2^{14(L+1)} = mu_L(S)`. ∎

**Lemma C6 (stratum fibration; `L >= 2`).** For `v < L`:
`v_q(H') = v iff v_q(pi H') = v` (digit `v` of `H` is 1 and digits `< v`
vanish, preserved by truncation); `pi^{-1}({H = 0}) = {H' = 0 mod q^L}`; and
`{H' = 0 mod q^L} = {H' = q^L} ⊔ {H' = 0}` — the collapsed tail fibrates into
the newborn pure stratum `L` and the new collapsed tail.

**Theorem C7 (all-z congruence and monotonicity; `L >= 2`).** For every state
`S'` at width `L+1`, every witness `z in R_L^2`:

```text
F_{L+1}(S'; z) mod q^L = F_L(pi S'; z mod q^{L-1}).
```

*Proof.* `D' = D + dd q^L ≡ D` and `H' = H + h q^L ≡ H (mod q^L)`;
`H' N_{L+1}(z) ≡ H (N_{L+1}(z) mod q^L) = H N_L(z')` by C1 with
`z' = z mod q^{L-1}`; the polar term by C2 with
`A' mod q^{L-1} = A`, `B' mod q^{L-1} = B`. Sum. ∎

**Corollary C7.1.**
(i) *Witnesses truncate:* `z in W_{L+1}(S')` implies
`z mod q^{L-1} in W_L(pi S')`; hence `acc_{L+1}(S')` implies
`acc_L(pi S')` — the acceptance events decrease along refinement.
(ii) *No re-acceptance at `L >= 2`:* `W_L(S) = empty` implies
`W_{L+1}(S') = empty` for all 16 children `S'`.
(iii) Hence `acc_{L+1} ∩ pi^{-1}(sigma_v) ⊆ pi^{-1}(acc_L ∩ sigma_v)` for
every `v < L`.

(This is the "arbitrary `z'`" extension of Theorem B1(1) that
`B1_HOSTILE_REVIEW.md` §1 already re-derived independently; here it is the
engine of the flow lemmas.)

*Machine verification of §2 (exact, zero mismatches):* C1 exhaustive at
`L = 2..5` (2^{2L+2} pairs each); C2 exhaustive at `L = 2..5` (2^{4L} tuples
at `L = 5`: 1,048,576); C3 exhaustive at `L = 2..5` (16,777,216 pairs at
`L = 5`); C4 on 320,000 random configs with upper width 3..7 and exhaustively
at the `1->2` edge (16,384 configs); C5 mass-exact over **all** states at
`L = 2->3, 3->4, 4->5, 5->6` (64 + 1024 + 16,384 + 262,144 parent states;
measures rebuilt from scratch and bit-identical to the campaign pickles
`measure2/3.pkl`, `work/dist4_measure.pkl` (sha256 `cb4988be...b4256`) and to
the fresh `L = 5, 6` rebuilds); C6 structural; C7 exhaustive over all states ×
all witnesses at widths 3 and 4 (16,384 + 1,048,576 pairs) and on 23.6M
sampled pairs at widths 5 and 6.

## 3. Theorem SM: the stratum-mass law at general L

**Theorem SM.** For every `L >= 1`, every `0 <= v < L`:
`P_L(v_q(H) = v) = 2^{-(v+1)}`; and `P_L(H = 0) = 2^{-L}`. On the inverse-limit
space: `P(v_q(H) = v) = 2^{-(v+1)}` for all `v >= 0` and `P(H = 0) = 0`.

*Proof.* Write `H = 1 + X`, `X = N(a1) + N(a2)`. Claim: for `1 <= v <= L`,
`P(X = 1 mod q^v) = 2^{-v}`.

- `v = 1`: digit 0 of `N(s,t)` is `s_0` (Frobenius; the `q`-terms start at
  digit 1), so `X mod 2 = s_0(a1) + s_0(a2)`, a sum of two independent fair
  bits: probability `1/2`.
- `2 <= v <= L`: digits `<= v-1` of `N(a)` depend only on `a mod q^{v-1}`
  (the C1 digit computation at modulus `q^v`). Hence, with
  `phi(a) = N(a) mod q^v` on `E_{v-1}` and `n(w) = #{a in E_{v-1} : phi(a) = w}`:

  ```text
  #{configs : X = 1 mod q^v} = 2^{4L-4v+4} * #{(a1,a2) in E_{v-1}^2 : phi(a1)+phi(a2) = 1}
                             = 2^{4L-4v+4} * 2^{-v} sum_{c in R_v} (-1)^{c_0} nhat(c)^2,
  ```

  where `nhat(c) = sum_a (-1)^{c . phi(a)}` (characters of `(R_v, +)`). The
  spectrum values, all exact:
  `nhat(0) = 2^{2v-2}`; `nhat(1) = 0` (the character reads digit 0 only:
  `sum_a (-1)^{s_0(a)} = 0`); for `c` with interlaced top `top(c) = k`,
  `1 <= k <= v-2`: `nhat(c) = S(c mod q^{v-1}, 0)`, the full-width inner sum of
  G1 at ambient width `v-1` with `lambda = 0`, so by Theorem A of
  `INNER_PROMOTION_G1G2.md` (proved-general) `|nhat(c)| = 2^{2(v-1)-k}`; for
  `k = v-1` the bilinear form `x^T A y`, `A[i][j] = c_{i+j+1}`, is
  anti-triangular with all anti-diagonal entries `c_{v-1} = 1`, so
  `det A = 1` and the double sum over `R_{v-1}^2` collapses to
  `±2^{v-1} = ±2^{2(v-1)-(v-1)}` — the same formula. Therefore

  ```text
  sum_c (-1)^{c_0} nhat(c)^2
    = 2^{4v-4} + sum_{k=1}^{v-1} 2^{4v-4-2k} ( sum_{top(c)=k} (-1)^{c_0} )
    = 2^{4v-4},
  ```

  because for each `k >= 1` exactly half of the `2^k` words with top `k` have
  `c_0 = 1`. So `#{X = 1 mod q^v} = 2^{4L-4v+4} 2^{3v-4} = 2^{4L-v}` and
  `P = 2^{-v}`. ∎ (claim)

Differencing the claim at `v` and `v+1` gives the stratum law for `v < L`;
`P_L(H = 0) = P(X = 1) = P(X = 1 mod q^L) = 2^{-L}`. On the limit space,
`{H = 0} = ∩_L {H = 0 mod q^L}` and continuity from above gives
`P(H = 0) = lim 2^{-L} = 0`. ∎

*Machine verification:* the stratum masses are exact at `L = 2..12`
(independent FWHT of the `H`-marginal; `P_L(v_q=v) = 2^{-(v+1)}`,
`P_L(H=0) = 2^{-L}` with zero exceptions) and against the full state tables at
`L = 2..5`; the Walsh spectrum law `|nhat(c)| = 2^{2(v-1)-top(c)}` (with
`nhat(1) = 0`) is verified exactly for every `c` at `v = 2..7`, together with
the cancellation `sum_{top(c)=k} (-1)^{c_0} = 0`.

*Dependency note:* for `k <= v-2` the proof leans on G1's Theorem A
(`[PG]`, audit promotion pending per the draft §4.1); the edge case
`k = v-1` and the `nhat(1) = 0` vanishing are proved directly here and
machine-verified. If G1 ever fell, Theorem SM's proof would need a
replacement — but the law itself is machine-exact through `L = 12`.

## 4. Theorem PA: partition, additivity, no hidden residue

**Theorem PA.**
(a) At every width `L` the strata `sigma^L_0, ..., sigma^L_{L-1}, sigma^L_L`
partition the state space, with exact masses `2^{-(v+1)}` and `2^{-L}` (SM).
(b) On `Omega`: `Omega = ⊔_{v>=0} {v_q(H)=v} ⊔ {H=0}` (disjoint; every
nonzero formal series has a unique finite valuation), with
`P(v_q(H)=v) = 2^{-(v+1)}`, `sum_{v>=0} 2^{-(v+1)} = 1 = P(H != 0)`, and
`P({H=0}) = 0` (SM, limit step). **The infinite-valuation boundary carries
exactly zero mass: there is no residue to hide.**
(c) For each fixed `v >= 1` (and `v = 0`) the events
`E_L = acc_L ∩ {v_q(H)=v}` on `Omega` are decreasing in `L >= max(v,2)`
(C7.1(iii)), each a measurable cylinder; hence

```text
A_{v,inf} := lim_{L->inf} A_{v,L} = P( ∩_{L} E_L | {v_q(H)=v} )
```

by continuity from above on the conditioned measure (the conditioning
cylinder has positive mass `2^{-(v+1)}`).
(d) `∩_L acc_L` is exactly the infinite-witness acceptance
`acc_inf = {∃ z in F2[[q]]^2 : D + H N(z) + q(Ay + Bx) = 0 in F2[[q]]}`.
*Proof.* (⇐) truncation. (⇒) the witness sets `W_L` form a finitely-branching
tree under truncation (C7: parents of witnesses are witnesses; each node has
at most 4 children — the two new digits), and if every level is nonempty,
König's infinity lemma gives an infinite path `z*` with
`F_L(z*_L) = 0` at every `L`, i.e. the infinite residual vanishes at every
modulus (C1 at every order). ∎
(e) **Countable additivity of the total.**

```text
P(acc_inf) = sum_{v>=0} P(acc_inf ∩ {v_q(H)=v}) + P(acc_inf ∩ {H=0})
           = sum_{v>=0} 2^{-(v+1)} A_{v,inf}  +  0,
```

the boundary term being bounded by `P({H=0}) = 0`. This is the exact
"no hidden residue" statement: the `H=0` slice enters the total with weight
exactly zero, at every finite width and in the limit.
(f) **Deep-state ledger, general width** (generalizes the H=0 findings of
`AGENT_BOUNDARY_CONTROL.md` §4.2-4.3). The deep state `(0,0,0,0)` is accepted
at every width (its residual is identically 0, fiber = full witness space) and
regenerates itself at every refinement. By Theorem 2 of
`DEATH_BOUNDARY_CLASSIFICATION.md` (all `L >= 2`) its death region is
`{dd=1, a=0, b+h=0}`: exactly two dead children per transition, the newborn
deep child `(0,0,0,q^L)` in the new-tail branch (`h=0`) and
`(q^L, 0, q^{L-1}, q^L)` in the newborn pure-stratum-`L` branch (`h=1`). Both
deaths are **interior to the diagonal transition loss `d(L,L)`**: a child lies
in either newborn branch (`H' in {0, q^L}` at width `L+1`) only if its parent
satisfies the collapsed-tail condition `H = 0`, so the entire newborn-branch
death bookkeeping is carried by the tail's own flow (Theorem FL below) and
the deep-state deaths are counted exactly once inside `d(L,L)` —
they generate no summation term of their own and no double count. The two
branches carry exactly equal mass (`2^{-(L+1)}` each, SM), exactly equal
accepted mass (split identity of `COLLAPSED_BIRTH_LEMMA.md`, general `L`),
and exactly equal dead-children-of-accepted-parents mass (branch-halving
lemma, Theorem FL(iii)) — so the `H=0` boundary injects no bias toward the
infinite-valuation residue at any width, and its total contribution to
`invlim` is the exact zero term of (e).

*Machine verification:* deep death regions `{1, 13}` at `L = 2,3,4,5`; the
two dead children identified exactly with equal masses at the transitions
`2->3, 3->4, 4->5` (masses `4764729344`, `5007931867136`,
`5144614906363904` — each exactly the config-count of the absolute branch
mass `2^{-(L+1)} d(L,L)`, see §5); regeneration (full fibers of size
`2^{2(L+1)-2}`) at widths 3,4,5,6.

## 5. Theorem FL: flow lemmas at general (v,L)

**Theorem FL.** Let `L >= 2`, `U = L+1`.
(i) *(Pure strata, `v < L`.)*
`A_{v,U} = A_{v,L} - d(v,L)` where

```text
d(v,L) := A_{v,L} - A_{v,U}
        = mu_U( dead children of accepted stratum-v parents ) / 2^{-(v+1)}
        >= 0
```

(the division by the stratum mass `2^{-(v+1)}`, which is the same at widths
`L` and `U` by SM; in config counts:
`2^{14U-(v+1)} (A_{v,L} - A_{v,U}) = Σ_{S accepted, v_q(H)=v} Σ_{dead children} mu_U(child)`).
(ii) *(Diagonal, `v = L`.)*
`B_{U} = B_{L} - d(L,L)` where
`d(L,L) := B_L - B_U = mu_U(dead children of accepted collapsed-tail parents) / 2^{-L} >= 0`,
using `P_U(acc | C_L) = B_U` — itself the split identity
`A_{L,U} = A_{U,U}` of `COLLAPSED_BIRTH_LEMMA.md` (proved-general there)
plus the equal branch masses (SM).
(iii) *(Branch halving.)* The involution
`T(H,A,B,D) = (H + q^L, A, B + q^{L-1}, D)` at width `U` preserves `mu_U`
(Corollary E of `COLLAPSED_BIRTH_LEMMA.md` at width `U`: it is that note's own
transport, involutive, applicable since both branches are even-`H`), preserves
the witness fiber (Lemma A of the same note — the same flip), fixes the
π-fiber (`pi(TS') = pi(S')`), and swaps the branches `h=0 ↔ h=1`. Hence the
dead-children-of-accepted-parents mass splits **exactly equally** between the
newborn pure stratum and the new tail: each branch carries absolute mass
`2^{-(L+1)} d(L,L)`, and per branch the conditional dead-children mass equals
`d(L,L)` exactly.

*Proof of (i).* All states in `pi^{-1}(acc_L) ∩ sigma^U_v` are children of
accepted stratum-`v` parents; of those, exactly the unaccepted ones are lost
(C7.1). Hence
`mu_U(acc_U ∩ sigma^U_v) = mu_U(pi^{-1}(acc_L) ∩ sigma^U_v) - (dead children of accepted stratum-v parents)`,
and the first term equals `mu_L(acc_L ∩ sigma^L_v)` by C5 + C6. Divide by
`2^{-(v+1)}`. (ii) is (i)'s argument on the fibration `C_L = {H'=q^L} ⊔ {H'=0}`
with the split identity supplying `P_U(acc | C_L) = B_U`. ∎

This is the general form of the measure-flow identity that
`AGENT_BOUNDARY_CONTROL.md` verified 9/9 at `2->3` and `3->4`.

*Machine verification (mass-exact, zero exceptions):* at `L = 2->3, 3->4,
4->5`, for every stratum `v <= L`: the pure flow identity, the diagonal flow
identity, and the exact equality of `d(v,L)` with the closed-form law value at
every measured `(v,L)`:

```text
2->3:  d(0,2) = 255/2048, d(1,2) = 127/4096, d(2,2) = 71/8192 (diagonal);
3->4:  d(0,3) = 4095/65536, d(1,3) = 2047/131072, d(2,3) = 1151/262144,
       d(3,3) = 583/524288 (diagonal);
4->5:  d(0,4) = 65535/2097152, d(1,4) = 32767/4194304, d(2,4) = 18431/8388608,
       d(3,4) = 9343/16777216, d(4,4) = 4679/33554432 (diagonal);
```

plus the branch halving at `L = 2,3,4` (deep children masses `4764729344`,
`5007931867136`, `5144614906363904` — each exactly the config-count of the
absolute branch mass `2^{-(L+1)} d(L,L)` at width `L+1` (i.e. `71·2^{26}`,
`583·2^{33}`, `4679·2^{40}`), equal within each pair; the per-branch
conditional dead-children mass equals `d(L,L)` exactly, which is the precise
meaning of the boundary agent's per-branch bookkeeping rows).

## 6. Theorem W12: width-1/2 degeneracies

**(a) The K=1 exclusion, explicit.** The strip lemma fails at target
precision `K=1` (`AGENT_BOUNDARY_CONTROL.md` §6: `N_1 = y_0 + x_0 y_0` is
genuinely nonlinear in the removed digits; exact census: 2 of the 3 accepted
all-even `L2` sources violate the fourfold fiber law — `(2,0,0,0)` and
`(2,0,0,2)`; note the accepted count is 3, not the 4 stated in that note's
§6 — `(0,0,0,2)` is unaccepted; the violating pair is exactly as claimed).
G17's framework contains **no strip reduction with target width 1**: the
flow/telescoping machinery of §§2, 5, 7 is proved and used only at widths
`>= 2`. The width-1 objects the summation consumes are exactly two, and both
are direct exact base facts:
- `B_1 = 1/2`: exhaustive `2^{14}`-config enumeration at `L = 1`
  (`P(H=0) = 1/2`, `P(D=0) = 1/2`, independent; accepted tail mass `1/2`);
- `d(1,1) = 7/128`: exact width-2 enumeration; and the tail-side flow
  identification **holds even at `1->2`**: the only accepted collapsed-tail
  parent at width 1 is `(0,0,0,0)`, its dead children are exactly
  `(0,0,0,2)` and `(2,0,1,2)` (masses `7/512` each), and the conditional
  `7/128` equals `d(1,1)` exactly. (The tail's one unaccepted parent
  `(0,0,0,1)` has no re-accepted children: `H'=0` forces the child residual's
  bit 0 to `D_0 = 1`.)

**New negative knowledge (exact):** acceptance monotonicity (C7.1) is **false
at `L = 1`**. Counterexample: the unit parent `(1,0,0,1)` at width 1 is
unaccepted (`D = 1`), and its identity child `(1,0,0,1)` at width 2 is
accepted with witnesses `(1,0)` and `(1,1)` — explicitly
`F_2((1,0,0,1); (1,0)) = D + H·N_2(1,0) + q(Ay+Bx) = 1 + 1·1 + 0 = 0` in
`R_2`. The full `1->2` census: 12 re-accepted children of unaccepted parents,
all children of the single unaccepted **unit** parent `(1,0,0,1)`, total
re-accepted mass exactly `21/128` of the width-2 total. The degeneracy is
therefore **confined to the unit row's first step** `A_{0,1} -> A_{0,2}`: it
touches the nonunit summation nowhere, because (i) the unit row enters the
total only through the external input `A_{0,inf} = 16/31` (unit campaign),
and (ii) the tail-side flow at `1->2` is exact as shown. This is why the
exclusion of `K=1` is not merely administrative: the general monotonicity
lemma genuinely cannot be extended to target width 1, and nothing in the
summation needs it.

The two `K=1`-failing strip instances are the two `L2` births; their death
regions are exactly the Theorem-3 regions at every width
(`{dd=1, a=1}` — dead patterns `{3,7,11,15}` — and `{a=0, dd+b+h=1}` — dead
patterns `{1,4,8,13}` — both verified here at `L=2`, 4 dead children each),
so their mass is inside the accounted `d(1,2) = 127/4096`; no unaccounted
mass and no `L >= 2` transition depends on any `K=1` statement.

**(b) Width-2 (K=2).** The `K=2` degeneracy is the corrected alignment
coefficient `C_x = H_0(1+y_0) + B_0` at `L = 2` (Theorem B1(2) / Theorem 1(2)
of the death-boundary note). It affects only the *description* of width-2
death boundaries — not any acceptance event, stratum mass, or transition
loss: the machinery G17 uses at width 2 (state commutation C4, congruence C7,
split identity, stratum masses) is in force at `L = 2` (C7 holds for all
`L >= 2`; the split identity is machine-exact at `L = 2` over all 256
effective configs in G16 and re-exact here via `A_{1,2} = B_2 = 57/128`), and
the transitions `d(1,2) = 127/4096`, `d(2,2) = 71/8192` are law-exact and
flow-exact. The `256/1024 -> 0` corrected-failure repair of the boundary
agent is the same instance.

**(c) Positive-precision conclusion.** Every transition used in the summation
with target width `>= 3` is governed by Theorems RC/FL at general `L >= 2`,
into which the width-1/2 objects enter only as the fixed exact base values
`B_1 = 1/2`, `d(1,1) = 7/128`, and the stratum masses. No width-1/2
degeneracy alters any positive-precision transition.

## 7. Theorem DS: the Dsum telescoping at general (v,L)

**(T1) Finite telescope.** For every `v >= 1` and `N >= v`:

```text
A_{v,N} = B_v - sum_{L=v}^{N-1} d(v,L),
```

with `d(v,v)` the diagonal flow term (Theorem FL(ii); at `v = 1` the exact
base loss `7/128`) and `d(v,L)` for `L > v` the pure flow term (FL(i)). All
terms `d(v,L) >= 0` (FL; base `d(1,1) = 7/128 > 0`), so `A_{v,N}` is
non-increasing in `N >= max(v,2)`.

**(T2) Limit.** `A_{v,inf} = B_v - sum_{L=v}^{infinity} d(v,L)` — let
`N -> infinity` in (T1); the left side converges by PA(c) (continuity from
above), the right side is a nonnegative series bounded by `B_v`.

**(T3) Aggregation.** With

```text
Dsum = sum_{j=2}^{infinity} 2^{-(j+1)} d(j,j),
Tsum = sum_{v=2}^{infinity} 2^{-(v+1)} sum_{L=v}^{infinity} d(v,L),
```

both absolutely convergent (Tonelli: `Tsum = sum_v 2^{-(v+1)}(B_v - A_{v,inf})
<= sum_v 2^{-(v+1)} B_v <= 1/4`; `Dsum <= sum_v 2^{-(v+1)} B_v`), and

```text
sum_{v>=2} 2^{-(v+1)} A_{v,inf} = B_2/4 - Dsum - Tsum.
```

*Proof.* `A_{v,inf} = B_v - sum_{L>=v} d(v,L)` gives the `Tsum` term directly
(Tonelli for the nonnegative double series). For the `B`-column, insert the
G16 recurrence `B_v = B_2 - sum_{j=2}^{v-1} d(j,j)` (proved at general `v`)
and exchange the nonnegative sums (Tonelli):

```text
sum_{v>=2} 2^{-(v+1)} B_v
  = B_2 sum_{v>=2} 2^{-(v+1)} - sum_{j>=2} d(j,j) sum_{v=j+1}^{inf} 2^{-(v+1)}
  = B_2/4 - sum_{j>=2} 2^{-(j+1)} d(j,j)
  = B_2/4 - Dsum.                                                   ∎
```

**(T4) Diagonal double-entry.** Combining (T2) and (T3): the diagonal loss
`d(j,j)` enters the total with exact weight

```text
2^{-(j+1)}  (stratum j's own limit deficit, T2)
+ 2^{-(j+1)} (the births of all deeper strata w >= j+1, via the B-telescoping in T3)
= 2^{-j},
```

matching the collapsed-tail identification `2^{-j} = sum_{w>=j} 2^{-(w+1)}`
(SM). This is the exact bookkeeping behind the draft's remark that the
diagonal loss "reduces the births of all deeper strata `v >= j+1`, whose total
valuation mass is `2^{-(j+1)}`" — plus the stratum's own `2^{-(j+1)}`.

**(T5) Newborn deep-stratum ledger closure.** At every `L >= 1` the deep
state contributes exactly two deaths to the transition `L -> L+1` (PA(f)),
one per branch, with equal masses (FL(iii)); both are interior to `d(L,L)`.
Hence in the ledger: `Dsum` absorbs the deep-state newborn deaths inside its
`d(L,L)` terms — no extra term, no omission, no double count — and since the
deep state regenerates at every width, the ledger closes identically at every
transition. The tail mass itself decomposes exactly as
`2^{-L} = sum_{w>=L} 2^{-(w+1)} + 0` (SM), so no mass is ever attributed to
the `H=0` residue; in the limit the deep stratum's entire contribution is the
zero boundary term of PA(e).

**Consequence (the summation, conditional on the law inputs).** With
`A_{0,inf} = 16/31` (unit row) and `A_{1,inf} = B_1 - sum_{L>=1} d(1,L)`
(itself a (T2) instance with base `B_1 = 1/2`):

```text
invlim = (1/2)(16/31) + (1/4)(95/248) + B_2/4 - Dsum - Tsum,
```

and, evaluating `Dsum`, `Tsum` from the closed-form ladder law (campaign debt
G10/G11/G13 — conditional input), the identity closes exactly at
`9088/19685` (§8).

*Machine verification:* (T1) at every reachable `(v,N)` — exact
`A_{v,N}` from the rebuilt measures for `v = 0..4`, `N <= 5`, and from the
campaign ladder rows through q-length 7; (T3)/(T4) exact rearrangement
identity; the exact evaluations `Dsum = 1129/975360`,
`Tsum = 4403/1889760` (geometric sums of the law, computed exactly), the
master identity `= 9088/19685`, `A_{1,inf} = 95/248`, and
`A_{v,inf} = ` artifact candidates for `v = 2..7` — all exact.

## 8. Exact validation summary

All checks exact integer/fraction arithmetic; harness
`~/scratch/countable_additivity_g17/` (independent re-implementation; measure
rebuilds cross-validated bit-identically against the campaign pickles and the
sha256-pinned `work/dist4_measure.pkl`).

| check | scope | result |
|---|---|---|
| C1 norm truncation | exhaustive L=2..5 | 0 mismatches |
| C2 polar truncation | exhaustive L=2..5 (up to 2^20 tuples) | 0 mismatches |
| C3 sigma-product truncation | exhaustive L=2..5 (up to 2^24 pairs) | 0 mismatches |
| C4 state commutation | 320k random configs (upper widths 3..7) + exhaustive 1->2 (2^14) | 0 mismatches |
| C5 pushforward `pi_*(mu_{L+1}) = mu_L` | all states at 2->3, 3->4, 4->5, 5->6 | 0 mismatches |
| measure controls | rebuild L=2..6 bit-identical to pickles / sha-pinned L4 | exact |
| C6 stratum fibration | structural + C5 | exact |
| C7 all-z congruence | exhaustive widths 3,4 (1,048,576 pairs); sampled 15.4M @ width 5, 8.2M @ width 6 | 0 mismatches |
| C7.1 monotonicity / no re-acceptance | all states×children at 2->3, 3->4; accepted parents + sampled unaccepted at 4->5 | 0 violations |
| SM stratum masses | exact L=2..12 (H-marginal FWHT) + state tables L=2..5 | exact |
| SM Walsh spectrum lemma | every c, v=2..7 (+ cancellation) | 0 violations |
| FL pure flow `d(v,L)` | mass-exact, all v<L, at 2->3, 3->4, 4->5 | exact, d >= 0 |
| FL diagonal flow `d(L,L)` | mass-exact at 2->3, 3->4, 4->5 | exact |
| FL branch halving | deep children masses, L=2,3,4 | equal, exact |
| d-law coincidence | every measured (v,L), L <= 5 (incl. d(1,1)) | exact (conditional input) |
| W12 B_1, d(1,1) | exhaustive 2^14 / width-2 enumeration | `1/2`, `7/128` exact |
| W12 re-acceptance census | all 1->2 children | 12 re-accepted, mass 21/128, unit parent only |
| W12 K=1 census | all-even L2 sources | 3 accepted, 2 violations = the two births |
| W12 K=2 | split identity `A_{1,2} = B_2 = 57/128` | exact |
| DS finite telescope | all reachable (v,N): exact A_{v,L} tables from rebuilt measures (v = 0..4, L <= 5) + artifact B rows | exact |
| DS closed geometric sums `Sig_d` | partial-sum identity at v in {1,2,3,7}, N in {10,30} | exact |
| DS Dsum/Tsum closed forms | `(1/7)(1/120 - 15/65024)`, `143/60960 - 1/62992` | `1129/975360`, `4403/1889760` exact |
| DS finite Tonelli exchange | artifact B rows, V = 3..7 | exact |
| DS master identity | `(1/2)(16/31) + (1/4)(95/248) + B_2/4 - Dsum - Tsum` | `= 9088/19685` exact |
| DS A_{v,inf} = B_v - Sig_d(v) | artifact stratum_limit_candidates, v = 1..7 | exact (v=1: `95/248`) |
| deep ledger | deep regions L=2..5, children, regeneration | `{1,13}`; masses above; full fibers |

Exact conditional-acceptance table rebuilt here (independent of all prior
artifacts; fractions of the width-`L` total):

```text
A_0,2 = 49/64          A_0,3 = 1313/2048      A_0,4 = 37921/65536     A_0,5 = 1147937/2097152
A_1,2 = 57/128         A_1,3 = 1697/4096      A_1,4 = 52257/131072    A_1,5 = 1639457/4194304
A_2,2 = 57/128         A_2,3 = 3577/8192      A_2,4 = 113313/262144   A_2,5 = 3607585/8388608
A_3,3 = 3577/8192      A_3,4 = 228345/524288  A_3,5 = 7297697/16777216
A_4,4 = 228345/524288  A_4,5 = 14609401/33554432
A_5,5 = 14609401/33554432
```

(each column is non-increasing in `v`-rows as `L` grows; `A_{v,v} = B_v` and
the split identity `A_{v,v+1} = B_{v+1}` is visible in the equal diagonal
pairs).

## 9. Hostile self-critique

1. **Dependency on G1.** Theorem SM's proof uses Theorem A of G1
   (`[PG]`, audit promotion pending) for `top <= v-2`. The edge cases
   (`k = v-1` full rank; `nhat(1) = 0`) are proved here directly. The stratum
   law is machine-exact at `L = 2..12` independently of G1; only the general
   proof leans on G1.
2. **The congruence C7 is the whole load-bearing bridge.** If it failed at
   some large `L`, monotonicity and the flow would fail. It is proved by
   three independent digit-index computations (C1, C2, and the D/H top-digit
   reduction), machine-verified exhaustively at widths 3,4 and on 23.6M
   sampled pairs at 5,6, and independently re-derived in
   `B1_HOSTILE_REVIEW.md` §1 (their "arbitrary `z'`" extension). Residual
   risk: a transcription error shared by all three derivations; mitigated by
   the exhaustive small-width checks.
3. **König step.** The tree of witnesses is finitely branching because a
   width-`L` witness has exactly 4 digit-extensions; the truncation map sends
   child witnesses to parent witnesses by C7 — verified. The identification
   of the infinite residual's vanishing with all finite vanishings is the C1
   lemma at every order (no convergence issue in `F2[[q]]`).
4. **The flow's "dead children" identification is definitional once C7.1(ii)
   holds; C7.1(ii) is exhausted at 2->3, 3->4 and sampled at 4->5, plus
   general proof.** The 4->5 exhaustification (all 262,144 children) was not
   run to completion here (sampled 1/37 of unaccepted-parent children, all
   accepted-parent children exhaustively); the general proof covers it.
5. **The master identity's `9088/19685` is conditional on the closed-form
   ladder law (G10/G11/G13)** — G17's own identities (T1)-(T5) are
   law-independent (they use `d` as the exact finite-cylinder loss); the
   numeric closure uses the law. The law coincided exactly with the measured
   losses at every `(v,L)` with `L <= 5` in this run and through q-length 7
   in the campaign artifact.
6. **Documentation discrepancy found:** the boundary-control note's §6 says
   "2 of the 4 accepted all-even L2 sources"; the exact count of accepted
   all-even L2 sources is 3 (`(0,0,0,2)` is unaccepted). The substantive
   claim — the two violating sources are exactly `(2,0,0,0)`, `(2,0,0,2)` —
   is confirmed. No mathematical consequence.
7. **New negative knowledge: monotonicity fails at 1->2** (re-acceptance;
   exact census above). The general theorems here are stated for `L >= 2`
   only, and the summation's width-1 inputs (`B_1`, `d(1,1)`) are validated
   directly; the tail-side flow at `1->2` happens to hold exactly (verified),
   and the failure is confined to the unit row, which enters the total only
   through the external input `16/31`. Had the re-acceptance touched the
   tail, `d(1,1)`'s flow interpretation would have failed — it does not.
8. **Branch halving** is proved via the Corollary-E/Lemma-A involution of
   G16 (proved-general there, machine-verified here at the deep-ledger level
   for L = 2,3,4). It is essential to the "no bias injection" reading of the
   H=0 split and is NOT the same as per-parent `h`-splitting (which is false:
   `h` is constant on each single config's lift-fiber for `L >= 3`, but varies
   across a parent's full preimage).
9. **Possible loopholes checked:** (i) conditioning consistency across the
   diagonal (the `A_{v,v} -> A_{v,v+1}` step changes the conditioning event;
   handled by FL(ii) + split identity, not silently); (ii) `A_{v,L}` defined
   only for `L >= v` — the summation never uses `L < v`; (iii) no circularity:
   SM ← G1 only; FL ← C7 + G16 split + SM; DS ← FL + G16 recurrence + Tonelli;
   PA ← SM + C7 + König; (iv) the state-measure pushforward is on states, and
   the stratum events are pullbacks — the flow divides by the *same* stratum
   mass at both widths (SM), which is what makes `d(v,L)` a conditional loss.
10. **Exposure.** The new digit lemmas (C1-C3) and Theorem SM's edge case
    follow the B1 proof style and have not had an independent hostile line
    review. The machine checks are deliberately redundant: the pushforward is
    verified on full state tables (not samples), the congruence both
    exhaustively and by sampling at new widths, and the telescoping both from
    independent measure rebuilds and from the campaign's independent artifact.

## 10. Ledger

**Proved-general (this note; exact algebra, machine-verified at every
reachable width; draft grade pending independent line review):**
- Lemma C1, C2, C3; Theorem C4 (state commutation, `L >= 2`, plus the exact
  `L = 1` edge); Theorem C5 (pushforward, all `L >= 1`); Lemma C6; Theorem C7
  + Corollary C7.1 (all-z congruence, monotonicity, no re-acceptance,
  `L >= 2`);
- Theorem SM (stratum-mass law and `P(H=0) = 0`; leans on G1 Theorem A for
  `top <= v-2`; edge cases direct);
- Theorem PA (partition, measurability, `A_{v,inf}` as the limit of the
  decreasing conditioned events, König identification, countable additivity
  with the exactly-zero boundary term, deep-state general ledger);
- Theorem FL (pure and diagonal flow with `d >= 0` at general `L >= 2`;
  branch halving);
- Theorem W12 (K=1 exclusion with the exact 1->2 re-acceptance census;
  K=2 absorption; positive-precision conclusion);
- Theorem DS (T1)-(T5) (finite telescope, limit, aggregation
  `B_2/4 - Dsum - Tsum`, diagonal double-entry `2^{-j}`, newborn
  deep-stratum ledger closure).

**Proved-finite (exact exhaustion; no general claim):**
- all machine checks of §8 at their stated scopes;
- the `d`-law coincidences at every measured `(v,L)`, `L <= 5` (this run) and
  through q-length 7 (campaign artifact);
- `B_v` values `v = 1..7` (base `B_1` exhaustive; others from the campaign
  artifact rows, re-exact through `v = 4` here);
- the exact rational evaluations `Dsum = 1129/975360`,
  `Tsum = 4403/1889760`, master `= 9088/19685`, `A_{1,inf} = 95/248`,
  `A_{v,inf}` = artifact candidates `v = 2..7` (conditional on the law);
- the 1->2 re-acceptance census and the K=1 strip census.

**Open (not addressed here):**
- the closed-form ladder law `d(v,L)` at general `(v,L)` (G10/G11/G13);
- the general census classification of death-positive classes and the width
  cutoff of the unit-exceptional class (Lemma L1's converse);
- the terminality law at all widths;
- whether every even-`A,B` accepted `H=0` state other than the deep state is
  immortal at general width (needed only for the *per-class attribution* of
  `d(L,L)`, not for the additivity framework — `d` is the exact loss);
- independent hostile line review of C1-C3 and SM's edge case;
- G1's audit promotion.

**Integrity boundary.** This note closes the countable-additivity half of G17
as specified: reduction compatibility, strata partition with zero-mass
infinite-valuation boundary, no hidden `H=0` residue, width-1/2 degeneracy
control with explicit K=1 exclusion, and the general `(v,L)` Dsum telescoping.
It adds no inverse-limit theorem beyond the conditional summation identity, no
claim about `9088/19685` beyond exact conditional re-derivation, and asserts
no cryptographic implication of any kind.
