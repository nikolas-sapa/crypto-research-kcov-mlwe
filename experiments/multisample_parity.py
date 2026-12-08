"""Measure the exact all-ones augmentation gate for m samples."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import public_residual_general, sample_transcript
from ringops import augmentation_mod2


def run(n, q, m, trials, seed):
    rng = np.random.default_rng(seed)
    rows = []
    for branch, real in [("real", True), ("random", False)]:
        events = equality = 0
        for _ in range(trials):
            a, b, cov, _, _ = sample_transcript(n, q, m, rng, real=real)
            if all(augmentation_mod2(a[i]) == 1 for i in range(m)):
                events += 1
                w = public_residual_general(a, b, cov, n, q)
                equality += int(augmentation_mod2(w) == augmentation_mod2(cov))
        rows.append({
            "branch": branch,
            "events": events,
            "equality": equality,
            "conditional_rate": equality / max(events, 1),
            "event_rate": events / trials,
        })
    return {"n": n, "q": q, "m": m, "trials": trials, "rows": rows}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=20000)
    parser.add_argument("--output", type=Path, default=Path("results/multisample_parity.json"))
    args = parser.parse_args()
    results = [run(8, 256, m, args.trials, 4000 + m) for m in [1, 2, 3, 4]]
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for result in results:
        print("m", result["m"], [(r["branch"], r["events"], round(r["conditional_rate"], 4)) for r in result["rows"]])


if __name__ == "__main__":
    main()
