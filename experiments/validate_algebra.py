"""Implementation consistency checks for ring arithmetic and Gram residuals."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from kcov import gram_matrix_general, det_ring, public_residual_general, public_residual_one_sample
from ringops import add, conj, covariance, mul, random_element, sample_noise, sub


def check_real_identity(n, q, trials, seed):
    rng = np.random.default_rng(seed)
    for _ in range(trials):
        a = random_element(n, q, rng)
        s = sample_noise((1,), n, rng)[0]
        e = sample_noise((1,), n, rng)[0]
        b = add(mul(a, s, n, q), e, q)
        cov = covariance([s], [e], n, q)
        residual = public_residual_one_sample(a, b, cov, n, q)
        v = sub(s, mul(conj(a, n, q), e, n, q), q)
        expected = mul(v, conj(v, n, q), n, q)
        if not np.array_equal(residual, expected):
            return False
    return True


def check_direct_equals_determinant(n, q, trials, seed):
    rng = np.random.default_rng(seed)
    for _ in range(trials):
        a = np.array([random_element(n, q, rng)], dtype=object)
        b = np.array([random_element(n, q, rng)], dtype=object)
        cov = random_element(n, q, rng)
        direct = public_residual_one_sample(a[0], b[0], cov, n, q)
        general = public_residual_general(a, b, cov, n, q)
        if not np.array_equal(direct, general):
            return False
    return True


def main():
    checks = []
    for q in [2, 4, 17, 256, 65536]:
        checks.append({"check": f"real_identity_q{q}", "passed": check_real_identity(8, q, 200, 1000 + q)})
    checks.append({"check": "direct_equals_gram_determinant", "passed": check_direct_equals_determinant(8, 256, 100, 727)})
    passed = all(row["passed"] for row in checks)
    print({"passed": passed, "checks": checks})
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
