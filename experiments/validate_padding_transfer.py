"""Validate exact covariance recovery from the ring-PKE padding descriptor.

This models the descriptor transfer used in the construction-level consequence:
F = lambda I_n - sigma^2 M_E, where M_E is negacyclic multiplication by E.
The first column of lambda I_n - F is sigma^2 times the coefficient vector of E.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
from ringops import augmentation_mod2, mul
from kcov import sample_transcript


def multiplication_matrix(h, n, q):
    columns = []
    for j in range(n):
        basis = np.zeros(n, dtype=np.int64)
        basis[j] = 1
        columns.append(mul(h, basis, n, q))
    return np.column_stack(columns).astype(np.int64)


def mul_int(a, b, n):
    c = np.convolve(np.asarray(a, dtype=np.int64), np.asarray(b, dtype=np.int64))
    out = np.zeros(n, dtype=np.int64)
    upper = min(n, len(c))
    out[:upper] = c[:upper]
    for k in range(n, len(c)):
        out[k - n] -= c[k]
    return out


def conj_int(a, n):
    out = np.zeros(n, dtype=np.int64)
    out[0] = a[0]
    if n > 1:
        out[1:] = -a[:0:-1]
    return out


def covariance_int(secret, errors, n):
    acc = np.zeros(n, dtype=np.int64)
    for z in [secret] + list(errors):
        acc += mul_int(z, conj_int(z, n), n)
    return acc


def multiplication_matrix_int(h, n):
    columns = []
    for j in range(n):
        basis = np.zeros(n, dtype=np.int64)
        basis[j] = 1
        columns.append(mul_int(h, basis, n))
    return np.column_stack(columns).astype(np.int64)


def descriptor(covariance_value, n, q, sigma2=2, lam=None):
    mat = multiplication_matrix_int(covariance_value.astype(np.int64), n)
    if lam is None:
        lam = int(sigma2 * n * n * q + n)
    return lam * np.eye(n, dtype=np.int64) - sigma2 * mat, lam


def recover_covariance(descriptor_matrix, lam, sigma2, n):
    first_column = (lam * np.eye(n, dtype=np.int64) - descriptor_matrix)[:, 0]
    if np.any(first_column % sigma2 != 0):
        raise ValueError("descriptor scale does not divide recovery column")
    return first_column // sigma2


def branch_counts(n, q, m, trials, rng, real):
    gate = equality = recovery_failures = 0
    for _ in range(trials):
        a, b, cov_modq, secret, errors = sample_transcript(n, q, m, rng, real=real, distribution="ternary")
        cov = covariance_int(secret, errors, n)
        desc, lam = descriptor(cov, n, q)
        try:
            recovered = recover_covariance(desc, lam, 2, n)
            if not np.array_equal(recovered, cov):
                recovery_failures += 1
                continue
        except ValueError:
            recovery_failures += 1
            continue
        alpha = sum(int(augmentation_mod2(z)) for z in a) % 2
        beta = sum(int(augmentation_mod2(z)) for z in b) % 2
        epsilon = int(augmentation_mod2(recovered % 2))
        if alpha:
            gate += 1
            equality += int(beta == epsilon)
    return {
        "real": real,
        "gate": gate,
        "equality": equality,
        "conditional_rate": equality / gate,
        "recovery_failures": recovery_failures,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--output", type=Path, default=Path("results/padding_transfer_validation.json"))
    args = parser.parse_args()
    rng = np.random.default_rng(20261209)
    rows = []
    for real in [True, False]:
        rows.append(branch_counts(16, 256, 1, args.trials, rng, real))
    output = {
        "n": 16,
        "q": 256,
        "m": 1,
        "trials_per_branch": args.trials,
        "sigma2": 2,
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
