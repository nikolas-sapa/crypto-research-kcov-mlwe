# Inverse-limit invariance: exact unit scaling and corrected constants

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-proof-20261216`.
Artifacts: `experiments/verify_invariance_proof.py`, `experiments/invariance_nonunit_exact.c`,
`results/invariance_proof_verification.json` (`all_pass: true`).
Hostile memo: `INVERSE_LIMIT_INVARIANCE_HOSTILE_VERIFICATION.md`.

## 1. Result

In the rank-one uniform-bit model at sample count `m=1`, with precision growing:

```text
unit-H stratum:       u_infty = 4/7 = 0.571428571428...
nonunit-H stratum:    a_infty = 3923/8680 = 0.4519585253456221...
total acceptance:     r_infty = 1269/2480 = 0.5116935483870968...
```

These supersede the candidate values `a_infty = 9/20` and `r_infty = 143/280`.
The exact differences are

```text
3923/8680 - 9/20    = 17/8680  = 0.0019585253456221...
1269/2480 - 143/280 = 17/17360 = 0.0009792626728111...
```

The unit-stratum value `4/7` is unchanged. The proof below closes the previously open
unit-scaling step in the nonunit hard core and uses only exact finite algebra, the proved
norm-digit uniformity theorem, and exact probability.

The unit stratum also has an exact finite-precision closed form at q-adic precision `L`:

```text
u_L = 4/7 + 2^-L - 1/(7 * 2^(3L-2)).
```

Thus its error is `O(2^-L)` per q-adic digit-pair. The nonunit finite sequence is also
`O(2^-L)`; exact rows at `L=4,5,6` have residuals from `3923/8680` equal to
`0.0034247754`, `0.0017100690`, `0.0008553980`, with ratio `1.99915`.

## 2. Ring, norm, and precision convention

Let `O = F_2[[q]]`, let `A = O + O t` with `t^2 = q t + q`, and let
`sigma(t) = t/(1+t)`. Then `q = t sigma(t)` and

```text
N(a0 + a1 t) = (a0 + a1 t) sigma(a0 + a1 t)
             = a0^2 + q a0 a1 + q a1^2 =: Q(a0,a1).
```

The involution fixes `O`, so `N(A) subset O`. The finite norm-image lemma gives

```text
N(A) = {0} union bigcup_{j>=0} q^j (1 + q^2 O).                    (1)
```

Membership in `N(A)` therefore depends only on `v_q(z)` and on the coefficient of
`q^(v_q(z)+1)`, the critical bit. At q-adic precision `L` write
`O_L = F_2[q]/q^L`, `A_L = O_L + O_L t`. Since `q = t^2/(1+t)`, the ideals satisfy
`(q^L) = (t^(2L))`, so `A_L` is the same ring as `F_2[t]/t^(2L)`. The exact t-adic
harness uses `K=2L`; the paired rows `K=2L-1` and `K=2L` agree through the checked range.

## 3. Exact distribution lemmas

### Lemma 3.1 (norm draws)

For `X` uniform in `A`, the nonzero norm draw `N(X)` satisfies

```text
P(v_q(N(X)) = j) = 2^-(j+1),   j >= 0.                            (2)
```

Conditional on `v_q(N(X)) = j`, the critical bit at `q^(j+1)` is zero and all digits at
positions `j+2` and higher are jointly uniform. This is Theorem U / Theorem U-prime. In
particular, conditional on its valuation, a norm draw is uniform over the finite set
`q^j(1+q^2 O)` modulo the current precision.

### Lemma 3.2 (sum of two norm draws)

Let `E = X + Y` with `X,Y` independent norm draws. Then

```text
P(v_q(E)=0) = 1/2,   P(v_q(E)=1) = 1/8,
P(v_q(E)=m) = 2^-m - (3/2) 4^-m,   m >= 2.                         (3)
```

Consequently, for `t >= 2`,

```text
r_t := P(v_q(E) >= t) = (2^t - 1) / 2^(2t-1).                      (4)
```

For every `m >= 2`, conditional on `v_q(E)=m`, the critical bit of `E` is fair and all
higher digits are uniform. To see fairness, split according to the two input valuations.
If the minimum is attained once, the other valuation is `m+1` or at least `m+2` with
equal geometric probability, giving critical bit `1` or `0` equally often. If the two
input valuations are equal, the leading terms cancel and the first nonzero digit of the
sum of two independent uniform high-digit strings is followed by an independent fair bit.

This also proves that for `t >= 2` and every `w >= 0`,

```text
P(v_q(E/q^t)=w | v_q(E)>=t)
  = 2^-(w+1) [1 - (3/2) 2^-(t+w)] / (1 - 2^-t),                   (5)
```

and that `E/q^t`, conditional on its valuation, is uniform over that valuation stratum.

### Lemma 3.3 (unit scaling is measure preserving)

Let `U` be a uniform unit of `O`, independent of `Z`. If `Z` is uniform over each
valuation stratum separately, then `U Z` has the same law as `Z` and is independent of
`U` in the sense that conditional on every fixed `U=u`, `uZ` has the law of `Z`.
Indeed, multiplication by a fixed unit is a bijection of every valuation stratum, and the
stratum `q^m O^*` is homogeneous under the unit group.

For `r >= 2`, every `1 + q^r u` lies in `1 + q^2 O` and hence is a norm unit by (1).
If `c` is uniform in `A`, then `(1+q^r u)N(c) = N(wc)` for a fixed unit `w` depending on
`u`, and `wc` is again uniform in `A`.

### Lemma 3.4 (unit-pair restricted norm draw)

Let `c` be uniform in `A` conditioned on `mu(c) := min(v_q(c0),v_q(c1)) = 0`. Then the
constant pairs `(c0(0),c1(0))` take the three nonzero values with equal probability
`1/3`. Since the constant term of `N(c)` is `c0(0)`,

```text
P(v_q(N(c))=0 | mu(c)=0) = 2/3,
P(v_q(N(c))=1 | mu(c)=0) = 1/3.                                    (6)
```

Conditional on either valuation, the critical bit is zero and the high digits are
uniform. Denote this restricted norm draw by `Z_mu`.

## 4. Unit-H stratum: exact finite formula and limit

Condition on `H = 1 + N(A)` being a unit, equivalently `N(A)` has zero constant
q-coordinate. Put `X = N(s)+N(e)`. Completing the square in the residual equation gives
the exact finite reduction

```text
accept  <=>  W := N(b) + H X  belongs to N(A_L).                    (7)
```

Here `b,s,e,A` are independent uniform. Conditional on the fixed unit `H`, `HX` has
valuation law equal to that of `X` and is high-scrambled with fair critical bit. Indeed,
the sum `X` already has fair normalized degree-one bit by the deep critical-bit balance
argument; multiplication by the fixed unit `H` merely xor's the deterministic degree-one
bit of `H` into that fair bit, while Lemma M preserves high-digit uniformity. No fairness
or uniformity assumption about the low bits of `H` itself is used.
Write `J = v_q(N(b))` and `I = v_q(HX)`, with zero encoded by valuation `L`.

The exact finite laws are

```text
P(J=j) = 2^-(j+1)  (0 <= j < L),     P(J=L) = 2^-L,
P(I=0) = 1/2, P(I=1) = 1/8,
P(I=i) = 2^-i - (3/2)4^-i  (2 <= i < L),
P(I=L) = r_L.                                                       (8)
```

The case analysis for `W=N(b)+HX` is:

| case | acceptance condition |
|---|---|
| `J=L` (`N(b)=0`) | `I <= L-2`: `1/2`; `I=L-1` or `I=L`: `1` |
| `I=L` (`HX=0`) | always `1` |
| `J<I<L` | accept iff `I >= J+2` |
| `I<J<L` | `1/2` |
| `J=I=j <= L-2` | `1/2 + 2^-(L-j-1)` |
| `J=I=L-1` | `1` |

The equal-valuation row follows by cancelling the leading `1` and exposing either the
fair critical bit or the finite top-digit boundary. Substituting (8) into the table and
summing the resulting geometric series gives the exact closed form

```text
u_L = 4/7 + 2^-L - 1/(7 * 2^(3L-2)).                               (9)
```

Hence `u_L -> 4/7` with exact error `2^-L + O(8^-L)`. The verifier checks (9) against
exact weighted enumeration for `L=2,...,6`; all rows match.

## 5. Nonunit-H stratum: unit scaling and the exact recursion

Now condition on `H` being nonunit. Then `A` is a unit of `A`, `C=N(A)` is a unit norm,
and `H=1+C`. Substituting `z=A^-1 u`, multiplying the residual equation by `C`, and
dividing by `C` gives the exact equation

```text
R Q(u) + q L_B(u) = E + N(B),                                      (10)
```

where `B=b0+b1 t` is uniform in `A`, `L_B(u)=b1 u0+b0 u1`,
`E=N(s)+N(e)` is a sum of two independent norm draws, and
`R=H/C = q^2 V` with `V=c/(1+q^2 c)` uniform in `O` and independent of `(B,E)`.

### 5.1 Shallow part

Let `lambda = min(v_q(b0),v_q(b1))`. If `lambda=0` (probability `3/4`), the linear term
`q L_B(u)` has a nonzero constant coefficient vector and solves the equation
coefficientwise from degree `1` upward, while `q^2 V Q(u)` only enters at degree `2` and
higher with strictly lower-index variables. Thus (10) is solvable iff
`v_q(E+N(B)) >= 1`. The constant term of `E` is the xor of two independent fair norm
constants, so this has probability exactly `1/2`, independent of `B`. The contribution is

```text
(3/4)(1/2) = 3/8.                                                  (11)
```

### 5.2 Deep part and the parameterized equation

If `lambda >= 1` (probability `1/4`), write `B=qC`. Then `N(B)=q^2 N(C)` and
`L_B=q L_C`. Equation (10) requires `v_q(E) >= 2`, which has probability `r_2=3/8`.
After division by `q^2` it becomes

```text
V Q(u) + L_C(u) = X_0 + N(C),     X_0 = E/q^2 | v_q(E)>=2.         (12)
```

More generally define `G_s` for `s >= 0` as

```text
V Q(u) + L_C(u) = X_s + q^s N(C),   X_s = E/q^(s+2) | v_q(E)>=s+2, (13)
```

with `V` uniform in `O`, `C` uniform in `A`, and `X_s` independent of `(V,C)`. Let `P_s`
be the solvability probability of `G_s`. The deep contribution to the nonunit limit is

```text
a_infty = 3/8 + (1/4)(3/8) P_0 = 3/8 + (3/32) P_0.                 (14)
```

### 5.3 Decomposition of `G_s`

Let `mu = v_q(C) = min(v_q(C0),v_q(C1))`. Let `a_s = P([q^0]X_s=1)` and
`q_s = P(v_q(X_s)>=1)`. From (4) and (5),

```text
a_s = P(v_q(E)=s+2 | v_q(E)>=s+2)
    = (2^(s+3)-3) / [4(2^(s+2)-1)],
q_s = r_(s+3)/r_(s+2)
    = (2^(s+3)-1) / [4(2^(s+2)-1)].                                 (15)
```

For `mu=0` (probability `3/4`), the degree-zero equation has coefficient vector
`(V0+C1(0), C0(0))`. The only critical pattern is `C0(0)=0, C1(0)=1, V0=1`, where
solvability requires `[q^0]X_s=0`; all other patterns are always solvable at degree zero
and lift triangularly. The contribution of `mu=0` is therefore

```text
3/4 - a_s/8.                                                       (16)
```

For `mu=lambda >= 1`, write `C=q^lambda b` with `b` uniform conditioned on
`mu(b)=0`; this event has probability `(3/4)4^-lambda`. Equation `G_s` becomes

```text
V Q(u) + q^lambda L_b(u) = X_s + q^(s+2lambda) N(b).               (17)
```

#### Unit `V` branch

If `V` is a unit (conditional probability `1/2`), multiply (17) by `V^-1` and set
`c=V^-1 b`. Then `c` is still uniform conditioned on `mu(c)=0`, and

```text
Q(u) + q^lambda L_c(u)
  = V^-1 X_s + q^(s+2lambda) V N(c).
```

Use polarization with `q^(lambda-1)c`:

```text
Q(u + q^(lambda-1)c)
  = Q(u) + q^(2lambda-2) N(c) + q^lambda L_c(u).
```

The equation is equivalent to

```text
Q(w) = V^-1 X_s + q^(2lambda-2) (1 + q^(s+2) V) N(c).              (18)
```

The factor `1+q^(s+2)V` is `1 mod q^2`, hence a norm unit. By Lemma 3.3,
`(1+q^(s+2)V)N(c)` has the law of the restricted norm draw `Z_mu` and is independent of
`V^-1 X_s`. By Lemma 3.3, `V^-1 X_s` has the same valuation-stratified law as `X_s`.
Thus the unit-`V` branch has probability

```text
K_d^(s) := P(X_s + q^(2d) Z_mu in N(A)),   d = lambda-1.           (19)
```

#### Exact evaluation of `K_d^(s)`

Let `W=v_q(X_s)`, with law (5) for `t=s+2`. Let `J=v_q(Z_mu) in {0,1}` with
`P(J=0)=2/3`, `P(J=1)=1/3`, and put `M=2d+J`. Conditional on `(W,M)`, membership in
`N(A)` is:

```text
W <= M: 1/2,     W = M+1: 0,     W >= M+2: 1.                       (20)
```

The first case has fair critical bit; the middle case puts the norm term leading `1`
in the critical position; the last case is dominated by the norm draw with critical bit
zero. Summing (5) with (20), using (4) for the tail, gives

```text
K_d^(s) = 1/2 + 3 / [4^(2d+3) (2^(s+2)-1)].                         (21)
```

In particular `K_0^(0)=33/64`; this differs from the unrestricted-norm value `43/84`, a
useful negative control.

#### Nonunit `V` branch

If `V=qV-prime` (conditional probability `1/2`), equation (17) has both variable terms
divisible by `q`. Solvability requires `v_q(X_s)>=1`, probability `q_s`. After division
by `q`, using `X_s/q = X_(s+1)` and `C/q=q^(lambda-1)b`, the resulting equation is
exactly `G_(s+1)`. Its conditional pass probability is `P_(s+1)`, independent of
`lambda`. The summed weight over `lambda>=1` is `1/4`, so this branch contributes
`(1/8) q_s P_(s+1)` to `P_s`.

Combining (16), the unit-`V` branch, and the nonunit-`V` branch gives

```text
P_s = 3/4 - a_s/8 + (1/2) M_s + (1/8) q_s P_(s+1),                  (22)
```

where, from (21) and `P(mu=lambda)=(3/4)4^-lambda`,

```text
M_s := (3/4) sum_{d>=0} 4^-(d+1) K_d^(s)
     = 1/8 + 1 / [112(2^(s+2)-1)].                                  (23)
```

### 5.4 Closed-form solution of the recursion

Substituting (15) and (23) into (22) gives

```text
P_s = (21 T - 20)/(28(T-1)) + (2T-1)/(32(T-1)) P_(s+1),
T = 2^(s+2).                                                        (24)
```

The coefficient of `P_(s+1)` is at most `1/8`, so (24) has a unique bounded solution.
Direct substitution verifies the closed form

```text
P_s = 4/5 + 68 / [1085(2^(s+2)-1)].                                 (25)
```

In particular

```text
P_0 = 4/5 + 68/(1085*3) = 2672/3255.                                (26)
```

Substituting into (14):

```text
a_infty = 3/8 + (3/32)(2672/3255) = 3923/8680.                      (27)
```

The unit and nonunit strata each have probability `1/2`, so

```text
r_infty = (1/2)(4/7) + (1/2)(3923/8680) = 1269/2480.                (28)
```

## 6. Convergence rate and exact checks

The finite unit formula (9) is exact and has error `2^-L + O(8^-L)`. For the nonunit
stratum, truncating at q-adic precision `L` changes the laws in Section 5 only on the
boundary events `v_q(E)>=L` (mass `2^-L`), `v_q(C)>=L` (mass `4^-L`), and the analogous
top-digit collision boundaries (mass `O(4^-L)`). The recursion coefficient in (24) is at
most `1/8`, so summing the perturbation over depths gives

```text
a_L = 3923/8680 + O(2^-L).                                          (29)
```

The exact finite nonunit rows at q-adic precision `L=4,5,6` are:

```text
L=4: 7461/16384       = 0.45538330078125, residual 0.003424775436
L=5: 237853/524288    = 0.45366859436035, residual 0.001710069015
L=6: 7596957/16777216 = 0.45281392335892, residual 0.000855398013
```

The last residual ratio is `1.99915`, matching the proved `O(2^-L)` rate and separating
`3923/8680` from `9/20` by more than three times the L=6 residual.

The verifier also checks, in exact rational arithmetic:

1. formula (9) against exact weighted enumeration for `L=2,...,6`;
2. formula (21) against direct summation for `s,d in {0,1,2,3}`;
3. recursion (24) with closed form (25) for `s=0,...,19`;
4. exact nonunit rows from `experiments/invariance_nonunit_exact.c` for `L=4,5,6`;
5. negative controls: `33/64 != 43/84`, `3923/8680 != 9/20`, `1269/2480 != 143/280`.

## 7. What changed in the old proof

The hostile audit correctly rejected the fresh-uniform deep quotient. The subsequent
valuation repair still left the hard-core coefficient `rho` unscaled. The decisive
identity is (18): after multiplying by `V^-1` and polarizing with `q^(lambda-1)c`, the
remaining norm coefficient is `1+q^(s+2)V`, which is a norm unit because `s+2 >= 2`.
This removes the unit-scaling obstruction without assuming any distribution on the deep
quotient. The only residual input is the exact norm-unit lemma (1), already proved.

The old constant `9/20` arises if one incorrectly replaces the restricted norm draw
`Z_mu` by an unrestricted norm draw in the hard-core calculation. The correct restricted
law has valuation only `0` or `1`, which raises the hard-core pass probability from
`43/84` to `33/64` at the first layer and shifts the inverse limit to `3923/8680`.

## 8. Boundaries

This proves the fixed-sample `m=1` inverse-limit acceptance in the rank-one uniform-bit
model. It does not address `m>=2`, joint `(n,m)` scaling, or any distribution-independent
statement. No key recovery, plaintext recovery, complete encryption attack, deployed or
standardized scheme impact, or contradiction of BJTW is implied. The unconditional
bounds and squeeze cap remain valid; the exact constants `9/20` and `143/280` are now
refuted as inverse-limit values, not merely unproved.
