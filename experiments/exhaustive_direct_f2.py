"""Exhaustive finite verification of the direct mod-2 augmentation test."""
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from ringops import add, augmentation_mod2, covariance, mul


def elements(n):
    for bits in itertools.product([0, 1], repeat=n):
        yield np.array(bits, dtype=np.int64)


def exhaustive(n):
    vals = list(elements(n))
    counts = {
        "real": {"odd": 0, "eq": 0, "total": 0},
        "random": {"odd": 0, "eq": 0, "total": 0},
    }
    for a in vals:
        alpha = augmentation_mod2(a)
        for s in vals:
            for e in vals:
                cov = covariance([s], [e], n, 2)
                eps = augmentation_mod2(cov)
                b_real = add(mul(a, s, n, 2), e, 2)
                beta_real = augmentation_mod2(b_real)
                counts["real"]["total"] += 1
                if alpha == 1:
                    counts["real"]["odd"] += 1
                    counts["real"]["eq"] += int(beta_real == eps)
                for b in vals:
                    beta = augmentation_mod2(b)
                    counts["random"]["total"] += 1
                    if alpha == 1:
                        counts["random"]["odd"] += 1
                        counts["random"]["eq"] += int(beta == eps)
    out = {"n": n}
    for branch in ["real", "random"]:
        c = counts[branch]
        out[branch] = {
            **c,
            "conditional_rate": c["eq"] / c["odd"],
            "unconditional_acceptance_rate": c["eq"] / c["total"],
        }
    out["acceptance_gap"] = out["real"]["unconditional_acceptance_rate"] - out["random"]["unconditional_acceptance_rate"]
    return out


def main():
    rows = [exhaustive(n) for n in [1, 2, 4]]
    Path("results/exhaustive_direct_f2.json").write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
