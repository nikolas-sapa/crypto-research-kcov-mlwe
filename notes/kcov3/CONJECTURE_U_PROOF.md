# Proof of Conjecture U: exact digit uniformity of the truncated norm

> **2026-12-16 status note:** the inverse-limit caveat in section 5 is historical and is
> superseded by the completed inverse-limit invariance proof in
> `INVERSE_LIMIT_INVARIANCE_PROOF.md`.

Date: 2026-12-15; hostile-review correction 2026-12-16.
Branch: `research/kcov-iii-exact-affine-20261215`.
Status: **Conjecture U is proved.** The further jump to unconditional inverse-limit
acceptance values is under hostile review and is not certified by this note alone; see
`THEOREM_U_HOSTILE_VERIFICATION.md` and `SCRAMBLING_CLOSURE_PROOF.md`.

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

## 4. Corrected scrambling corollaries

The first version of this section was too compressed. Hostile review found two wording
and scope errors: sum digits are uniform only at positions `2` and higher (the degree-one
bit is exactly biased in general), and the multiplication fact needed later is scalar
multiplication of a scrambled element by a unit, not merely input scaling inside the norm.
The corrected statements and proofs are in `SCRAMBLING_CLOSURE_PROOF.md`.

Correct summary:

1. norm draws are high-scrambled: conditional on valuation and low coefficients, all
   normalized digits at positions `2` and higher are jointly uniform;
2. sums of independent high-scrambled elements remain high-scrambled after normalization;
3. multiplication by an independent unit preserves high-scrambling through a triangular
   coefficientwise bijection;
4. collision-depth geometric laws require the additional low-bit randomness conditions
   used in the inverse-limit proof and are not consequences of Theorem U alone.

## 5. Status of the inverse-limit theorem

The exact values `u_infty = 4/7`, `a_infty = 9/20`, and `r_infty = 143/280` are **not**
certified as completed unconditional theorems by this note. Theorem U and the corrected
closure lemmas establish finite high-digit uniformity mechanisms, but the previous
inverse-limit proof route is invalid as written: exact finite enumeration falsifies the
fresh-uniform distribution assumed for `g=(E+Q(B))/q^2`, independently of the additional
correlation with `(b0,b1)`. Until a new exact joint-distribution reduction is proved,
public text must describe the inverse-limit values as unproven candidates, not as
unconditional theorems. The independent refutations `a_infty >= 111/256` and
`r_infty >= 1801/3584` remain unconditional.

## 6. Verification record

| check | result |
|---|---|
| multiplicativity of Q under `t^2 = qt + q`, exhaustive `K=4` (`65,536` instances) | 0 failures |
| multiplicativity under wrong law `t^2 = q`, same instances | 12,288 failures (negative control) |
| norm-image form/cardinality/unit surjectivity and within-stratum fiber equality, exhaustive `K=4..8` | 0 failures |
| every same-stratum fiber-pair bijection mechanism, exhaustive `K=5` | 35 pairs, 0 failures |
| exact tuple uniformity through `K=12` (`tuple_audit.c`) | 0 deviations |
| full high-tuple sum and unit-multiplication uniformity, exact weighted enumeration `K=5..8` | 0 deviations |
| degree-one sum-bit uniformity | exact bias observed; rejected as a theorem statement (negative control) |

## 7. Boundaries

- Rank-one, `m = 1`, uniform-bit model. Joint `(n, m)` scaling and `m >= 2` remain open.
- No key recovery, plaintext recovery, complete encryption attack, deployed or
  standardized scheme impact, or contradiction of BJTW is implied.
- The unconditional refutations of the old conjectures stand as before. The exact values
  `4/7`, `9/20`, and `143/280` remain conditional pending the separate inverse-limit
  joint-distribution reduction audit.
