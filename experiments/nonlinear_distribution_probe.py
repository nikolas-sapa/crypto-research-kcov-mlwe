"""Distribution sensitivity of the order-three nonlinear mod-2 test."""
import json
import math
import random
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments"))

from xcyclotomic import aug as xaug, xmul, xnorm
from nonlinear_probe import apply_bit_columns, x_to_t_columns


def sample_noise_bits(n, rng, distribution):
    if distribution == "binary":
        return rng.getrandbits(n)
    out = 0
    for i in range(n):
        if distribution == "ternary":
            bit = rng.choice((-1, 0, 1)) & 1
        elif distribution == "rounded_gaussian":
            bit = round(rng.gauss(0.0, 2.0)) & 1
        elif distribution == "zero":
            bit = 0
        else:
            raise ValueError(distribution)
        out |= bit << i
    return out


def lowbit_accept(a, b, covariance, n, columns):
    if xaug(a):
        return xaug(b) == xaug(covariance), "parity"
    h = 1 ^ xnorm(a, n)
    w = xmul(h, covariance, n) ^ xnorm(b, n)
    at = apply_bit_columns(a, columns)
    bt = apply_bit_columns(b, columns)
    et = apply_bit_columns(covariance, columns)
    wt = apply_bit_columns(w, columns)
    recovered_s0 = (bt ^ et) & 1
    w2 = (wt >> 2) & 1
    if recovered_s0:
        return w2 == 0, "high_order"
    b0 = bt & 1
    b1 = (bt >> 1) & 1
    a1 = (at >> 1) & 1
    e2 = (et >> 2) & 1
    predicted = e2 ^ (b1 & (1 ^ b0)) ^ (a1 & b0)
    return w2 == predicted, "high_order"


def run_case(n, distribution, trials, seed):
    rng = random.Random(seed)
    columns = x_to_t_columns(n)
    rows = {}
    branch_stats = {}
    for real in (True, False):
        accepts = 0
        branch_counts = {"parity": [0, 0], "high_order": [0, 0]}
        e0 = e00 = e01 = covariance_trials = 0
        for _ in range(trials):
            a = rng.getrandbits(n)
            s = sample_noise_bits(n, rng, distribution)
            e = sample_noise_bits(n, rng, distribution)
            covariance = xnorm(s, n) ^ xnorm(e, n)
            b = xmul(a, s, n) ^ e if real else rng.getrandbits(n)
            et = apply_bit_columns(covariance, columns)
            covariance_trials += 1
            if et & 1:
                e0 += 1
            elif (et >> 2) & 1:
                e01 += 1
            else:
                e00 += 1
            accept, branch = lowbit_accept(a, b, covariance, n, columns)
            accepts += accept
            branch_counts[branch][0] += 1
            branch_counts[branch][1] += int(accept)
        key = "real" if real else "random"
        rows[key] = accepts / trials
        branch_stats[key] = {
            name: {
                "trials": vals[0],
                "acceptance_rate": vals[1] / vals[0] if vals[0] else None,
            }
            for name, vals in branch_counts.items()
        }
    return {
        "n": n,
        "distribution": distribution,
        "trials_per_branch": trials,
        **rows,
        "advantage": rows["real"] - rows["random"],
        "branch_stats": branch_stats,
        "covariance_lowbit_rates_random_branch_sample": {
            "E0_one": e0 / covariance_trials,
            "E0_zero_E2_zero": e00 / covariance_trials,
            "E0_zero_E2_one": e01 / covariance_trials,
        },
    }


def main():
    started = time.time()
    rows = []
    seed = 20261210
    for n in [16, 32, 64, 128]:
        for distribution in ["binary", "ternary", "rounded_gaussian", "zero"]:
            row = run_case(n, distribution, 10000, seed + 1000 * n + len(distribution))
            rows.append(row)
            print(n, distribution, row["real"], row["random"], row["advantage"])
    output = {
        "model": "order-three nonlinear test under several noise distributions",
        "seed": seed,
        "rows": rows,
        "runtime_seconds": time.time() - started,
    }
    (ROOT / "results" / "nonlinear_distribution_probe.json").write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
