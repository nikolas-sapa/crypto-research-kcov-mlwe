"""Validate the direct even-modulus augmentation distinguisher.

The test uses only aug(a_i), aug(b_i) and aug(E), not the Gram residual.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import sample_transcript
from ringops import augmentation_mod2


def direct_bits(a, b, covariance_value):
    alpha = sum(augmentation_mod2(x) for x in a) % 2
    beta = sum(augmentation_mod2(x) for x in b) % 2
    epsilon = augmentation_mod2(covariance_value)
    return alpha, beta, epsilon


def run_case(n, q, m, trials, seed, distribution):
    rng = np.random.default_rng(seed)
    rows = []
    for branch_name, real in [("real", True), ("random", False)]:
        odd_alpha = equality = accepted = 0
        even_alpha = even_alpha_equality = 0
        for _ in range(trials):
            a, b, cov, _, _ = sample_transcript(n, q, m, rng, real=real, distribution=distribution)
            alpha, beta, epsilon = direct_bits(a, b, cov)
            if alpha == 1:
                odd_alpha += 1
                equality += int(beta == epsilon)
                accepted += int(beta == epsilon)
            else:
                even_alpha += 1
                even_alpha_equality += int(beta == epsilon)
        rows.append({
            "branch": branch_name,
            "odd_alpha_events": odd_alpha,
            "equality_given_odd_alpha": equality,
            "conditional_equality_rate": equality / max(odd_alpha, 1),
            "accepts": accepted,
            "acceptance_rate": accepted / trials,
            "even_alpha_events": even_alpha,
            "equality_given_even_alpha_rate": even_alpha_equality / max(even_alpha, 1),
        })
    return {
        "n": n,
        "q": q,
        "m": m,
        "trials_per_branch": trials,
        "seed": seed,
        "distribution": distribution,
        "rows": rows,
        "absolute_acceptance_gap": rows[0]["acceptance_rate"] - rows[1]["acceptance_rate"],
        "predicted_gap": 0.25,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20261208)
    parser.add_argument("--output", type=Path, default=Path("results/direct_even_modulus_validation.json"))
    args = parser.parse_args()
    cases = []
    seed = args.seed
    for n in [4, 8, 16, 32, 64]:
        for q in [2, 4, 16, 256, 65536, 6, 10, 2 * 65537]:
            cases.append((n, q, 1, seed, "ternary"))
            seed += 1
    for m in [2, 3, 4, 5]:
        cases.append((32, 65536, m, seed, "ternary"))
        seed += 1
    for distribution in ["binary", "rounded_gaussian", "zero"]:
        cases.append((32, 65536, 1, seed, distribution))
        seed += 1
    results = [run_case(*case[:3], args.trials, case[3], case[4]) for case in cases]
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    gaps = [r["absolute_acceptance_gap"] for r in results]
    cond = [r["rows"][0]["conditional_equality_rate"] for r in results]
    print(f"cases={len(results)} trials_per_branch={args.trials}")
    print(f"real conditional equality min/max: {min(cond):.6f}/{max(cond):.6f}")
    print(f"acceptance-gap min/max/mean: {min(gaps):.6f}/{max(gaps):.6f}/{sum(gaps)/len(gaps):.6f}")


if __name__ == "__main__":
    main()
