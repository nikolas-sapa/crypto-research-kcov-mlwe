# Higher-precision random-walk bounds for exact consistency

Status: exact machine-checked finite-group analysis. Independent audit requested before integrating this as a paper theorem.

Artifact:

```text
experiments/validate_residual_random_walk_ladder.py
results/residual_random_walk_ladder.json
results/residual_random_walk_ladder_log.txt
```

## Finite reduction

Work in `A_r=F2[t]/(t^r)`, with `sigma(t)=t/(1+t)` and `N(x)=x sigma(x)`. For a fixed precision `r`, define the xor closure of the norm image by

```text
C_r = {xor-sums of elements N(x): x in A_r}.
```

Because characteristic two makes addition coefficientwise xor, `C_r` is an `F2`-vector space. The artifact computes the following finite data.

| precision `r` | witness bits `k` | candidates | `\|C_r\|` | increments | support | rank | `\|H\|` | zero multiplicity |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 6 | 64 | 16 | 4096 | 297 | 13 | 8192 | 16 |
| 8 | 6 | 64 | 16 | 4096 | 297 | 13 | 8192 | 16 |
| 9 | 8 | 256 | 32 | 65536 | 2345 | 17 | 131072 | 64 |
| 10 | 8 | 256 | 32 | 65536 | 2345 | 17 | 131072 | 64 |

Here `k` is the least number of low `t`-adic coefficients determining `N(x)` at precision `r`. The artifact exhaustively verifies:

1. `N(x)` depends only on `x mod t^k`;
2. the low `k` coefficients of a product depend only on the low `k` coefficients of its factors;
3. every norm lies in the coordinate subspace `C_r`.

Consequently precision-`r` consistency depends only on `z,a_i,b_i mod t^k`. Each sample contributes one of `(2^k)^2` equally likely reduced increments. Lift multiplicities are equal, so reduced counting ratios are the exact precision-`r` probabilities.

## Residual random walk

For each reduced candidate `z`, define

```text
F_z=N(z)+sum_i N(b_i+a_i z)+E.
```

Every legitimate reduced covariance target is a sum of norms, hence lies in `C_r`. After fixing a linear coordinate isomorphism `C_r ≅ (F2)^d`, the vector of residuals is a finite xor random walk. Acceptance means that at least one coordinate `F_z` is zero.

The artifact uses one byte per coordinate as an implementation representation. The unused high bits are fixed zero, so this byte packing is an injective linear embedding and does not alter xor addition, subgroup rank, or zero coordinates.

At both precision seven and precision eight:

- the increments generate a subgroup `H` of order `8192`;
- the zero increment has multiplicity `16`, so the walk is lazy and aperiodic;
- every covariance-dependent initial state lies in `H`;
- exactly `3979` of the `8192` states have at least one zero coordinate.

At both precision nine and precision ten:

- the increments generate a subgroup `H` of order `131072`;
- the zero increment has multiplicity `64`, so the walk is lazy and aperiodic;
- every covariance-dependent initial state lies in `H`;
- exactly `61323` of the `131072` states have at least one zero coordinate.

Thus the limiting relaxation acceptance rates are uniform over all reduced covariance classes:

```text
precision 7/8:  3979/8192   ≈ 0.4857177734
precision 9/10: 61323/131072 ≈ 0.4678573608.
```

The one-sample chain rows were independently cross-checked by direct union enumeration for every covariance class and every analyzed precision. The artifact reports all such crosschecks passing.

## Resulting high-precision advantage bounds

Consistency at precision `n` implies consistency after reduction modulo any lower precision. Therefore these relaxation rates upper-bound exact random-branch acceptance.

For every power-of-two `n>=8`, under the same random-branch independence condition used in the precision-four theorem,

```text
limsup_m Pr_rand[D_exact accepts] <= 3979/8192,
liminf_m Adv(D_exact) >= 1 - 3979/8192 = 4213/8192 ≈ 0.5142822266.
```

For every power-of-two `n>=16`,

```text
limsup_m Pr_rand[D_exact accepts] <= 61323/131072,
liminf_m Adv(D_exact) >= 1 - 61323/131072 = 69749/131072 ≈ 0.5321426392.
```

The convergence is uniform over the finitely many reduced covariance classes. Hence the same bounds apply even if the covariance law varies with `m`, provided the reduced public vectors remain independent uniform conditioned on the covariance.

These are upper bounds on random acceptance through finite-precision relaxations. They are not claims that exact high-precision random acceptance equals the relaxation limit.

## Exact two-sample finite bounds

The same artifact exactly convolves the increment law for two samples.

At precision seven/eight, the maximum reduced-covariance-class random-pass rate is

```text
2299/4096 ≈ 0.5612792969.
```

Thus, for `m=2` and power-of-two `n>=8`, exact random acceptance is at most `2299/4096`, so

```text
Adv(D_exact) >= 1797/4096 ≈ 0.4387207031.
```

At precision nine/ten, the maximum is

```text
36107/65536 ≈ 0.5509490967.
```

Thus, for `m=2` and power-of-two `n>=16`, exact random acceptance is at most `36107/65536`, so

```text
Adv(D_exact) >= 29429/65536 ≈ 0.4490509033.
```

These improve the precision-four two-sample bound `21/32` for larger dimensions, but do not replace it at `n=4`, where reductions modulo `t^7` or `t^9` are unavailable.

## Validation output

The artifact reported:

```text
precision7_stationary_random_acceptance  = 3979/8192
precision7_stationary_advantage          = 4213/8192
precision9_stationary_random_acceptance  = 61323/131072
precision9_stationary_advantage          = 69749/131072
precision7_m2_maximum                    = 2299/4096
precision9_m2_maximum                    = 36107/65536
paired_precision_stationary_matches      = true
all_one_sample_crosschecks_pass          = true
```

## Remaining audit points

1. The finite increment enumerations are exact but large enough that independent replication is desirable.
2. The proof writeup must distinguish relaxation acceptance from exact high-precision acceptance.
3. The bounds are asymptotic in `m` at fixed precision, not a proof of the exact asymptotic random-pass rate of the full precision-`n` solver.
4. No key-recovery or witness-recovery consequence follows directly.

## 2026-12-09 extension: precision 11/12 and 13/14

The ladder was extended in `/Users/nikolassapalidis/scratch/kcov-next/ladder-11/`
(artifacts `ladder11_results.json`, `ladder13_results.json`,
`ladder14_results.json`, `crosscheck11_results.json`,
`chain_compare11_results.json`, `m2_convolution11_results.json`).

New validated rows:

| precision | k | closure | support | zero mult | rank | accepting | rate |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 11/12 | 10 | 64 | 18,729 | 256 | 21 | 962,443 / 2,097,152 | 0.4589285851 |
| 13/14 | 12 | 128 | 149,801 | 1,024 | 25 | 15,249,291 / 33,554,432 | 0.4544642866 |

Validation status:

- precision 11 vs 12 agree exactly; precision 13 vs 14 agree exactly;
- chain-vs-direct one-sample comparison passes in every covariance class at
  precision 11 and 12 (64 classes each);
- zero-increment multiplicity is positive at every rung (lazy/aperiodic walk);
- all covariance initial states lie in the generated subgroup;
- the precision-13/14 chain-vs-direct crosscheck is complete: direct union
  enumeration agrees exactly with the chain construction in every one of the
  128 covariance classes at precision 13, and the precision-14 enumeration
  reproduces the same increment law, subgroup, and stationary count exactly.
  The 13/14 row is therefore validated at the same standard as the earlier
  rungs.

The two-sample exact maximum at precision eleven is `572299/1048576`, computed
by exact integer Walsh-Hadamard xor-convolution over the generated subgroup.
The convolution machinery was cross-validated by exact agreement of the
one-sample convolution rows with direct union enumeration in every covariance
class. Hence for `n>=16` at `m=2` the advantage lower bound improves to
`476277/1048576 ~= 0.4542`.

At precision thirteen the same exact xor-convolution gives two-sample maximum

```text
9113483/16777216 ~= 0.5432059169,
```

again cross-validated by exact agreement of the one-sample convolution rows
with direct union enumeration in all 128 covariance classes. Hence for `n>=16`
at `m=2` the advantage lower bound improves to `7663733/16777216 ~= 0.4568`.
For comparison, the asymptotic advantage lower bound at this precision is
`18305141/33554432 ~= 0.5455`, so two samples already capture most of the
asymptotic relaxation effect.

## Exact relaxation-rate formula (conjecture)

Write the stationary relaxation acceptance at rung `j` as `rho_j`, where
`j=0` is precision four and `j>=1` is precision `2j+3` (equivalently `2j+4`,
which pairs). The six computed rungs fit the exact formula

```text
rho_j = 9/20 + 1/(7 * 2^j) + 1/(1120 * 16^j)
```

with zero residual at every rung:

| j | precision | exact rho | formula value |
|---:|---|---|---|
| 0 | 4 | 19/32 | 19/32 |
| 1 | 5/6 | 267/512 | 267/512 |
| 2 | 7/8 | 3979/8192 | 3979/8192 |
| 3 | 9/10 | 61323/131072 | 61323/131072 |
| 4 | 11/12 | 962443/2097152 | 962443/2097152 |
| 5 | 13/14 | 15249291/33554432 | 15249291/33554432 |

Equivalently, writing `eps_j = rho_j - 9/20`, the scaled residual
`eps_j * 7 * 2^j - 1` is exactly `1/(160 * 8^j)` at every computed rung.

Consequences if the formula persists:

1. the relaxation rates converge to exactly `9/20` geometrically;
2. the best asymptotic exact-consistency advantage provable purely through
   finite-precision relaxation is `11/20 = 0.55`;
3. the exact high-precision random acceptance could be lower still, so the
   true advantage may exceed `11/20`.

This is a machine-checked finite observation at six rungs, not a proof. The
appearance of `7` may be related to the inverse-limit norm stratification in
`notes/ASYMPTOTIC_CONSISTENCY_RATE.md` (unit-stratum rate `4/7`), but no
structural derivation is currently known. Proving or disproving the formula
is now the sharpest open problem in this direction.

A further arithmetic observation: writing `A_j` for the accepting count and
`S_j` for the increment support size, the recurrence residuals satisfy
`16 A_j - A_{j+1} = S_j - 4` exactly at rungs `j=1..4`. No explanation is
known.
