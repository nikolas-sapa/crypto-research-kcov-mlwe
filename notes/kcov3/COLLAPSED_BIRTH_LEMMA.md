# Collapsed-birth lemma (G16): general proof of `B_{v+1} = B_v − d(v,v)`

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: G16 of `UNIFIED_PROOF_DRAFT.md` §5. Mechanism inputs:
`AGENT_BOUNDARY_CONTROL.md` (H=0 deep-state behavior, boundary split at the next
`h` digit), `AGENT_CARRIER_PROOF.md` / `AGENT_CARRIER_GENERAL_PROOF.md` (carrier
valuation law), `UNIFIED_PROOF_DRAFT.md` §1.1, §2.3, §2.6.
Machine-readable companion: `results/collapsed_birth_lemma.json`
(top-level `all_exact_checks_pass`; every number below is an exact integer or exact
fraction). All computation this note is exact integer arithmetic (Python `int`/
`fractions` and exact C with `unsigned`/`u64`); no floating point anywhere.

## 0. What this note proves

**Theorem G16 (collapsed birth).** Under the exact finite-cylinder definitions of
§1, for every `v ≥ 1`:

```text
B_{v+1} = B_v − d(v,v),      B_v := A_{v,v},      d(v,L) := A_{v,L} − A_{v,L+1},
```

with the base value `B_1 = 1/2`.

This is proved here at general `v` — not merely at the five finite precisions
previously checked. The proof is a complete chain of seven lemmas (§3), each of
which is (i) proved by short exact algebra at general `L`, and (ii) verified
exhaustively by exact integer computation at every width reachable here
(§5). The "collapsed deeper valuations" enter exactly where Lemma R and the split
picture of §3.7 say they do; the lemma is not a notational triviality — the two
split branches of the boundary carry *different* joint laws of `(A,B,D)` (§6,
negative control), and the equality of their acceptance probabilities is a
nontrivial interaction of the measure transport with the witness-fiber symmetry.

What this note does **not** prove: the closed-form identification
`d(v,v) = [c_v·2^{4v−1} − 1]/2^{6v+1}` (that is the critical-ladder law, campaign
debt G10/G11/G13; at every precision checked the two coincide exactly); boundary
control and countable additivity at general `L` (G17); the general `Dsum/Tsum`
telescoping. See the ledger in §7.

## 1. Exact finite-cylinder definitions

Fix width `L ≥ 1`. Ring `R_L = F2[q]/(q^L)`, `q = 2`; carryless polynomial
arithmetic. State `S = (H, A, B, D)` with `H, D ∈ R_L`, `A, B ∈ R_{L−1}`;
witnesses `z = (x, y) ∈ R_{L−1}²`. Norm and polarized product (as in
`invlim2_qcompressed.c`):

```text
N(x, y)   = x² ⊕ q·(xy) ⊕ q·(y²)                in R_L,
pmul(m,b) = coordinates of the product in E_L := R_L[θ]/(θ² ⊕ q·θ ⊕ q),
            m = s ⊕ θt, b = x ⊕ θy  ↦  (sx ⊕ q·ty,  sy ⊕ tx ⊕ q·ty).
```

`E_L` is free of rank 2 over `R_L`; conjugation `σ(s ⊕ θt) = s ⊕ θ̄t` with
`θ̄ = q ⊕ θ` is an involutive ring automorphism fixing `R_L`, and
`N(x,y) = (x ⊕ θy)·σ(x ⊕ θy)` is exactly the model norm. In particular
`N` is multiplicative, `N ∘ σ = N`, and `pmul(m, b) = m·b` in `E_L`.

Input measure `μ_L` (uniform-bit rank-one independent-covariance model; this is
the exact pushforward computed by `invlim2_qcompressed.c`, reproduced independently
here at `L = 2..5` with zero mismatches against
`results/invlim2_qcompressed.json`): draw `a₁, a₂, b₁, b₂, c₁, c₂, c₃` uniform
i.i.d. in `E_L = R_L²` and set

```text
H      = 1 ⊕ N(a₁) ⊕ N(a₂)
(A,B)  = coordinates of ( σ(a₁)·b₁ ⊕ σ(a₂)·b₂ ) reduced mod q^{L−1}   (both coords)
D      = N(b₁) ⊕ N(b₂) ⊕ N(c₁) ⊕ N(c₂) ⊕ N(c₃)
```

Acceptance: `acc(S) ⟺ ∃ z = (x,y) ∈ R_{L−1}²: D ⊕ H·N(z) ⊕ q·(Ay ⊕ Bx) = 0 in R_L.`
Witness fiber `W(S) = { z : residual = 0 }`.

Valuation strata: `v_q(H) = ctz(H)` for `H ≠ 0`, `v_q(0) = L`. For `v < L`,
`A_{v,L} = P_L(acc | v_q(H) = v)`; **at the boundary `v = L`, `A_{L,L} = P_L(acc | H ≡ 0 mod q^L) = P_L(acc | H = 0)` — the collapsed tail cylinder.** In the
inverse-limit model this collapsed stratum represents the union of all true
strata `w ≥ L` (total mass `2^{−L}`, matching `Σ_{w≥L} 2^{−(w+1)}`) together with
the zero-mass infinite-valuation residue. `B_v := A_{v,v}` is therefore *not* a
pure fixed-valuation birth probability — it is the acceptance of the collapsed
tail, and the lemma below is exactly the statement that its split at the next `h`
digit is accepted-mass-preserving.

## 2. Where the collapsed deeper valuations enter

The source stratum at `L = v` is `A_{v,v} = P_v(acc | H = 0)`: the collapsed tail.
Lifting the cylinder to width `v+1`, the condition `H ≡ 0 (mod q^v)` splits at the
new top digit `h = H_{L−1}` into two branches of **equal mass**:

```text
h = 1:  H = q^v    — the newborn pure stratum v (mass 2^{−(v+1)})
h = 0:  H = 0      — the new collapsed tail, carrying all deeper valuations (mass 2^{−(v+1)})
```

so `B_v = ½(A_{v,v+1} + B_{v+1})` as a mass identity. The recurrence
`B_{v+1} = B_v − d(v,v)` — with `d(v,v) := A_{v,v} − A_{v,v+1}` — is *exactly
equivalent* to

```text
A_{v+1,v+1} = A_{v,v+1},  i.e.  P_{v+1}(acc | H = 0) = P_{v+1}(acc | H = q^v),
```

the **split-acceptance identity**: the two branches of the collapsed boundary
carry equal accepted mass. This is the precise finite-cylinder form of the
boundary-split finding of `AGENT_BOUNDARY_CONTROL.md` (§4.2, "the H=0 boundary
splits at the next h digit into two branches of exactly equal mass and exactly
equal accepted mass"), which that note verified at 2→3 and 3→4; here it is proved
at general `L` and reverified through `L = 7`.

## 3. The proof chain (all lemmas general `L`)

Throughout, `ϑ := (0, q^{L−2}) ∈ E_{L−1}` (the element with `s = 0`,
`t = q^{L−2}`; note `s_0(ϑ) = 0`, `N(ϑ) = q^{2L−3}`, which is `q` at `L = 2` and
`0` for `L ≥ 3`).

### 3.1 Lemma R (effective reduction; general `L`)

The state `(H, A, B, D)` depends on the configuration only through the seven
coordinates reduced mod `q^{L−1}` (as elements of `E_{L−1}`), and each effective
configuration has exactly `2^{14}` full preimages (2 inert top-`q`-digit bits per
coordinate; the norm's digit `L−1` and all recorded product digits involve only
input digits `≤ L−2`). Consequently, with

```text
cnt_L(C, P, G) = #{(m₁,m₂,b₁,b₂) ∈ E_{L−1}⁴ : N(m₁)⊕N(m₂) = C,
                   m₁b₁ ⊕ m₂b₂ ≡ P (mod q^{L−1}),  N(b₁)⊕N(b₂) = G},
edist(w)       = #{(c₁,c₂,c₃) ∈ E_{L−1}³ : N(c₁)⊕N(c₂)⊕N(c₃) = w},
```

```text
μ_L(H, A, B, D) = 2^{14} · Σ_G cnt_L(1 ⊕ H, (A,B), G) · edist(D ⊕ G).
```

*Machine check:* the effective formula reproduces the independently rebuilt full
measure exactly (all supported states, `L = 2, 3, 4`; zero mismatches).

### 3.2 Lemma P1 (norm perturbation; general `L ≥ 2`)

For every `m = (s,t) ∈ E_{L−1}`:

```text
N(m ⊕ ϑ) ⊕ N(m) = q^{L−1}·s₀(m) ⊕ q^{2L−3}   (reduced mod q^L).
```

*Proof.* `N(s,t) = s² ⊕ q·st ⊕ q·t²`. Replacing `t ↦ t ⊕ q^{L−2}`: the middle term
changes by `q^L·s ≡ q^{L−1}s₀` (mod `q^L`); the last term changes by
`q·(q^{L−2})² = q^{2L−3}` (Frobenius: `(t ⊕ q^{L−2})² = t² ⊕ q^{2L−4}`); `s²`
unchanged. ∎

### 3.3 Lemma P2 (product perturbation; general `L ≥ 2`)

For all `m, b ∈ E_{L−1}`:

```text
pmul(m ⊕ ϑ, b) ⊕ pmul(m, b) = (0, x₀(b)·q^{L−2})   mod q^{L−1},
pmul(m, b ⊕ ϑ) ⊕ pmul(m, b) = (0, s₀(m)·q^{L−2})   mod q^{L−1},
pmul(ϑ, ϑ)                  = (0, 0)               mod q^{L−1}.
```

*Proof.* Direct digit computation: in `pmul(m,b) = (sx ⊕ q·ty, sy ⊕ tx ⊕ q·ty)`
the perturbations contribute `q^{L−1}`-multiples (masked away mod `q^{L−1}`)
plus exactly one visible top-`B` digit `q^{L−2}·(bottom digit of the other
factor); `ϑ² = q^{2L−3}(1 ⊕ θ)` vanishes mod `q^{L−1}`. ∎

### 3.4 Theorem T1 (odd-C transport; general `L ≥ 2`) — the measure half

For every **odd** `C ∈ R_L` (i.e. `C₀ = 1`), every `P ∈ R_{L−1}²`, every `G ∈ R_L`:

```text
cnt_L(C, P, G) = cnt_L(C ⊕ q^{L−1}, P ⊕ (0, q^{L−2}), G).
```

*Proof.* Two involutions of the configuration space `E_{L−1}⁴`, chosen by the
parity of `G` alone:

```text
Σ₁ (G even): (m₁,m₂,b₁,b₂) ↦ (m₁⊕ϑ, m₂⊕ϑ, b₁⊕ϑ, b₂⊕ϑ)
Σ₂ (G odd):  (m₁,m₂,b₁,b₂) ↦ (m₁⊕ϑ, m₂⊕ϑ, b₁,    b₂)
```

Both preserve the odd-`C` class and their `G`-parity class, so both are
involutions there. Their signature effects, by P1, P2, `N(m)₀ = s₀(m)`,
`N(b)₀ = x₀(b)` (digit 0 of `N(s,t)` is `s₀`), and `C₀ = s₀(m₁) ⊕ s₀(m₂)` on the
odd-`C` class:

```text
ΔC = q^{L−1}(s₀(m₁) ⊕ s₀(m₂)) = q^{L−1}·C₀ = q^{L−1}      (the q^{2L−3} terms cancel)
ΔG = 0        (Σ₁: q^{L−1}G₀ = 0 since G even;  Σ₂: b's untouched)
ΔP = (0, q^{L−2})   (Σ₁: (C₀ ⊕ G₀) = 1;  Σ₂: G₀ = 1)
```

So each `Σᵢ` bijects `cnt⁻¹(C,P,G)` onto `cnt⁻¹(C ⊕ q^{L−1}, P ⊕ (0,q^{L−2}), G)`
within its parity class. ∎

*Machine check:* exhaustive sweep of all `2^{8L−8}` configurations with zero
violations at `L = 2` (256), `L = 3` (2^16), `L = 4` (2^24), `L = 5` (2^32),
`L = 6` (2^40, 16 sharded exact C runs).

### 3.5 Corollary E (even-H measure transport; general `L ≥ 2`)

For every even `H` (`H₀ = 0`) and all `(A,B,D)`:

```text
μ_L(H, A, B, D) = μ_L(H ⊕ q^{L−1}, A, B ⊕ q^{L−2}, D).
```

*Proof.* `C := 1 ⊕ H` is odd; apply T1 inside the `edist`-sum of Lemma R (the
`edist` weight depends on `D ⊕ G` only, and `G` is preserved). ∎

*Machine check:* every even-`H` cell, `L = 2..5` (32, 512, 8192, 131072 cells),
zero violations. The deep pair `H ∈ {0, q^{L−1}}` is the case `v_q(H) ≥ L−1`.

**Sharpness (negative control).** The analogous statement for **odd** `C` — i.e.
even-`C` transport — is *false*: 11 / 43 / 299 signature cells mismatch at
`L = 2, 3, 4`. So "odd `C`" (equivalently even `H`) is the exact class; the deep
boundary is not an instance of a broader symmetry.

### 3.6 Lemma A (pointwise witness-fiber symmetry; general `L ≥ 2`) — the acceptance half

For every state `S = (H,A,B,D)` at width `L` and the involution
`τ(S) := (H ⊕ q^{L−1}, A, B ⊕ q^{L−2}, D)`:

```text
W(τS) = W(S)   as subsets of R_{L−1}²;  in particular  acc(τS) = acc(S).
```

*Proof.* For every witness `z = (x,y)`, the residuals differ by
`q^{L−1}N(z) ⊕ q^{L−1}x = q^{L−1}(N₀(z) ⊕ x₀) = q^{L−1}(x₀ ⊕ x₀) = 0`: the
`H`-flip contributes `q^{L−1}·N₀(z)` (only the bottom digit of `N(z)` survives
multiplication by `q^{L−1}`), and `N₀(z) = x₀² = x₀`; the `B`-flip contributes
`q·q^{L−2}x = q^{L−1}x`, whose top digit is `x₀`. The cancellation is exact and
simultaneous for all `z`. ∎

*Machine check:* every supported state at `L = 2..5` (56, 896, 14336, 229376),
zero violations. Note this holds for **all** `H`, not only even.

### 3.7 Theorem (assembly; general `v ≥ 1`)

```text
A_{v+1,v+1} = A_{v,v+1}   for every v ≥ 1,   hence   B_{v+1} = B_v − d(v,v),
with base B_1 = 1/2.
```

*Proof.* Fix `L = v+1`. Using Corollary E (backward, at `H = 0`) and Lemma A
with `τ(0, A, B, D) = (q^{L−1}, A, B ⊕ q^{L−2}, D)`:

```text
P(acc, H = q^{L−1})
  = Σ_{A,B,D} μ_L(q^{L−1}, A, B, D) · acc(q^{L−1}, A, B, D)
  = Σ_{A,B,D} μ_L(0, A, B ⊕ q^{L−2}, D) · acc(0, A, B ⊕ q^{L−2}, D)   [Cor. E + Lemma A]
  = P(acc, H = 0),      (relabel (A, B ⊕ q^{L−2}, D) ↦ (A,B,D))
```

and conditionalizing: `A_{L,L} = P(acc|H=0) = P(acc|H=q^{L−1}) = A_{L−1,L}`. With
`L = v+1`: `B_{v+1} = A_{v+1,v+1} = A_{v,v+1} = A_{v,v} − d(v,v) = B_v − d(v,v)`. ∎

**Base.** At `L = 1`: the only witness is `(0,0)` with `N = 0`, so
`acc ⟺ D = 0`; `H = 1 ⊕ x_{a₁} ⊕ x_{a₂}` is uniform and independent of
`D = x_{b₁} ⊕ x_{b₂} ⊕ x_{c₁} ⊕ x_{c₂} ⊕ x_{c₃}` (disjoint variables), so
`P(H = 0) = 2^{−1}` (the stratum-mass law at `L = 1`) and
`B_1 = A_{1,1} = P(D = 0) = 1/2`. Exact count over all `2^{14}` configurations:
`P(H=0) = 1/2`, `A_{1,1} = 1/2`.

## 4. Relation to the law term and to the boundary-control findings

The recurrence is proved with `d(v,v) = A_{v,v} − A_{v,v+1}`, the exact transition
loss. The closed form is the diagonal instance of the critical-ladder law
(`results/invlim2_critical_ladder.json`, `experiments/verify_invlim2_critical_ladder.py`):

```text
d(v,L) = [ ((8^v − 1)/7) · 2^{4L−4v+3} − 1 ] / 2^{5L+v+1}     (v ≥ 1;  v=0: (2^{4L}−1)/2^{5L+1}),
d(v,v) = [ ((8^v − 1)/7) · 8 − 1 ] / 2^{6v+1}.
```

That law is *not* proved here (campaign debt G10/G11/G13); at every precision
checked (below) it coincides exactly with the finite-cylinder `d(v,v)`. The mechanism hint from
`AGENT_BOUNDARY_CONTROL.md` — the `H=0` deep state's child-`v=L` death conditional
equals the law term `d(L,L)` — is consistent with and now explained by: the deep
stratum's transition loss *is* the collapsed birth loss (the same `d(v,v)`), and
the split identity is what makes the collapsed-tail bookkeeping close.

## 5. Exact validation (all integer/fraction arithmetic)

| check | scope | result |
|---|---|---|
| full-measure rebuild vs `results/invlim2_qcompressed.json` | L = 2..5, all rows/strata | exact match, 0 mismatches |
| effective reduction (Lemma R) | L = 2, 3, 4, all supported states | 0 mismatches |
| Lemma P1 / P2 | L = 2..5, all `m` (all `(m,b)`) | 0 violations |
| Theorem T1 (transport involutions) | L = 2: 2^8; L = 3: 2^16; L = 4: 2^24; L = 5: 2^32; L = 6: 2^40 configs | 0 violations |
| Corollary E (even-H transport) | L = 2..5, every even-H cell (32/512/8192/131072) | 0 violations |
| Lemma A (fiber symmetry) | L = 2..5, every supported state (56/896/14336/229376) | 0 violations |
| split identity `A_{L,L} = A_{L−1,L}` | L = 2..5 (independent rebuild) and L = 6, 7 (artifact rows) | exact, 0 exceptions |
| birth checks `B_v − B_{v+1} = d(v,v)` (closed form) | v = 2..6 (artifact rows through q-length 7); v = 2..4 also by independent rebuild | exact |
| base `B_1 = 1/2` | L = 1, all 2^14 configs | exact |
| negative control: even-C transport | L = 2, 3, 4 | fails as required (11/43/299 cells) |
| negative control: single-draw shift symmetry of `ρ` | L = 2, 3, 4 | no nontrivial shift symmetry exists |
| negative control: joint law equality across the split | L = 2, 3, 4 | joint laws differ (marginals equal) — identity is nontrivial |

Exact values contributed (all exact): `B_5 = 14609401/33554432` (matches the
artifact row), `B_6 = 934964217/2147483648`, `B_7 = 59837410297/137438953472`
(from the artifact's q-length 6, 7 rows). The `v = 7` closed-form birth check
requires the q-length 8 row; a full exact q-length-8 run (`2^30` states) was
launched; the `v ≥ 8` checks need q-lengths `≥ 9` (state spaces `2^34+`), beyond
exact reach in this environment — they are covered by the general proof, not by
enumeration.

## 6. Hostile self-critique

1. **The identity is not a trivial equality of conditional laws.** Verified
   exactly: the conditional joint law of `(A,B,D)` given `H = 0` differs from the
   one given `H = q^{L−1}` (at L = 2: 4 of 16 cells; L = 3: 16 of 128; L = 4: 64
   of 1024 — support `{A odd, D ≡ 1 mod q²}`, sign character
   `(−1)^{a_{L−2} ⊕ b_{L−2} ⊕ D_{L−1}}`), while all one-dimensional marginals
   agree. The accepted-mass equality therefore does not follow from measure
   equality; it uses the `τ`-coupling (Lemma A) in an essential way. The
   difference measure `δ` is a top-layer checkerboard of total mass zero with
   per-cell magnitude exactly `2^{−6(L−1)}` of the branch mass — its structure is
   fully determined by the transport theorem.
2. **The transport is genuinely second-order.** The single-draw signature law `ρ`
   has *no* nontrivial shift symmetry (verified L = 2..4); only the convolved
   `ρ∗ρ` transports. Any attempted one-draw proof must fail; the involution must
   act on both draws jointly (as `Σ₁/Σ₂` do).
3. **Oddness of `C` is essential.** Even-`C` transport fails (exact counts
   above). The deep pair sits inside the odd class because `H = 0` and
   `H = q^{L−1}` are even.
4. **Width-2 and width-1 edge cases.** `L = 2` is covered by the general
   involutions (verified exhaustively, 256 configs) — the perturbation lemma's
   `q^{2L−3}` term is `q ≠ 0` there but cancels in `ΔC`/`ΔG` between the two
   flipped coordinates. `L = 1` is degenerate (no `ϑ` exists, `A = B = 0`, single
   witness) and is handled as the explicit base case, where the stratum-mass law
   and `B_1 = 1/2` are computed exactly.
5. **Possible loopholes checked and closed.** (i) The inert top digits: uniform
   `2^{14}` multiplicity per effective configuration, transported trivially — so
   the transport lifts from `E_{L−1}⁴` to the full configuration space. (ii) The
   `c`-draws: transported trivially; the `edist` weighting is identical on both
   sides because `G` is preserved exactly (not merely in parity). (iii) The
   `σ`-absorption is a bijection with `N ∘ σ = N`. (iv) The acceptance test's
   witness space is `R_{L−1}²` at every width — Lemma A's cancellation does not
   depend on any witness-extension property. (v) The identification
   `A_{v,v+1} = P(acc | H = q^v)`: at width `v+1` the pure stratum `v` is the
   single value `H = q^v`.
6. **Exposure.** The digit-level lemmas P1/P2 and the Lemma-A cancellation have
   the same proof style as Theorem B1 of `AGENT_BOUNDARY_CONTROL.md` and have not
   had an independent hostile line review. The machine checks are deliberately
   redundant: the involutions are verified *pointwise on configurations* (stronger
   than the fiber-size equality they imply), and the measure-level consequences
   are verified separately from the full rebuilt measure, so a formula error in
   the effective reduction cannot fake a pass end-to-end.

## 7. Ledger

**Proved general (this note; exact algebra + exhaustive machine verification at
every reachable width):**
- Lemma R (effective reduction), Lemma P1, Lemma P2, Theorem T1 (odd-C transport),
  Corollary E (even-H transport), Corollary M (split masses), Lemma A (pointwise
  fiber symmetry);
- **Theorem G16**: `B_{v+1} = B_v − d(v,v)` for every `v ≥ 1` with `d` the exact
  finite-cylinder transition loss, and `B_1 = 1/2` — including the collapsed-tail
  interpretation of the source stratum `A_{v,v}` (deeper valuations collapsed at
  the boundary; the split at the next `h` digit preserves accepted mass exactly).

**Proved finite (exact integer exhaustion; no general claim):**
- closed-form identification `d(v,v) = [c_v 2^{4v−1} − 1]/2^{6v+1}` at
  `v = 2..6` (artifact rows through q-length 7), `v = 2..4` additionally by
  independent rebuild;
- stratum-mass values `2^{−(v+1)}` / `2^{−L}` at `L ≤ 5` (this note) and L2–L4
  (campaign artifacts);
- all machine checks in §5 at their stated finite scopes.

**Open (not addressed here; explicitly out of scope):**
- the general closed-form ladder law `d(v,L)` for all `(v,L)` (campaign gaps
  G10/G11/G13) — G16 now reduces the diagonal birth column to it cleanly;
- boundary control and countable additivity at general `L` (G17), including the
  newborn deep-stratum ledger `Dsum` at all widths;
- birth checks at `v ≥ 7` by direct enumeration (q-length `≥ 9`; compute-bounded,
  covered by the general proof);
- independent hostile line review of P1/P2/Lemma A (draft grade, as for Theorem B1).

**Integrity boundary.** This note closes G16 as stated in `UNIFIED_PROOF_DRAFT.md`
§5 (G16) with the recurrence proved at general `v` under the exact finite-cylinder
definitions. It does not close the ladder law's closed form, G17, or the total
`invlim(2) = 9088/19685` theorem, and asserts no cryptographic implication.
