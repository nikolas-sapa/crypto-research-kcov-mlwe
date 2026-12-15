"""Exact finite verification for the hard-core polarization repair lane.

Checks the algebraic mechanism behind the corrected target decomposition
T = E/q^s + (1+q^s)Q(b).  Finite hit rates are boundary-affected and are
reported, not treated as the inverse-limit proof.
"""
import json
import math
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    out = 0
    for i in range(k):
        if (a >> i) & 1:
            for j in range(k - i):
                if (b >> j) & 1:
                    out ^= 1 << (i + j)
    return out


def qform(a0, a1, k):
    mask = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & mask)


def valuation(x):
    return (x & -x).bit_length() - 1


@lru_cache(maxsize=None)
def norm_data(k):
    dist = defaultdict(int)
    for a0 in range(1 << k):
        for a1 in range(1 << k):
            dist[qform(a0, a1, k)] += 1
    return dict(dist), set(dist)


def frac(num, den):
    g = math.gcd(num, den)
    return [num // g, den // g]


def deep_distribution(k, s):
    dist, _ = norm_data(k)
    vals = [x for x in dist if x]
    out = defaultdict(int)
    for x in vals:
        for y in vals:
            w = x ^ y
            if w and valuation(w) >= s:
                out[w] += dist[x] * dist[y]
    return dict(out)


def hit_measure(s, ell, use_norm_term=True, factor=None):
    k = s + ell
    mask = (1 << ell) - 1
    dist_l, image_l = norm_data(ell)
    deep = deep_distribution(k, s)
    factor = (1 + (1 << s)) if factor is None else factor
    scaled = defaultdict(int)
    if use_norm_term:
        for z, count in dist_l.items():
            if z:
                scaled[qmul(factor, z, ell)] += count
    hit = total = omitted_hit = 0
    for w, ew in deep.items():
        base = (w >> s) & mask
        if use_norm_term:
            for z, cz in scaled.items():
                weight = ew * cz
                total += weight
                hit += weight * ((base ^ z) in image_l)
        else:
            total += ew
            hit += ew * (base in image_l)
        omitted_hit += ew * (base in image_l)
    return {
        "s": s,
        "quotient_precision": ell,
        "source_precision": k,
        "hits": hit,
        "total": total,
        "hit_ratio": frac(hit, total),
        "omitted_norm_term_hit_ratio": frac(omitted_hit, total),
        "hit_minus_half": frac(hit - total // 2, total) if total % 2 == 0 else [2 * hit - total, 2 * total],
    }


def unit_factor_check(s, ell):
    factor = 1 + (1 << s)
    dist, _ = norm_data(ell)
    preimages = [(a0, a1) for a0 in range(1 << ell) for a1 in range(1 << ell)
                 if qform(a0, a1, ell) == factor]
    correct_scaled = defaultdict(int)
    for z, count in dist.items():
        correct_scaled[qmul(factor, z, ell)] += count
    correct_is_norm_distribution = correct_scaled == defaultdict(int, dist)
    wrong_factor = 3
    wrong_scaled = defaultdict(int)
    for z, count in dist.items():
        wrong_scaled[qmul(wrong_factor, z, ell)] += count
    return {
        "s": s,
        "precision": ell,
        "factor": factor,
        "factor_mod4": factor & 3,
        "norm_preimage_count": len(preimages),
        "correct_scaled_distribution_equals_norm_distribution": correct_is_norm_distribution,
        "wrong_1_plus_q_scaled_distribution_differs": wrong_scaled != defaultdict(int, dist),
    }


def main():
    factor_checks = [unit_factor_check(s, ell) for s in (2, 3) for ell in (4, 5)]
    rows = [hit_measure(s, ell) for s in (2, 3) for ell in (3, 4, 5, 6)]
    omitted_controls = [hit_measure(s, ell, use_norm_term=False) for s in (2,) for ell in (4, 5)]
    result = {
        "experiment": "hardcore-polarization-repair",
        "method": "exact weighted integer enumeration in F2[q]/q^K; no randomness",
        "factor_checks": factor_checks,
        "target_rows": rows,
        "omitted_norm_term_controls": omitted_controls,
        "interpretation": "finite boundary-affected exact evidence for the corrected target mechanism; inverse-limit critical-bit proof is in notes/kcov3/HARDCORE_POLARIZATION_REPAIR.md",
    }
    ok = all(
        row["factor_mod4"] == 1
        and row["norm_preimage_count"] > 0
        and row["correct_scaled_distribution_equals_norm_distribution"]
        and row["wrong_1_plus_q_scaled_distribution_differs"]
        for row in factor_checks
    ) and all(
        row["hit_ratio"] != row["omitted_norm_term_hit_ratio"]
        for row in rows
    )
    result["all_pass"] = ok
    out = ROOT / "results" / "hardcore_repair_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
