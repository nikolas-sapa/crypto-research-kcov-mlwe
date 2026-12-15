"""Hostile reproducibility artifact for Theorem U and scrambling closure.

Exact integer enumeration throughout; no randomness is used.  The artifact checks:
1. multiplicativity of the q-coordinate norm under the correct ring law t^2 = qt + q,
   with the wrong law t^2 = q as a negative control;
2. finite norm-image form, cardinality, unit surjectivity, and equal fiber sizes within
   valuation strata;
3. the load-bearing fiber-bijection mechanism for every pair of same-stratum values at
   precision K=5;
4. full-tuple uniformity of post-normalization digits at positions 2 and higher for sums
   of independent norm draws and for multiplication by independent units;
5. independence of those high digits from the degree-one bit at small precision;
6. degree-one bias as a negative control: the corollaries must not be read as claiming
   uniformity of bit 1.

Output: results/theorem_u_verification.json.
"""
import json
import math
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def qmul(a, b, K):
    r = 0
    for i in range(K):
        if (a >> i) & 1:
            for j in range(K - i):
                if (b >> j) & 1:
                    r ^= 1 << (i + j)
    return r


def qform(a0, a1, K):
    m = (1 << K) - 1
    return qmul(a0, a0, K) ^ (((qmul(a0, a1, K) ^ qmul(a1, a1, K)) << 1) & m)


def tmul_correct(a0, a1, b0, b1, K):
    m = (1 << K) - 1
    q11 = qmul(a1, b1, K)
    return (qmul(a0, b0, K) ^ ((q11 << 1) & m),
            qmul(a0, b1, K) ^ qmul(a1, b0, K) ^ ((q11 << 1) & m))


def tmul_wrong(a0, a1, b0, b1, K):
    m = (1 << K) - 1
    return (qmul(a0, b0, K) ^ ((qmul(a1, b1, K) << 1) & m),
            qmul(a0, b1, K) ^ qmul(a1, b0, K))


def qinv(a, K):
    for x in range(1 << K):
        if qmul(a, x, K) == 1:
            return x
    raise ValueError("nonunit inverse requested")


def valuation(x):
    return (x & -x).bit_length() - 1


def norm_data(K):
    dist = defaultdict(int)
    fibers = defaultdict(list)
    for a0 in range(1 << K):
        for a1 in range(1 << K):
            v = qform(a0, a1, K)
            dist[v] += 1
            fibers[v].append((a0, a1))
    return dist, fibers


def check_multiplicativity(K=4):
    out = {}
    for name, mul in (("t^2=qt+q", tmul_correct), ("t^2=q_control", tmul_wrong)):
        failures = 0
        trials = 0
        for a0 in range(1 << K):
            for a1 in range(1 << K):
                qa = qform(a0, a1, K)
                for b0 in range(1 << K):
                    for b1 in range(1 << K):
                        c0, c1 = mul(a0, a1, b0, b1, K)
                        lhs = qform(c0, c1, K)
                        rhs = qmul(qa, qform(b0, b1, K), K)
                        failures += lhs != rhs
                        trials += 1
        out[name] = {"K": K, "trials": trials, "failures": failures}
    return out


def check_norm_image_and_fibers(K):
    dist, _ = norm_data(K)
    image = set(dist)
    form_violations = []
    for v in sorted(image):
        if v == 0:
            continue
        J = valuation(v)
        if ((v >> J) & 3) != 1:
            form_violations.append(v)
    units_total = sum(1 for u in range(1 << K) if (u & 3) == 1)
    units_missed = [u for u in range(1 << K) if (u & 3) == 1 and u not in image]
    strata = {}
    for v in image:
        if v == 0:
            continue
        J = valuation(v)
        strata.setdefault(J, []).append(v)
    rows = []
    for J in sorted(strata):
        sizes = [dist[v] for v in strata[J]]
        rows.append({
            "J": J,
            "values": len(strata[J]),
            "fiber_size_min": min(sizes),
            "fiber_size_max": max(sizes),
            "within_stratum_equal": len(set(sizes)) == 1,
            "expected_values_when_free_digits": (1 << max(K - J - 2, 0)),
        })
    return {
        "K": K,
        "image_size": len(image),
        "predicted_image_size": (1 << (K - 1)) + 1,
        "form_violations": len(form_violations),
        "form_violation_examples": form_violations[:4],
        "units_total": units_total,
        "units_missed": len(units_missed),
        "unit_miss_examples": units_missed[:4],
        "strata": rows,
        "all_theorem_range_strata_equal": all(
            row["within_stratum_equal"] for row in rows if row["J"] < K - 2
        ),
    }


def check_fiber_bijections(K=5):
    dist, fibers = norm_data(K)
    strata = defaultdict(list)
    for v in fibers:
        if v:
            strata[valuation(v)].append(v)
    pairs_tested = 0
    inputs_mapped = 0
    failures = []
    for J in sorted(strata):
        if J >= K - 2:
            continue
        Kl = K - J
        maskl = (1 << Kl) - 1
        vals = sorted(strata[J])
        for ii, v in enumerate(vals):
            for vp in vals[ii + 1:]:
                s, sp = v >> J, vp >> J
                u = qmul(sp, qinv(s & maskl, Kl), Kl)
                preimage = None
                for w0 in range(1 << Kl):
                    for w1 in range(1 << Kl):
                        if qform(w0, w1, Kl) == u:
                            preimage = (w0, w1)
                            break
                    if preimage is not None:
                        break
                if preimage is None:
                    failures.append({"v": v, "vp": vp, "failure": "ratio norm preimage missing"})
                    continue
                w0, w1 = preimage
                if (qform(w0, w1, K) & maskl) != u:
                    failures.append({"v": v, "vp": vp, "failure": "lift compatibility failed"})
                mapped = 0
                for a0, a1 in fibers[v]:
                    c0, c1 = tmul_correct(w0, w1, a0, a1, K)
                    mapped += qform(c0, c1, K) == vp
                inputs_mapped += len(fibers[v])
                if mapped != len(fibers[v]) or len(fibers[v]) != len(fibers[vp]):
                    failures.append({
                        "v": v, "vp": vp, "mapped": mapped,
                        "fiber_v": len(fibers[v]), "fiber_vp": len(fibers[vp]),
                    })
                pairs_tested += 1
    cross_control = None
    nonzero = [v for v in fibers if v]
    if len(nonzero) >= 2:
        v = nonzero[0]
        vp = next((x for x in nonzero if valuation(x) != valuation(v)), None)
        if vp is not None:
            w0, w1 = 1, 0
            mismatches = 0
            for a0, a1 in fibers[v]:
                c0, c1 = tmul_correct(w0, w1, a0, a1, K)
                mismatches += qform(c0, c1, K) != vp
            cross_control = {
                "v": v, "vp": vp, "mismatches_with_identity_map": mismatches,
                "control_failed_as_expected": mismatches > 0,
            }
    return {
        "K": K,
        "pairs_tested": pairs_tested,
        "inputs_mapped": inputs_mapped,
        "failures": failures,
        "failure_count": len(failures),
        "cross_stratum_negative_control": cross_control,
    }


def high_tuple_row(totals, K):
    rows = []
    for V in sorted(totals):
        nfree = K - V - 2
        if nfree < 1:
            continue
        data = totals[V]
        total = data["total"]
        npat = 1 << nfree
        counts = [data["high"][p] for p in range(npat)]
        uniform = bool(total) and len(set(counts)) == 1 and counts[0] * npat == total
        bit1_ones = data["bit1"][1]
        bit1_total = data["bit1"][0] + data["bit1"][1]
        independence = None
        if nfree >= 2 and total:
            independence = True
            for bit in (0, 1):
                bitcount = sum(data["joint"][(bit, p)] for p in range(4))
                for p in range(4):
                    highcount = sum(data["joint"][(bb, p)] for bb in (0, 1))
                    if data["joint"][(bit, p)] * total != bitcount * highcount:
                        independence = False
        rows.append({
            "V": V,
            "free_positions": nfree,
            "total_weight": total,
            "pattern_count": npat,
            "count_per_pattern_if_uniform": total // npat if total % npat == 0 else None,
            "high_tuple_uniform": uniform,
            "bit1_ones": bit1_ones,
            "bit1_total": bit1_total,
            "bit1_exactly_half": 2 * bit1_ones == bit1_total,
            "bit1_independent_of_first_two_high_bits": independence,
        })
    return rows


def check_sum_scrambling(K):
    dist, _ = norm_data(K)
    vals = [x for x in dist if x]
    totals = defaultdict(lambda: {
        "total": 0, "high": defaultdict(int), "bit1": [0, 0], "joint": defaultdict(int),
    })
    for x in vals:
        cx = dist[x]
        for y in vals:
            w = x ^ y
            if not w:
                continue
            V = valuation(w)
            nfree = K - V - 2
            if nfree < 1:
                continue
            weight = cx * dist[y]
            u = w >> V
            pat = (u >> 2) & ((1 << nfree) - 1)
            bit = (u >> 1) & 1
            row = totals[V]
            row["total"] += weight
            row["high"][pat] += weight
            row["bit1"][bit] += weight
            if nfree >= 2:
                row["joint"][(bit, pat & 3)] += weight
    rows = high_tuple_row(totals, K)
    return {"K": K, "rows": rows, "all_high_tuples_uniform": all(r["high_tuple_uniform"] for r in rows)}


def check_unit_multiplication_scrambling(K):
    dist, _ = norm_data(K)
    vals = [x for x in dist if x]
    totals = defaultdict(lambda: {
        "total": 0, "high": defaultdict(int), "bit1": [0, 0], "joint": defaultdict(int),
    })
    valuation_failures = 0
    for x in vals:
        cx = dist[x]
        vx = valuation(x)
        for h in range(1 << K):
            if not (h & 1):
                continue
            y = qmul(h, x, K)
            if not y:
                valuation_failures += 1
                continue
            V = valuation(y)
            valuation_failures += V != vx
            nfree = K - V - 2
            if nfree < 1:
                continue
            weight = cx
            u = y >> V
            pat = (u >> 2) & ((1 << nfree) - 1)
            bit = (u >> 1) & 1
            row = totals[V]
            row["total"] += weight
            row["high"][pat] += weight
            row["bit1"][bit] += weight
            if nfree >= 2:
                row["joint"][(bit, pat & 3)] += weight
    nonunit_valuation_failures = 0
    h = 2 if K > 1 else 0
    for x in vals:
        if x & 1:
            y = qmul(h, x, K)
            nonunit_valuation_failures += y == 0 or valuation(y) != valuation(x)
    rows = high_tuple_row(totals, K)
    return {
        "K": K,
        "rows": rows,
        "valuation_preservation_failures": valuation_failures,
        "nonunit_multiplier_control_valuation_failures": nonunit_valuation_failures,
        "all_high_tuples_uniform": all(r["high_tuple_uniform"] for r in rows),
    }


def check_deep_quotient_distribution(K, prefix_lengths=(2, 3, 4)):
    dist, _ = norm_data(K)
    vals = [x for x in dist if x]
    deep = defaultdict(int)
    total = 0
    for x in vals:
        cx = dist[x]
        for y in vals:
            w = x ^ y
            if w == 0 or valuation(w) >= 2:
                weight = cx * dist[y]
                deep[w] += weight
                total += weight
    full_length = K - 2
    full = defaultdict(int)
    nonzero_total = 0
    norm_image_hit_nonzero = 0
    small_dist, _ = norm_data(full_length)
    small_image = set(small_dist)
    for w, count in deep.items():
        if w:
            nonzero_total += count
            norm_image_hit_nonzero += count * ((w >> 2) in small_image)
        full[w >> 2] += count
    full_counts = [full[g] for g in range(1 << full_length)]
    prefixes = []
    for L in prefix_lengths:
        if L > full_length:
            continue
        mask = (1 << L) - 1
        hist = defaultdict(int)
        for w, count in deep.items():
            hist[(w >> 2) & mask] += count
        counts = [hist[g] for g in range(1 << L)]
        prefixes.append({
            "L": L,
            "counts": counts,
            "uniform": len(set(counts)) == 1,
            "min": min(counts),
            "max": max(counts),
        })
    return {
        "K": K,
        "interpretation": "distribution of g=(X+Y)/q^2 for independent norm draws X,Y conditioned on v_q(X+Y)>=2; zero residue included as a truncated-ring event",
        "total_weight": total,
        "zero_residue_weight": deep.get(0, 0),
        "nonzero_deep_weight": nonzero_total,
        "nonzero_quotient_norm_image_hits": norm_image_hit_nonzero,
        "nonzero_quotient_norm_image_ratio": [
            norm_image_hit_nonzero // math.gcd(norm_image_hit_nonzero, nonzero_total),
            nonzero_total // math.gcd(norm_image_hit_nonzero, nonzero_total),
        ] if nonzero_total else None,
        "full_quotient_counts": full_counts,
        "full_quotient_uniform": len(set(full_counts)) == 1,
        "prefixes": prefixes,
        "fresh_uniform_g_assumption_falsified": any(not row["uniform"] for row in prefixes),
    }


def main():
    result = {
        "experiment": "theorem-u-hostile-verification",
        "method": "exact integer enumeration; no randomness; bitmasks are coefficients of F2[q]/q^K",
        "seed": None,
        "multiplicativity": check_multiplicativity(4),
        "norm_image": [check_norm_image_and_fibers(K) for K in range(4, 9)],
        "fiber_bijections": check_fiber_bijections(5),
        "sum_scrambling": [check_sum_scrambling(K) for K in range(5, 9)],
        "unit_multiplication_scrambling": [check_unit_multiplication_scrambling(K) for K in range(5, 9)],
        "deep_quotient_distribution": [check_deep_quotient_distribution(K) for K in range(5, 9)],
    }
    norm_ok = all(
        row["image_size"] == row["predicted_image_size"]
        and row["form_violations"] == 0
        and row["units_missed"] == 0
        and row["all_theorem_range_strata_equal"]
        for row in result["norm_image"]
    )
    sum_rows = [r for block in result["sum_scrambling"] for r in block["rows"]]
    mult_rows = [r for block in result["unit_multiplication_scrambling"] for r in block["rows"]]
    independence_rows = [r for r in sum_rows + mult_rows if r["bit1_independent_of_first_two_high_bits"] is not None]
    negative_controls = {
        "wrong_law_multiplication_failures_positive":
            result["multiplicativity"]["t^2=q_control"]["failures"] > 0,
        "sum_bit1_bias_observed": any(not r["bit1_exactly_half"] for r in sum_rows),
        "fiber_cross_stratum_control_failed_as_expected":
            result["fiber_bijections"]["cross_stratum_negative_control"] is not None
            and result["fiber_bijections"]["cross_stratum_negative_control"]["control_failed_as_expected"],
        "nonunit_multiplier_control_failures_positive": any(
            block["nonunit_multiplier_control_valuation_failures"] > 0
            for block in result["unit_multiplication_scrambling"]
        ),
        "fresh_uniform_deep_quotient_falsified": all(
            block["fresh_uniform_g_assumption_falsified"]
            for block in result["deep_quotient_distribution"]
        ),
    }
    result["negative_controls"] = negative_controls
    ok = (
        result["multiplicativity"]["t^2=qt+q"]["failures"] == 0
        and norm_ok
        and result["fiber_bijections"]["failure_count"] == 0
        and all(block["all_high_tuples_uniform"] for block in result["sum_scrambling"])
        and all(block["all_high_tuples_uniform"] for block in result["unit_multiplication_scrambling"])
        and all(block["valuation_preservation_failures"] == 0 for block in result["unit_multiplication_scrambling"])
        and all(r["bit1_independent_of_first_two_high_bits"] for r in independence_rows)
        and all(negative_controls.values())
    )
    result["all_pass"] = ok
    out = REPO / "results" / "theorem_u_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
