"""Brute-force discovery of exact linear invariants in small mod-2 transcripts.

This is a discovery aid only. Any invariant must subsequently be proved
algebraically before it can be claimed as a result.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import public_residual_one_sample
from ringops import add, covariance, mul


def elems(n):
    return [np.array(x, dtype=np.int64) for x in itertools.product([0, 1], repeat=n)]


def row_features(a, b, cov, w, n):
    return np.concatenate([w, cov, a, b]).astype(np.uint8)


def gf2_nullspace(mat):
    mat = mat.copy().astype(np.uint8) % 2
    rows, cols = mat.shape
    pivots = []
    r = 0
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if mat[i, c]:
                p = i
                break
        if p is None:
            continue
        if p != r:
            mat[[r, p]] = mat[[p, r]]
        for i in range(rows):
            if i != r and mat[i, c]:
                mat[i] ^= mat[r]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for f in free:
        x = np.zeros(cols, dtype=np.uint8)
        x[f] = 1
        for row, c in enumerate(pivots):
            if mat[row, f]:
                x[c] = 1
        basis.append(x)
    return basis, pivots


def discover(n):
    values = elems(n)
    real_rows = []
    rand_rows = []
    for a in values:
        for s in values:
            for e in values:
                cov = covariance([s], [e], n, 2)
                b = add(mul(a, s, n, 2), e, 2)
                w = public_residual_one_sample(a, b, cov, n, 2)
                real_rows.append(row_features(a, b, cov, w, n))
                # one canonical uniform b value per hidden tuple is enough for testing invariants later;
                # all random rows are generated after the kernel is known
    mat = np.array(real_rows, dtype=np.uint8)
    kernel, pivots = gf2_nullspace(mat)
    # evaluate violation probabilities over random b across complete hidden sampling
    results = []
    for vec in kernel:
        violations = total = 0
        for a in values:
            for s in values:
                for e in values:
                    cov = covariance([s], [e], n, 2)
                    for b in values:
                        w = public_residual_one_sample(a, b, cov, n, 2)
                        violations += int((row_features(a, b, cov, w, n) @ vec) % 2)
                        total += 1
        results.append((vec, violations / total))
    return mat.shape, len(kernel), results


def bitnames(n):
    names = []
    for prefix in ["W", "E", "a", "b"]:
        names.extend(f"{prefix}{i}" for i in range(n))
    return names


for n in [2, 4]:
    shape, dim, results = discover(n)
    print("n", n, "real matrix shape", shape, "kernel dimension", dim)
    names = bitnames(n)
    for vec, rate in sorted(results, key=lambda x: x[1])[:12]:
        print([names[i] for i in np.flatnonzero(vec)], "random violation rate", rate)
