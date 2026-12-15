# Six-rung law: exact structural reduction (working memo)

Status: new research artifact, not yet merged into the paper proof chain.  This memo records the exact counting model discovered on 2026-12-15.  It is a proof skeleton with computational corroboration, not yet a final theorem write-up.

## Indexing

Let `s=j+1`, where `j=0,...,5` labels the six rungs in the published table.  The paired odd/even relaxation at rung `j` has odd precision `2s+1` and even precision `2s+2` in the indexing used by the scripts (the paper calls the first rung precision four; this terminology must be normalized before publication).  The output/base ring is

`B_{s+1}=F2[q]/(q^(s+1))`,

and the quadratic algebra is represented as

`A=B[t]/(t^2+q t+q)`,  `sigma(t)=q+t`.

An element `z=x+t y` has norm

`N(z)=z sigma(z)=x^2+q x y+q y^2`.

## Increment-space parametrization

Computations at small precision indicate, and the proof audit must make theorem-grade, that the translation-invariant increment space is exactly the space of functions

`h(z)=c+u N(z)+T(w,z)`

with `c,u in B_(s+1)`, `w` in the same precision-length input module, and

`T(w,z)=w sigma(z)+sigma(w)z=q(alpha y+beta x)`

for `w=alpha+t beta`, `z=x+t y`.  There is one linear relation in this parametrization:

`q^s N(z)=T(t^(2s-1),z)`  (up to the exact finite-precision basis normalization).

Consequently sampling a uniform increment in the generated subgroup is equivalent, for counting purposes, to sampling independent uniform `(c,u,w)` and dividing all fiber counts by two.

This was numerically exact for `s=1,2,3`: accepted triples were exactly twice the published stationary accepting counts `19,267,3979`.

## Exact valuation recurrence

For uniform independent `(c,u,w)` the acceptance count decomposes according to the q-adic valuation `ell=v_q(u)` in `B_(s+1)`.

1. **Unit case, ell=0.** Completing the square gives
   `N(z+w/u)=c/u+N(w)/u^2`.
   Since `c` is uniform and independent, the right side is uniform.  Hence acceptance is the norm-image density
   `H(s+1)=1/2+2^-(s+1)`.
   Empirically the finite norm image has size `2^s+1` in a base of cardinality `2^(s+1)`.

2. **Nonunit case, ell>=1.** The constant output coefficient is unaffected by `uN(z)` and by `T(w,z)`, so solvability requires `c0=0`, contributing a factor `1/2`.  Write `c=qC` and divide the whole equation by `q`.  This reduces the output length to `s` and the nonlinear coefficient valuation to `lambda=ell-1`:
   `C+q^lambda U N(z)+L_w(z)=0 in R_s=F2[q]/(q^s)`,
   where `L_w(z)=beta x+alpha y` is R_s-linear in `(x,y)` and `U` is a unit.  The zero-coefficient case is represented by `lambda=s`.

3. **Critical case lambda=0.** Split according to `g=v_q(alpha,beta)=min(v_q(alpha),v_q(beta))`.
   - `g=0`: at least one linear coefficient is a unit.  Residue analysis over F2 has three equally likely nonzero residue pairs `(alpha0,beta0)=(1,0),(1,1),(0,1)`.  The first two are solvable for every residue constant; the third only when the residue constant is zero.  Thus the residue success probability is `(1+1+1/2)/3=5/6`.  A q-adic lifting lemma (still to be written in full) lifts residue solutions exactly, so conditional acceptance is `5/6`.
   - `g>=1`: the linear term is divisible by `q`, hence lies in the polar/trace image and can be absorbed by completing the square.  Acceptance is the norm-image density `H(s)=1/2+2^-s`.

   Since `Pr(g=0)=3/4`, the exact critical probability is
   `F_s=(3/4)(5/6)+(1/4)(1/2+2^-s)=3/4+2^-(s+2)`.
   This exactly matches exhaustive component censuses for `s=1,2,3`:
   `7/8`, `13/16`, `25/32`.

4. **Recursive case lambda>=1.** Let `g=v_q(alpha,beta)`.
   - If `g<lambda`, the linear term dominates the q-adically smaller nonlinear term.  Solvability is exactly the divisibility condition `C in q^g R_s`, with probability `2^-g` (proof lemma: successive q-adic lifting/contraction).
   - If `g>=lambda`, all variable-dependent terms are divisible by `q^lambda`.  Solvability first requires `C` divisible by `q^lambda` (probability `2^-lambda`).  After division, the reduced instance is exactly the critical problem at length `s-lambda`; conditional quotients of `alpha,beta,C` are uniform in `R_(s-lambda)`.

   For `1<=lambda<=s`,
   `P(lambda,s)=sum_{g=0}^{lambda-1} (3/4)4^-g 2^-g  +  2^(-3 lambda) F_(s-lambda)`
   `=(6/7)(1-8^-lambda)+8^-lambda F_(s-lambda)`,
   with `F_0=1` by the terminal zero-equation convention and `F_m=3/4+2^-(m+2)` for `m>=1`.

## Exact total formula

Weights among uniform `u in B_(s+1)` are:

- `w0=1/2` for `ell=0`;
- `w_ell=2^-(ell+1)` for `1<=ell<s`;
- `w_s=w_zero=2^-(s+1)` for the single exact-valuation-`s` element and for zero.

Thus
`rho(s)= (1/2)H(s+1)`
` + sum_{ell=1}^{s-1} 2^-(ell+1) (1/2)P(ell-1,s)`
` + 2^-(s+1)(1/2)P(s-1,s)`
` + 2^-(s+1)(1/2)P(s,s)`.

A Fraction arithmetic implementation of this formula gives exactly the published rates:

| s | j | rho(s) |
|---:|---:|---|
| 1 | 0 | 19/32 |
| 2 | 1 | 267/512 |
| 3 | 2 | 3979/8192 |
| 4 | 3 | 61323/131072 |
| 5 | 4 | 962443/2097152 |
| 6 | 5 | 15249291/33554432 |

and predicts the next two:

- `j=6`, `s=7`: `242790283/536870912`
- `j=7`, `s=8`: `3875057547/8589934592`.

Most importantly, simplifying the recurrence yields exactly

`rho(s)=9/20 + 1/(7*2^(s-1)) + 1/(1120*16^(s-1))`,

which is the six-rung empirical law after substituting `j=s-1`.  Thus the recurrence is not merely a fit; it derives the constants structurally:

- `5` comes from the critical residue success probability `5/6`;
- `7` comes from the geometric series `sum 8^-g = 8/7` over the ideal valuation of two random linear coefficients;
- `20` comes from mixing the unit critical/linear branches;
- the `16^-j` term is a finite-length boundary correction.

## Proof obligations before theorem label

The following are still lemmas, despite exact agreement on all six known rungs:

1. Prove the uniform-increment parametrization and the one-dimensional kernel relation for all `s`.
2. Prove the finite norm-image count `|N(A)|=2^(L-1)+1` at output length `L` (with the correct effective input precision).
3. Prove the q-adic lifting lemma for the `g=0` critical residue case.
4. Prove the dominant-linear lifting/divisibility lemma for `g<lambda`.
5. Prove the exact precision-change statement for division by `q`, including the effective input-length/tail behavior.
6. Reconcile script/paper precision nomenclature.

## Machine-readable reproduction

Temporary census scripts used for the discovery were `/tmp/count_parameters.py` and `/tmp/critical_count.py`.  They must be moved into `experiments/` with fixed seeds/not applicable exhaustive enumeration before final submission.  Exhaustive confirmations:

- parameter triple acceptance ratios for `s=1,2,3`: `19/32`, `267/512`, `3979/8192`;
- critical-equation ratios after dividing out the constant obstruction: `7/8`, `13/16`, `25/32`;
- critical `g=0` conditional ratio: `5/6` at `s=1,2,3`;
- critical `g>=1` conditional ratios: `H(s)`, namely `1`, `3/4`, `5/8`.
