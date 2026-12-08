"""Exact statistical distance of small full mod-2 rank-one transcripts.

Uses uniform secret/error bits in R2 for m=1. This is an information-theoretic
measurement, not an efficient attack and not distribution-independent.
"""
import itertools
import json
from pathlib import Path

import numpy as np


def mul(a, b, n):
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if x and y:
                k = i + j
                sign = -1 if k >= n else 1
                k %= n
                out[k] = (out[k] + sign) % 2
    return out


def conj(a, n):
    return [a[0]] + [a[n - i] for i in range(1, n)]


def add(a, b):
    return [(x + y) % 2 for x, y in zip(a, b)]


def normish(a, n):
    return mul(a, conj(a, n), n)


def cov(s, e, n):
    return add(normish(s, n), normish(e, n))


def code(v):
    out = 0
    for i, x in enumerate(v):
        out |= int(x) << i
    return out


def analyze(n):
    elems = list(itertools.product([0, 1], repeat=n))
    size = 2 ** n
    real_counts = np.zeros(size ** 3, dtype=np.int64)
    random_counts = np.zeros(size ** 3, dtype=np.int64)
    for av in elems:
        a = code(av)
        for sv in elems:
            for ev in elems:
                covc = code(cov(sv, ev, n))
                bv_real = code(add(mul(av, sv, n), ev))
                real_counts[(a * size + bv_real) * size + covc] += 1
                for bv in range(size):
                    random_counts[(a * size + bv) * size + covc] += 1
    real_total = int(real_counts.sum())
    random_total = int(random_counts.sum())
    diff = np.abs(real_counts / real_total - random_counts / random_total)
    full_tv = float(diff.sum() / 2)

    def aug_index(idx):
        covc = idx % size
        b = (idx // size) % size
        a = idx // (size * size)
        return (a.bit_count() % 2) * 4 + (b.bit_count() % 2) * 2 + (covc.bit_count() % 2)

    real_marg = np.zeros(8)
    random_marg = np.zeros(8)
    for idx in range(size ** 3):
        real_marg[aug_index(idx)] += real_counts[idx] / real_total
        random_marg[aug_index(idx)] += random_counts[idx] / random_total
    parity_tv = float(np.abs(real_marg - random_marg).sum() / 2)
    return {
        "n": n,
        "transcripts": size ** 3,
        "full_statistical_distance": full_tv,
        "augmentation_marginal_statistical_distance": parity_tv,
        "nonlinear_information_gap": full_tv - parity_tv,
    }


def main():
    rows = [analyze(n) for n in [1, 2, 4]]
    Path("results/exact_mod2_information.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
