"""Exact higher-precision residual random-walk analysis.

This artifact analyzes precision 7/8 and precision 9/10 relaxations of rank-one
mod-2 quadratic consistency.  It exhaustively checks the low-bit invariance
used to finiteize the problem, enumerates the increment law, computes the
generated xor subgroup and stationary accepting mass, and independently
cross-checks the one-sample rows by direct union enumeration.
"""
import json
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from local_units import norm, tmul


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


def coordinate_data(norm_image):
    closure = xor_closure(norm_image)
    pivot_basis = gf2_basis(closure)
    rows = [pivot_basis[i] for i in sorted(pivot_basis, reverse=True)]
    dimension = len(rows)
    if len(closure) != 1 << dimension:
        raise AssertionError("norm closure is not a full xor-coordinate subspace")
    coords = {}
    for c in range(1 << dimension):
        value = 0
        for j, row in enumerate(rows):
            if (c >> j) & 1:
                value ^= row
        if value in coords:
            raise AssertionError("coordinate collision")
        coords[value] = c
    if len(coords) != len(closure):
        raise AssertionError("coordinate map does not cover closure")
    return sorted(closure), rows, coords, dimension


def subgroup_from_increments(increments):
    basis = gf2_basis(increments)
    group = {0}
    for row in basis.values():
        group |= {x ^ row for x in list(group)}
    return group, len(basis)


def minimal_norm_bits(r):
    for k in range(1, r + 1):
        mask = (1 << k) - 1
        if all(norm(x, r) == norm(x & mask, r) for x in range(1 << r)):
            return k
    raise AssertionError("unreachable")


def analyze_precision(r):
    full_count = 1 << r
    k = minimal_norm_bits(r)
    low_mask = (1 << k) - 1
    norm_image = {norm(x, r) for x in range(full_count)}
    closure, basis_rows, coords, dimension = coordinate_data(norm_image)

    invariance = {
        "norm_depends_only_on_low_bits": all(
            norm(x, r) == norm(x & low_mask, r) for x in range(full_count)
        ),
        "product_low_bits_depend_only_on_low_bits": all(
            (tmul(a, z, r) & low_mask) == (tmul(a & low_mask, z & low_mask, r) & low_mask)
            for a in range(full_count)
            for z in range(full_count)
        ),
        "norm_image_in_closure": all(x in coords for x in norm_image),
    }
    if not all(invariance.values()):
        raise AssertionError((r, invariance))

    candidate_count = 1 << k
    width = 8
    if dimension > width:
        raise AssertionError("byte packing is too narrow")
    pair_side = 1 << k
    pair_count = pair_side * pair_side

    product_cache = [
        [tmul(a, z, r) & low_mask for z in range(pair_side)]
        for a in range(pair_side)
    ]
    norm_coord_cache = [coords[norm(x & low_mask, r)] for x in range(pair_side)]

    def pack(components):
        state = 0
        for i, component in enumerate(components):
            state |= component << (width * i)
        return state

    def accepting(state):
        return 0 in state.to_bytes(candidate_count, "little")

    increments = Counter()
    for a in range(pair_side):
        products = product_cache[a]
        for b in range(pair_side):
            increments[pack(norm_coord_cache[b ^ products[z]] for z in range(candidate_count))] += 1

    group, rank = subgroup_from_increments(increments)
    norm_at_candidates = [coords[norm(z, r)] for z in range(candidate_count)]

    def initial_state(covariance):
        c = coords[covariance]
        return pack(c ^ norm_at_candidates[z] for z in range(candidate_count))

    initials = {value: initial_state(value) for value in closure}
    stationary = {}
    for value, initial in initials.items():
        accepted = sum(accepting(initial ^ h) for h in group)
        stationary[value] = {
            "initial_in_subgroup": initial in group,
            "accepting_states": accepted,
            "coset_size": len(group),
            "fraction": str(Fraction(accepted, len(group))),
            "rate": accepted / len(group),
        }

    # Direct one-sample enumeration: for each reduced public pair, compute the
    # set of covariance coordinates for which some candidate witness exists.
    pair_masks = []
    for a in range(pair_side):
        products = product_cache[a]
        for b in range(pair_side):
            mask = 0
            for z in range(candidate_count):
                mask |= 1 << (norm_at_candidates[z] ^ norm_coord_cache[b ^ products[z]])
            pair_masks.append(mask)

    one_sample_rows = []
    for value in closure:
        c = coords[value]
        direct_accepted = sum((mask >> c) & 1 for mask in pair_masks)
        chain_accepted = sum(
            multiplicity
            for inc, multiplicity in increments.items()
            if accepting(initials[value] ^ inc)
        )
        total = pair_count
        one_sample_rows.append({
            "covariance": value,
            "direct_accepted": direct_accepted,
            "chain_accepted": chain_accepted,
            "total": total,
            "fraction": str(Fraction(direct_accepted, total)),
            "matches": direct_accepted == chain_accepted,
        })

    # Exact two-sample distribution.  The two-fold convolution is shared across
    # covariance classes; only the initial translation changes.
    two_fold = defaultdict(int)
    increment_items = list(increments.items())
    for x, cx in increment_items:
        for y, cy in increment_items:
            two_fold[x ^ y] += cx * cy
    two_total = pair_count * pair_count
    two_sample_rows = []
    for value, initial in initials.items():
        accepted = sum(count for state, count in two_fold.items() if accepting(initial ^ state))
        two_sample_rows.append({
            "covariance": value,
            "accepted": accepted,
            "total": two_total,
            "fraction": str(Fraction(accepted, two_total)),
            "rate": accepted / two_total,
        })

    return {
        "precision": r,
        "candidate_bits": k,
        "candidate_count": candidate_count,
        "public_pair_count_per_sample": pair_count,
        "norm_image": sorted(norm_image),
        "norm_closure": closure,
        "closure_basis_rows": basis_rows,
        "closure_dimension": dimension,
        "byte_packing_note": "states pack each coordinate in one byte; zero padding is an injective linear embedding and does not change xor-group rank",
        "invariance": invariance,
        "increment_total_count": sum(increments.values()),
        "increment_support_size": len(increments),
        "increment_zero_multiplicity": increments[0],
        "increment_multiplicities_sorted": sorted(increments.values()),
        "generated_subgroup_rank": rank,
        "generated_subgroup_size": len(group),
        "initial_states_in_subgroup": all(row["initial_in_subgroup"] for row in stationary.values()),
        "stationary_uniform_across_covariance": len({row["accepting_states"] for row in stationary.values()}) == 1,
        "stationary_by_covariance": {str(key): value for key, value in stationary.items()},
        "stationary_random_acceptance": stationary[closure[0]]["fraction"],
        "stationary_advantage": str(1 - Fraction(stationary[closure[0]]["fraction"])),
        "one_sample_rows": one_sample_rows,
        "one_sample_direct_crosschecks_pass": all(row["matches"] for row in one_sample_rows),
        "one_sample_maximum_fraction": str(max(Fraction(row["direct_accepted"], row["total"]) for row in one_sample_rows)),
        "two_sample_rows": two_sample_rows,
        "two_sample_maximum_fraction": str(max(Fraction(row["accepted"], row["total"]) for row in two_sample_rows)),
        "two_fold_support_size": len(two_fold),
    }


def main():
    started = time.time()
    analyses = [analyze_precision(r) for r in (7, 8, 9, 10)]
    result = {
        "model": "higher-precision residual finite random walks for exact mod-2 quadratic consistency",
        "counting_convention": "reduced low-bit transcript counts; every reduced class has equal full-precision lift multiplicity",
        "analyses": analyses,
        "paired_precision_stationary_matches": (
            analyses[0]["stationary_random_acceptance"] == analyses[1]["stationary_random_acceptance"]
            and analyses[2]["stationary_random_acceptance"] == analyses[3]["stationary_random_acceptance"]
        ),
        "all_one_sample_crosschecks_pass": all(a["one_sample_direct_crosschecks_pass"] for a in analyses),
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "residual_random_walk_ladder.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "precision7_stationary_random_acceptance": analyses[0]["stationary_random_acceptance"],
        "precision7_stationary_advantage": analyses[0]["stationary_advantage"],
        "precision9_stationary_random_acceptance": analyses[2]["stationary_random_acceptance"],
        "precision9_stationary_advantage": analyses[2]["stationary_advantage"],
        "precision7_m2_maximum": analyses[0]["two_sample_maximum_fraction"],
        "precision9_m2_maximum": analyses[2]["two_sample_maximum_fraction"],
        "paired_precision_stationary_matches": result["paired_precision_stationary_matches"],
        "all_one_sample_crosschecks_pass": result["all_one_sample_crosschecks_pass"],
        "seconds": result["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
