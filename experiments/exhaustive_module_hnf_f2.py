"""Exhaustive small finite verification for HNF KCov-M-LWE augmentation bits."""
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from ringops import add, augmentation_mod2, covariance, mul


def elements(n):
    return [np.array(bits, dtype=np.int64) for bits in itertools.product([0, 1], repeat=n)]


def exhaustive(n, d):
    vals = elements(n)
    real = {"gate": 0, "eq": 0, "total": 0}
    rand = {"gate": 0, "eq": 0, "total": 0}
    for bits in itertools.product(vals, repeat=d * d + 2 * d):
        avals = bits[: d * d]
        x = list(bits[d * d :])
        A = [avals[i * d : (i + 1) * d] for i in range(d)]
        cov = covariance([], x, n, 2)
        eps = augmentation_mod2(cov)
        breal = []
        for i in range(d):
            acc = x[d + i].copy()
            for j in range(d):
                acc = add(acc, mul(A[i][j], x[j], n, 2), 2)
            breal.append(acc)
        gate = all(sum(augmentation_mod2(A[i][j]) for i in range(d)) % 2 == 1 for j in range(d))
        beta_real = sum(augmentation_mod2(z) for z in breal) % 2
        real["total"] += 1
        if gate:
            real["gate"] += 1
            real["eq"] += int(beta_real == eps)
        for bbits in itertools.product(vals, repeat=d):
            beta = sum(augmentation_mod2(z) for z in bbits) % 2
            rand["total"] += 1
            if gate:
                rand["gate"] += 1
                rand["eq"] += int(beta == eps)
    out = {"n": n, "d": d}
    for name, c in [("real", real), ("random", rand)]:
        out[name] = {**c, "conditional_rate": c["eq"] / c["gate"], "unconditional_acceptance_rate": c["eq"] / c["total"]}
    out["acceptance_gap"] = out["real"]["unconditional_acceptance_rate"] - out["random"]["unconditional_acceptance_rate"]
    out["predicted_gap"] = 2 ** (-(d + 1))
    return out


def main():
    rows = [exhaustive(1, 1), exhaustive(1, 2)]
    Path("results/exhaustive_module_hnf_f2.json").write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
