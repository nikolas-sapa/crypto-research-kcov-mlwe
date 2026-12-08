"""Probe higher-order mod-2 norm coefficients for extra affine-linear leakage.

In the local coordinate t=X+1, write a norm coefficient functional as a Boolean
polynomial in the coefficients of x. If all cross-quadratic monomials vanish,
the functional is affine linear in the secret coefficients. For every tested n,
exactly one independent nonzero functional survives: augmentation/constant
coefficient x0. The remaining functionals are linear relations satisfied by
every norm output and therefore leak nothing about x.
"""
import json
import sys
from pathlib import Path

import numpy as np


def gf2_rref(matrix):
    matrix = matrix.copy() % 2
    rows, cols = matrix.shape
    r = 0
    pivots = []
    for c in range(cols):
        pivot = -1
        for i in range(r, rows):
            if matrix[i, c]:
                pivot = i
                break
        if pivot < 0:
            continue
        matrix[[r, pivot]] = matrix[[pivot, r]]
        for i in range(rows):
            if i != r and matrix[i, c]:
                matrix[i] ^= matrix[r]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return matrix, pivots


def gf2_null(matrix):
    reduced, pivots = gf2_rref(matrix)
    cols = matrix.shape[1]
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for f in free:
        x = np.zeros(cols, dtype=np.uint8)
        x[f] = 1
        for row, pc in enumerate(pivots):
            if reduced[row, f]:
                x[pc] = 1
        basis.append(x)
    return basis


def series_tools(n):
    def mul(p, q):
        out = [0] * n
        for i, a in enumerate(p):
            if not a:
                continue
            for j, b in enumerate(q):
                if b and i + j < n:
                    out[i + j] ^= 1
        return out

    sigma_t = [0] * n
    for r in range(1, n):
        sigma_t[r] = 1
    sigma_powers = []
    for k in range(n):
        z = [0] * n
        z[0] = 1
        for _ in range(k):
            z = mul(z, sigma_t)
        sigma_powers.append(z)

    def norm(x):
        sx = [0] * n
        for k, coeff in enumerate(x):
            if coeff:
                sx = [u ^ v for u, v in zip(sx, sigma_powers[k])]
        return mul(x, sx)

    return norm


def analyze(n):
    norm = series_tools(n)
    basis_vectors = []
    for i in range(n):
        z = [0] * n
        z[i] = 1
        basis_vectors.append(z)

    entries = []
    norms = [norm(z) for z in basis_vectors]
    for i in range(n):
        entries.append(("square", i, i, norms[i]))
    for i in range(n):
        for j in range(i + 1, n):
            both = [int(bool(u) ^ bool(v)) for u, v in zip(basis_vectors[i], basis_vectors[j])]
            cross = [a ^ b ^ c for a, b, c in zip(norm(both), norms[i], norms[j])]
            entries.append(("cross", i, j, cross))

    cross_matrix = np.array([v for typ, _, _, v in entries if typ == "cross"], dtype=np.uint8)
    null_basis = gf2_null(cross_matrix)
    rows = []
    for functional in null_basis:
        induced = []
        for typ, i, _, value in entries:
            if typ == "square" and sum(int(functional[p]) for p in range(n) if value[p]) % 2:
                induced.append(i)
        rows.append({
            "coefficient_positions": np.where(functional)[0].astype(int).tolist(),
            "induced_linear_indices": induced,
        })
    informative = [row for row in rows if row["induced_linear_indices"]]
    return {
        "n": n,
        "crossfree_dimension": len(rows),
        "functionals": rows,
        "informative_functionals": informative,
    }


def main():
    output = [analyze(n) for n in [2, 4, 8, 16, 32]]
    Path("results/higher_order_linear_probe.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps([
        {
            "n": row["n"],
            "crossfree_dimension": row["crossfree_dimension"],
            "informative_functionals": row["informative_functionals"],
        }
        for row in output
    ], indent=2))


if __name__ == "__main__":
    main()
