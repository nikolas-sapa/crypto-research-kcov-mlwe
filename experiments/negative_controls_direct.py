"""Negative controls for the direct augmentation test."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import sample_transcript
from ringops import augmentation_mod2, random_element


def rates(n, q, m, trials, seed, control):
    rng = np.random.default_rng(seed)
    rows = []
    for branch, real in [("real", True), ("random", False)]:
        odd = eq = 0
        for _ in range(trials):
            a, b, cov, _, _ = sample_transcript(n, q, m, rng, real=real)
            if control == "independent_covariance":
                cov = random_element(n, q, rng)
            elif control == "flip_covariance_bit":
                cov = cov.copy()
                cov[0] ^= 1
            alpha = sum(augmentation_mod2(x) for x in a) % 2
            beta = sum(augmentation_mod2(x) for x in b) % 2
            if alpha == 1:
                odd += 1
                eq += int(beta == augmentation_mod2(cov))
        rows.append({"branch": branch, "odd_alpha_events": odd, "equality": eq, "rate": eq / max(odd, 1)})
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=10000)
    parser.add_argument("--output", type=Path, default=Path("results/negative_controls_direct.json"))
    args = parser.parse_args()
    results = []
    for label, n, q, m, control in [
        ("even_q_baseline_m1", 16, 256, 1, "none"),
        ("even_q_baseline_m4", 16, 256, 4, "none"),
        ("odd_q_no_mod2_reduction", 16, 17, 1, "none"),
        ("independent_covariance_even_q", 16, 256, 1, "independent_covariance"),
        ("flipped_covariance_bit_even_q", 16, 256, 1, "flip_covariance_bit"),
    ]:
        results.append({"label": label, "n": n, "q": q, "m": m, "control": control, "rows": rates(n, q, m, args.trials, 99173, control)})
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for result in results:
        print(result["label"], [(r["branch"], round(r["rate"], 4)) for r in result["rows"]])


if __name__ == "__main__":
    main()
