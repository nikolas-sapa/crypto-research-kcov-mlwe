"""Validate the even-modulus augmentation distinguisher with fixed seeds."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import public_residual_one_sample, sample_transcript
from ringops import augmentation_mod2


def run_case(n, q, trials, seed, distribution):
    rng = np.random.default_rng(seed)
    rows = []
    for branch_name, real in [("real", True), ("random", False)]:
        alpha_one = 0
        equality_given_alpha_one = 0
        accepted = 0
        equality_alpha_zero = 0
        alpha_zero = 0
        for _ in range(trials):
            a, b, covariance_value, _, _ = sample_transcript(
                n, q, 1, rng, real=real, distribution=distribution
            )
            residual = public_residual_one_sample(a[0], b[0], covariance_value, n, q)
            alpha = augmentation_mod2(a[0])
            epsilon = augmentation_mod2(covariance_value)
            omega = augmentation_mod2(residual)
            if alpha == 1:
                alpha_one += 1
                equality_given_alpha_one += int(omega == epsilon)
                accepted += int(omega == epsilon)
            else:
                alpha_zero += 1
                equality_alpha_zero += int(omega == epsilon)
        rows.append({
            "branch": branch_name,
            "alpha_one_events": alpha_one,
            "equality_given_alpha_one": equality_given_alpha_one,
            "accepts": accepted,
            "acceptance_rate": accepted / trials,
            "conditional_equality_rate": equality_given_alpha_one / max(alpha_one, 1),
            "alpha_zero_events": alpha_zero,
            "equality_given_alpha_zero_rate": equality_alpha_zero / max(alpha_zero, 1),
        })
    advantage = rows[0]["acceptance_rate"] - rows[1]["acceptance_rate"]
    return {
        "n": n,
        "q": q,
        "trials_per_branch": trials,
        "seed": seed,
        "distribution": distribution,
        "rows": rows,
        "absolute_acceptance_gap": advantage,
        "predicted_gap": 0.25,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=20261208)
    parser.add_argument("--output", type=Path, default=Path("results/even_modulus_validation.json"))
    args = parser.parse_args()

    cases = []
    seed = args.seed
    for n in [4, 8, 16, 32, 64]:
        for q in [2, 4, 16, 256, 65536, 6, 10, 2 * 65537]:
            cases.append((n, q, seed, "ternary"))
            seed += 1
    for distribution in ["binary", "rounded_gaussian", "zero"]:
        cases.append((32, 65536, seed, distribution))
        seed += 1

    results = [run_case(n, q, args.trials, case_seed, dist) for n, q, case_seed, dist in cases]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n")

    gaps = [r["absolute_acceptance_gap"] for r in results]
    cond_real = [r["rows"][0]["conditional_equality_rate"] for r in results]
    print(f"cases={len(results)} trials_per_branch={args.trials}")
    print(f"real conditional equality min/max: {min(cond_real):.6f}/{max(cond_real):.6f}")
    print(f"acceptance-gap min/max/mean: {min(gaps):.6f}/{max(gaps):.6f}/{sum(gaps)/len(gaps):.6f}")


if __name__ == "__main__":
    main()
