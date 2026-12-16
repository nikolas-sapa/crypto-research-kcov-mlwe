# Agent fiber reduction: exact strip mechanism for Lemmas S/E

Date: 2026-12-16. Scope: the stateless witness-fiber strip used by
`INVLIM2_CRITICAL_STRIPPING.md` and audited in
`results/critical_stripping.json`. This note isolates the algebraic proof, the
machine checks, and the boundary. It does not claim a weighted transition or
inverse-limit theorem.

## 0. Exact definitions recovered from the code

Let `q=2` in carryless binary-polynomial arithmetic (`qmul` in
`experiments/verify_critical_stripping.py:8-17` and
`experiments/invlim2_critical_states.c:8-22`). Write `R_L` for residues modulo
`q^L`.

At precision `L`:

- `H,D in R_L`, `A,B in R_{L-1}`;
- a witness is `z=(x,y) in R_{L-1}^2`;
- the scalar norm is
  `N_L(x,y)=x^2+qxy+qy^2 (mod q^L)`;
- the residual is
  `F_L(S;z)=D + H N_L(x,y) + q(Ay+Bx) in R_L`
  (`experiments/invlim2_critical_states.c:55-65`,
  `experiments/verify_death_measure_exact.py:118-132`);
- the witness fiber is
  `W_L(S)={z in R_{L-1}^2 : F_L(S;z)=0}`.

Interlace the witness digits as
`v_{2i}=x_i`, `v_{2i+1}=y_i`. The exact norm ANF is
(`notes/kcov3/AGENT_SIGN_WEIGHTED.md:76-84`):

```text
N_n(x,y) = v_n  xor  XOR_{i+j=2n-1, i<j} v_i v_j .
```

For the stateless lift test, extend each witness component by one digit at
position `L-1`:

```text
z^(e) = (x + e_x q^(L-1), y + e_y q^(L-1)),   e=(e_x,e_y) in F2^2.
```

There are two formulations:

1. **Literal extension test.** `Lift_L^lit(S,z)` holds iff some `e` makes
   `[F_{L+1}(S;z^(e))]_L = 0`.
2. **Implemented coefficient test.** For `K>=3`, the code equivalently uses
   `O_K(S,z)=[F_{K+1}(S;z)]_K`,
   `C_x(S,z)=H_0 y_0 + B_0`,
   `C_y(S,z)=H_0 x_0 + A_0`, and tests
   `O_K + C_x e_x + C_y e_y = 0`
   (`experiments/verify_critical_stripping.py:48-58`,
   `experiments/critical_stripping_l5.c:37-55`). The code's `c0/c1` naming swaps
   the role of `e_x/e_y`; since all four `(e_x,e_y)` are enumerated, the swap is
   immaterial.

`Critical_L(S)` means `W_L(S)` is nonempty and no `z in W_L(S)` has a lift.
Unless stated otherwise below, `Critical^lit` denotes formulation 1 and
`Critical^model` denotes formulation 2.

## 1. Digit-reindexing lemma for one witness digit

**Lemma D (lift linearization).** For `K>=3`, for every state `S` and every
`z` of width `K-1`,

```text
[F_{K+1}(S;z^(e))]_K
  = O_K(S,z) + (H_0 y_0 + B_0)e_x + (H_0 x_0 + A_0)e_y.
```

Proof, line by line.

1. Only output bit `K` is needed; all additions below are in `F2`.
2. In `N_K`, the new `x`-digit is `v_{2K-2}` and the new `y`-digit is
   `v_{2K-1}`.
3. By the ANF, `v_{2K-2}` enters `N_K` only in the ordered pair `(1,2K-2)`,
   because `1+(2K-2)=2K-1`; its coefficient is `v_1=y_0`.
4. `v_{2K-1}` enters `N_K` only in the pair `(0,2K-1)`; its coefficient is
   `v_0=x_0`.
5. For `K>=3`, the linear ANF term `v_K` is an old digit: its component index is
   `floor(K/2) < K-1`.
6. Hence
   `Delta N_K = y_0 e_x + x_0 e_y`.
7. Multiplication by `H` contributes `H_0 Delta N_K` at bit `K`.
8. Multiplication by `q` shifts the polar term, so
   `Delta [q(Ay+Bx)]_K = A_0 e_y + B_0 e_x`.
9. Adding the displayed terms gives Lemma D.

At `K=2`, step 5 fails for `x`: `v_2=x_1` is itself the new digit. The exact
correction is

```text
C_x = H_0(1+y_0) + B_0,   C_y = H_0 x_0 + A_0.
```

At `K=1`, both free digits are the bottom digits and
`N_1=y_0+x_0y_0`; the lift predicate is nonlinear in `(e_x,e_y)`, so the
coefficient-shortcut model is not the right object.

## 2. Exact strip map and fiber reduction

Let `S=(H,A,B,D)` be all even:

```text
H=qU,  A=qP,  B=qQ,  D=qE,   T=(U,P,Q,E).
```

At every ambient precision `M`, distributing one factor `q` gives

```text
F_M(S;z)
  = qE + qU N_M(z) + q(qPy+qQx)
  = q [ E + U N_M(z) + q(Py+Qx) ]
  = q G_M(T;z).
```

In particular

```text
F_M(S;z)=0 mod q^M   <=>   G_M(T;z)=0 mod q^(M-1).
```

**Lemma F (fourfold fiber reduction).** If `L>=3` and `S=qT`, then reduction
`rho(z)=z mod q^(L-2)` maps `W_L(S)` four-to-one onto `W_{L-1}(T)`:

```text
W_L(S) = { z' + q^(L-2)e : z' in W_{L-1}(T), e in F2^2 }.
```

Proof.

1. `F_L(S;z)=qG_{L-1}(T;z)`, so `z in W_L(S)` iff
   `G_{L-1}(T;z)=0 mod q^(L-1)`.
2. Decompose `z=z'+q^(L-2)e`, where `z'` has digits through position `L-3` and
   `e` is the pair at position `L-2`.
3. For output bit `n<=L-2` of `N`, the ANF uses `v_n` and pair factors whose
   witness-component indices are at most `n-1`; for `n=0`, only `x_0` occurs.
   Thus all needed indices are `<L-2` once `L-2>=1`, i.e. `L>=3`.
4. The polar bit `n<=L-2` uses witness digits with index at most `n-1<=L-3`.
5. Therefore `G_{L-1}(T;z)` is independent of `e`.
6. Each stripped witness `z'` has exactly four lifts `e`, and no other `z`
   reduces to it. This proves the displayed product decomposition.

The exceptional case `L=2` is not covered: the removed digit is position `0`,
and `N_0=x_0` sees it. The fiber law therefore begins at source precision 3.

## 3. Strip invariance of criticality

**Lemma S (literal-extension form).** Let `L>=3`, let `S=qT`, and use the
literal extension test. Then

```text
Critical_L^lit(S)  <=>  Critical_{L-1}^lit(T).
```

Proof.

1. By Lemma F, `W_L(S)` is the product `W_{L-1}(T) x F2^2`; write a source
   witness as `z'(e)=z'+q^(L-2)e`.
2. Exact division at ambient precision `L+1` gives
   `F_{L+1}(S;z'(e))=qG_L(T;z'(e))`.
3. Taking bit `L` gives
   `O_L(S;z'(e)) = [G_L(T;z'(e))]_{L-1}`.
4. The right side is exactly the next-bit residual tested when the stripped
   witness `z'` is extended by `e` in the literal test at precision `L-1`.
5. Because `S` is all-even, its own next digits at position `L-1` have zero
   influence on output bit `L`: for `L>=3`, Lemma D gives coefficients
   `H_0y_0+B_0=0` and `H_0x_0+A_0=0`.
6. Therefore a source witness has a literal lift iff
   `O_L(S;z'(e))=0`, equivalently iff the corresponding pair `(z',e)` is a
   literal lift of `z'` in the stripped system.
7. As `(z',e)` ranges over the product fiber, “no source witness lifts” is
   literally the same quantified statement as “no stripped witness lifts.” This
   proves both directions.

**Model-test version.** For `L>=4`, the stripped precision is `L-1>=3`, so
Lemma D applies to `T` and `Critical^model_{L-1}=Critical^lit_{L-1}`. Hence

```text
Critical_L^model(qT) <=> Critical_{L-1}^model(T),   L>=4.
```

This is exactly the previously stated range “stripped target precision >=3.”

## 4. Lemma E: nonunit critical states are all-even

Assume `v_q(H)>=1`, `L>=3`, and `S` is critical at precision `L` under either
the literal or model test (they agree at `L>=3`).

1. `H_0=0`.
2. Lemma D specializes to
   `C_x=B_0`, `C_y=A_0`, independent of the witness.
3. If `(A_0,B_0)!=(0,0)`, the linear form `C_xe_x+C_ye_y` attains both `F2`
   values as `(e_x,e_y)` ranges over all four values; hence every witness has a
   lift. This contradicts criticality. Thus `A_0=B_0=0`.
4. At output bit `0`, `F_L(S;z)_0=D_0+H_0N_0=D_0`, since the polar term has a
   factor `q`. Acceptance supplies a witness, so `D_0=0`.
5. `H,A,B,D` are all even.

Combining Lemmas E/F/S gives the residue-level bijection

```text
Crit_v(L)  ->  Crit_{v-1}(L-1),   S -> S/q,
```

for `v>=1`, with literal semantics for `L>=3` and with the implemented model
semantics for `L>=4`. It is injective because division by `q` is injective on
all-even residues. It is surjective because Lemma S applied to every stripped
critical `T` makes `qT` critical. Consequently

```text
count(v,L)=count(v-1,L-1),
nonunit_critical_count(L)=total_critical_count(L-1),
|W_L(S)|=4|W_{L-1}(S/q)|.
```

## 5. Machine-validated steps

A fresh exhaustive all-even-state audit enumerated every `S=qT`, every source
witness digit pattern, and every split `z=z'+q^(L-2)e`. It checked exact shift,
fiber acceptance, direct obstruction equality, and the coefficient-model
predicate. Results:

| source `L` -> stripped `K=L-1` | all-even states | accepted source states | witness cells | shift failures | fiber failures | direct-obstruction failures | naive-model failures | corrected-model failures | source literal-critical | target literal-critical |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 -> 2 | 64 | 38 | 1024 | 0 | 0 | 0 | 256 | 0 | 1 | 1 |
| 4 -> 3 | 1024 | 534 | 65536 | 0 | 0 | 0 | 0 | 0 | 21 | 21 |
| 5 -> 4 | 16384 | 7958 | 4194304 | 0 | 0 | 0 | 0 | 0 | 229 | 229 |

Interpretation:

- `shift failures=0` verifies `F_L(S;z)=qG_{L-1}(T;z)` for every tested cell.
- `fiber failures=0` verifies the fourfold product law.
- `direct-obstruction failures=0` verifies
  `F_{L+1}(S;z)_L=G_L(T;z)_{L-1}`.
- At `K=2`, the old coefficient shortcut fails exactly where `U_0e_x=1`; the
  `+U_0e_x` correction repairs every tested cell.
- At `K>=3`, the uncorrected coefficient shortcut is exact.
- The literal critical counts at the right are the nonunit/all-even source
  critical states and the total stripped critical states, matching the known
  recursions `1`, `21`, `229`.

Existing artifacts independently supply the critical census:
`L5=(v0,v1,v2,v3)=(1856,208,20,1)` and `L4=(208,20,1)`, with zero strip and
fiber failures (`results/critical_stripping.json`, precision pairs 4->3 and
5->4).

## 6. Exact boundary analysis

### `L=3 -> K=2`

Equation division and fiber reduction are still exact. The failure is confined
to the implemented coefficient shortcut for the stripped lift test. At `K=2`,
the omitted norm-linear term `x_1` adds `U_0 e_x`.

Exhaustive all-even source states at `L=3`:

- 32 of 64 states have `U` odd;
- each has 8 witness-extension cells with `e_x=1` among 16 cells;
- total naive obstruction-predicate mismatches: `32*8=256`;
- after adding `U_0e_x`: 0 mismatches.

The two critical-status discrepancies under the old model are exactly:

```text
(6,0,0,4) -> (3,0,0,2): source critical, target model noncritical;
                        target literal critical. Missing coefficient is U0.
(6,0,2,4) -> (3,0,1,2): source noncritical, target model critical;
                        target literal noncritical. Missing coefficient is U0.
```

Thus the `L3->L2` artifact failure is a definitional/boundary-model failure,
not a failure of the digit-shift itself. With literal four-extension testing —
or the displayed corrected coefficient — the stripped critical correspondence
survives this pair exhaustively.

### `L=2 -> K=1`

This boundary is genuinely degenerate:

- the stripped witness width is 0, so the removed source digit is the bottom
  digit;
- `N_0=x_0`, so acceptance at `K=1` can depend on the removed digit;
- `N_1=y_0+x_0y_0`, so the extension predicate has a quadratic `e_xe_y` term.

Exhaustive all-even `L=2` states (4 total) show two structural failures of the
fourfold fiber law:

```text
(2,0,0,0) -> (1,0,0,0): target fiber {(0,0)}; source fiber has only
                        {(0,0),(0,1)}, not all four lifts.
(2,0,0,2) -> (1,0,0,1): target fiber empty; source fiber is
                        {(1,0),(1,1)}.
```

There are no nonunit critical states at `L=2`, so this does not change the
counting rows; it does block any general strip theorem at target precision 1.

### Precise validity range

- Exact equation division `F=qG`: all precisions.
- Fourfold fiber reduction: source `L>=3` (stripped target `K>=2`).
- Literal-extension criticality strip: source `L>=3`.
- Implemented coefficient-test criticality strip: source `L>=4`
  (stripped target `K>=3`), unless the `K=2` correction `U_0e_x` is added.
- Source `L=2` / target `K=1`: not valid; both fiber independence and affine
  lift form fail.

## 7. Remaining gaps and negative knowledge

1. This proves the residue-level witness-fiber bijection, not the weighted
   transition loss. Coefficient-digit rescue remains a different automaton
   (`INVLIM2_CRITICAL_STRIPPING.md:272-304`).
2. The result does not prove the unit base case. At iterated target precision
   `L-v`, the unit norm-image criterion must be joined explicitly; the safe
   existing model boundary is `L-v>=3`.
3. The literal `K=2` extension is understood exhaustively and algebraically,
   but the standard artifact definition still uses the old coefficient shortcut;
   any theorem text should either state `K>=3` or explicitly adopt the corrected
   `K=2` coefficient.
4. `K=1` is not a near miss; it has a nonlinear obstruction and non-product
   fibers. Do not smooth over it.
5. Nothing here measures input-distribution mass. In particular, equality of
   critical counts does not imply equality of weighted death mass.
6. The scrambled-cross-term negative control remains necessary: the proof uses
   the exact polar cross term `Ay+Bx`, not an arbitrary bilinear perturbation.

## 8. Hostile self-review

- The proof depends on carryless addition. It should not be quoted in integer
  or ordinary 2-adic language without saying `q=2` and XOR/polynomial
  multiplication.
- The fourfold fiber law is proved by an index bound, not by equation division
  alone. This answers the hostile-review gap about reductions landing exactly
  on stripped witnesses.
- `Critical^lit` and `Critical^model` are deliberately separated. At `K=2` the
  old model is demonstrably wrong; at `K>=3` it is proved equivalent to literal
  extension.
- Lemma E is existential per witness, not a statement about uniform survival
  over all witnesses. It must not be conflated with automaton death.
- The proof covers every `v>=1`, including the zero-`H` boundary convention
  `v_q(0)=L`; stripping shifts that convention consistently (`0 -> 0`).
- The counting recurrence follows for state counts and fiber cardinalities.
  Weighted loss, chain enhancement, and the final `9088/19685` remain outside
  this theorem.
