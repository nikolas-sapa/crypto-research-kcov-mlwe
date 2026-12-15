# Hostile verification memo: inverse-limit invariance theorem

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-proof-20261216`.
Target: `notes/kcov3/INVERSE_LIMIT_INVARIANCE_PROOF.md`.
Artifact: `results/invariance_proof_verification.json` (`all_pass: true`).

This memo attacks the load-bearing steps before the result is called a theorem. The
review specifically checks whether the old unit-scaling gap was actually closed or only
renamed.

## Verdict table

| claim | verdict | reason |
|---|---|---|
| q-adic precision `L` equals `A/t^(2L)` | accepted | `q=t^2/(1+t)` gives `(q^L)=(t^(2L))`; finite harness agrees through checked rows |
| norm draw valuation and digit law | accepted | Theorem U / U-prime plus norm-image count |
| sum of two norm draws: valuation and critical-bit fairness | accepted | exact geometric split; direct exact enumeration agrees |
| unit-H finite closed form `u_L` | accepted | case table evaluated exactly; matches enumeration `L=2..6` |
| nonunit reduction (10) | accepted | direct substitution `z=A^-1 u` and division by `C` |
| unit-scaling identity (18) | accepted | polarization with `q^(lambda-1)c` leaves norm unit `1+q^(s+2)V` |
| restricted norm law `Z_mu` | accepted | three nonzero constant pairs give valuation `0` with probability `2/3` and `1` with probability `1/3` |
| `K_d^(s)` closed form (21) | accepted | exact sum of (5) with acceptance rule (20) |
| recursion (22) and closed form `P_s` | accepted | direct substitution; contraction coefficient at most `1/8` gives uniqueness |
| corrected constants `4/7, 3923/8680, 1269/2480` | accepted as theorem | follows from (9), (25), (27), (28) |
| old nonunit and total constants `9/20, 143/280` | refuted as inverse-limit values | exact differences `17/8680` and `17/17360`; still valid relaxation constants |
| convergence rate `O(2^-L)` | accepted with caveat | unit exact; nonunit boundary-tail bound plus contraction; exact finite nonunit closed form not derived |

## Line-by-line attack

### 1. Precision correspondence

The proof is stated in q-adic precision `L`, not t-adic precision `K`. In the completed
ring, `q=t^2/(1+t)` is a unit times `t^2`, so `(q^L)=(t^(2L))`. Thus
`A_L=O_L+O_L t` is isomorphic to `F_2[t]/t^(2L)`. The finite t-adic harness computes the
same ring at `K=2L`. Paired rows `K=2L-1` and `K=2L` agree through the checked range; the
proof does not require a general pairing-law theorem.

### 2. Unit-stratum finite formula

The reduction `W=N(b)+H(N(s)+N(e))` is exact when `H` is a unit. The case table accounts
for both zero boundaries, unequal valuations, and equal-valuation cancellation. The
closed form (9) was checked against exact weighted enumeration at `L=2,3,4,5,6` with
zero mismatches. The exact residual is `2^-L - 1/(7*2^(3L-2))`, so the unit rate is
`O(2^-L)` and its limit is `4/7`.


### 2a. Independent correction to the unit-stratum scrambling sentence

The first version of the proof text attributed the fairness of the critical bit of `HX`
to a fairness property of the degree-one coefficient of `H` itself. That justification is
not needed and is not the correct mechanism. The load-bearing fact is instead that the
sum `X=N(s)+N(e)` already has fair normalized degree-one bit; multiplication by any fixed
unit `H` xor's only the deterministic degree-one bit of `H` into that fair input bit.
Lemma M preserves the high digits. The proof text has been corrected accordingly. This
does not change the finite formula or the verification artifact.

### 3. Nonunit reduction

Equation (10) is obtained by `z=A^-1 u`, multiplying the residual by `C=N(A)`, and
dividing by `C`. The polarization term becomes `q L_B(u)`, the norm term becomes
`Q(u)/C`, and the quotient coefficient is `R=H/C=q^2 V`. The map
`c -> c/(1+q^2 c)` is a triangular bijection of `O`, so `V` is uniform and independent
of `(B,E)`. No fresh-uniform assumption on a deep quotient is used.

### 4. The unit-scaling step

This is the step the previous repair left open. In (17), multiplying by `V^-1` and
setting `c=V^-1 b` gives a coefficient `1` on `Q(u)` and a coefficient `V` on the
correlated norm term. Polarization with `q^(lambda-1)c` subtracts
`q^(2lambda-2)N(c)` and leaves

```text
q^(2lambda-2) (1 + q^(s+2) V) N(c).
```

Because `s+2 >= 2`, the factor `1+q^(s+2)V` is a norm unit. Multiplying `c` by a unit
norm preimage produces a restricted norm draw with the same law for every fixed `V`.
Thus the unit scaling is removed exactly, not averaged heuristically.

### 5. Restricted norm draw

For `c` conditioned on `mu(c)=0`, the constant pair `(c0(0),c1(0))` is one of three
nonzero pairs with equal probability. Since `N(c)(0)=c0(0)`, valuation `0` occurs for
the two pairs with `c0(0)=1` and valuation `1` for the pair `(0,1)`. Direct exact
enumeration at `L=4..8` confirms that the next high-digit pairs are uniform in both
strata. Hence `Z_mu` has valuation law `(2/3,1/3)`, critical bit zero, and uniform high
digits.

### 6. Formula for `K_d^(s)` and recursion

The acceptance rule (20) has only three cases: fair critical bit when `W<=M`, forced
failure when `W=M+1`, and forced success when `W>=M+2`. Summing the exact law (5) gives
(21). The direct exact sums and closed form agree for `s,d in {0,1,2,3}`. The recursion
(22) sums the three disjoint `mu` cases: `mu=0`, unit `V` with `mu>=1`, and nonunit `V`
with `mu>=1`. In the last branch, division by `q` gives exactly `G_(s+1)` after summing
the geometric `lambda` weights. The coefficient of `P_(s+1)` is at most `1/8`, so the
bounded solution is unique. Exact substitution confirms (25).

### 7. Finite data and model discrimination

The finite nonunit sequence was computed independently in the original `(H,y,D)` model
by `experiments/invariance_nonunit_exact.c`. At `L=4,5,6` the residuals from `3923/8680`
are `0.0034247754, 0.0017100690, 0.0008553980` with ratio `1.99915`. The residuals from
`9/20` do not halve: `0.0053833008, 0.0036685944, 0.0028139234`. This is independent
exact evidence against carrying over the old constant.

## Residual caveats

1. The exact finite nonunit formula in `L` was not derived. The proof proves the limit
   and the `O(2^-L)` order; exact rows `L=4,5,6` test the rate. The constant in the
   `O(2^-L)` bound is not optimized.
2. The pairing `K=2L-1` and `K=2L` remains an empirical precision-pairing observation in
   the harness range. The theorem is stated for q-adic precision `L` and does not rely on
   proving that pairing law.
3. The result is for `m=1`, rank one, uniform-bit model only. No joint `(n,m)` claim is
   made.

## Bottom line

No load-bearing gap remains in the `m=1` inverse-limit proof. The unit stratum is `4/7`;
the nonunit stratum is `3923/8680`; the total is `1269/2480`. The old candidates `9/20`
and `143/280` are refuted as inverse-limit values, while remaining valid relaxation
constants.
