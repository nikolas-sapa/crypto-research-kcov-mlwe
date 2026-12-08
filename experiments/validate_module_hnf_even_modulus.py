"""Validate the direct augmentation test for HNF-shaped Known-Covariance M-LWE.

Transcript form following BJTW's KCov-M-LWE formulation:
x in R^(2d), A in R_q^(d×d), b=[A|I_d]x, leak x^*x.
The decision experiment replaces b by an independent uniform vector.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from ringops import add, augmentation_mod2, covariance, mul, random_element, sample_noise


def sample_hnf_transcript(n, q, d, rng, real, distribution="ternary"):
    x = sample_noise((2 * d,), n, rng, distribution)
    A = np.array([[random_element(n, q, rng) for _ in range(d)] for _ in range(d)], dtype=object)
    cov = covariance([], x, n, q)
    if real:
        b = []
        for i in range(d):
            acc = x[d + i].copy()
            for j in range(d):
                acc = add(acc, mul(A[i, j], x[j], n, q), q)
            b.append(acc)
        b = np.array(b, dtype=object)
    else:
        b = np.array([random_element(n, q, rng) for _ in range(d)], dtype=object)
    return A, b, cov


def run_case(n, q, d, trials, seed, distribution):
    rng = np.random.default_rng(seed)
    rows = []
    for branch, real in [("real", True), ("random", False)]:
        gates = eq = 0
        for _ in range(trials):
            A, b, cov = sample_hnf_transcript(n, q, d, rng, real, distribution)
            column_gate = True
            for j in range(d):
                if sum(augmentation_mod2(A[i, j]) for i in range(d)) % 2 != 1:
                    column_gate = False
                    break
            if column_gate:
                gates += 1
                beta = sum(augmentation_mod2(x) for x in b) % 2
                eq += int(beta == augmentation_mod2(cov))
        rows.append({
            "branch": branch,
            "gate_events": gates,
            "equality": eq,
            "conditional_rate": eq / max(gates, 1),
            "acceptance_rate": eq / trials,
            "expected_gate_rate": 2 ** (-d),
        })
    return {
        "n": n,
        "q": q,
        "d": d,
        "trials_per_branch": trials,
        "seed": seed,
        "distribution": distribution,
        "rows": rows,
        "absolute_acceptance_gap": rows[0]["acceptance_rate"] - rows[1]["acceptance_rate"],
        "predicted_gap": 2 ** (-(d + 1)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=20000)
    parser.add_argument("--output", type=Path, default=Path("results/module_hnf_even_modulus_validation.json"))
    args = parser.parse_args()
    results = []
    seed = 81821
    for d in [1, 2, 3, 4]:
        for q in [2, 256, 6]:
            results.append(run_case(8, q, d, args.trials, seed, "ternary"))
            seed += 1
    results.append(run_case(8, 256, 3, args.trials, seed, "zero"))
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for row in results:
        print(
            "d", row["d"], "q", row["q"], row["distribution"],
            "gap", round(row["absolute_acceptance_gap"], 5),
            "pred", row["predicted_gap"],
            "real", round(row["rows"][0]["conditional_rate"], 4),
            "rand", round(row["rows"][1]["conditional_rate"], 4),
        )


if __name__ == "__main__":
    main()
