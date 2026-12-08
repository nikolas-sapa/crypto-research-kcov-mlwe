"""Negacyclic ring arithmetic in R_q = Z_q[X]/(X^n+1)."""
import numpy as np


def mod_ring(a, q):
    return np.asarray(a, dtype=np.int64) % q


def add(a, b, q):
    return (a + b) % q


def sub(a, b, q):
    return (a - b) % q


def mul(a, b, n, q):
    """Multiply coefficient vectors in Z_q[X]/(X^n+1)."""
    c = np.convolve(np.asarray(a, dtype=np.int64), np.asarray(b, dtype=np.int64))
    out = np.zeros(n, dtype=np.int64)
    upper = min(n, len(c))
    out[:upper] = c[:upper]
    for k in range(n, len(c)):
        out[k - n] -= c[k]
    return out % q


def conj(a, n, q):
    """Ring conjugation a(X) -> a(X^-1)."""
    a = np.asarray(a, dtype=np.int64)
    out = np.zeros(n, dtype=np.int64)
    out[0] = a[0]
    if n > 1:
        out[1:] = -a[:0:-1]
    return out % q


def normish(a, n, q):
    """Return a * conjugate(a)."""
    return mul(a, conj(a, n, q), n, q)


def augmentation_mod2(a):
    """Evaluate the mod-2 reduction at X=1."""
    return int(np.sum(a, dtype=np.int64) % 2)


def random_element(n, q, rng):
    return rng.integers(0, q, size=n, dtype=np.int64)


def sample_noise(shape, n, rng, distribution="ternary"):
    """Sample coefficient-wise test noise distributions.

    These distributions are validation inputs, not a claim that one is exactly
    the discrete Gaussian of Micciancio-Suhl. The main theorem is
    distribution-independent.
    """
    if distribution == "ternary":
        return rng.integers(-1, 2, size=shape + (n,), dtype=np.int64)
    if distribution == "binary":
        return rng.integers(0, 2, size=shape + (n,), dtype=np.int64)
    if distribution == "rounded_gaussian":
        return np.rint(rng.normal(0.0, 2.0, size=shape + (n,))).astype(np.int64)
    if distribution == "zero":
        return np.zeros(shape + (n,), dtype=np.int64)
    raise ValueError(f"unknown distribution: {distribution}")


def covariance(s, e, n, q):
    """s s-bar + sum_i e_i e_i-bar in R_q."""
    acc = np.zeros(n, dtype=np.int64)
    for x in list(s) + list(e):
        acc = add(acc, normish(x, n, q), q)
    return acc
