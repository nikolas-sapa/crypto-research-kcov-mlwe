"""Negative controls for the augmentation attack."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import public_residual_one_sample, sample_transcript
from ringops import augmentation_mod2, random_element


def equality_rates(n, q, trials, seed, control):
    rng = np.random.default_rng(seed)
    output = []
    for branch_name, real in [("real", True), ("random", False)]:
        alpha_one = equality = 0
        for _ in range(trials):
            a, b, covariance_value, _, _ = sample_transcript(n, q, 1, rng, real=real)
            if control == "independent_covariance":
                covariance_value = random_element(n, q, rng)
            elif control == "flip_covariance_bit":
                covariance_value = covariance_value.copy()
                covariance_value[0] ^= 1
            elif control != "none":
                raise ValueError(control)
            residual = public_residual_one_sample(a[0], b[0], covariance_value, n, q)
            if augmentation_mod2(a[0]) == 1:
                alpha_one += 1
                equality += int(augmentation_mod2(residual) == augmentation_mod2(covariance_value))
        output.append({
            "branch": branch_name,
            "alpha_one_events": alpha_one,
            "equality": equality,
            "rate": equality / max(alpha_one, 1),
        })
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=10000)
    parser.add_argument("--output", type=Path, default=Path("results/negative_controls.json"))
    args = parser.parse_args()
    results = []
    for label, n, q, control in [
        ("even_q_baseline", 16, 256, "none"),
        ("odd_q_no_mod2_reduction", 16, 17, "none"),
        ("independent_covariance_even_q", 16, 256, "independent_covariance"),
        ("flipped_covariance_bit_even_q", 16, 256, "flip_covariance_bit"),
    ]:
        rows = equality_rates(n, q, args.trials, 99173, control)
        results.append({"label": label, "n": n, "q": q, "control": control, "rows": rows})
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for result in results:
        print(result["label"], [(r["branch"], round(r["rate"], 4)) for r in result["rows"]])


if __name__ == "__main__":
    main()
