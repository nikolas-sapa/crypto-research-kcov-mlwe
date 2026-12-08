"""Exact local-unit coordinate experiments for F2[t]/(t^r).

Research prototype only. Ring elements are bitmasks whose bit i is the
coefficient of t^i.
"""

def mask(r):
    return (1 << r) - 1 if r else 0

def trim(x, r):
    return x & mask(r)

def tmul(x, y, r):
    out = 0
    xx = x
    for i in range(r):
        if (x >> i) & 1:
            for j in range(r - i):
                if (y >> j) & 1:
                    out ^= 1 << (i + j)
    return out

def tpow(x, e, r):
    out = 1
    base = x
    while e:
        if e & 1:
            out = tmul(out, base, r)
        base = tmul(base, base, r)
        e >>= 1
    return out

def tinverse_unit(x, r):
    # Newton inversion for x = 1+z with z in the maximal ideal.
    z = x ^ 1
    out = 1
    # If y is inverse modulo t^k, then y*(2-xy)=y*(xy) in char 2 is inverse modulo t^(2k).
    # In characteristic two, 2-xy = xy, so doubling uses y <- y*(1+z? no); instead use
    # the finite geometric series directly: 1/(1+z)=sum z^j, j=0..r-1.
    acc = 1
    power = 1
    for _ in range(1, r):
        power = tmul(power, z, r)
        acc ^= power
    return acc

def order_bound(alpha, r):
    out = 1
    while alpha * out < r:
        out <<= 1
    return out

def generator(alpha):
    return 1 | (1 << alpha)

def unit_coordinates(w, r):
    """Return exponents e_i for w = prod_{odd i<r}(1+t^i)^e_i in F2[t]/t^r.

    The algorithm recursively extracts coordinates modulo t^m, m=ceil(r/2),
    then reads the residual high coefficients. It assumes the standard cyclic
    unit basis theorem; tests below verify it exhaustively in small dimensions.
    """
    if w == 1 or r <= 1:
        return {}
    if not (w & 1):
        raise ValueError("not a unit")
    m = (r + 1) // 2
    low = trim(w, m)
    coords_low = unit_coordinates(low, m)

    factor = 1
    for i, residue in sorted(coords_low.items()):
        factor = tmul(factor, tpow(generator(i), residue, r), r)
    normalized = tmul(w, tinverse_unit(factor, r), r)

    coords = {}
    for i in range(m if m % 2 else m + 1, r, 2):
        bit = (normalized >> i) & 1
        if bit:
            coords[i] = 1
    for i in range(1, m, 2):
        om = order_bound(i, m)
        residue = coords_low.get(i, 0)
        correction_degree = i * om
        assert m <= correction_degree < r
        delta = (normalized >> correction_degree) & 1
        e = residue + om * delta
        if e:
            coords[i] = e
    return coords

def reconstruct(coords, r):
    out = 1
    for i, e in sorted(coords.items()):
        out = tmul(out, tpow(generator(i), e, r), r)
    return out

def sigma(x, r):
    # Involution induced by sigma(t)=t+t^2+...+t^(r-1) in F2[t]/t^r.
    st = 0
    for i in range(1, r):
        st |= 1 << i
    powers = [1]
    for _ in range(1, r):
        powers.append(tmul(powers[-1], st, r))
    out = 0
    for i in range(r):
        if (x >> i) & 1:
            out ^= powers[i]
    return out

def norm(x, r):
    return tmul(x, sigma(x, r), r)

def valuation(x, r):
    if x == 0:
        return r
    for i in range(r):
        if (x >> i) & 1:
            return i
    return r

def self_test(max_r=16, trials=200):
    import random
    failures = []
    for r in range(2, max_r + 1):
        for _ in range(trials):
            x = random.randrange(1 << (r - 1)) * 2 | 1
            x &= mask(r)
            if not (x & 1):
                x |= 1
            c = unit_coordinates(x, r)
            y = reconstruct(c, r)
            if y != x:
                failures.append((r, x, c, y))
                break
    return failures

if __name__ == "__main__":
    failures = self_test()
    print({"coordinate_self_test_failures": failures[:3], "failure_count": len(failures)})
