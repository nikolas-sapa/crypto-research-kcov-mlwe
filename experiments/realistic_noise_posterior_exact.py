"""Exact small-dimension Bayesian posterior analysis for nonuniform mod-2 noise.

This is not an attack complexity claim.  It separates exact algebraic support
leakage from distribution-dependent posterior inference in the smallest
rank-one setting (n=4,m=1), where exhaustive enumeration is possible.

Controls:
  * p=1/2 must give exact tail indistinguishability;
  * covariance-erased posterior (a,b only) is reported separately;
  * every exact-positive secret must remain in the algebraic consistency support.
"""
import json
from fractions import Fraction
from math import log2
from pathlib import Path

N = 4
SIZE = 1 << N


def xmul(a, b, n=N):
    out = 0
    for i in range(n):
        if (a >> i) & 1:
            for j in range(n):
                if (b >> j) & 1:
                    out ^= 1 << ((i + j) % n)
    return out


def xconj(a, n=N):
    out = a & 1
    for i in range(1, n):
        out |= ((a >> i) & 1) << (n - i)
    return out


def xnorm(a, n=N):
    return xmul(a, xconj(a, n), n)


def bernoulli_weight(x, p):
    w = Fraction(1)
    for i in range(N):
        w *= p if (x >> i) & 1 else (1 - p)
    return w


def entropy_bits(probs):
    return -sum(float(x) * log2(float(x)) for x in probs if x)


def exact_consistent_secret_support(a, b, E):
    out = []
    for s in range(SIZE):
        e = b ^ xmul(a, s)
        if xnorm(s) ^ xnorm(e) == E:
            out.append(s)
    return out


def analyze(p):
    weights = [bernoulli_weight(x, p) for x in range(SIZE)]
    posterior_sums = {}
    posterior_cov_erased = {}
    instances = []
    aweight = Fraction(1, SIZE)
    for a in range(SIZE):
        for s0 in range(SIZE):
            for e0 in range(SIZE):
                b = xmul(a, s0) ^ e0
                E = xnorm(s0) ^ xnorm(e0)
                w = aweight * weights[s0] * weights[e0]
                key = (a, b, E)
                if key not in posterior_sums:
                    posterior_sums[key] = [Fraction(0) for _ in range(SIZE)]
                posterior_sums[key][s0] += aweight * weights[s0] * weights[e0]
                key2 = (a, b)
                if key2 not in posterior_cov_erased:
                    posterior_cov_erased[key2] = [Fraction(0) for _ in range(SIZE)]
                posterior_cov_erased[key2][s0] += aweight * weights[s0] * weights[e0]
                instances.append((w, a, b, E, s0))

    # Exact dyadic tail plane in X coordinates at n=4: t^2=X^2+1, t^3=all ones.
    tail = [0, 0b0101, 0b1111, 0b1010]

    agg = {
        "instances": Fraction(0),
        "posterior_entropy": Fraction(0),
        "prior_entropy": Fraction(N) * sum(-float(q) * log2(float(q)) for q in [p, 1-p] if q),
        "exact_secret_map_probability": Fraction(0),
        "expected_decodable_bits": Fraction(0),
        "support_secret_count": Fraction(0),
        "tail_actual_mass": Fraction(0),
        "tail_max_mass": Fraction(0),
        "tail_second_mass": Fraction(0),
        "tail_cosets_hit": Fraction(0),
        "true_secret_in_support_failures": 0,
        "posterior_support_mismatch_failures": 0,
    }
    erased = {"posterior_entropy": Fraction(0), "exact_secret_map_probability": Fraction(0)}

    for w, a, b, E, s0 in instances:
        raw = posterior_sums[(a, b, E)]
        total = sum(raw)
        post = [x / total for x in raw]
        support = {i for i, x in enumerate(post) if x}
        algebraic = set(exact_consistent_secret_support(a, b, E))
        if s0 not in support:
            agg["true_secret_in_support_failures"] += 1
        if support != algebraic:
            agg["posterior_support_mismatch_failures"] += 1

        agg["instances"] += w
        h = entropy_bits(post)
        agg["posterior_entropy"] += float(w) * h
        agg["exact_secret_map_probability"] += w * max(post)
        bit_score = 0.0
        for bit in range(N):
            p1 = float(sum(post[s] for s in range(SIZE) if (s >> bit) & 1))
            bit_score += max(p1, 1 - p1)
        agg["expected_decodable_bits"] += float(w) * bit_score
        agg["support_secret_count"] += w * len(support)

        coset_masses = sorted((float(post[s0 ^ d]) for d in tail), reverse=True)
        coset_total = sum(coset_masses)
        if coset_total:
            normalized = [x / coset_total for x in coset_masses]
            actual = float(post[s0]) / coset_total
        else:
            normalized = [0.0, 0.0, 0.0, 0.0]
            actual = 0.0
        agg["tail_actual_mass"] += float(w) * actual
        agg["tail_max_mass"] += float(w) * normalized[0]
        agg["tail_second_mass"] += float(w) * normalized[1]
        # Count distinct tail cosets in support by quotienting out translations.
        unseen = set(support)
        cc = 0
        while unseen:
            x = next(iter(unseen))
            cc += 1
            for d in tail:
                unseen.discard(x ^ d)
        agg["tail_cosets_hit"] += w * cc

        raw2 = posterior_cov_erased[(a, b)]
        total2 = sum(raw2)
        post2 = [x / total2 for x in raw2]
        erased["posterior_entropy"] += float(w) * entropy_bits(post2)
        erased["exact_secret_map_probability"] += w * max(post2)

    total_weight = agg.pop("instances")
    assert total_weight == 1
    out = {
        "n": N,
        "m": 1,
        "p_odd": str(p),
        "posterior_entropy_bits": agg["posterior_entropy"],
        "prior_entropy_bits": float(agg["prior_entropy"]),
        "exact_secret_map_probability": float(agg["exact_secret_map_probability"]),
        "expected_decodable_bits": float(agg["expected_decodable_bits"]),
        "mean_support_secret_count": float(agg["support_secret_count"]),
        "tail_actual_mass_within_true_coset": float(agg["tail_actual_mass"]),
        "tail_max_mass_within_true_coset": float(agg["tail_max_mass"]),
        "tail_second_mass_within_true_coset": float(agg["tail_second_mass"]),
        "mean_support_tail_cosets_hit": float(agg["tail_cosets_hit"]),
        "covariance_erased_posterior_entropy_bits": erased["posterior_entropy"],
        "covariance_erased_exact_secret_map_probability": float(erased["exact_secret_map_probability"]),
        "true_secret_in_support_failures": agg["true_secret_in_support_failures"],
        "posterior_support_mismatch_failures": agg["posterior_support_mismatch_failures"],
        "enumeration_instances": SIZE ** 3,
        "method": "exact exhaustive Bayes over all a,s,e; no Monte Carlo",
    }
    return out


def main():
    rows = [analyze(Fraction(1, 2)), analyze(Fraction(1, 4)), analyze(Fraction(1, 10)), analyze(Fraction(2, 3)), analyze(Fraction(212901562805201, 10**15))]
    path = Path("results/realistic_noise_posterior_exact.json")
    path.write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
