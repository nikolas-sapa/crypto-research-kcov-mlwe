"""X-basis helpers for R_2 = F2[X]/(X^n+1)."""
from local_units import tmul, tpow


def aug(a):
    return a.bit_count() & 1


def xmul(a, b, n):
    out = 0
    mask = (1 << n) - 1
    for i in range(n):
        if (a >> i) & 1:
            if i:
                out ^= ((b << i) | (b >> (n - i))) & mask
            else:
                out ^= b
    return out


def xconj(a, n):
    out = 0
    for i in range(n):
        if (a >> i) & 1:
            out |= 1 << ((-i) % n)
    return out


def xnorm(a, n):
    return xmul(a, xconj(a, n), n)


def x_to_t(a, n):
    """Map coefficients in X to coefficients in t=X+1."""
    out = 0
    p = 1
    one_plus_t = 3
    for i in range(n):
        if (a >> i) & 1:
            out ^= p
        p = tmul(p, one_plus_t, n)
    return out


def _t_to_x_slow(a, n):
    out = 0
    # Repeatedly express t^i = (X+1)^i in the X basis.
    p = 1
    for i in range(n):
        if (a >> i) & 1:
            out ^= p
        nxt = 0
        for j in range(n):
            if (p >> j) & 1:
                nxt ^= 1 << j
                if j + 1 < n:
                    nxt ^= 1 << (j + 1)
                else:
                    nxt ^= 1 << 0
        p = nxt
    return out


def t_to_x(a, n):
    return _t_to_x_slow(a, n)


def gram_completion(A, B, E, n):
    """Return H, y, W such that H*F(z) = N(Hz+y) + W."""
    H = 1
    y = 0
    nb = 0
    for a, b in zip(A, B):
        H ^= xnorm(a, n)
        y ^= xmul(xconj(a, n), b, n)
        nb ^= xnorm(b, n)
    W = xmul(H, E ^ nb, n) ^ xnorm(y, n)
    return H, y, W
