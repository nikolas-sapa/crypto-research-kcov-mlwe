"""Exhaustive finite verification of the mod-2 identities for small rings."""
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import public_residual_one_sample
from ringops import add, augmentation_mod2, covariance, mul


def elements(n):
    for bits in itertools.product([0, 1], repeat=n):
        yield np.array(bits, dtype=np.int64)


def exhaustive(n):
    vals = list(elements(n))
    real_events = real_eq = 0
    rand_events = rand_eq = 0
    total_real = total_rand = 0
    for a in vals:
        alpha = augmentation_mod2(a)
        for s in vals:
            for e in vals:
                cov = covariance([s], [e], n, 2)
                eps = augmentation_mod2(cov)
                b_real = add(mul(a, s, n, 2), e, 2)
                w_real = public_residual_one_sample(a, b_real, cov, n, 2)
                total_real += 1
                if alpha == 1:
                    real_events += 1
                    real_eq += int(augmentation_mod2(w_real) == eps)
                for b in vals:
                    w_rand = public_residual_one_sample(a, b, cov, n, 2)
                    total_rand += 1
                    if alpha == 1:
                        rand_events += 1
                        rand_eq += int(augmentation_mod2(w_rand) == eps)
    return {
        "n": n,
        "real": {
            "alpha_one_events": real_events,
            "equality": real_eq,
            "rate": real_eq / real_events,
            "unconditional_acceptance_rate": real_eq / total_real,
        },
        "random": {
            "alpha_one_events": rand_events,
            "equality": rand_eq,
            "rate": rand_eq / rand_events,
            "unconditional_acceptance_rate": rand_eq / total_rand,
        },
        "acceptance_gap": real_eq / total_real - rand_eq / total_rand,
    }


def main():
    rows = [exhaustive(n) for n in [1, 2, 4]]
    Path("results/exhaustive_f2.json").write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
