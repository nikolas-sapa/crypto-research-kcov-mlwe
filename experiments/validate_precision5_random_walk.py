"""Exact precision-five/six residual random-walk analysis.

The artifact independently recomputes the finite low-bit consistency model,
checks its reduction assumptions exhaustively, and validates the finite Markov
chain against direct brute-force enumeration at one and two samples.
"""
import json
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]


def tmul(x, y, r):
    out = 0
    xx = x
    i = 0
    while xx:
        if xx & 1:
            yy = y
            j = 0
            while yy:
                if (yy & 1) and i + j < r:
                    out ^= 1 << (i + j)
                yy >>= 1
                j += 1
        xx >>= 1
        i += 1
    return out


def sigma(x, r):
    # sigma(t)=t/(1+t)=t+t^2+...+t^(r-1) modulo t^r in characteristic two.
    st = sum(1 << i for i in range(1, r))
    out = 0
    for i in range(r):
        if (x >> i) & 1:
            power = 1 if i == 0 else st
            for _ in range(1, i):
                power = tmul(power, st, r)
            out ^= power if i else x & 1
    return out


def sigma_direct(x, r):
    # The constant coefficient is fixed; positive powers are substituted.
    st = sum(1 << i for i in range(1, r))
    powers = [1]
    for _ in range(1, r):
        powers.append(tmul(powers[-1], st, r))
    out = x & 1
    for i in range(1, r):
        if (x >> i) & 1:
            out ^= powers[i]
    return out


def norm(x, r):
    return tmul(x, sigma_direct(x, r), r)


def gf2_basis(elements):
    basis = {}
    for value in elements:
        x = value
        while x:
            i = x.bit_length() - 1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return basis


def independent_rows(row_basis):
    # Convert pivot echelon rows into one independent row per pivot.  Any such
    # set spans the same vector space; the coordinate order is arbitrary but fixed.
    return [row_basis[i] for i in sorted(row_basis, reverse=True)]


def xor_closure(generators):
    values = {0}
    changed = True
    while changed:
        changed = False
        for x in list(values):
            for y in generators:
                z = x ^ y
                if z not in values:
                    values.add(z)
                    changed = True
    return values


def subgroup_from_increments(increments):
    basis = gf2_basis(increments)
    group = {0}
    for row in basis.values():
        group |= {x ^ row for x in list(group)}
    return group, len(basis)


def make_coordinate_map(norm_image):
    norm_closure = xor_closure(norm_image)
    rows = independent_rows(gf2_basis(norm_closure))
    dimension = len(rows)
    assert len(norm_closure) == 1 << dimension
    coords = {}
    for c in range(1 << dimension):
        value = 0
        for j, row in enumerate(rows):
            if (c >> j) & 1:
                value ^= row
        assert value in norm_closure
        assert value not in coords
        coords[value] = c
    return sorted(norm_closure), rows, coords, dimension


def analyze_precision(r):
    # For r in {5,6}, exhaustive checks below show that precision-r norm values
    # depend only on input coefficients below t^4.  Consequently z,a_i,b_i can
    # be represented by four bits each.
    k = 4
    candidate_count = 1 << k
    full_count = 1 << r
    norm_image = {norm(x, r) for x in range(full_count)}
    closure, rows, coords, dimension = make_coordinate_map(norm_image)
    assert dimension == 3

    invariance = {
        "norm_low4": all(norm(x, r) == norm(x & 15, r) for x in range(full_count)),
        "residual_low4": all(
            norm(b ^ tmul(a, z, r), r) == norm((b & 15) ^ tmul(a & 15, z & 15, r), r)
            for a in range(full_count)
            for b in range(full_count)
            for z in range(full_count)
        ),
        "norm_image_in_closure": all(x in coords for x in norm_image),
    }

    def pack(components):
        state = 0
        for i, component in enumerate(components):
            state |= component << (dimension * i)
        return state

    def accepting(state):
        mask = (1 << dimension) - 1
        return any((state >> (dimension * z)) & mask == 0 for z in range(candidate_count))

    def increment(a, b):
        return pack(coords[norm(b ^ tmul(a, z, r), r)] for z in range(candidate_count))

    increments = [increment(a, b) for a in range(16) for b in range(16)]
    increment_counter = Counter(increments)
    group, rank = subgroup_from_increments(increment_counter)

    norm_index = [coords[norm(z, r)] for z in range(candidate_count)]
    covariance_index = {value: coords[value] for value in closure}
    initials = {}
    stationary = {}
    for value in closure:
        state = pack(covariance_index[value] ^ norm_index[z] for z in range(candidate_count))
        coset = [state ^ h for h in group]
        accepted = sum(accepting(x) for x in coset)
        initials[value] = state
        stationary[value] = {
            "in_subgroup": state in group,
            "accepting_states": accepted,
            "coset_size": len(coset),
            "fraction": str(Fraction(accepted, len(coset))),
            "rate": accepted / len(coset),
        }

    def exact_distribution(m, initial):
        dp = {initial: 1}
        items = list(increment_counter.items())
        for _ in range(m):
            nxt = defaultdict(int)
            for state, count in dp.items():
                for inc, multiplicity in items:
                    nxt[state ^ inc] += count * multiplicity
            dp = dict(nxt)
        return dp

    finite_rows = []
    for m in range(1, 9):
        class_rows = []
        for value in closure:
            dp = exact_distribution(m, initials[value])
            accepted = sum(count for state, count in dp.items() if accepting(state))
            total = 256 ** m
            class_rows.append({
                "covariance": value,
                "accepted": accepted,
                "total": total,
                "fraction": str(Fraction(accepted, total)),
                "rate": accepted / total,
            })
        finite_rows.append({
            "m": m,
            "classes": class_rows,
            "maximum_fraction": max((Fraction(row["accepted"], row["total"]) for row in class_rows)).__str__(),
            "maximum_rate": max(row["rate"] for row in class_rows),
        })

    # Independent brute-force validation at m=1,2 over every reduced covariance
    # class, public tuple, and candidate witness.
    norm_cache = [norm(x, r) for x in range(16)]
    product_cache = [[tmul(a, z, r) for z in range(16)] for a in range(16)]

    def brute_accepts(m, covariance):
        accepted = 0
        total = 256 ** m
        for public in range(total):
            # Recompute per candidate below.  This direct loop deliberately does
            # not use the Markov-chain state representation.
            pass_accept = False
            for z in range(16):
                value = norm_cache[z] ^ covariance
                cursor = public
                for _ in range(m):
                    a = cursor & 15
                    b = (cursor >> 4) & 15
                    cursor >>= 8
                    value ^= norm_cache[(b ^ product_cache[a][z]) & 15]
                if value == 0:
                    pass_accept = True
                    break
            accepted += pass_accept
        return accepted, total

    brute_rows = []
    for m in (1, 2):
        for value in closure:
            accepted, total = brute_accepts(m, value)
            row = next(row for row in finite_rows[m - 1]["classes"] if row["covariance"] == value)
            brute_rows.append({
                "m": m,
                "covariance": value,
                "brute_accepted": accepted,
                "markov_accepted": row["accepted"],
                "total": total,
                "matches": accepted == row["accepted"],
            })

    return {
        "precision": r,
        "norm_image": sorted(norm_image),
        "norm_closure": closure,
        "closure_basis_rows": rows,
        "closure_dimension": dimension,
        "candidate_bits": k,
        "candidate_count": candidate_count,
        "invariance": invariance,
        "increment_count_total": len(increments),
        "increment_support_size": len(increment_counter),
        "increment_zero_multiplicity": increment_counter[0],
        "increment_multiplicities_sorted": sorted(increment_counter.values()),
        "generated_subgroup_rank": rank,
        "generated_subgroup_size": len(group),
        "initial_states_in_subgroup": all(row["in_subgroup"] for row in stationary.values()),
        "stationary_by_covariance": {str(key): value for key, value in stationary.items()},
        "stationary_random_acceptance": stationary[closure[0]]["fraction"],
        "stationary_advantage": str(1 - Fraction(stationary[closure[0]]["fraction"])),
        "finite_rows": finite_rows,
        "brute_force_crosschecks": brute_rows,
        "brute_force_crosschecks_pass": all(row["matches"] for row in brute_rows),
    }


def main():
    started = time.time()
    analyses = [analyze_precision(r) for r in (5, 6)]
    result = {
        "model": "precision-five and precision-six residual finite random walks",
        "counting_convention": "reduced low-bit transcript counts; every reduced class has equal full-precision lift multiplicity",
        "analyses": analyses,
        "precision5_matches_precision6_stationary": analyses[0]["stationary_random_acceptance"] == analyses[1]["stationary_random_acceptance"],
        "all_crosschecks_pass": all(row["brute_force_crosschecks_pass"] for row in analyses),
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "precision5_random_walk.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "precision5_stationary_random_acceptance": analyses[0]["stationary_random_acceptance"],
        "precision5_stationary_advantage": analyses[0]["stationary_advantage"],
        "precision6_stationary_random_acceptance": analyses[1]["stationary_random_acceptance"],
        "precision5_m2_maximum": analyses[0]["finite_rows"][1]["maximum_fraction"],
        "all_crosschecks_pass": result["all_crosschecks_pass"],
        "seconds": result["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
