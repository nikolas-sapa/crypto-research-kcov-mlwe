# Death automaton closed at general precision (G10)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: G10 of `UNIFIED_PROOF_DRAFT.md` §5. Machine-readable companion:
`results/death_automaton_g10.json` (top-level `all_exact_checks_pass: true`;
every number below is an exact integer or exact fraction). All arithmetic in
this note is exact (`C` `uint64` carryless arithmetic and Python `int`;
no floating point anywhere). Scratch enumerators (not part of the repo):
`~/scratch/g10/g10_sweep.c` (full sweep, this artifact) and
`~/scratch/g10/g10_py_check.py` (independent second implementation, cross-check).

Mechanism inputs: `INVLIM2_SIXBIT_REFINEMENT.md` (the finite core at 3→4),
`AGENT_BOUNDARY_CONTROL.md` (Theorem B1 draft-grade digit arguments, K=2
correction, deep-state classes), `DEATH_BOUNDARY_CLASSIFICATION.md` (Theorem 1
normal form, deep/birth closed forms), `COLLAPSED_BIRTH_LEMMA.md` (the collapsed
birth `B_{v+1} = B_v − d(v,v)` at general `v`, whose microscopic input is the
law proved here), `INVLIM2_PROOF_ARCHITECTURE.md` (items 4–5), and the wave-1..4
`AGENT_*` conventions of `AGENT_FIBER_REDUCTION.md` §0.

## 0. What this note proves (and the three needed statements)

**Theorem A (six-bit affine refinement law; all `L ≥ 2`, all accepted states,
including `H = 0`).** At precision `L` let `S = (H,A,B,D)` be accepted
(`H,D ∈ R_L`, `A,B ∈ R_{L−1}`), `z = (x,y) ∈ R_{L−1}²` a witness. The child of
`S` with lift digits `(h,a,b,d) ∈ F2⁴` (at positions `L, L−1, L−1, L`) and the
extended witness `z^e = (x ⊕ e0 q^{L−1}, y ⊕ e1 q^{L−1})` satisfy

```text
F_{L+1}(S'; z^e) ≡ F_L(S; z)  (mod q^L)                         (inheritance)
[F_{L+1}(S'; z^e)]_L = obs(z) ⊕ d ⊕ a·y0 ⊕ b·x0 ⊕ h·n0(z)
                       ⊕ e0·Cx(z) ⊕ e1·Cy(z)                    (six-bit law)
```

with `x0 = x_0, y0 = y_0`, `n0(z) = N(z) mod q = x0`,
`Cx(z) = B0 ⊕ H0·y0` and `Cy(z) = A0 ⊕ H0·x0` for `L ≥ 3`, and the sharp
`L = 2` exception `Cx(z) = B0 ⊕ H0·(1 ⊕ y0)` (`Cy` uncorrected — the `K=2`
correction of Lemma D / Theorem B1(2), here re-derived; see §3.3 for why only
`Cx` is corrected). The constant has the exact closed form (Corollary A.1)

```text
obs(z) = XOR_{i=0}^{L-1} H_i · N(z)_{L-i}  ⊕  [Ay]_{L-1}  ⊕  [Bx]_{L-1},
```

digit-`L` of the zero-extended residual; nothing in the proof uses `H ≠ 0`, so
`H = 0` is included verbatim.

**Theorem B (witness resolution; the automaton closes).** For every child `S'`
of an accepted `S` at every `L ≥ 2`:

```text
W_{L+1}(S') = { z^e : z ∈ W_L(S), e ∈ F2²,  six-bit equation = 0 }   (exactly).
```

So the child is accepted iff some parent witness solves the affine
`e`-resolution, and the six new binary digits are the *only* new degrees of
freedom: bits `0..L−1` of the child residual are pinned to the parent residual
(which vanishes on parent witnesses), bit `L` is affine in exactly the six new
digits, and no other digit exists at precision `L+1`. That is the precise sense
in which the six-bit block closes under refinement.

**Theorem C (death-rank law; all `L ≥ 2`).** Let `S` be accepted with `H` even
(`H = 0` included or not) and `A0 = B0 = 0`. Then every witness is aligned
(`Cx = Cy = 0`), and with `u(z) = (1, y0, x0, n0(z)) = (1, y0, x0, x0)`:

```text
Death(S) = { w = (h,a,b,d) ∈ F2⁴ :  w · u(z) = obs(z) ⊕ 1  for all z ∈ W_L(S) },
death probability (uniform over the 16 lifts)
    = 2^(dim−4)   if the obstruction system is consistent  (dim = 4 − rank{u(z)}),
    = 0           otherwise.
```

Moreover the `b` and `h` columns of `u` coincide (`n0(z) = x0`), so
`rank{u(z)} ≤ 3`, `dim ≥ 1`, and a positive death probability is always in
`{1/8, 1/4, 1/2}`.

**Corollary C2 (immortality dichotomy; all `L ≥ 2`).** Every accepted even-`H`
state with `(A0,B0) ≠ (0,0)` has death probability exactly `0` (every child
rescued). This includes all `H = 0` odd-`AB` states.

**Theorem D (deep boundary; `H = 0`).** (i) Theorems A–C hold verbatim at
`H = 0`. (ii) At `H = 0`, acceptance is the linear system `Ay ⊕ Bx = D≫1` in
`R_{L−1}` (which forces `D` even); the fiber is the affine coset
`{z : Ay ⊕ Bx = D≫1}` of `ker((x,y) ↦ Ay ⊕ Bx)`, and `u` and `obs` are affine
functions on it. (iii) Deep state `S = (0,0,0,0)`: `W =` full witness space,
`obs ≡ 0`, and at **every** `L ≥ 2`:

```text
Death((0,0,0,0)) = { d = 1,  a = 0,  b ⊕ h = 0 }   (lift patterns 1 and 13;
                                                    probability 1/8),
```

whose two dead lifts are `(0,0,0,q^L)` (the newborn deep stratum `v = L+1`,
matching `AGENT_BOUNDARY_CONTROL.md` §4.3) and `(q^L, 0, q^L, q^L)` (the pure
stratum `v = L`). (iv) The scaling map `(A,B,D) ↦ (qA, qB, qD)` bijects accepted
`H=0` states at `L` onto accepted even-`AB` `H=0` states at `L+1` (proved in
§6.4; confirmed `7=7, 55=55, 439=439` at `L = 2,3,4 → 3,4,5`).

**Scope sharpness (exact).** `L = 1` is genuinely outside: there the witness
bottom digits *are* refinement digits (`x0 = e0`), so `b·x0` is a product of
two refinement digits; exhaustive check gives **96 of 256** six-bit
assignments non-affine (e.g. `(H,D)=(0,0)`, `b=1`: flipping `e0` moves bit 1).
The same bottom-digit phenomenon is the known structural `K=1` strip failure;
the scope `L ≥ 2` is sharp.

**Semantics of "death probability".** Throughout, death probability is the
fraction of the 16 lift patterns whose child fiber is empty (the uniform-lift
reading used by `death_rank.json` and the six-bit note). The exact-measure
weighted death mass equals this times the input-measure lift weights, which
carry the tracked digit-correlation atoms (`±2^33`-type, `input_spectrum.json`);
closing *that* weighting is campaign debt G11/G13 and is **not** claimed here.

## 1. Exact finite-cylinder definitions

As in `COLLAPSED_BIRTH_LEMMA.md` §1 and `AGENT_FIBER_REDUCTION.md` §0:
`R_L = F2[q]/(q^L)`, `q = 2`, carryless; state `S = (H,A,B,D)` with `H,D ∈ R_L`,
`A,B ∈ R_{L−1}`; witness `z = (x,y) ∈ R_{L−1}²`;

```text
N(x,y)   = x² ⊕ q·(xy) ⊕ q·(y²),
F_L(S;z) = D ⊕ H·N(z) ⊕ q·(Ay ⊕ Bx)   ∈ R_L,
W_L(S)   = { z ∈ R_{L−1}² : F_L(S;z) = 0 },   accepted ⟺ W_L(S) ≠ ∅.
```

Children of `S`: the 16 states `S'(S;h,a,b,d) = (H ⊕ h q^L, A ⊕ a q^{L−1},
B ⊕ b q^{L−1}, D ⊕ d q^L)` at precision `L+1`; a child is **dead** iff its fiber
at `L+1` is empty; bit index of a lift pattern is `d + 2a + 4b + 8h` (the
`child_state` order of `DEATH_BOUNDARY_CLASSIFICATION.md` §0).

The obstruction system of a state (all witnesses aligned) is the affine system
over `F2` in the unknown `w = (h,a,b,d)`:

```text
w · u(z) = obs(z) ⊕ 1     for all z ∈ W_L(S),      u(z) = (1, y0, x0, n0(z)),
```

equivalent to `T(z) = obs(z) ⊕ d ⊕ a y0 ⊕ b x0 ⊕ h n0(z) = 1` for all `z`
(the child dies through every witness).

## 2. Digit lemmas (all general `L ≥ 2`)

Interleave witness digits `v_{2k} = x_k`, `v_{2k+1} = y_k`
(`AGENT_SIGN_WEIGHTED.md` ANF). The exact norm ANF is

```text
N_n(z) = v_n  ⊕  XOR_{i+j = 2n−1, i<j} v_i v_j .
```

The extension `z ↦ z^e` adds exactly two coordinates, `v_{2L−2} = e0` and
`v_{2L−1} = e1`.

**Lemma N1 (norm digits under extension).** For `n ≤ L−1`:
`N_n(z^e) = N_n(z)` (a new index `2L−2` or `2L−1` can appear in the pair slot
only when `2n−1 ≥ 2L−2`, i.e. `n ≥ L`). For `n = L`:

```text
N_L(z^e) = N_L(z) ⊕ e0·y0 ⊕ e1·x0 ⊕ [L = 2]·e0,
```

where `N_L(z)` is digit `L` of the *untruncated* norm polynomial of `z`. The
`e0`-slot: the pairs `{2L−2, 1}` give `e0·y0`; the Frobenius term of `x'² = x² ⊕ e0 q^{2L−2}`
contributes `e0` to digit `L` exactly when `2L−2 = L`, i.e. `L = 2`. The
`e1`-slots: the pair `{2L−1, 0}` gives `e1·x0`; the Frobenius term of
`y'² = y² ⊕ e1 q^{2L−2}` sits inside `q·y'²` at digit `2L−1 ≥ L+1` and never
reaches digit `L`. Finally `N_0(z) = x0² = x0`, so `n0(z) = N(z) mod q = x0`
(the `h`-column equals the `b`-column).

**Lemma N2 (polar digits).** `A'y' ⊕ B'x' ≡ Ay ⊕ Bx (mod q^{L−1})`, hence
`q(A'y' ⊕ B'x') ≡ q(Ay ⊕ Bx) (mod q^L)` (inheritance of bits `0..L−1` through
the polar term), and

```text
[q(A'y' ⊕ B'x')]_L = [Ay]_{L−1} ⊕ [Bx]_{L−1} ⊕ a·y0 ⊕ b·x0 ⊕ e1·A0 ⊕ e0·B0,
```

from the digit-`L−1` expansion `Σ_{i+j=L−1} A'_i y'_j = [Ay]_{L−1} ⊕ a·y0 ⊕ e1·A0`
(the `i = j = L−1` term has degree `2L−2 ≥ L` and never lands on digit `L−1`).

## 3. Theorem A: the six-bit affine refinement law

### 3.1 Proof (general `L ≥ 2`)

Write `F_{L+1}(S'; z^e) = D' ⊕ H'·N(z^e) ⊕ q(A'y' ⊕ B'x')` reduced mod `q^{L+1}`
and compute bit by bit.

*Bits `0..L−1` (inheritance).* `D' ≡ D (mod q^L)`; by Lemma N1,
`N(z^e) ≡ N(z) (mod q^L)` (all differing terms sit at digits `≥ L`), so
`H'·N(z^e) ≡ H·N(z) (mod q^L)` (`H' ≡ H (mod q^L)`); by Lemma N2 the polar term
agrees mod `q^L`. Sum: `F_{L+1}(S';z^e) ≡ F_L(S;z) (mod q^L)`. In particular,
for `z ∈ W_L(S)` the low bits vanish, and every child witness reduces mod
`q^{L−1}` to a parent witness.

*Bit `L`.* Each summand contributes its digit `L`:

```text
D' :                        d
H'·N(z^e) :  Σ_{i+j=L} H'_i N(z^e)_j
             = Σ_{i=0}^{L−1} H_i N(z)_{L−i}          (Lemma N1, j ≤ L−1)
               ⊕ H_0·(e0 y0 ⊕ e1 x0 ⊕ [L=2]e0)      (N_L slots)
               ⊕ h·N(z^e)_0 = h·x0                  (H'_L = h, N_0 = x0)
q(A'y'⊕B'x'): [Ay]_{L−1} ⊕ [Bx]_{L−1} ⊕ a y0 ⊕ b x0 ⊕ e1 A0 ⊕ e0 B0
```

Summing and regrouping gives the six-bit law with

```text
obs(z) = Σ_{i=0}^{L−1} H_i·N(z)_{L−i} ⊕ [Ay]_{L−1} ⊕ [Bx]_{L−1},
Cx(z)  = B0 ⊕ H0·y0 ⊕ [L=2]·H0,      Cy(z) = A0 ⊕ H0·x0,
n0(z)  = x0.
```

No step used `H ≠ 0` or `H` even: the law holds for **all** accepted states,
including `H = 0` and all unit states. ∎

Note `obs(z)` is exactly `[F_{L+1}(S; z)]_L`, the top bit of the zero-extended
residual — the operational definition used by `verify_death_rank.py` — so the
closed form and the operational value coincide (Corollary A.1, machine-verified:
0 mismatches on all 2,164,800 witness rows at `L = 2..5`).

### 3.2 Why six bits close (Theorem B, proof)

`(⊃)` For `z ∈ W_L(S)` and any `e`, the child residual at `z^e` has bits
`0..L−1` zero (inheritance) and bit `L` given by the affine law; it is a child
witness iff the law's value is `0`. `(⊂)` Proved in §3.1: every child witness
reduces to a parent witness, and then satisfies the same equation. Hence
`W_{L+1}(S')` is exactly the affine `e`-resolution of the parent fiber, the
child is accepted iff some parent witness admits an `e` killing bit `L`, and
the entire refinement step is computed from parent data `(W_L(S), u|_W, obs|_W, C)`
plus the six new digits — no other precision-`L+1` information exists (the
residual has `L+1` bits, all accounted). The automaton therefore closes on
six-bit blocks at every `L ≥ 2`. ∎

### 3.3 Why only `Cx` carries the `L = 2` correction

At `L = 2` the extension digit `e0` sits at position `L−1 = 1` of `x`, and
`x'² = x² ⊕ e0 q^{2L−2} = x² ⊕ e0 q²` — the Frobenius term lands on digit
`2L−2 = 2 = L` **inside the un-multiplied `x'²`** of `N = x'² ⊕ q x'y' ⊕ q y'²`.
The `e1`-analogue sits inside `q·y'²` at digit `2L−1 = 3 = L+1` and is truncated
away. Hence `Cx` gains the `H0·(1 ⊕ y0)` form at `L = 2` while `Cy` keeps
`A0 ⊕ H0·x0` at every `L ≥ 2` — the asymmetric `K=2` correction of
`AGENT_BOUNDARY_CONTROL.md` Theorem B1(2) / Lemma D, here re-derived and
machine-isolated: using the `L ≥ 3` `Cx` at `L = 2` fails on exactly the
`H0 = 1` rows (1024 s-rows at `L = 2`, 0 at `L = 3,4,5`), and using the `L = 2`
form at `L ≥ 3` fails likewise. For **even** `H` (the scope of Theorems C/D)
the correction is void (`H0 = 0`): the law of §0 holds verbatim at every
`L ≥ 2` in the form first written.

### 3.4 Consequences used later

1. *(Alignment)* `z` is **aligned** iff `(Cx(z), Cy(z)) = (0,0)`. For even `H`:
   aligned iff `A0 = B0 = 0`, witness-independently. For unit `H` (`H0 = 1`):
   aligned iff `(x0, y0) = (A0, B0)` at `L ≥ 3`, `(x0, y0) = (A0, 1 ⊕ B0)` at
   `L = 2` — matching `DEATH_BOUNDARY_CLASSIFICATION.md` Corollary 4.2.
2. *(Non-aligned rescue)* If some fiber witness is non-aligned, the affine map
   `e ↦ C(z)·e` is surjective, so every child is accepted (death probability 0)
   — Theorem B1(3) of `AGENT_BOUNDARY_CONTROL.md`, re-derived.
3. *(Death-rank input)* When every witness is aligned, the child dies iff
   `T(z) = 1` for all `z ∈ W_L(S)` — the obstruction system.

## 4. Theorem C: the death-rank law at general `L`

*Proof.* Let `S` be accepted, even `H`, `A0 = B0 = 0` (H = 0 allowed). By §3.4
all witnesses are aligned, so by Theorem B the child with lift digits `w` is
accepted iff some `z ∈ W_L(S)` has `T_w(z) = 0`, i.e. dead iff `T_w(z) = 1` for
**all** `z ∈ W_L(S)`. Since `T_w(z) = obs(z) ⊕ w·u(z)`, the dead set is

```text
Death(S) = { w ∈ F2⁴ : M w = c },   M = rows u(z) (z ∈ W),  c = (obs(z) ⊕ 1)_z,
```

an affine system over `F2` in 4 unknowns. If it is inconsistent the dead set is
empty (death probability 0); if consistent it is an affine subspace of
dimension `dim = 4 − rank(M)` with `2^dim` elements, so the death probability
(the fraction of the 16 uniform lifts) is `2^dim / 16 = 2^{dim−4}`. Finally
`u(z) = (1, y0, x0, x0)` has coincident `b`- and `h`-columns (`n0 = x0`), so
`rank(M) ≤ 3`, `dim ≥ 1`, and positive death probabilities lie in
`{1/8, 1/4, 1/2}`. ∎

**Remarks (honesty items).**
- The proof uses **no fiber-structure hypothesis whatsoever** — the law is
  fiber-structure-free linear algebra given Theorems A/B. The "affine
  rectangular tail spaces" fiber claim cited in `INVLIM2_SIXBIT_REFINEMENT.md`
  §3 is not needed for the law itself; it is only raw material for *closed-form*
  rank/consistency classification (census work, still open — see ledger).
- For **odd** `H` the same argument gives the all-state region form: death
  probability 0 if some witness is non-aligned, else `2^{dim−4}` over the
  aligned subsystem (equations restricted to aligned witnesses). This is
  `DEATH_BOUNDARY_CLASSIFICATION.md` Theorem 1(3), independently re-derived
  here; the task's even-`H` phrasing is the clean special case where alignment
  is automatic.
- "Mortal" = consistent. Inconsistent even-`H` `A0=B0=0` states are immortal at
  that transition (death probability exactly 0).
- The measured per-state consistency values (dim 1/2/3 → probabilities
  1/8, 1/4, 1/2) are all observed: births and chain states at 1/4–1/2, the deep
  state at 1/8.

## 5. The deep boundary: `H = 0` (Theorem D)

### 5.1 Inclusion

Theorems A/B/C nowhere use `H ≠ 0`: the `h`-coefficient is `h·N(z^e)_0 = h·x0`
regardless (the child's `H`-digit `h` enters bit `L` through `q^L·N(z^e)_0`
even when the parent `H` is 0), and `Cx ⊕ i·H0`-terms vanish. So `H = 0` states
satisfy the same six-bit law, the same resolution, and the same death-rank law
(alignment: `Cx = B0`, `Cy = A0` at every `L ≥ 2`). No separate bound is
needed — `H = 0` is **included**.

### 5.2 Structure of `H = 0` states

`F_L((0,A,B,D); z) = D ⊕ q(Ay ⊕ Bx)`, and `q·M = 0` in `R_L` iff `M = 0` in
`R_{L−1}`. Hence (writing `D = q·D₁`, `D₁ = D≫1`):

```text
accepted(0,A,B,D) ⟺ D even  and  Ay ⊕ Bx = D₁  is solvable in R_{L−1},
W_L(0,A,B,D) = { z : Ay ⊕ Bx = D₁ }   — an affine coset of
ker((x,y) ↦ Ay ⊕ Bx);
on it, u(z) = (1, y0, x0, x0) and obs(z) = [Ay]_{L−1} ⊕ [Bx]_{L−1} are affine
functions of z, so the obstruction system is an explicit F2-linear system
computable from (A,B,D) (consistency ⟺ the affine functional z ↦ obs(z) ⊕ 1
agrees with some w·u on the coset; a finite rank/consistency computation).
```

Machine check: `Ay ⊕ Bx` is constant on the fiber of every accepted `H=0`
state at `L = 2..5` (0 violations among 7 + 55 + 439 + 3511 states).

### 5.3 Deep-state closed form (all `L ≥ 2`)

For `S = (0,0,0,0)`: `W_L(S)` = full witness space, `obs ≡ 0` (all `H_i = 0`,
`A = B = 0`), `u(z) = (1, y0, x0, x0)` ranges over a rank-3 set, so
`dim = 1` and the law gives death probability `2^{−3} = 1/8`; solving
`d ⊕ a y0 ⊕ (b ⊕ h) x0 = 1` over all `(x0,y0) ∈ F2²` gives exactly

```text
Death((0,0,0,0)) = { d = 1, a = 0, b ⊕ h = 0 }  — lift patterns 1 and 13,
```

a **mixed** boundary (codim 3), independent of `L`, verified literally at
`L = 2..5` (the `4→5` row `dead bits {1,13}` of `AGENT_BOUNDARY_CONTROL.md`
§2.2/§4 and `DEATH_BOUNDARY_CLASSIFICATION.md` Theorem 2). The dead lift
`(0,0,0,q^L)` is the newborn deep-stratum death of `AGENT_BOUNDARY_CONTROL.md`
§4.3; the dead lift `(q^L,0,q^L,q^L)` lands in the pure stratum `v = L` (a
birth-stratum death). Both feed the collapsed-tail ledger whose split identity
`A_{L,L} = A_{L−1,L}` is proved at general `L` in `COLLAPSED_BIRTH_LEMMA.md`
(Theorem G16) — the deep-state death law here is that lemma's microscopic
per-state input.

### 5.4 Scaling bijection (bonus general theorem)

The map `(A,B,D) ↦ (qA, qB, qD)` bijects accepted `H=0` states at precision
`L` onto accepted `H=0` even-`AB` states at precision `L+1`.
*Proof.* Injectivity clear; every accepted `H=0` state has `D` even (§5.2), and
every even-`AB` `H=0` state at `L+1` has the form `(0, qA', qB', qD'')`.
Acceptance equivalence: `W_{L+1}(0,qA',qB',qD'') = {z' : q(A'y' ⊕ B'x') = D''}`
which is nonempty iff `A'y ⊕ B'x = D₁(D'')` is solvable mod `q^{L−1}` with
`(x,y) = (x',y') mod q^{L−1}` — exactly `W_L(0,A',B',D'') ≠ ∅` (top witness
digits free). Moreover the target fiber is `W_L(source) × F2²`. ∎
Confirmed exactly: `h0_accepted(L) = h0_even_ab(L+1)`, values `7 = 7`,
`55 = 55`, `439 = 439` at `L = 2,3,4 → 3,4,5`.

### 5.5 Who dies inside the `H = 0` even-`AB` class

At `L = 2..5` the consistency histogram of accepted even-`AB` `H=0` states is
exactly `(inconsistent = all but one, one dim-1 consistent state)` — the single
death-positive state is the deep state `(0,0,0,0)` at probability `1/8`
(counts `0+1, 6+1, 54+1, 438+1`). This extends the measured statement "only
`(0,0,0,0)` is death-positive" of `AGENT_BOUNDARY_CONTROL.md` §4.2 from
`L ≤ 4` to `L = 5`; the **general-width** classification remains open (it is
the `H=0` sibling of the open mixed-bottom census, see ledger).

## 6. Exact validation (all integer/fraction arithmetic)

Sweep scope at every `L ∈ {2,3,4,5}`: **all** states (`2^6 + 2^10 + 2^14 +
2^18 = 279,616` states), all accepted states' full fibers, all 64 six-bit
assignments per witness row, all 16 children with **literal** full witness
sweeps over `R_L²`, plus negative controls. Two independent implementations
(`C` sweep; independent-structure Python) agree on all counts at `L = 2,3`.

| L | accepted | witness rows | law rows (64/row) | law fail | obs-form fail | inherit fail | resolution comp | res fail |
|---|---|---|---|---|---|---|---|---|
| 2 | 38   | 64       | 4,096       | 0 | 0 | 0 | 608       | 0 |
| 3 | 534  | 2,048    | 131,072     | 0 | 0 | 0 | 8,544     | 0 |
| 4 | 7,958  | 65,536   | 4,194,304   | 0 | 0 | 0 | 127,328   | 0 |
| 5 | 122,646 | 2,097,152 | 134,217,728 | 0 | 0 | 0 | 1,962,336 | 0 |

Totals: 138,547,200 law rows; 2,164,800 witness rows (closed-form `obs` vs
operational `obs`, 0 mismatches); 2,098,816 literal-vs-model resolution
comparisons, 0 mismatches.

**Death-rank law (literal dead counts from the resolution sweep):**

| L | mortal states (even H≠0, A0=B0=0) | rank-law mismatches | histogram (inconsistent / dim3→1/2 / dim2→1/4) |
|---|---|---|---|
| 2 | 2     | 0 | 0 / 0 / 2 |
| 3 | 31    | 0 | 21 / 8 / 2 |
| 4 | 479   | 0 | 405 / 72 / 2 |
| 5 | 7,519 | 0 | 6,933 / 584 / 2 |

`L=3` and `L=4` histograms reproduce `results/death_rank.json` exactly (21/8/2
and 405/72/2). `hist_other = 0` at every `L` (no dim-0/dim-4 cases — structurally
impossible since `rank ≤ 3`). Consistent prob-1/2 counts `8 → 72 → 584 = 512+64+8`
match the regeneration chain counts `8→64→512 (v1), 8→64 (v2), 8 (v3)` of the
six-bit note; the prob-1/4 count is constantly 2 (the two births).

**`H = 0` extension (same laws, literal checks):**

| L | accepted H=0 | even-AB accepted | rank-law mismatches | fiber-affinity fail | death-positive |
|---|---|---|---|---|---|
| 2 | 7     | 1   | 0 | 0 | 1 (deep, 1/8) |
| 3 | 55    | 7   | 0 | 0 | 1 (deep, 1/8) |
| 4 | 439   | 55  | 0 | 0 | 1 (deep, 1/8) |
| 5 | 3,511 | 439 | 0 | 0 | 1 (deep, 1/8) |

**Deep and birth closed forms (literal 16-lift death masks):** deep state mask
`{d=1, a=0, b⊕h=0}` exact at `L = 2..5` (0 failures); birth masks
`{d=1, a=1}` / `{a=0, d⊕b⊕h=1}` exact at `L = 2..5` (0 failures) — re-deriving
`DEATH_BOUNDARY_CLASSIFICATION.md` Theorems 2 and 3.

**Prior-artifact reproduction (controls):** accepted censuses 38/534/7958 at
L2/L3/L4 (= `agent_boundary_control.json`); six-bit coefficient rows 2048 and
acceptance comparisons 8544 at 3→4 (= `sixbit_refinement.json`); swapped-`e`
control row failures 512 at `L = 3` (= original control).

**Negative controls (all effective, as required):**

| control | L2 | L3 | L4 | L5 |
|---|---|---|---|---|
| swapped `x0/y0` in e-coefficients (s-rows failing) | 512 | 16,384 | 524,288 | 16,777,216 |
| `L ≥ 3` `Cx` used at `L = 2` | **1,024** | 0 | 0 | 0 |
| dropped constant column (rank-law states mismatching) | 2 | 4 | 20 | 148 |
| `n0` replaced by `y0` (s-rows failing) | 1,024 | 32,768 | 1,048,576 | 33,554,432 |

The `L=2`-scoped control confirms the `K=2` correction is real and correctly
scoped; the dropped-constant count at `L = 4` is 20 = 19 (mortal, matching the
prior artifact's 19) + 1 (`H=0` scope added here). The `n0=y0` control fails on
exactly the rows with `x0 ≠ y0` and `h = 1` (32 per such row), confirming the
`h`-column is `x0`, not `y0`.

**Scope sharpness:** at `L = 1` the six-bit shape is genuinely non-affine
(96 of 256 s-rows; the witness bottom digit *is* the refinement digit, so
`b·x0 = b·e0` is quadratic in the six bits) — recorded as the structural reason
the automaton starts at `L ≥ 2`, the same phenomenon as the `K=1` strip failure.

## 7. Independent line review of the existing mechanism notes

(Conducted line-by-line against the independent derivation of §3–5; findings
recorded, none inherited silently.)

1. **`INVLIM2_SIXBIT_REFINEMENT.md`.** The law statement (§ Statement) is
   correct at `L ≥ 3` but is written without the `L = 2` exception for the
   `e0`-coefficient; the exception exists only in
   `AGENT_BOUNDARY_CONTROL.md` B1(2)/Lemma D and
   `DEATH_BOUNDARY_CLASSIFICATION.md` Theorem 1(2). For the even-`H` death-law
   scope the exception is void, so Theorems C/D are unaffected — but as a
   general-`L` statement of the law, the note's formula is **false at `L = 2`
   for odd `H`** (exact: 1024 failing s-rows at `L = 2`). Closed here by
   Theorem A with the scoped correction. Further: (a) the note's validation is
   at 3→4 only despite general-precision language — now closed (validation
   2..5 + general proof); (b) §3 consequence 3 justifies the linear-system
   claim via "affine rectangular tail spaces" — unnecessary for the law (the
   rank law is fiber-structure-free; §4 here), so that cited artifact
   (`critical_witness_fibers.json`) is not load-bearing for G10; (c) the
   `h`/`b` column coincidence (`n0 = x0`, rank ≤ 3, value set {1/8, 1/4, 1/2})
   is not recorded there — recorded here; (d) the later empirical sections
   (ladder coefficients, chain masses, regeneration, direction laws) are
   consistently flagged as mechanism/measurement, not theorem — no overclaim
   found; their open items are unaffected by this note.
2. **`verify_death_rank.py` / `death_rank.json`.** The verifier's "brute-force
   enumeration of digit patterns" is the `T`-model (six-bit law with
   `e`-coefficients dropped), **not** literal extended-witness acceptance; the
   literal link was machine-checked only at 3→4 (`sixbit_refinement.c`,
   `compared 8544 model_mismatch 0`). Before this note, the general-`L`
   death-rank law therefore rested on (i) a rank-law↔T-model check at L3/L4 and
   (ii) a T-model↔literal check at 3→4 only. Both links are now proved at
   general `L` (Theorems A/B) and literally validated at `L = 2..5`
   (2,098,816 comparisons, 0 mismatches). The artifact's numbers all reproduce.
3. **`AGENT_BOUNDARY_CONTROL.md` Theorem B1.** B1(1) (low-bit lemma),
   B1(2) (bit-`L` linearity, asymmetric `K=2` correction), B1(3) (rescue
   dichotomy) re-derived independently; agreement on all coefficients including
   the `L = 2` `Cx`-only correction and the operational alignment definition.
   Corollary B1.1 confirmed and **extended to `H = 0` odd-`AB` states** (same
   rescue, `C = (B0, A0) ≠ 0`). No error found. B1's "draft grade" digit
   arguments are now independently proved here (Theorems A/B/C2).
4. **`DEATH_BOUNDARY_CLASSIFICATION.md`.** Theorem 1 = Theorems A+B here
   (independently re-derived; the normal form `(x0, y0, x0, 1)` in
   `(h,a,b,d)`-order and the region form confirmed). Theorems 2 and 3 (deep and
   birth masks) re-verified literally at `L = 2..5`. Corollary 4.2's `L = 2`
   alignment pair `(A0, 1 ⊕ B0)` is consistent with the asymmetric correction
   (checked). §8 open item 1 (right-hand-side closed form): **partially
   answered** — `o(w,e) = obs(z) ⊕ e0Cx ⊕ e1Cy` now has the exact general-`L`
   closed form of Corollary A.1 at all states; what remains open is the
   *constancy of `obs` on aligned fibers* at general width (needed for the
   hyperplane-region form), which this note does not resolve.
5. **`K=1` strip boundary** (structurally uncontrolled,
   `AGENT_BOUNDARY_CONTROL.md` §6): the proofs here use no strip argument at
   any point — nothing is inherited through the `K=1` gap; and the exact `L=1`
   non-affinity (§6, scope sharpness) confirms the same bottom-digit phenomenon
   is the reason the refinement automaton (and the strip) start at `L ≥ 2`.
6. **`COLLAPSED_BIRTH_LEMMA.md` (G16).** Used only as stated: its Theorem G16
   (`B_{v+1} = B_v − d(v,v)` at general `v`) consumes the per-state death law
   proved here; the deep-state closed form (§5.3) supplies the two dead lifts
   of the collapsed boundary, one per split branch, consistent with its split
   picture. No circularity: G16's proof (transport + fiber symmetry) is
   independent of Theorems A–D here.

## 8. Hostile self-critique

1. **What could make Theorem A wrong?** An index slip in the digit lemmas.
   Mitigations: (i) two independent implementations with different structures
   (`C` polynomial sweep vs Python ANF-adjacent implementation) agree exactly
   on all counts at `L = 2,3`; (ii) validation is exhaustive over **all**
   states (not just accepted-even ones), all witnesses, all 64 assignments,
   at four widths, at the coefficient level (not merely acceptance level);
   (iii) the closed-form `obs` is checked against the operational `obs` on all
   2,164,800 witness rows; (iv) four negative controls fire exactly where they
   must and nowhere else. The residual exposure is the usual one: the machine
   checks cover `L ≤ 5`, and the general claim rests on the §2–3 digit
   algebra, which is short and fully displayed.
2. **What Theorem C does *not* say.** It is a per-state, uniform-lift law. It
   does **not** compute measure-weighted death mass (correction atoms
   `±2^33`-type live there), does **not** classify which states are consistent
   (the census), and does **not** prove the counting recursion `c_v = 8c_{v−1}+1`
   — those are G11/G13. The observed prob-1/2 count growth `8 → 72 → 584`
   matches the regeneration counts but is recorded as consistency, not proof.
3. **`H = 0` honesty.** Inclusion (§5.1) is complete for the per-state law; the
   *measure-side* deep-boundary bookkeeping (newborn `Dsum` telescoping,
   countable additivity) is G17 debt and is not touched. The "only the deep
   state dies inside the `H=0` even-`AB` class" statement is proved-finite
   (`L ≤ 5`), not general.
4. **Scope.** `L ≥ 2` is sharp with an exact structural reason and an exact
   failure census at `L = 1`. `L = 1` is the campaign's degenerate base
   (single witness; `B_1 = 1/2` handled separately in G16), so no G10 statement
   is lost.
5. **Possible loopholes checked.** (i) The resolution theorem's converse (every
   child witness reduces to a parent witness) is proved, not assumed — without
   it the death set could miss witnesses born from non-parent reductions; the
   literal sweep rules this out empirically as well. (ii) The deep-state
   probability `1/8` differs from the model-predictor folklore value `1/4`
   attached to births: verified literally (2 dead lifts, patterns 1 and 13) —
   the `1/4` figures in the earlier notes refer to birth states and to
   e=0-only predictions, not to the deep state's 16-lift count. (iii) The
   scaling bijection (§5.4): the division-by-`q` step in the acceptance
   equivalence is valid because the congruence is mod `q^L` with both sides
   divisible by `q`; top witness digits are free because the equation constrains
   only `mod q^{L−1}` — both points re-checked on the 7/55/439 count identity.
6. **No cryptographic implication.** This is finite mechanistic bookkeeping of
   the exact rank-one model; no deployed-scheme or key-recovery claim follows.

## 9. Ledger

**Proved general (this note; exact algebra + exhaustive machine verification at
every reachable width `L = 2..5`, two independent implementations):**
- Lemma N1, Lemma N2 (norm/polar digit behavior under six-bit extension);
- **Theorem A** (six-bit affine refinement law) at every `L ≥ 2`, all accepted
  states, with exact closed-form `obs` (Corollary A.1), exact `e`-coefficients
  including the `L = 2` `Cx`-only `K=2` correction (sharpness isolated by
  control), and `n0(z) = x0`;
- **Theorem B** (witness resolution / six-bit closure of the automaton);
- **Theorem C** (death-rank law: `2^{dim−4}` if the obstruction system is
  consistent, else 0; `rank ≤ 3`; value set `{1/8, 1/4, 1/2}`) — for every even
  `H` with `A0 = B0 = 0`, `H = 0` included;
- **Corollary C2** (immortality of every even-`H` state with `(A0,B0) ≠ (0,0)`,
  including `H = 0` odd-`AB`);
- **Theorem D** (`H = 0`): inclusion, affine-coset fiber structure, deep-state
  closed form `Death = {d=1, a=0, b⊕h=0}` (probability 1/8) at every `L ≥ 2`,
  scaling bijection `h0_accepted(L) = h0_even_ab(L+1)`;
- birth-state death masks at every `L ≥ 2` (re-derivation of
  `DEATH_BOUNDARY_CLASSIFICATION.md` Theorem 3).

**Proved finite (exact integer exhaustion; no general claim):**
- all sweep counts of §6 at `L = 2..5`, including the `L = 5` new exact values
  (accepted 122,646; mortal 7,519 with histogram 6,933/584/2; `H=0` 3,511/439);
- "only the deep state is death-positive inside the `H=0` even-`AB` class" at
  `L = 2..5`;
- the `L = 1` non-affinity census (96/256 s-rows);
- consistency-histogram agreement with `results/death_rank.json` at `L = 3,4`.

**Open (not addressed here; explicitly out of scope):**
- closed-form rank/consistency classification over state classes at general
  `(v,L)` (the counting recursion `c_v = 8c_{v−1} + 1`; G11/G13), including
  whether the mixed-bottom `v ≥ 1` non-birth/deep states and the non-deep
  `H = 0` even-`AB` states are inconsistent at **every** width (true `L ≤ 5`);
- measure-weighted death masses (digit-correlation atoms, chain masses,
  correction atom `2^{−(5L+v+1)}`) — G11/G13;
- constancy of `obs` on aligned fibers at general width (hyperplane-region
  form) — `DEATH_BOUNDARY_CLASSIFICATION.md` §8.1, partially answered here by
  the closed form;
- unit-stratum death combinatorics at general width (unit exceptional class at
  `L ≥ 6`, ib-companion immortality) — untouched here;
- boundary control and countable additivity at general `L` (G17).

**Integrity boundary.** This note closes G10 as stated in
`UNIFIED_PROOF_DRAFT.md` §5 (G10): the six-bit affine refinement law at every
precision `L → L+1` (Theorems A/B), the consistency-conditional death
probability law at general precision for mortal even nonzero-`H` states
(Theorem C), and `H = 0` explicitly included with the deep-boundary closed
forms (Theorem D). It does not close the measure-weighted ladder law, the
counting recursion, or the total `invlim(2) = 9088/19685` theorem, and asserts
no cryptographic implication of any kind.
