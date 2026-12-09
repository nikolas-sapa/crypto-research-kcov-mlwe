"""Bounded probe of nonlinear mod-2 information in rank-one transcripts.

Two tests are measured:
1. the order-three t^2 consistency equation for the Gram residual on a0=0;
2. exact norm-image membership of the same residual on the a0=0 branch.

The exact rows use the uniform-bit m=1 model and aggregate norm/covariance
multiplicities instead of enumerating all transcripts. Monte Carlo rows use the
original X-basis negacyclic representation to catch basis or modeling errors.
"""
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path
import random

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from norm_membership import norm_membership
from xcyclotomic import aug as xaug, xconj, xmul, xnorm


def bit_parity(x):
    return x.bit_count() & 1


def lowest_set_bit(x):
    return (x & -x).bit_length() - 1


def tmul(x, y, n):
    mask = (1 << n) - 1
    out = 0
    while x:
        low = x & -x
        i = low.bit_length() - 1
        out ^= (y << i) & mask
        x ^= low
    return out


def t_sigma_powers(n):
    sigma_t = ((1 << n) - 1) ^ 1
    powers = [1]
    for _ in range(1, n):
        powers.append(tmul(powers[-1], sigma_t, n))
    return powers


def tnorm_values(n):
    powers = t_sigma_powers(n)
    values = []
    for x in range(1 << n):
        sx = 0
        xx = x
        while xx:
            low = xx & -xx
            i = low.bit_length() - 1
            sx ^= powers[i]
            xx ^= low
        values.append(tmul(x, sx, n))
    return values


def xor_convolve(left, right):
    out = Counter()
    for x, cx in left.items():
        for y, cy in right.items():
            out[x ^ y] += cx * cy
    return out


def x_to_t_columns(n):
    columns = []
    power = 1
    one_plus_t = 3
    for _ in range(n):
        columns.append(power)
        power = tmul(power, one_plus_t, n)
    return columns


def apply_bit_columns(x, columns):
    out = 0
    while x:
        low = x & -x
        out ^= columns[low.bit_length() - 1]
        x ^= low
    return out


def probability_of_bit(dist, denominator, bit):
    return sum(count for value, count in dist.items() if (value >> bit) & 1) / denominator


def mask_probability(dist, denominator, mask):
    return sum(count for value, count in dist.items() if bit_parity(value & mask)) / denominator


def exact_uniform_model(n):
    values = tnorm_values(n)
    total = 1 << n
    norm_dist = Counter(values)
    covariance_dist = xor_convolve(norm_dist, norm_dist)
    h_dist = Counter(1 ^ values[a] for a in range(total) if not (a & 1))

    member = [norm_membership(w, n)[0] for w in range(total)]
    membership_mismatches = sum(
        member[w] != (w in norm_dist) for w in range(total)
    )

    random_w = Counter()
    pass_by_covariance = Counter()
    weight_by_covariance = Counter()
    denominator = 0
    for h, ch in h_dist.items():
        for e, ce in covariance_dist.items():
            he = tmul(h, e, n)
            he_weight = ch * ce
            for u, cu in norm_dist.items():
                w = he ^ u
                weight = he_weight * cu
                random_w[w] += weight
                denominator += weight
                weight_by_covariance[e] += weight
                pass_by_covariance[e] += weight * member[w]

    coefficient_rows = []
    for k in range(n):
        real_p = probability_of_bit(norm_dist, total, k)
        random_p = probability_of_bit(random_w, denominator, k)
        coefficient_rows.append({
            "coefficient": k,
            "real_probability_one": real_p,
            "random_probability_one": random_p,
            "absolute_difference": abs(real_p - random_p),
        })

    width = min(8, n)
    mask_rows = []
    for mask in range(1, 1 << width):
        real_p = mask_probability(norm_dist, total, mask)
        random_p = mask_probability(random_w, denominator, mask)
        mask_rows.append({
            "mask": mask,
            "real_probability_one": real_p,
            "random_probability_one": random_p,
            "absolute_difference": abs(real_p - random_p),
        })
    mask_rows.sort(key=lambda row: (-row["absolute_difference"], row["mask"]))

    valuation_rows = []
    for v in range(n + 1):
        mass_num = 0
        pass_num = 0
        for w, count in random_w.items():
            if (lowest_set_bit(w) if w else n) == v:
                mass_num += count
                pass_num += count * member[w]
        if mass_num:
            valuation_rows.append({
                "valuation": v,
                "random_mass": mass_num / denominator,
                "norm_membership_probability": pass_num / mass_num,
            })

    real_w_tv = 0.5 * sum(
        abs(norm_dist[w] / total - random_w[w] / denominator)
        for w in set(norm_dist) | set(random_w)
    )
    membership_pass = sum(
        count * member[w] for w, count in random_w.items()
    ) / denominator
    support_advantage = 1.0 - (0.25 + 0.5 * membership_pass)

    covariance_rows = []
    covariance_denominator = total * total
    for e, ce in covariance_dist.items():
        covariance_rows.append({
            "covariance": e,
            "covariance_probability": ce / covariance_denominator,
            "random_c0_norm_membership_probability": (
                pass_by_covariance[e] / weight_by_covariance[e]
            ),
        })
    covariance_rows.sort(
        key=lambda row: (-row["random_c0_norm_membership_probability"], row["covariance"])
    )
    nonzero_probabilities = [
        row["random_c0_norm_membership_probability"]
        for row in covariance_rows
        if row["covariance"] != 0
    ]
    covariance_sensitivity = {
        "zero_covariance_probability": pass_by_covariance[0] / weight_by_covariance[0],
        "max_attainable_probability": covariance_rows[0]["random_c0_norm_membership_probability"],
        "min_attainable_probability": covariance_rows[-1]["random_c0_norm_membership_probability"],
        "max_nonzero_attainable_probability": max(nonzero_probabilities),
        "top_accepting_covariances": covariance_rows[:8],
    }

    lowbit = None
    if n >= 4:
        e0_one = 0
        e0_zero_e2_zero = 0
        e0_zero_e2_one = 0
        for e, ce in covariance_dist.items():
            if e & 1:
                e0_one += ce
            elif (e >> 2) & 1:
                e0_zero_e2_one += ce
            else:
                e0_zero_e2_zero += ce
        lowbit_denominator = total * total
        p_e0_one = e0_one / lowbit_denominator
        p_e0_zero_e2_zero = e0_zero_e2_zero / lowbit_denominator
        p_e0_zero_e2_one = e0_zero_e2_one / lowbit_denominator
        c0_pass = (
            0.75 * p_e0_one
            + p_e0_zero_e2_zero
            + 0.5 * p_e0_zero_e2_one
        )
        random_accept = 0.25 + 0.5 * c0_pass
        lowbit = {
            "real_accept": 1.0,
            "random_accept": random_accept,
            "advantage": 1.0 - random_accept,
            "covariance_e0_one_probability": p_e0_one,
            "covariance_e0_zero_e2_zero_probability": p_e0_zero_e2_zero,
            "covariance_e0_zero_e2_one_probability": p_e0_zero_e2_one,
            "random_c0_consistency_probability": c0_pass,
            "zero_coefficient_variant": {
                "real_accept": 7 / 8,
                "random_accept": 17 / 32,
                "advantage": 11 / 32,
                "observed_real_accept": 0.5 + 0.5 * (1 - coefficient_rows[2]["real_probability_one"]),
                "observed_random_accept": 0.25 + 0.5 * (1 - coefficient_rows[2]["random_probability_one"]),
            },
        }
        lowbit["zero_coefficient_variant"]["observed_advantage"] = (
            lowbit["zero_coefficient_variant"]["observed_real_accept"]
            - lowbit["zero_coefficient_variant"]["observed_random_accept"]
        )

    return {
        "n": n,
        "membership_implementation_mismatches": membership_mismatches,
        "norm_image_size": len(norm_dist),
        "covariance_support_size": len(covariance_dist),
        "h_support_size": len(h_dist),
        "random_c0_norm_membership_probability": membership_pass,
        "norm_support_real_accept": 1.0,
        "norm_support_random_accept": 0.25 + 0.5 * membership_pass,
        "norm_support_advantage": support_advantage,
        "w_marginal_statistical_distance": real_w_tv,
        "covariance_sensitivity": covariance_sensitivity,
        "coefficient_rows": coefficient_rows,
        "top_low_linear_masks": mask_rows[:8],
        "valuation_rows": valuation_rows,
        "lowbit_branching_exact": lowbit,
    }


def direct_lowbit_trial(n, trials, seed):
    rng = random.Random(seed)
    columns = x_to_t_columns(n)
    out = {}
    for real in (True, False):
        accepts = 0
        for _ in range(trials):
            a = rng.getrandbits(n)
            s = rng.getrandbits(n)
            e = rng.getrandbits(n)
            covariance = xnorm(s, n) ^ xnorm(e, n)
            b = xmul(a, s, n) ^ e if real else rng.getrandbits(n)
            if xaug(a):
                accept = xaug(b) == xaug(covariance)
            else:
                h = 1 ^ xnorm(a, n)
                w = xmul(h, covariance, n) ^ xnorm(b, n)
                at = apply_bit_columns(a, columns)
                bt = apply_bit_columns(b, columns)
                et = apply_bit_columns(covariance, columns)
                wt = apply_bit_columns(w, columns)
                recovered_s0 = (bt ^ et) & 1
                w2 = (wt >> 2) & 1
                if recovered_s0:
                    accept = w2 == 0
                else:
                    b0 = bt & 1
                    b1 = (bt >> 1) & 1
                    a1 = (at >> 1) & 1
                    e2 = (et >> 2) & 1
                    predicted = e2 ^ (b1 & (1 ^ b0)) ^ (a1 & b0)
                    accept = w2 == predicted
            accepts += accept
        out["real" if real else "random"] = accepts / trials
    out["advantage"] = out["real"] - out["random"]
    return out


def norm_membership_trial(n, trials, seed):
    rng = random.Random(seed)
    columns = x_to_t_columns(n)
    accepts = 0
    conditional_trials = 0
    attempts = 0
    started = time.time()
    while conditional_trials < trials:
        attempts += 1
        a = rng.getrandbits(n)
        if xaug(a):
            continue
        s = rng.getrandbits(n)
        e = rng.getrandbits(n)
        b = rng.getrandbits(n)
        covariance = xnorm(s, n) ^ xnorm(e, n)
        h = 1 ^ xnorm(a, n)
        w = xmul(h, covariance, n) ^ xnorm(b, n)
        wt = apply_bit_columns(w, columns)
        accepts += norm_membership(wt, n)[0]
        conditional_trials += 1
    p = accepts / trials
    standard_error = math.sqrt(p * (1 - p) / trials)
    return {
        "n": n,
        "conditional_c0_trials": trials,
        "raw_attempts": attempts,
        "random_c0_norm_membership_probability": p,
        "standard_error": standard_error,
        "norm_support_real_accept": 1.0,
        "norm_support_random_accept": 0.25 + 0.5 * p,
        "norm_support_advantage": 0.75 - 0.5 * p,
        "seconds": time.time() - started,
    }


def residual_identity_checks(n, trials, seed):
    rng = random.Random(seed)
    failures = 0
    for _ in range(trials):
        a = rng.getrandbits(n)
        s = rng.getrandbits(n)
        e = rng.getrandbits(n)
        covariance = xnorm(s, n) ^ xnorm(e, n)
        b = xmul(a, s, n) ^ e
        h = 1 ^ xnorm(a, n)
        w = xmul(h, covariance, n) ^ xnorm(b, n)
        z = s ^ xmul(xconj(a, n), e, n)
        failures += w != xnorm(z, n)
    return {"n": n, "trials": trials, "failures": failures}


def adversarial_lowbit_trial(n, trials, seed):
    rng = random.Random(seed)
    columns = x_to_t_columns(n)
    consistency = {}
    zero_coefficient = {}
    for real in (True, False):
        consistency_accepts = 0
        zero_accepts = 0
        for _ in range(trials):
            a = rng.getrandbits(n)
            s = 3
            e = 0
            covariance = xnorm(s, n)
            b = xmul(a, s, n) if real else rng.getrandbits(n)
            if xaug(a):
                consistency_accept = zero_accept = xaug(b) == xaug(covariance)
            else:
                h = 1 ^ xnorm(a, n)
                w = xmul(h, covariance, n) ^ xnorm(b, n)
                at = apply_bit_columns(a, columns)
                bt = apply_bit_columns(b, columns)
                et = apply_bit_columns(covariance, columns)
                wt = apply_bit_columns(w, columns)
                w2 = (wt >> 2) & 1
                zero_accept = w2 == 0
                recovered_s0 = (bt ^ et) & 1
                if recovered_s0:
                    consistency_accept = w2 == 0
                else:
                    b0 = bt & 1
                    b1 = (bt >> 1) & 1
                    a1 = (at >> 1) & 1
                    e2 = (et >> 2) & 1
                    predicted = e2 ^ (b1 & (1 ^ b0)) ^ (a1 & b0)
                    consistency_accept = w2 == predicted
            consistency_accepts += consistency_accept
            zero_accepts += zero_accept
        key = "real" if real else "random"
        consistency[key] = consistency_accepts / trials
        zero_coefficient[key] = zero_accepts / trials
    consistency["advantage"] = consistency["real"] - consistency["random"]
    zero_coefficient["advantage"] = zero_coefficient["real"] - zero_coefficient["random"]
    return {
        "consistency_variant": consistency,
        "zero_coefficient_variant": zero_coefficient,
    }


def main():
    started = time.time()
    lines = []
    result = {
        "model": "uniform-bit rank-one m=1 mod-2 test distribution",
        "seed_base": 20261209,
        "exact_dimensions": [1, 2, 4, 8, 16],
        "notes": [
            "t is X+1; coefficient 0 is augmentation at X=1.",
            "On a0=0 the norm-support test accepts iff W is in the norm image.",
            "The lowbit test uses the parity attack on a0=1 and an exact [t^2]W consistency equation on a0=0.",
        ],
    }
    try:
        import sympy
        result["sympy_version"] = sympy.__version__
    except ImportError:
        result["sympy_version"] = None

    result["residual_identity_checks"] = [
        residual_identity_checks(n, 2000, 20261209 + 17 * n)
        for n in [4, 8, 16, 32]
    ]
    lines.append(
        "residual identity random-check failures: "
        + ", ".join(
            "n={}:{}".format(row["n"], row["failures"])
            for row in result["residual_identity_checks"]
        )
    )

    exact_rows = []
    for n in result["exact_dimensions"]:
        row = exact_uniform_model(n)
        exact_rows.append(row)
        lines.append(
            "exact n={}: p0(norm)={:.15g}, support_adv={:.15g}, "
            "W_TV={:.15g}, mismatches={}".format(
                n,
                row["random_c0_norm_membership_probability"],
                row["norm_support_advantage"],
                row["w_marginal_statistical_distance"],
                row["membership_implementation_mismatches"],
            )
        )
        if n >= 4:
            lines.append(
                "  lowbit coefficient2: real P[1]={:.15g}, random P[1]={:.15g}, "
                "consistency advantage={:.15g}".format(
                    row["coefficient_rows"][2]["real_probability_one"],
                    row["coefficient_rows"][2]["random_probability_one"],
                    row["lowbit_branching_exact"]["advantage"],
                )
            )
    result["exact_uniform_rows"] = exact_rows

    lowbit_mc = []
    for n in [4, 8, 16, 32, 64]:
        row = {"n": n, "trials_per_branch": 20000, **direct_lowbit_trial(n, 20000, 20261209 + n)}
        lowbit_mc.append(row)
        lines.append(
            "lowbit MC n={}: real={:.6f}, random={:.6f}, advantage={:.6f}".format(
                n, row["real"], row["random"], row["advantage"]
            )
        )
    result["lowbit_branching_monte_carlo"] = lowbit_mc

    support_mc = []
    for n, trials in [(32, 5000), (64, 3000), (128, 750)]:
        row = norm_membership_trial(n, trials, 20261209 + n)
        support_mc.append(row)
        lines.append(
            "norm MC n={}: c0 pass={:.6f} +/- {:.6f}, support_adv={:.6f}, "
            "seconds={:.3f}".format(
                n,
                row["random_c0_norm_membership_probability"],
                row["standard_error"],
                row["norm_support_advantage"],
                row["seconds"],
            )
        )
    result["norm_membership_monte_carlo"] = support_mc

    result["distribution_sensitivity"] = {
        "zero_covariance_norm_support": {
            "random_c0_membership_probability": 1.0,
            "random_accept": 0.75,
            "real_accept": 1.0,
            "advantage": 0.25,
            "reason": "W=N(b) when the public covariance is zero.",
        },
        "fixed_secret_t_zero_error_lowbit": {
            "description": "s=t=X+1 and e=0; separates the exact consistency test from the naive zero-coefficient variant",
            "predicted": {
                "consistency_variant": {"real_accept": 1.0, "random_accept": 0.5, "advantage": 0.5},
                "zero_coefficient_variant": {"real_accept": 0.5, "random_accept": 0.375, "advantage": 0.125},
            },
            "observed": adversarial_lowbit_trial(16, 20000, 20261209 + 999),
        },
    }
    lines.append(
        "sensitivity: zero covariance gives norm-support advantage 0.25; "
        "s=t,e=0 consistency advantage={:.6f}, zero-coefficient advantage={:.6f}".format(
            result["distribution_sensitivity"]["fixed_secret_t_zero_error_lowbit"]["observed"]["consistency_variant"]["advantage"],
            result["distribution_sensitivity"]["fixed_secret_t_zero_error_lowbit"]["observed"]["zero_coefficient_variant"]["advantage"],
        )
    )
    result["runtime_seconds"] = time.time() - started

    out_path = ROOT / "results" / "nonlinear_probe.json"
    log_path = ROOT / "results" / "nonlinear_probe_log.txt"
    out_path.write_text(json.dumps(result, indent=2) + "\n")
    log_path.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"wrote {out_path} and {log_path}")


if __name__ == "__main__":
    main()
