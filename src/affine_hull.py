"""Affine hulls of rank-one mod-2 consistency witness sets.

Research prototype. Ring elements are integer bitmasks in the t basis.
"""
from local_units import generator, order_bound, valuation
from norm_membership import c_factor
from witness_recovery import affine_H0_witness_t, _affine_H0_columns


def mask(r):
    return (1 << r) - 1 if r else 0


def tmul(x, y, r):
    out = 0
    yy = y & mask(r)
    xx = x & mask(r)
    while yy:
        bit = yy & -yy
        j = bit.bit_length() - 1
        out ^= (xx << j) & mask(r)
        yy ^= bit
    return out


def tpow(x, e, r):
    out = 1
    base = x & mask(r)
    while e:
        if e & 1:
            out = tmul(out, base, r)
        base = tmul(base, base, r)
        e >>= 1
    return out


def tinverse_unit(x, r):
    if not (x & 1):
        raise ValueError("not a unit")
    if r <= 1:
        return 1
    y = 1
    precision = 1
    while precision < r:
        y = tmul(y, tmul(x, y, r), r)
        precision *= 2
    if tmul(x, y, r) != 1:
        raise AssertionError("unit inverse verification failed")
    return y


_SIGMA_POWERS = {}


def _sigma_powers(r):
    if r in _SIGMA_POWERS:
        return _SIGMA_POWERS[r]
    st = mask(r) ^ 1
    powers = [1]
    for _ in range(1, r):
        powers.append(tmul(powers[-1], st, r))
    _SIGMA_POWERS[r] = powers
    return powers


def sigma(x, r):
    powers = _sigma_powers(r)
    out = 0
    xx = x & mask(r)
    while xx:
        bit = xx & -xx
        out ^= powers[bit.bit_length() - 1]
        xx ^= bit
    return out


def norm(x, r):
    return tmul(x, sigma(x, r), r)


def reconstruct(coords, r):
    out = 1
    for i, e in sorted(coords.items()):
        out = tmul(out, tpow(generator(i), e, r), r)
    return out


def unit_coordinates(w, r):
    if w == 1 or r <= 1:
        return {}
    if not (w & 1):
        raise ValueError("not a unit")
    m = (r + 1) // 2
    low = w & mask(m)
    coords_low = unit_coordinates(low, m)
    factor = 1
    for i, residue in sorted(coords_low.items()):
        factor = tmul(factor, tpow(generator(i), residue, r), r)
    normalized = tmul(w, tinverse_unit(factor, r), r)
    coords = {}
    for i in range(m if m % 2 else m + 1, r, 2):
        if (normalized >> i) & 1:
            coords[i] = 1
    for i in range(1, m, 2):
        om = order_bound(i, m)
        residue = coords_low.get(i, 0)
        correction_degree = i * om
        delta = (normalized >> correction_degree) & 1
        e = residue + om * delta
        if e:
            coords[i] = e
    return coords


class GF2Basis:
    def __init__(self):
        self.pivot_rows = {}

    def reduction(self, x):
        while x:
            pivot = x.bit_length() - 1
            row = self.pivot_rows.get(pivot)
            if row is None:
                return x, pivot
            x ^= row
        return 0, None

    def add(self, x):
        x, pivot = self.reduction(x)
        if pivot is None:
            return False
        self.pivot_rows[pivot] = x
        return True

    def contains(self, x):
        reduced, _ = self.reduction(x)
        return reduced == 0

    def rank(self):
        return len(self.pivot_rows)

    def vectors(self):
        return list(self.pivot_rows.values())

    def copy(self):
        out = GF2Basis()
        out.pivot_rows = dict(self.pivot_rows)
        return out


def gf2_basis(vectors):
    basis = GF2Basis()
    for vector in vectors:
        basis.add(vector)
    return basis


def same_subspace(left_vectors, right_vectors):
    left = gf2_basis(left_vectors)
    right = gf2_basis(right_vectors)
    if left.rank() != right.rank():
        return False
    return all(right.contains(vector) for vector in left.vectors())


def rref_rows(rows, nvars):
    mat = [row for row in rows if row]
    pivot_columns = []
    pivot_row_index = 0
    for col in range(nvars):
        pivot = None
        for row_index in range(pivot_row_index, len(mat)):
            if (mat[row_index] >> col) & 1:
                pivot = row_index
                break
        if pivot is None:
            continue
        mat[pivot_row_index], mat[pivot] = mat[pivot], mat[pivot_row_index]
        for row_index in range(len(mat)):
            if row_index != pivot_row_index and ((mat[row_index] >> col) & 1):
                mat[row_index] ^= mat[pivot_row_index]
        pivot_columns.append(col)
        pivot_row_index += 1
        if pivot_row_index == len(mat):
            break
    return {col: mat[row_index] for row_index, col in enumerate(pivot_columns)}


def gf2_nullspace(rows, nvars):
    rr = rref_rows(rows, nvars)
    pivots = set(rr)
    out = []
    for free in range(nvars):
        if free in pivots:
            continue
        vector = 1 << free
        for pivot, row in rr.items():
            if (row >> free) & 1:
                vector |= 1 << pivot
        out.append(vector)
    for vector in out:
        for row in rows:
            if (row & vector).bit_count() & 1:
                raise AssertionError("GF(2) nullspace verification failed")
    return out


def orthogonal_complement(direction_vectors, n):
    return gf2_nullspace(direction_vectors, n)


def multiplication_columns(a, r):
    columns = [a & mask(r)]
    for _ in range(1, r):
        columns.append((columns[-1] << 1) & mask(r))
    return columns


def apply_linear_columns(columns, x):
    out = 0
    xx = x
    while xx:
        bit = xx & -xx
        out ^= columns[bit.bit_length() - 1]
        xx ^= bit
    return out


def multiply_vector(a, x, r):
    return apply_linear_columns(multiplication_columns(a, r), x)


def multiply_subspace(a, vectors, r):
    columns = multiplication_columns(a, r)
    out = [apply_linear_columns(columns, vector) for vector in vectors]
    return gf2_basis(out).vectors()


def _valuation_pow2_residue(x, exponent):
    x %= 1 << exponent
    if x == 0:
        return exponent
    return (x & -x).bit_length() - 1


def _smith_2adic(matrix, exponent):
    modulus = 1 << exponent
    a = [[x % modulus for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    transform = [[1 if i == j else 0 for j in range(cols)] for i in range(cols)]
    row_transform = [[1 if i == j else 0 for j in range(rows)] for i in range(rows)]

    def swap_columns(mat, i, j):
        for row in mat:
            row[i], row[j] = row[j], row[i]

    rank = 0
    for k in range(min(rows, cols)):
        best = None
        best_valuation = exponent + 1
        for i in range(k, rows):
            for j in range(k, cols):
                value_valuation = _valuation_pow2_residue(a[i][j], exponent)
                if value_valuation < best_valuation:
                    best_valuation = value_valuation
                    best = (i, j)
        if best is None or best_valuation >= exponent:
            break
        pivot_row, pivot_col = best
        a[k], a[pivot_row] = a[pivot_row], a[k]
        row_transform[k], row_transform[pivot_row] = row_transform[pivot_row], row_transform[k]
        swap_columns(a, k, pivot_col)
        swap_columns(transform, k, pivot_col)
        pivot = a[k][k] % modulus
        pivot_valuation = _valuation_pow2_residue(pivot, exponent)
        odd_part = (pivot >> pivot_valuation) % modulus
        inverse = pow(odd_part, -1, modulus)
        a[k] = [(x * inverse) % modulus for x in a[k]]
        row_transform[k] = [(x * inverse) % modulus for x in row_transform[k]]

        for i in range(rows):
            if i == k:
                continue
            value = a[i][k] % modulus
            if not value:
                continue
            if _valuation_pow2_residue(value, exponent) < pivot_valuation:
                raise AssertionError("2-adic Smith column elimination failed")
            factor = (value >> pivot_valuation) % modulus
            if factor:
                a[i] = [(a[i][j] - factor * a[k][j]) % modulus for j in range(cols)]
                row_transform[i] = [(row_transform[i][j] - factor * row_transform[k][j]) % modulus for j in range(rows)]

        for j in range(cols):
            if j == k:
                continue
            value = a[k][j] % modulus
            if not value:
                continue
            if _valuation_pow2_residue(value, exponent) < pivot_valuation:
                raise AssertionError("2-adic Smith row elimination failed")
            factor = (value >> pivot_valuation) % modulus
            if factor:
                for i in range(rows):
                    a[i][j] = (a[i][j] - factor * a[i][k]) % modulus
                for i in range(cols):
                    transform[i][j] = (transform[i][j] - factor * transform[i][k]) % modulus
        rank += 1
    diagonal = [a[i][i] % modulus for i in range(rank)]
    return diagonal, transform, rank, row_transform


_SMITH_2ADIC_CACHE = {}


def smith_2adic_cached(matrix, exponent):
    key = (tuple(tuple(int(x) for x in row) for row in matrix), exponent)
    if key not in _SMITH_2ADIC_CACHE:
        _SMITH_2ADIC_CACHE[key] = _smith_2adic(matrix, exponent)
    return _SMITH_2ADIC_CACHE[key]


def integer_kernel_projection(columns, row_moduli):
    nout = len(row_moduli)
    nin = len(columns)
    if nin == 0:
        return []
    if nout == 0:
        return [[1 if i == j else 0 for j in range(nin)] for i in range(nin)]
    if any(modulus & (modulus - 1) for modulus in row_moduli):
        raise ValueError("2-adic kernel solver requires power-of-two row moduli")
    exponent = max(modulus.bit_length() - 1 for modulus in row_moduli)
    if exponent == 0:
        return [[1 if i == j else 0 for j in range(nin)] for i in range(nin)]
    modulus = 1 << exponent
    matrix = []
    for row in range(nout):
        scale = modulus // int(row_moduli[row])
        matrix.append([(int(columns[col][row]) % int(row_moduli[row])) * scale % modulus for col in range(nin)])
    diagonal, transform, rank, _row_transform = smith_2adic_cached(matrix, exponent)
    out = []
    for col in range(rank):
        pivot_valuation = _valuation_pow2_residue(diagonal[col], exponent)
        coefficient = (1 << (exponent - pivot_valuation)) % modulus
        out.append([(transform[row][col] * coefficient) % modulus for row in range(nin)])
    for col in range(rank, nin):
        out.append([transform[row][col] % modulus for row in range(nin)])
    for vector in out:
        for row in range(nout):
            value = sum(vector[j] * int(columns[j][row]) for j in range(nin))
            if value % int(row_moduli[row]):
                raise AssertionError("modular kernel projection verification failed")
    return out


def solve_modular_columns_fast(columns, row_moduli, target):
    nout = len(row_moduli)
    nin = len(columns)
    if nin == 0:
        return [] if all(int(value) % int(modulus) == 0 for value, modulus in zip(target, row_moduli)) else None
    if nout == 0:
        return [0] * nin
    if any(modulus & (modulus - 1) for modulus in row_moduli):
        raise ValueError("2-adic modular solver requires power-of-two row moduli")
    exponent = max(modulus.bit_length() - 1 for modulus in row_moduli)
    if exponent == 0:
        return [0] * nin
    modulus = 1 << exponent
    matrix = []
    scaled_target = []
    for row in range(nout):
        scale = modulus // int(row_moduli[row])
        matrix.append([(int(columns[col][row]) % int(row_moduli[row])) * scale % modulus for col in range(nin)])
        scaled_target.append((int(target[row]) % int(row_moduli[row])) * scale % modulus)
    diagonal, transform, rank, row_transform = smith_2adic_cached(matrix, exponent)
    transformed_target = [
        sum(row_transform[row][j] * scaled_target[j] for j in range(nout)) % modulus
        for row in range(nout)
    ]
    y = [0] * nin
    for row in range(rank):
        pivot_valuation = _valuation_pow2_residue(diagonal[row], exponent)
        value = transformed_target[row]
        if value and _valuation_pow2_residue(value, exponent) < pivot_valuation:
            return None
        y[row] = (value >> pivot_valuation) % modulus
    for row in range(rank, nout):
        if transformed_target[row]:
            return None
    out = [
        sum(transform[row][col] * y[col] for col in range(nin)) % modulus
        for row in range(nin)
    ]
    for row in range(nout):
        value = sum(out[j] * int(columns[j][row]) for j in range(nin))
        if (value - int(target[row])) % int(row_moduli[row]):
            raise AssertionError("2-adic modular solver verification failed")
    return out


_UNIT_NORM_DATA_CACHE = {}


def unit_norm_data(r):
    if r in _UNIT_NORM_DATA_CACHE:
        return _UNIT_NORM_DATA_CACHE[r]
    gens = list(range(1, r, 2))
    orders = [order_bound(i, r) for i in gens]
    columns = []
    for i in gens:
        coordinates = unit_coordinates(norm(generator(i), r), r)
        columns.append([int(coordinates.get(j, 0) % order_bound(j, r)) for j in gens])
    data = (gens, orders, columns)
    _UNIT_NORM_DATA_CACHE[r] = data
    return data


def unit_norm_coset_system(U, q, p, r):
    gens = list(range(1, r, 2))
    orders_r = [order_bound(i, r) for i in gens]
    qc = unit_coordinates(q & mask(p), p)
    Uc = unit_coordinates(U, r)
    qgens = list(range(1, p, 2))
    nq = len(qgens)
    nrows = nq + len(gens)
    columns = []
    for i in gens:
        coordinates = unit_coordinates(norm(generator(i), r), r)
        column = [0] * nrows
        if i < p:
            column[qgens.index(i)] = 1
        for jpos, j in enumerate(gens):
            column[nq + jpos] = coordinates.get(j, 0) % order_bound(j, r)
        columns.append(column)
    row_moduli = []
    target = []
    for j in qgens:
        row_moduli.append(order_bound(j, p))
        target.append(qc.get(j, 0) % order_bound(j, p))
    for j, order in zip(gens, orders_r):
        row_moduli.append(order)
        target.append(Uc.get(j, 0) % order)
    return gens, orders_r, columns, row_moduli, target


_UNITARY_GENERATORS_CACHE = {}
_UNITARY_DIRECTION_CACHE = {}


def unitary_congruence_generators(r, p=0):
    cache_key = (r, p)
    if cache_key in _UNITARY_GENERATORS_CACHE:
        return list(_UNITARY_GENERATORS_CACHE[cache_key])
    if p <= 0:
        gens, orders, columns = unit_norm_data(r)
        row_moduli = orders
    else:
        gens, orders, columns, row_moduli, _target = unit_norm_coset_system(1, 1, p, r)
    exponent_vectors = integer_kernel_projection(columns, row_moduli)
    out = []
    seen = set()
    for exponents in exponent_vectors:
        coords = {
            i: int(e) % order_bound(i, r)
            for i, e in zip(gens, exponents)
        }
        key = tuple(coords.get(i, 0) for i in gens)
        if key in seen:
            continue
        seen.add(key)
        unit = reconstruct(coords, r)
        if norm(unit, r) != 1:
            raise AssertionError("generated non-unitary unit")
        if p and ((unit ^ 1) & mask(p)):
            raise AssertionError("generated unit violates congruence")
        if unit != 1:
            out.append(unit)
    _UNITARY_GENERATORS_CACHE[cache_key] = tuple(out)
    return out


def unitary_congruence_direction(r, p=0):
    key = (r, p)
    if key not in _UNITARY_DIRECTION_CACHE:
        if p <= 1:
            _UNITARY_DIRECTION_CACHE[key] = tuple((1 << i) for i in range(1, r))
        else:
            _UNITARY_DIRECTION_CACHE[key] = tuple(subgroup_affine_direction(unitary_congruence_generators(r, p), r))
    return list(_UNITARY_DIRECTION_CACHE[key])


def invariant_unit_span(generators, r):
    basis = GF2Basis()
    basis.add(1)
    worklist = [1]
    multiply = {}
    for unit in sorted(set(generators)):
        multiply[unit] = multiplication_columns(unit, r)
    while worklist:
        vector = worklist.pop()
        for columns in multiply.values():
            image = apply_linear_columns(columns, vector)
            if basis.add(image):
                worklist.append(image)
    return basis


def maximal_ideal_part(basis):
    vectors = basis.vectors()
    constant_positions = [i for i, vector in enumerate(vectors) if vector & 1]
    if not constant_positions:
        return vectors
    pivot = constant_positions[0]
    out = []
    for i, vector in enumerate(vectors):
        if i == pivot:
            continue
        if vector & 1:
            out.append(vector ^ vectors[pivot])
        else:
            out.append(vector)
    return gf2_basis(out).vectors()


def subgroup_affine_direction(generators, r):
    linear_span = invariant_unit_span(generators, r)
    return maximal_ideal_part(linear_span)


def unit_norm_preimage_unit(U, r):
    if not (U & 1):
        raise ValueError("not a unit")
    gens, orders, columns = unit_norm_data(r)
    if not gens:
        return 1 if U == 1 else None
    Uc = unit_coordinates(U, r)
    target = [int(Uc.get(j, 0) % order_bound(j, r)) for j in gens]
    exponents = solve_modular_columns_fast(columns, orders, target)
    if exponents is None:
        return None
    coords = {i: int(e) % order_bound(i, r) for i, e in zip(gens, exponents)}
    u = reconstruct(coords, r)
    if norm(u, r) != U:
        raise AssertionError("unit norm preimage verification failed")
    return u


def split_norm_target(w, r):
    if w == 0:
        return None
    vw = valuation(w, r)
    if vw % 2:
        return None
    ell = vw // 2
    q = r - vw
    U = w >> vw
    c = c_factor(r) & mask(q)
    ck = tpow(c, ell, q)
    Uprime = tmul(U, tinverse_unit(ck, q), q)
    return ell, q, Uprime


def norm_preimage_fast(w, r):
    if w == 0:
        return 0
    split = split_norm_target(w, r)
    if split is None:
        return None
    ell, _q, Uprime = split
    q = r - 2 * ell
    u = unit_norm_preimage_unit(Uprime, q)
    if u is None:
        return None
    out = (u << ell) & mask(r)
    if norm(out, r) != w:
        raise AssertionError("norm preimage verification failed")
    return out


def unit_norm_in_coset_preimage(U, qresidue, p, r):
    if p <= 0:
        return unit_norm_preimage_unit(U, r)
    gens, _orders, columns, row_moduli, target = unit_norm_coset_system(U, qresidue, p, r)
    exponents = solve_modular_columns_fast(columns, row_moduli, target)
    if exponents is None:
        return None
    coords = {i: int(e) % order_bound(i, r) for i, e in zip(gens, exponents)}
    u = reconstruct(coords, r)
    if norm(u, r) != U or ((u ^ qresidue) & mask(p)):
        raise AssertionError("constrained unit preimage verification failed")
    return u


def norm_preimage_in_coset_fast(w, y, h, r):
    if h & 1:
        return norm_preimage_fast(w, r)
    if h == 0:
        return y if norm(y, r) == w else None
    k = valuation(h, r)
    if w == 0:
        if y != 0 and valuation(y, r) < min(k, (r + 1) // 2):
            return None
        v = y & mask(k)
        if norm(v, r) != 0 or ((v ^ y) & mask(k)):
            raise AssertionError("zero-norm coset preimage verification failed")
        return v
    vw = valuation(w, r)
    if vw % 2:
        return None
    ell = vw // 2
    q = r - 2 * ell
    split = split_norm_target(w, r)
    if split is None:
        return None
    _ell, _q, Uprime = split
    if ell >= k:
        if y != 0 and valuation(y, r) < k:
            return None
        v = norm_preimage_fast(w, r)
        if v is None or ((v ^ y) & mask(k)):
            raise AssertionError("high-valuation coset preimage verification failed")
        return v
    if valuation(y, r) != ell:
        return None
    qunit = y >> ell
    p = min(k - ell, q)
    u = unit_norm_in_coset_preimage(Uprime, qunit, p, q)
    if u is None:
        return None
    need = k - ell
    if need > q:
        u |= (qunit >> q) << q
    v = (u << ell) & mask(r)
    if norm(v, r) != w or ((v ^ y) & mask(k)):
        raise AssertionError("constrained norm preimage verification failed")
    return v


def norm_preimage_affine_hull(w, r):
    if w == 0:
        start = (r + 1) // 2
        return 0, [1 << i for i in range(start, r)], {"kind": "zero_norm", "ell": None, "q": r}
    split = split_norm_target(w, r)
    if split is None:
        return None
    ell, q, Uprime = split
    u0 = unit_norm_preimage_unit(Uprime, q)
    if u0 is None:
        return None
    direction = [1 << i for i in range(ell + 1, r)]
    v0 = (u0 << ell) & mask(r)
    if norm(v0, r) != w:
        raise AssertionError("affine-hull base preimage verification failed")
    return v0, direction, {"kind": "norm", "ell": ell, "q": q, "u0": u0}


def norm_preimage_in_coset_affine_hull(w, y, h, r):
    if h & 1:
        return norm_preimage_affine_hull(w, r)
    if h == 0:
        if norm(y, r) != w:
            return None
        return y, [], {"kind": "exact_coset"}
    k = valuation(h, r)
    if w == 0:
        if y != 0 and valuation(y, r) < min(k, (r + 1) // 2):
            return None
        start = max(k, (r + 1) // 2)
        v = y & mask(k)
        return v, [1 << i for i in range(start, r)], {"kind": "zero_norm_coset", "k": k}
    vw = valuation(w, r)
    if vw % 2:
        return None
    ell = vw // 2
    if ell >= k:
        if y != 0 and valuation(y, r) < k:
            return None
        return norm_preimage_affine_hull(w, r)
    if valuation(y, r) != ell:
        return None
    q = r - 2 * ell
    need = k - ell
    p = min(need, q)
    v0 = norm_preimage_in_coset_fast(w, y, h, r)
    if v0 is None:
        return None
    u0 = (v0 >> ell) & mask(q)
    kernel_direction = unitary_congruence_direction(q, p)
    low_direction = multiply_subspace(u0, kernel_direction, q)
    lift_length = r - ell
    direction = [(vector << ell) & mask(r) for vector in low_direction]
    direction.extend(1 << (ell + i) for i in range(max(q, need), lift_length))
    direction = gf2_basis(direction).vectors()
    return v0, direction, {
        "kind": "norm_coset",
        "ell": ell,
        "q": q,
        "k": k,
        "need": need,
        "p": p,
        "u0": u0,
    }


def affine_H0_kernel(y, n):
    columns = _affine_H0_columns(y, n)
    rows = []
    for row in range(n):
        equation = 0
        for j, column in enumerate(columns):
            if (column >> row) & 1:
                equation |= 1 << j
        rows.append(equation)
    return gf2_nullspace(rows, n)


def t_gram_completion_fast(A, B, E, precision):
    H = 1
    y = 0
    nb = 0
    for a, b in zip(A, B):
        H ^= norm(a, precision)
        y ^= tmul(sigma(a, precision), b, precision)
        nb ^= norm(b, precision)
    D = E ^ nb
    W = tmul(H, D, precision) ^ norm(y, precision)
    return H, y, D, W


def affine_hull_from_completion(complete, n):
    H, y, D, W = complete(n)
    meta = {"H": H, "y": y, "D": D, "W": W}
    if H & 1:
        hull = norm_preimage_affine_hull(W, n)
        if hull is None:
            return None, meta
        v, vdirection, hull_meta = hull
        z0 = multiply_vector(tinverse_unit(H, n), v ^ y, n)
        inverse_columns = multiplication_columns(tinverse_unit(H, n), n)
        direction = [apply_linear_columns(inverse_columns, vector) for vector in vdirection]
        direction = gf2_basis(direction).vectors()
        meta.update({"branch": "unit", "v": v, "preimage_hull": hull_meta})
        return (z0, direction), meta
    if H == 0:
        z0 = affine_H0_witness_t(y, D, n)
        if z0 is None:
            return None, meta
        direction = affine_H0_kernel(y, n)
        meta.update({"branch": "zero"})
        return (z0, direction), meta

    k = valuation(H, n)
    R = n + k
    Hr, yr, _Dr, Wr = complete(R)
    hull = norm_preimage_in_coset_affine_hull(Wr, yr, Hr, R)
    if hull is None:
        return None, meta
    v, vdirection, hull_meta = hull
    unit_part = Hr >> k
    inverse_unit_part = tinverse_unit(unit_part, n)
    delta = (v ^ yr) >> k
    z0 = multiply_vector(inverse_unit_part, delta, n)
    inverse_columns = multiplication_columns(inverse_unit_part, n)
    direction = []
    for vector in vdirection:
        if vector & mask(k):
            raise AssertionError("preimage direction is not divisible by the required power of t")
        direction.append(apply_linear_columns(inverse_columns, vector >> k))
    direction = gf2_basis(direction).vectors()
    meta.update({"branch": "nonunit", "k": k, "R": R, "v": v, "preimage_hull": hull_meta})
    return (z0, direction), meta


def affine_hull_public_t(A, B, E, n):
    def complete(precision):
        return t_gram_completion_fast(A, B, E, precision)
    return affine_hull_from_completion(complete, n)


_XT_COLUMNS_CACHE = {}


def xt_columns(n):
    if n in _XT_COLUMNS_CACHE:
        return _XT_COLUMNS_CACHE[n]
    columns = [1]
    for _ in range(1, n):
        columns.append(((columns[-1] << 1) ^ columns[-1]) & mask(n))
    _XT_COLUMNS_CACHE[n] = columns
    return columns


def xt_basis_change(a, n):
    return apply_linear_columns(xt_columns(n), a)


def affine_hull_public_x(A, B, E, n):
    At = [xt_basis_change(a, n) for a in A]
    Bt = [xt_basis_change(b, n) for b in B]
    Et = xt_basis_change(E, n)
    result, meta = affine_hull_public_t(At, Bt, Et, n)
    if result is None:
        return None, meta
    z0t, directiont = result
    z0x = xt_basis_change(z0t, n)
    directionx = gf2_basis([xt_basis_change(vector, n) for vector in directiont]).vectors()
    return (z0x, directionx), meta


def common_linear_functionals(direction, offset, n):
    functionals = orthogonal_complement(direction, n)
    return [(functional, (functional & offset).bit_count() & 1) for functional in functionals]
