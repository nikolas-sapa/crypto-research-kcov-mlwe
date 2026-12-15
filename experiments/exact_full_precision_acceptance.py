"""Exact full-precision acceptance dynamics at ring precision n=4,8.

Deterministic exact computation.  The script first validates the full-precision
high-bit invariance directly in the t-basis.  It then uses that proved exact
symmetry to compress redundant witness/sample lifts and computes the exact
finite-xor-chain distribution by integer Walsh-Hadamard transforms.  This is
not a relaxation truncation and not Monte Carlo.
"""
import json
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def mask(r):
    return (1 << r) - 1 if r else 0


def tmul(x, y, r):
    out = 0
    xx = x & mask(r)
    yy = y & mask(r)
    i = 0
    while xx:
        if xx & 1:
            out ^= (yy << i) & mask(r)
        xx >>= 1
        i += 1
    return out


def sigma_powers(r):
    st = mask(r) ^ 1
    powers = [1]
    for _ in range(1, r):
        powers.append(tmul(powers[-1], st, r))
    return powers


def sigma(x, r, powers):
    out = 0
    xx = x & mask(r)
    while xx:
        bit = xx & -xx
        out ^= powers[bit.bit_length() - 1]
        xx ^= bit
    return out


def tnorm(x, r, powers):
    return tmul(x, sigma(x, r, powers), r)


def qmul(x, y, L):
    out = 0
    xx = x & mask(L)
    yy = y & mask(L)
    i = 0
    while xx:
        if xx & 1:
            out ^= (yy << i) & mask(L)
        xx >>= 1
        i += 1
    return out


def qnorm_xy(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def pair_mul(z1, z2, L):
    x, y = z1
    u, v = z2
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return (
        qmul(x, u, L) ^ qyv,
        qmul(x, v, L) ^ qmul(y, u, L) ^ qyv,
    )


def pair_add(z1, z2):
    return z1[0] ^ z2[0], z1[1] ^ z2[1]


def split_index(z, s):
    low = (1 << s) - 1
    return z & low, (z >> s) & low


def join_index(pair, s):
    return pair[0] | (pair[1] << s)


def pack_components(values, width):
    out = 0
    for i, value in enumerate(values):
        out |= value << (width * i)
    return out


def component(state, index, width):
    return (state >> (width * index)) & ((1 << width) - 1)


def gf2_pivot_rows(vectors):
    basis = {}
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                break
            x ^= basis[pivot]
    return [(pivot, basis[pivot]) for pivot in sorted(basis, reverse=True)]


class GroupCoordinates:
    def __init__(self, vectors):
        self.rows = gf2_pivot_rows(vectors)
        self.rank = len(self.rows)
        self.size = 1 << self.rank

    def element(self, coords):
        out = 0
        for bit, (_pivot, row) in enumerate(self.rows):
            if (coords >> bit) & 1:
                out ^= row
        return out

    def coordinate(self, element):
        residual = element
        out = 0
        for bit, (pivot, row) in enumerate(self.rows):
            if (residual >> pivot) & 1:
                out |= 1 << bit
                residual ^= row
        if residual:
            raise ValueError("element outside generated group")
        return out

    def self_test(self):
        for coords in range(self.size):
            if self.coordinate(self.element(coords)) != coords:
                return False
        return True


def fwht_inplace(values):
    size = len(values)
    h = 1
    while h < size:
        for i in range(0, size, 2 * h):
            for j in range(i, i + h):
                x = values[j]
                y = values[j + h]
                values[j] = x + y
                values[j + h] = x - y
        h <<= 1


def fwht(values):
    out = list(values)
    fwht_inplace(out)
    return out


def inverse_fwht(values):
    out = fwht(values)
    size = len(out)
    if any(x % size for x in out):
        raise AssertionError("nonintegral inverse Walsh-Hadamard transform")
    return [x // size for x in out]


def full_precision_invariance(n):
    """Exhaustively compare full and reduced increments at exact precision n.

    Returns exact mismatch counters.  For n=8 this inspects all 2^24 triples
    (a,b,z) once; no sampling is involved.
    """
    k = n - 2
    reduced_mask = mask(k)
    powers = sigma_powers(n)
    size = 1 << n
    norm_table = [tnorm(x, n, powers) for x in range(size)]
    product_table = [[0] * size for _ in range(size)]
    for a in range(size):
        row = product_table[a]
        for z in range(size):
            row[z] = tmul(a, z, n)
    mismatches = 0
    first = None
    checked = 0
    for a in range(size):
        ar = a & reduced_mask
        for z in range(size):
            zr = z & reduced_mask
            full_az = product_table[a][z]
            red_az = product_table[ar][zr]
            for b in range(size):
                full_value = norm_table[b ^ full_az]
                reduced_value = norm_table[(b & reduced_mask) ^ red_az]
                checked += 1
                if full_value != reduced_value:
                    mismatches += 1
                    if first is None:
                        first = {"a": a, "b": b, "z": z, "full": full_value, "reduced": reduced_value}
    fiber_counts = Counter(x & reduced_mask for x in range(size))
    return {
        "ring_precision": n,
        "reduction_precision": k,
        "triples_checked": checked,
        "mismatches": mismatches,
        "first_mismatch": first,
        "all_reduction_fibers_have_exactly_four_lifts": sorted(set(fiber_counts.values())) == [4],
        "fiber_lift_count": 4,
    }


def closed_form_rate(s):
    return Fraction(9, 20) + Fraction(1, 7 * 2 ** (s - 1)) + Fraction(1, 1120 * 16 ** (s - 1))


def build_exact_chain(n, max_m):
    s = n // 2 - 1
    L = s + 1
    reduced_elements = 1 << (2 * s)
    zpairs = [split_index(z, s) for z in range(reduced_elements)]

    multiply = {}
    for a in zpairs:
        for z in zpairs:
            multiply[(a, z)] = pair_mul(a, z, L)

    znorms = [qnorm_xy(x, y, L) for x, y in zpairs]

    def increment(aidx, bidx):
        a = split_index(aidx, s)
        b = split_index(bidx, s)
        values = []
        for z in zpairs:
            w = pair_add(b, multiply[(a, z)])
            values.append(qnorm_xy(w[0], w[1], L))
        return pack_components(values, L)

    raw_increments = []
    for aidx in range(reduced_elements):
        for bidx in range(reduced_elements):
            raw_increments.append(increment(aidx, bidx))
    increment_counter = Counter(raw_increments)
    sample_total = reduced_elements * reduced_elements

    group = GroupCoordinates(increment_counter)
    if not group.self_test():
        raise AssertionError("group coordinate roundtrip failed")

    increment_coords = Counter()
    outside = 0
    for state, multiplicity in increment_counter.items():
        try:
            increment_coords[group.coordinate(state)] += multiplicity
        except ValueError:
            outside += 1
    if outside:
        raise AssertionError("increment outside its generated group")

    counts = [0] * group.size
    for coord, multiplicity in increment_coords.items():
        counts[coord] = multiplicity

    acceptance = []
    accepting_states = 0
    for coord in range(group.size):
        state = group.element(coord)
        ok = any(component(state, z, L) == 0 for z in range(reduced_elements))
        acceptance.append(ok)
        accepting_states += ok

    covariance_classes = []
    initial_coords = {}
    for c in range(1 << L):
        initial = pack_components([c ^ znorms[z] for z in range(reduced_elements)], L)
        try:
            initial_coords[c] = group.coordinate(initial)
            in_group = True
        except ValueError:
            in_group = False
        covariance_classes.append({"c": c, "initial_state_in_subgroup": in_group})
    if not all(row["initial_state_in_subgroup"] for row in covariance_classes):
        raise AssertionError("covariance initial state outside generated subgroup")

    transform = fwht(counts)
    power = [1] * group.size
    finite_rows = []
    inverse_matches_direct_m1 = None
    for m in range(1, max_m + 1):
        power = [power[i] * transform[i] for i in range(group.size)]
        distribution = inverse_fwht(power)
        expected_total = sample_total ** m
        if sum(distribution) != expected_total:
            raise AssertionError("distribution total mismatch")
        if m == 1:
            inverse_matches_direct_m1 = distribution == counts
            if not inverse_matches_direct_m1:
                raise AssertionError("one-step inverse transform does not match increment law")
        class_rows = []
        for c in range(1 << L):
            initial = initial_coords[c]
            accepted = sum(
                distribution[y]
                for y in range(group.size)
                if acceptance[initial ^ y]
            )
            class_rows.append({
                "covariance_class": c,
                "accepted_sequences": str(accepted),
                "total_sequences": str(expected_total),
                "fraction": str(Fraction(accepted, expected_total)),
            })
        rates = [Fraction(row["accepted_sequences"]) / Fraction(row["total_sequences"]) for row in class_rows]
        limit = closed_form_rate(s)
        finite_rows.append({
            "m": m,
            "classes": class_rows,
            "minimum_fraction": str(min(rates)),
            "maximum_fraction": str(max(rates)),
            "maximum_absolute_deviation_from_limit": str(max(abs(rate - limit) for rate in rates)),
        })

    stationary_fraction = Fraction(accepting_states, group.size)
    theorem_fraction = closed_form_rate(s)
    return {
        "n": n,
        "s": s,
        "output_q_length": L,
        "reduced_witnesses": reduced_elements,
        "reduced_sample_pairs": sample_total,
        "increment_support_size": len(increment_counter),
        "zero_increment_multiplicity": increment_counter.get(0, 0),
        "group_rank": group.rank,
        "group_size": group.size,
        "accepting_states": accepting_states,
        "stationary_fraction": str(stationary_fraction),
        "closed_form_fraction": str(theorem_fraction),
        "stationary_matches_closed_form": stationary_fraction == theorem_fraction,
        "covariance_classes": covariance_classes,
        "inverse_transform_m1_matches_increment_law": inverse_matches_direct_m1,
        "finite_rows": finite_rows,
        "increment_coordinate_counts": {str(k): v for k, v in sorted(increment_coords.items())},
        "group_coordinate_self_test": True,
    }


def q_power_table(n, L):
    powers = sigma_powers(n)
    qt = tmul(2, sigma(2, n, powers), n)
    out = [1]
    for _ in range(1, L):
        out.append(tmul(out[-1], qt, n))
    return out, powers


def qcoords_to_t(c, qpowers):
    out = 0
    for i, value in enumerate(qpowers):
        if (c >> i) & 1:
            out ^= value
    return out


def direct_reduced_brute_force(n, chain, max_m):
    """Direct t-basis one-sample census and, at n=4, two-sample census."""
    s = n // 2 - 1
    L = s + 1
    k = n - 2
    size = 1 << k
    qpowers, powers = q_power_table(n, L)
    norm_cache = [tnorm(x, n, powers) for x in range(1 << n)]
    product_cache = [[tmul(a, z, n) for z in range(size)] for a in range(size)]
    sample_total = size * size
    rows = []
    for m in range(1, max_m + 1):
        class_rows = []
        for c in range(1 << L):
            et = qcoords_to_t(c, qpowers)
            accepted = 0
            public_count = sample_total ** m
            for public in range(public_count):
                cursor = public
                samples = []
                for _ in range(m):
                    a = cursor & (size - 1)
                    b = (cursor >> k) & (size - 1)
                    cursor >>= 2 * k
                    samples.append((a, b))
                pass_accept = False
                for z in range(size):
                    value = et ^ norm_cache[z]
                    for a, b in samples:
                        value ^= norm_cache[b ^ product_cache[a][z]]
                    if value == 0:
                        pass_accept = True
                        break
                accepted += pass_accept
            class_rows.append({
                "covariance_class": c,
                "accepted_sequences": accepted,
                "total_sequences": public_count,
                "fraction": str(Fraction(accepted, public_count)),
            })
        rows.append({"m": m, "classes": class_rows})
    comparisons = []
    for row in rows:
        m = row["m"]
        chain_row = next(x for x in chain["finite_rows"] if x["m"] == m)
        exact_match = True
        for direct_class, chain_class in zip(row["classes"], chain_row["classes"]):
            if int(chain_class["accepted_sequences"]) != direct_class["accepted_sequences"]:
                exact_match = False
        comparisons.append({"m": m, "direct_matches_chain": exact_match})
    return {"rows": rows, "comparisons": comparisons, "all_compared_rows_match": all(x["direct_matches_chain"] for x in comparisons)}


def relaxation_comparison(s):
    rows = []
    for sp in range(1, s + 1):
        rows.append({
            "s": sp,
            "even_relaxation_precision": 2 * sp + 2,
            "stationary_rate": str(closed_form_rate(sp)),
            "decimal": float(closed_form_rate(sp)),
        })
    return rows


def analyze(n, max_m, direct_m):
    started = time.time()
    invariance = full_precision_invariance(n)
    chain = build_exact_chain(n, max_m)
    direct = direct_reduced_brute_force(n, chain, direct_m)
    s = n // 2 - 1
    return {
        "n": n,
        "invariance": invariance,
        "chain": chain,
        "direct_reduced_bruteforce": direct,
        "relaxation_ladder_comparison": relaxation_comparison(s),
        "runtime_seconds": round(time.time() - started, 3),
    }


def main():
    analyses = [
        analyze(4, max_m=12, direct_m=2),
        analyze(8, max_m=12, direct_m=1),
    ]
    out = {
        "experiment": "exact_full_precision_acceptance",
        "method": "exact exhaustive invariance plus exact finite xor-chain integer Walsh-Hadamard transforms; no Monte Carlo",
        "seed": None,
        "parameters": {"dimensions": [4, 8], "maximum_m": 12, "direct_bruteforce_rows": {"4": 2, "8": 1}},
        "analyses": analyses,
        "summary": {
            "full_invariance_zero_mismatches": all(row["invariance"]["mismatches"] == 0 for row in analyses),
            "stationary_matches_closed_form": all(row["chain"]["stationary_matches_closed_form"] for row in analyses),
            "direct_bruteforce_matches_chain": all(row["direct_reduced_bruteforce"]["all_compared_rows_match"] for row in analyses),
            "interpretation": "at exact precision n=2s+2, the compressed chain is an exact quotient by proved high-bit invariance, not a relaxation",
        },
        "negative_controls": {
            "inverse_transform_checked_at_m1": all(row["chain"]["inverse_transform_m1_matches_increment_law"] for row in analyses),
            "reduction_fibers_uniform": all(row["invariance"]["all_reduction_fibers_have_exactly_four_lifts"] for row in analyses),
            "zero_increment_positive": all(row["chain"]["zero_increment_multiplicity"] > 0 for row in analyses),
        },
    }
    path = ROOT / "results" / "exact_full_precision_acceptance.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["summary"], indent=2))
    for row in analyses:
        print(json.dumps({
            "n": row["n"],
            "s": row["chain"]["s"],
            "group_rank": row["chain"]["group_rank"],
            "stationary": row["chain"]["stationary_fraction"],
            "last_m": row["chain"]["finite_rows"][-1],
            "runtime_seconds": row["runtime_seconds"],
        }, indent=2))


if __name__ == "__main__":
    main()
