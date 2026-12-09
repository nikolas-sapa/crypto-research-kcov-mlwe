"""Exact rank-one mod-2 quadratic consistency solver.

Arithmetic after the initial basis change is performed in the local presentation
A_r=F2[t]/(t^r), where sigma(t)=t/(1+t). In the nonunit-H branch the completed
norm equation is lifted from precision n to precision n+valuation(H).
"""
from constrained_norm import norm_preimage_congruence
from local_units import norm as tnorm, sigma as tsigma, tmul, valuation
from norm_membership import norm_membership
from xcyclotomic import x_to_t, xmul, xnorm


def to_t_basis(values, n):
    return [x_to_t(x, n) for x in values]


def t_gram_completion(A, B, E, precision):
    """Compute H,y,D,W in t coordinates in the given t-adic precision."""
    H = 1
    y = 0
    nb = 0
    for a, b in zip(A, B):
        H ^= tnorm(a, precision)
        y ^= tmul(tsigma(a, precision), b, precision)
        nb ^= tnorm(b, precision)
    D = E ^ nb
    W = tmul(H, D, precision) ^ tnorm(y, precision)
    return H, y, D, W


def _in_gf2_span(columns, target, n):
    basis = [0] * n
    for col in columns:
        x = col
        while x:
            i = x.bit_length() - 1
            if not basis[i]:
                basis[i] = x
                break
            x ^= basis[i]
    x = target
    while x:
        i = x.bit_length() - 1
        if not basis[i]:
            return False
        x ^= basis[i]
    return True


def affine_H0_consistent_t(H, y, D, n):
    """Solve z*sigma(y)+sigma(z)*y=D in t coordinates when H=0."""
    sy = tsigma(y, n)
    columns = []
    for j in range(n):
        zj = 1 << j
        columns.append(tmul(zj, sy, n) ^ tmul(tsigma(zj, n), y, n))
    return _in_gf2_span(columns, D, n)


def exact_consistency_t(A, B, E, n):
    """Decide exact quadratic consistency for inputs already in t coordinates."""
    if n & (n - 1):
        raise ValueError("n must be a power of two")
    if len(A) != len(B):
        raise ValueError("A and B must have equal lengths")

    H, y, D, W = t_gram_completion(A, B, E, n)

    if H & 1:
        return norm_membership(W, n)[0]
    if H == 0:
        return affine_H0_consistent_t(H, y, D, n)

    k = valuation(H, n)
    precision = n + k
    Hr, yr, _Dr, Wr = t_gram_completion(A, B, E, precision)
    if valuation(Hr, precision) != k:
        raise AssertionError("lifted H changed valuation")
    return norm_preimage_congruence(Wr, yr, Hr, precision)


def exact_consistency(A, B, E, n):
    """Decide consistency for X-basis inputs in F2[X]/(X^n+1)."""
    return exact_consistency_t(to_t_basis(A, n), to_t_basis(B, n), x_to_t(E, n), n)


def brute_exists(A, B, E, n):
    for z in range(1 << n):
        value = xnorm(z, n)
        for a, b in zip(A, B):
            value ^= xnorm(b ^ xmul(a, z, n), n)
        if value == E:
            return True
    return False
