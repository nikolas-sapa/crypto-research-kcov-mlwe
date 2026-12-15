# Realistic/nonuniform noise posterior analysis

Date: 2026-12-15. Artifact: `experiments/realistic_noise_posterior_exact.py`, `results/realistic_noise_posterior_exact.json`.

## Scope control

This is an exact exhaustive Bayes calculation at `n=4,m=1` over all `4096` triples `(a,s,e)` in the mod-2 HNF rank-one game. It is not Monte Carlo, not an efficient attack, and not a full-size realistic encryption experiment. "Noise" means iid Bernoulli parity bits with specified `p_odd`; this models the parity law induced by narrow integer noise, not the full integer distribution.

The calculation separates:

1. exact algebraic support: secrets consistent with `(a,b,E)`;
2. posterior statistical inference: prior-weighted distribution over that support;
3. covariance-erased control: posterior from `(a,b)` alone.

There were zero true-secret support failures and zero mismatches between posterior support and brute-force algebraic consistency support in every row.

## Exact results

| p_odd | posterior entropy | MAP exact-secret prob. | true-tail mass | erased entropy | erased MAP |
|---:|---:|---:|---:|---:|---:|
| 1/2 | 2.8750 | 0.1484 | 0.2500 | 4.0000 | 0.0625 |
| 1/4 | 1.7300 | 0.5065 | 0.6127 | 2.6342 | 0.3950 |
| 1/10 | 0.5486 | 0.8108 | 0.9058 | 0.8796 | 0.7710 |
| 2/3 | 2.3264 | 0.3600 | 0.4309 | 3.3828 | 0.2385 |
| 0.212901562805201 | 1.4314 | 0.5786 | 0.6961 | 2.2257 | 0.4795 |

"True-tail mass" is posterior mass of the true secret normalized within its four-element tail-translation coset. Uniform indistinguishability baseline is `1/4`.

## Interpretation

1. The `p=1/2` negative control is exact: every tail translate has mass `1/4`, confirming the proved tail-translation indistinguishability in the uniform-bit toy model.
2. Nonuniform noise reweights tail cosets strongly. At Gaussian-like parity bias `p=0.212901562805201`, true-tail mass is about `0.696`; at `p=0.1`, about `0.906`.
3. Much of the total secret information is already present in `(a,b)` for narrow noise. The covariance hint still reduces entropy substantially: at Gaussian-like parity bias, mean posterior entropy drops from `2.2257` bits without covariance to `1.4314` bits with covariance, and exact-secret MAP probability rises from `0.4795` to `0.5786`.
4. Exact algebraic leakage by itself remains distribution-independent partial consistency leakage. The large narrow-noise effects are posterior statistical inference, not algebraic recovery and not key recovery.
5. Tail translation is not an information-theoretic hiding symmetry once the noise prior is nonuniform. This does not contradict the proved affine rank cap: the cap constrains exact common linear functionals of witness sets, while Bayesian inference can still rank tail translates by prior probability.

## Negative controls and limitations

- Uniform-bit control passes exactly (`tail mass=0.25`).
- Covariance-erased rows isolate the incremental value of covariance.
- No endpoints `p=0` or `p=1` are used; degenerate priors have a different support semantics.
- `n=4` is too small for asymptotic scaling claims. The correct use of this artifact is as a controlled proof of mechanism: nonuniform priors reweight algebraically indistinguishable tail cosets.
- No claim is made about standardized schemes, full encryption attacks, or key recovery at production dimensions.
