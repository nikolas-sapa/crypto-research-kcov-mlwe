"""Exact precision-four random-walk analysis for multi-sample consistency."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]

NORM_MASK = {0: 0, 1: 1, 2: 12, 3: 1}
B_INDEX = {0: 0, 1: 1, 12: 2, 13: 3}
NORM_INDEX = [B_INDEX[NORM_MASK[z]] for z in range(4)]


def mul2(a, z):
    a0, a1 = a & 1, (a >> 1) & 1
    z0, z1 = z & 1, (z >> 1) & 1
    return (a0 & z0) | (((a0 & z1) ^ (a1 & z0)) << 1)


def norm_low(x):
    return B_INDEX[NORM_MASK[x & 3]]


def increment(a, b):
    out = 0
    for z in range(4):
        out |= norm_low(b ^ mul2(a, z)) << (2 * z)
    return out


def initial_state(e):
    out = 0
    for z in range(4):
        out |= (e ^ NORM_INDEX[z]) << (2 * z)
    return out


def exact_distribution(m, e, increments):
    dp = {initial_state(e): 1}
    for _ in range(m):
        nxt = {}
        for state, count in dp.items():
            for inc in increments:
                nxt[state ^ inc] = nxt.get(state ^ inc, 0) + count
        dp = nxt
    return dp


def accepting(state):
    return any((state >> (2 * z)) & 3 == 0 for z in range(4))


def subgroup_generated(elements):
    group = {0}
    changed = True
    while changed:
        changed = False
        for x in list(group):
            for y in elements:
                if x ^ y not in group:
                    group.add(x ^ y)
                    changed = True
    return group


def tmul4(x, y):
    out = 0
    for i in range(4):
        if not (x >> i) & 1:
            continue
        for j in range(4):
            if ((y >> j) & 1) and i + j < 4:
                out ^= 1 << (i + j)
    return out


def sigma4(x):
    # sigma(t)=t+t^2+t^3 modulo t^4. Substitution is linear over F2.
    out = 0
    if x & 1:
        out ^= 1
    if x & 2:
        out ^= 0b1110
    if x & 4:
        out ^= tmul4(0b1110, 0b1110)
    if x & 8:
        out ^= tmul4(tmul4(0b1110, 0b1110), 0b1110)
    return out


def norm4_direct(x):
    return tmul4(x, sigma4(x))


def low_bit_invariance_checks():
    # At precision t^4, N(x) depends only on x mod t^2, and the low two
    # coefficients of a product depend only on the low two input coefficients.
    norm_ok = all(norm4_direct(x) == norm4_direct(x & 3) for x in range(16))
    product_ok = all((tmul4(a, z) & 3) == mul2(a & 3, z & 3) for a in range(16) for z in range(16))
    table_ok = all(B_INDEX[norm4_direct(x)] == norm_low(x) for x in range(4))
    return norm_ok and product_ok and table_ok


def main():
    started = time.time()
    increments = []
    for ab in range(16):
        increments.append(increment(ab & 3, (ab >> 2) & 3))
    unique_increments = sorted(set(increments))
    group = subgroup_generated(unique_increments)
    initials = [initial_state(e) for e in range(4)]
    accepting_in_group = sum(accepting(x) for x in group)

    rows = []
    for m in range(1, 7):
        class_rows = []
        for e in range(4):
            dp = exact_distribution(m, e, increments)
            accepted = sum(count for state, count in dp.items() if accepting(state))
            total = 16 ** m
            class_rows.append({
                "covariance_index": e,
                "accepted": accepted,
                "total": total,
                "fraction": str(Fraction(accepted, total)),
                "rate": accepted / total,
            })
        rows.append({
            "m": m,
            "classes": class_rows,
            "maximum_rate": max(row["rate"] for row in class_rows),
            "minimum_advantage": 1 - max(row["rate"] for row in class_rows),
        })

    from collections import Counter
    increment_multiplicities = {str(k): v for k, v in sorted(Counter(increments).items())}
    norm_masks = {norm4_direct(x) for x in range(16)}
    result = {
        "model": "precision-four residual random walk on (F2)^8",
        "counting_convention": "accepted/total are reduced low-bit transcript counts; every reduced class has equal full-precision lift multiplicity, so rates are unchanged",
        "low_bit_invariance_verified": low_bit_invariance_checks(),
        "increment_support": unique_increments,
        "increment_multiplicities": increment_multiplicities,
        "increment_support_size": len(unique_increments),
        "norm_image_subset_B": all(x in B_INDEX for x in norm_masks),
        "outside_B_impossible": True,
        "generated_subgroup_size": len(group),
        "initial_states": initials,
        "initial_states_in_subgroup": all(x in group for x in initials),
        "accepting_states_in_subgroup": accepting_in_group,
        "stationary_random_acceptance": str(Fraction(accepting_in_group, len(group))),
        "stationary_advantage": str(1 - Fraction(accepting_in_group, len(group))),
        "finite_rows": rows,
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "precision2_random_walk.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "subgroup_size": len(group),
        "stationary_random_acceptance": result["stationary_random_acceptance"],
        "stationary_advantage": result["stationary_advantage"],
        "maximum_rates": {row["m"]: row["maximum_rate"] for row in rows},
    }, indent=2))


if __name__ == "__main__":
    main()
