"""Exact validation of unit scaling laws for xor sums of norm draws."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    m = (1 << k) - 1
    for i in range(k):
        if (a >> i) & 1:
            r ^= (b << i) & m
    return r


def qnorm(a0, a1, k):
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & m)


def xor_convolve(a, b):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                out[i ^ j] += x * y
    return out


def distributions(k):
    n = 1 << k
    base = [0] * n
    for a0 in range(n):
        for a1 in range(n):
            base[qnorm(a0, a1, k)] += 1
    units = list(range(1, n, 2))
    scaled = {}
    for u in units:
        row = [0] * n
        for x, w in enumerate(base):
            row[qmul(u, x, k)] = w
        scaled[u] = row
    return base, units, scaled


def convolve_scales(scaled, scales):
    n = len(next(iter(scaled.values())))
    out = [1] + [0] * (n - 1)
    for s in scales:
        out = xor_convolve(out, scaled[s])
    return out


def check_precision(k):
    base, units, scaled = distributions(k)
    xor2 = xor_convolve(base, base)
    xor5 = convolve_scales(scaled, [1] * 5)

    multiplication_failures = []
    for u in units:
        permuted = [0] * len(xor2)
        for x, w in enumerate(xor2):
            permuted[qmul(u, x, k)] = w
        if permuted != xor2:
            multiplication_failures.append(u)

    pair_rows = []
    pair_failures = []
    pair_negative_mismatches = 0
    pair_negative_equalities = 0
    for a in units:
        for b in units:
            product = qmul(a, b, k)
            norm_class = ((product >> 1) & 1) == 0
            same = xor_convolve(scaled[a], scaled[b]) == xor2
            pair_rows.append({"a": a, "b": b, "product": product, "norm_unit_product": norm_class, "equal": same})
            if norm_class and not same:
                pair_failures.append({"a": a, "b": b})
            if not norm_class:
                pair_negative_mismatches += int(not same)
                pair_negative_equalities += int(same)

    probe_units = [u for u in (1, 3, 5, 7) if u in units]
    five_rows = []
    five_failures = []
    five_negative_mismatches = 0
    five_negative_equalities = 0
    for a in probe_units:
        for b in probe_units:
            for c in probe_units:
                for d in probe_units:
                    for e in probe_units:
                        scales = [a, b, c, d, e]
                        product = 1
                        for u in scales:
                            product = qmul(product, u, k)
                        norm_class = ((product >> 1) & 1) == 0
                        same = convolve_scales(scaled, scales) == xor5
                        if len(five_rows) < 12:
                            five_rows.append({"scales": scales, "product": product, "norm_unit_product": norm_class, "equal": same})
                        if norm_class and not same:
                            five_failures.append({"scales": scales, "product": product})
                        if not norm_class:
                            five_negative_mismatches += int(not same)
                            five_negative_equalities += int(same)

    return {
        "precision": k,
        "unit_count": len(units),
        "xor2_unit_multiplication_failures": multiplication_failures[:8],
        "xor2_unit_multiplication_pass": not multiplication_failures,
        "pair_cases": len(pair_rows),
        "pair_normclass_failures": pair_failures[:5],
        "pair_nonnorm_control_mismatches": pair_negative_mismatches,
        "pair_nonnorm_control_equalities": pair_negative_equalities,
        "pair_law_pass": not pair_failures and pair_negative_mismatches > 0,
        "xor5_probe_cases": len(probe_units) ** 5,
        "xor5_probe_examples": five_rows,
        "xor5_normclass_failures": five_failures[:5],
        "xor5_nonnorm_control_mismatches": five_negative_mismatches,
        "xor5_nonnorm_control_equalities": five_negative_equalities,
        "xor5_law_pass": not five_failures and five_negative_mismatches > 0,
        "pass": not multiplication_failures and not pair_failures and pair_negative_mismatches > 0 and not five_failures and five_negative_mismatches > 0,
    }


def main():
    rows = [check_precision(k) for k in (3, 4, 5)]
    ok = all(r["pass"] for r in rows)
    out = {
        "experiment": "unit-scaled xor norm convolution laws",
        "method": "exact integer convolution of truncated norm distributions; scaled distributions obtained by exact unit permutation",
        "theorem_laws": [
            "xor-two norm distribution is invariant under multiplication by every fixed unit",
            "if units a,b have ab in 1+q^2O then aX+bY has the unscaled xor-two law",
            "if five unit scales have product in 1+q^2O then the scaled xor-five law equals the unscaled xor-five law",
        ],
        "rows": rows,
        "negative_control_meaning": "products outside the norm-unit class must mismatch the unscaled law; mismatch counts are positive in every audited precision",
        "all_pass": ok,
    }
    (ROOT / "results" / "scaled_norm_xor.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
