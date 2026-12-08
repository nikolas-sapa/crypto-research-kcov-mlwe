"""Known-Covariance Ring-LWE transcript generation and public residuals."""
import numpy as np

from ringops import add, conj, covariance, mod_ring, mul, normish, random_element, sample_noise, sub


def sample_transcript(n, q, m, rng, real, distribution="ternary"):
    """Sample the rank-one decisional KCov-RLWE experiment.

    a is a length-m vector of ring elements, s one ring element, and e a
    length-m vector. In the random branch b is independent uniform while the
    same style of genuine covariance hint is exposed.
    """
    a = np.array([random_element(n, q, rng) for _ in range(m)], dtype=object)
    s = sample_noise((1,), n, rng, distribution)[0]
    e = sample_noise((m,), n, rng, distribution)
    e_norm = covariance([s], e, n, q)
    if real:
        b = np.array([
            add(mul(a[i], s, n, q), e[i], q) for i in range(m)
        ], dtype=object)
    else:
        b = np.array([random_element(n, q, rng) for _ in range(m)], dtype=object)
    return a, b, e_norm, s, e


def public_residual_one_sample(a, b, covariance_value, n, q):
    """Public residual W for m=1: (1+a a-bar)E - b b-bar.

    This equals the general bordered-Gram determinant at ring rank one because
    the cross terms cancel exactly when m=1.
    """
    aa = normish(a, n, q)
    h = aa.copy()
    h[0] = (h[0] + 1) % q
    bb = normish(b, n, q)
    return sub(mul(h, covariance_value, n, q), bb, q)


def gram_matrix_general(a, b, covariance_value, n, q):
    """Bordered Gram matrix Gamma for rank-one secret and m samples.

    Entries are numpy coefficient vectors stored in an object array. Used for
    small-m validation, not for production-scale experiments.
    """
    entries = np.empty((m := len(a) + 1, m), dtype=object)
    samples = len(a)
    for i in range(m):
        for j in range(m):
            entries[i, j] = np.zeros(n, dtype=np.int64)
    for i in range(samples):
        z = np.zeros(n, dtype=np.int64)
        z[0] = 1
        entries[i, i] = z.copy()
        for j in range(samples):
            entries[i, j] = add(entries[i, j], mul(a[i], conj(a[j], n, q), n, q), q)
        entries[i, samples] = b[i]
        entries[samples, i] = conj(b[i], n, q)
    entries[samples, samples] = covariance_value
    return entries


def det_ring(matrix, n, q):
    """Division-free recursive determinant over the commutative ring."""
    size = matrix.shape[0]
    if size == 1:
        return matrix[0, 0].copy()
    if size == 2:
        return sub(
            mul(matrix[0, 0], matrix[1, 1], n, q),
            mul(matrix[0, 1], matrix[1, 0], n, q),
            q,
        )
    acc = np.zeros(n, dtype=np.int64)
    for col in range(size):
        minor = np.delete(np.delete(matrix, 0, axis=0), col, axis=1)
        term = mul(matrix[0, col], det_ring(minor, n, q), n, q)
        acc = add(acc, term, q) if col % 2 == 0 else sub(acc, term, q)
    return acc


def public_residual_general(a, b, covariance_value, n, q):
    return det_ring(gram_matrix_general(a, b, covariance_value, n, q), n, q)
