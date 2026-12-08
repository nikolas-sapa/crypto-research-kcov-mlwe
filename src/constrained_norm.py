"""Decide whether a norm equation has a preimage in a prescribed ideal coset.

Question: does there exist v in A=F2[t]/(t^r) such that
    v*sigma(v) = w   and   v-y in hA ?
For nonunit h=t^k u this is a congruence modulo t^k. The unit-coordinate
basis turns the residual unit constraints into a modular lattice problem.
"""
from local_units import (
    generator, norm, order_bound, tinverse_unit, tmul, tpow,
    unit_coordinates, valuation,
)
from norm_membership import _congruence_hnf, c_factor, norm_membership


def _modular_system_decide(variable_columns, row_moduli, target):
    """Decide C*x = target mod row_moduli via the column congruence lattice."""
    nout = len(target)
    columns = [list(map(int, col)) for col in variable_columns]
    for j, modulus in enumerate(row_moduli):
        col = [0] * nout
        col[j] = int(modulus)
        columns.append(col)
    H = _congruence_hnf(columns, row_moduli)
    y = [0] * nout
    for i in range(nout - 1, -1, -1):
        pivot = int(H[i, i])
        rem = int(target[i])
        for j in range(i + 1, nout):
            rem -= int(H[i, j]) * y[j]
        if pivot == 0 or rem % pivot:
            return False
        y[i] = rem // pivot
    return True


def _unit_norm_in_coset(U, q, p, r):
    """Decide N(u)=U and u=q (mod t^p), for units U,q in A_r."""
    if p <= 0:
        return norm_membership(U, r)[0]
    gens = list(range(1, r, 2))
    orders_r = [order_bound(i, r) for i in gens]
    qc = unit_coordinates(q & ((1 << p) - 1), p)
    Uc = unit_coordinates(U, r)

    nq = p // 2
    nr = len(gens)
    nrows = nq + nr
    columns = []
    for i in gens:
        hc = unit_coordinates(norm(generator(i), r), r)
        col = [0] * nrows
        # Congruence rows: generator u_i contributes only when i<p, and then
        # simply alpha_i mod order_p(i).
        if i < p:
            col[gens.index(i)] = 1
        for jpos, j in enumerate(gens):
            col[nq + jpos] = hc.get(j, 0) % orders_r[jpos]
        columns.append(col)

    row_moduli = [0] * nrows
    target = [0] * nrows
    qgens = list(range(1, p, 2))
    for jpos, j in enumerate(qgens):
        row_moduli[jpos] = order_bound(j, p)
        target[jpos] = qc.get(j, 0) % order_bound(j, p)
    for jpos, j in enumerate(gens):
        row_moduli[nq + jpos] = orders_r[jpos]
        target[nq + jpos] = Uc.get(j, 0) % orders_r[jpos]
    return _modular_system_decide(columns, row_moduli, target)


def norm_preimage_congruence(w, y, h, r):
    """Decide exists v: N(v)=w and v-y in hA."""
    if h & 1:
        return norm_membership(w, r)[0]
    if h == 0:
        return norm(y, r) == w
    k = valuation(h, r)
    if w == 0:
        # N(v)=0 iff v in t^ceil(r/2)A. The two principal ideals meet iff
        # y lies in their sum t^min(k,ceil(r/2))A.
        return y == 0 or valuation(y, r) >= min(k, (r + 1) // 2)
    vw = valuation(w, r)
    if vw % 2:
        return False
    ell = vw // 2
    U = w >> vw
    c = c_factor(r) & ((1 << (r - vw)) - 1)
    ck = tpow(c, ell, r - vw)
    Uprime = tmul(U, tinverse_unit(ck, r - vw), r - vw)

    if ell >= k:
        if not (y == 0 or valuation(y, r) >= k):
            return False
        return norm_membership(Uprime, r - vw)[0]

    if valuation(y, r) != ell:
        return False
    q = y >> ell
    # u is only needed in A_(r-2ell). Congruence coefficients beyond that
    # quotient are irrelevant to N(t^ell u) and can be chosen freely on a lift.
    return _unit_norm_in_coset(Uprime, q, min(k - ell, r - vw), r - vw)


_IDEAL_CACHE = {}
_NORM_TABLE_CACHE = {}


def brute_preimage_congruence(w, y, h, r):
    key = (h, r)
    if key not in _IDEAL_CACHE:
        _IDEAL_CACHE[key] = {tmul(h, x, r) for x in range(1 << r)}
    if r not in _NORM_TABLE_CACHE:
        _NORM_TABLE_CACHE[r] = [norm(v, r) for v in range(1 << r)]
    ideal = _IDEAL_CACHE[key]
    norms = _NORM_TABLE_CACHE[r]
    return any(norms[v] == w and (v ^ y) in ideal for v in range(1 << r))


def self_test(max_r=8):
    import random
    bad = []
    for r in [r for r in range(2, max_r + 1) if not (r & (r - 1))]:
        triples = ((w, y, h) for w in range(1 << r) for y in range(1 << r) for h in range(1 << r))
        if r > 5:
            rng = random.Random(r)
            triples = ((rng.randrange(1 << r), rng.randrange(1 << r), rng.randrange(1 << r)) for _ in range(20000))
        checked = 0
        for w, y, h in triples:
            got = norm_preimage_congruence(w, y, h, r)
            want = brute_preimage_congruence(w, y, h, r)
            checked += 1
            if got != want:
                bad.append((r, w, y, h, got, want))
                print('FAIL', bad[-1])
                return bad
        print('r', r, 'congruence checked', checked)
    return bad


if __name__ == '__main__':
    failures = self_test()
    print({'failure_count': len(failures), 'first_failures': failures[:5]})
