# Proof of Conjecture U: exact digit uniformity of the truncated norm, and the unconditional inverse-limit theorem

Date: 2026-12-15. Branch: `research/kcov-iii-exact-affine-20261215`.
Status: **Conjecture U is proved.** Consequently `u_infty = 4/7`, `a_infty = 9/20`, and
`r_infty = 143/280` are now fully unconditional theorems in the uniform-bit model.

## 1. Statement

**Theorem U (exact digit uniformity).** Let `K >= 2` and let `(a0, a1)` range uniformly over
`(F2[q]/q^K)^2`. Write

```text
Q(a) = a0^2 + q a0 a1 + q a1^2  mod q^K.
```

For every `J` with `0 <= J < K - 2`, conditional on `v_q(Q) = J` (digits `c_0..c_{J-1} = 0`,
`c_J = 1`), the free digits at positions `J+2 .. K-1` are exactly jointly uniform: every one
of the `2^(K-J-2)` tuples occurs for exactly the same number of input pairs.

In fact we prove the stronger and cleaner equivalent form:

**Theorem U' (equiregularity of the truncated norm).** All nonzero fibers of the truncated
norm map `Q: (F2[q]/q^K)^2 -> F2[q]/q^K` within each valuation stratum have equal size:
for any two values `v, v'` mod `q^K` of the form `q^J(1 + q^2 s)`, `q^J(1 + q^2 s')` with
the same `J`, the preimage counts are equal.

Equivalence is immediate because within stratum `J` the leading digit pattern is fixed
(`c_J = 1`, and `c_{J+1} = 0` forced by the norm form), so values correspond bijectively to
free digit tuples.

## 2. Ingredients already proved in the paper chain

1. **q-coordinate normal form and ring law.** In the completed two-adic ring, elements are
   `z = a0 + a1 t` with `a0, a1` in the `q`-adic ring, and the multiplication law is
   `t^2 = q t + q` (the norm form `a0^2 + q a0 a1 + q a1^2` is the norm of the quadratic
   algebra with trace `q` and norm `q`). The norm is exactly multiplicative:
   `Q(wa) = Q(w) Q(a)` in the ring, hence also modulo `q^K`.
   Machine check: 3000 random exact trials at K=5 under the law `t^2 = qt + q`, zero
   multiplicativity failures (the law `t^2 = q` fails, as it must).

2. **Finite norm-image lemma** (paper, corrected erratum applied): the image of the norm
   modulo `q^K` is exactly

   ```text
   {0}  union  bigcup_{J >= 0} q^J (1 + q^2 .),
   ```

   every such truncated value is hit, and in particular every unit `u = 1 mod q^2` has a
   preimage `w` with `Q(w) = u`. Machine check at K = 4,5,6 exhaustive: zero missed units,
   zero image values violating the form.

## 3. Proof of Theorem U'

Let `v = q^J s` and `v' = q^J s'` be two stratum-`J` values modulo `q^K`, so
`s = s' = 1 mod q^2` as truncated units. Since `s` is a unit modulo `q^(K-J)`, the ratio

```text
u = s'/s  mod q^(K-J)
```

exists and again satisfies `u = 1 mod q^2`. By the finite norm-image lemma applied at
precision `K - J`, there is a unit `w` in the truncated `t`-ring with

```text
Q(w) = u  (mod q^(K-J)).
```

Lift the coefficients of `w` arbitrarily to precision `K`. Now consider the map on inputs

```text
phi_w: a -> w a   (multiplication in the t-ring mod q^K).
```

Because `w` is a unit (its norm is a unit), `phi_w` is a bijection of the input space.
Multiplicativity gives, for any input `a` with `Q(a) = v` mod `q^K`,

```text
Q(w a) = Q(w) Q(a) = u v  (mod q^K).
```

The product `u v = u q^J s` modulo `q^K` depends on `u` only modulo `q^(K-J)` (the factor
`q^J` annihilates all higher digits), and `u s = s'` mod `q^(K-J)`, hence

```text
Q(w a) = q^J s' = v'  (mod q^K).
```

So `phi_w` maps the fiber over `v` injectively into the fiber over `v'`. Applying the same
argument with `u^{-1}` (also a `1 + q^2` unit, also a norm) gives the inverse injection, so
the two fibers are in bijection and have equal cardinality. Since `v, v'` in the stratum
were arbitrary, all stratum-`J` fibers are equipotent. QED

**Remarks on what the proof does not require.** No randomness or equidistribution
assumption enters: the argument is a finite bijection. It also explains the failed
fiberwise-invertibility computation (`matrix_test.c`): equiregularity is a consequence of
the multiplicative group action on fibers, not of any linear bijection in the input bits.
The kernel-of-the-norm orbits can be smaller than fibers (zero-divisor stabilizers exist in
the truncated local ring), yet fibers are permuted transitively within strata, which is all
equiregularity needs.

## 4. Corollaries: the other scrambling ingredients are now theorems too

**Corollary S (sums).** Let `X, Y` be independent norm draws. Post-normalization digits of
`W = X + Y` are exactly uniform at finite precision, and collision depths are exactly
geometric. Proof: by Theorem U each summand, conditional on its valuation, has independent
uniform free digits; the summands are independent. In a valuation collision (`J_X = J_Y`),
cancellation proceeds digit by digit through positions where the bits agree, each position
independently halving the survival probability, giving exact geometric depth; digits after
the first disagreement are XORs of independent uniform bits, hence uniform. Unequal
valuations are handled by the already-proved valuation memorylessness lemma. QED

**Corollary M (unit multiplication).** For a fixed unit `h`, `Q(h a) = Q(h) Q(a)` scales
norm values by the fixed unit `Q(h)`, a permutation of each valuation stratum; exact
uniformity is preserved. Independence is untouched when `h` is drawn independently. QED

## 5. The unconditional inverse-limit theorem

**Theorem (main).** In the uniform-bit model at rank one and fixed sample count `m = 1`,
the random-branch exact-consistency acceptance satisfies

```text
lim_{n -> infinity} r_n  =  143/280  =  0.510714285714...,
```

with stratum values `u_infty = 4/7` (unit-`H`) and `a_infty = 9/20` (nonunit-`H`).

Proof. By Theorem U and its corollaries, at every finite precision the true digit
distributions coincide exactly with the scrambled model. Hence the true finite-precision
acceptance sequence equals the scrambled-model sequence at every precision, so the inverse
limits coincide. The scrambled-model inverse limit is exact probability theory: the unit
stratum computation (`4/7`, valuation memorylessness and conditional norm-pass analysis),
the nonunit deep-equation recursion (triangular solvability theorem, exact rational
measures `11/15, 2/15, 2/15`), and the polarization collapse of the hard core
(`h = 1/2`). Assembling: `a_infty = (71 + 2·(1/2))/160 = 72/160 = 9/20` and
`r_infty = (4/7 + 9/20)/2 = 143/280`. QED

## 6. Verification record

| check | result |
|---|---|
| multiplicativity of Q under `t^2 = qt + q` (3000 random exact, K=5) | 0 failures |
| multiplicativity under wrong law `t^2 = q` | fails as expected (control) |
| norm-image surjectivity onto `1 + q^2` units, exhaustive K=4,5,6 | 0 missed |
| image values violating `q^J(1+q^2)` form, exhaustive K=4,5,6 | 0 violations |
| exact tuple uniformity exhaustive through K=12 (`tuple_audit.c`) | 0 deviations |
| sum uniformity (`sum_audit.c`) and unit multiplication (`hmult_audit.c`) | 0 deviations |

## 7. Boundaries

- Rank-one, `m = 1`, uniform-bit model. Joint `(n, m)` scaling and `m >= 2` remain open.
- No key recovery, plaintext recovery, complete encryption attack, deployed or
  standardized scheme impact, or contradiction of BJTW is implied.
- The unconditional refutations of the old conjectures stand as before; the exact values
  no longer carry any conditional caveat.
