"""Hostile finite audit of the invlim(2) valuation-critical ladder.

This validates exact finite evidence and derives the sharp candidate. It does not
claim an inverse-limit theorem.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "invlim2_qcompressed.json"
OUT = ROOT / "results" / "invlim2_critical_ladder.json"


def crit(v, L):
    if v == 0:
        return Fraction(2 ** (4 * L) - 1, 2 ** (5 * L + 1))
    return Fraction(((8 ** v - 1) // 7) * 2 ** (4 * L - 4 * v + 3) - 1, 2 ** (5 * L + v + 1))


def geom_pow(coeff, base_exp, start):
    r = Fraction(2) ** base_exp
    return coeff * r ** start / (1 - r)


def candidate_total():
    a0 = Fraction(16, 31)
    a1 = Fraction(95, 248)
    b2 = Fraction(57, 128)
    p = lambda e: Fraction(2) ** e
    dsum = (
        geom_pow(Fraction(1, 7) * p(1), -4, 2)
        - geom_pow(Fraction(1, 7) * p(1), -7, 2)
        - geom_pow(p(-2), -7, 2)
    )
    tsum = (
        geom_pow(Fraction(1, 7) * p(2), -4, 2)
        - geom_pow(Fraction(1, 7) * p(2), -7, 2)
        - geom_pow(Fraction(1, 31) * p(3), -7, 2)
    )
    return Fraction(1, 2) * a0 + Fraction(1, 4) * a1 + b2 / 4 - dsum - tsum


def stratum_limit(v):
    if v == 0:
        return Fraction(16, 31)
    if v == 1:
        return Fraction(95, 248)
    # Birth recursion B_{x+1}=B_x-d(x,x), then subtract the infinite critical tail.
    birth = {2: Fraction(57, 128)}
    for x in range(2, v):
        birth[x + 1] = birth[x] - crit(x, x)
    av = Fraction(8 ** v - 1, 7)
    tail = av * Fraction(2) ** (-6 * v + 3) - Fraction(2) ** (-6 * v + 4) / 31
    return birth[v] - tail


def ratio(row):
    return Fraction(int(row["accepts"]), int(row["total"]))


def sratio(row, v):
    item = row["by_H_q_valuation"][v]
    return Fraction(int(item["accepts"]), int(item["total"]))


def main():
    data = json.loads(SRC.read_text())
    rows = {int(r["q_precision"]): r for r in data["rows"]}
    transition_checks = []
    for L in range(2, 7):
        if L not in rows or L + 1 not in rows:
            continue
        for v in range(0, L + 1):
            actual = sratio(rows[L], v) - sratio(rows[L + 1], v)
            expected = crit(v, L)
            transition_checks.append({
                "valuation": v,
                "transition": [L, L + 1],
                "actual": str(actual),
                "expected": str(expected),
                "pass": actual == expected,
            })
    birth_checks = []
    for v in range(2, 7):
        if v in rows and v + 1 in rows:
            actual = sratio(rows[v], v) - sratio(rows[v + 1], v + 1)
            expected = crit(v, v)
            birth_checks.append({
                "valuation_transition": [v, v + 1],
                "actual": str(actual),
                "expected": str(expected),
                "pass": actual == expected,
            })
    cand = candidate_total()
    residuals = []
    for L, row in sorted(rows.items()):
        residuals.append({"q_precision": L, "residual_from_candidate": str(ratio(row) - cand)})
    mutant = Fraction((8 ** (2 - 1)) * 2 ** (4 * 5 - 4 * 2 + 3) - 1, 2 ** (5 * 5 + 2 + 1))
    true_val = crit(2, 5)
    negative_control = {
        "mutation": "replace the exact coefficient a_v=(8^v-1)/7 by the nearby geometric coefficient 8^(v-1)",
        "mutant_at_v2_L5": str(mutant),
        "true_at_v2_L5": str(true_val),
        "fails_as_required": mutant != true_val,
    }
    result = {
        "experiment": "invlim(2) valuation-critical ladder hostile finite audit",
        "status": "exact finite evidence and sharp inverse-limit candidate; no inverse-limit theorem claimed",
        "critical_law": "v=0: (2^(4L)-1)/2^(5L+1); v>=1: [((8^v-1)/7)2^(4L-4v+3)-1]/2^(5L+v+1)",
        "transition_checks": transition_checks,
        "collapsed_birth_checks": birth_checks,
        "stratum_limit_candidates": {str(v): str(stratum_limit(v)) for v in range(0, 8)},
        "candidate": {
            "value": str(cand),
            "numerator": cand.numerator,
            "denominator": cand.denominator,
            "decimal": float(cand),
            "difference_from_9_over_20": str(cand - Fraction(9, 20)),
        },
        "residuals_from_candidate": residuals,
        "negative_control": negative_control,
        "scope_boundary": "uniform-bit rank-one independent-covariance model; exact finite q-length rows through 7 only",
    }
    result["all_pass"] = (
        all(x["pass"] for x in transition_checks)
        and all(x["pass"] for x in birth_checks)
        and negative_control["fails_as_required"]
        and cand == Fraction(9088, 19685)
    )
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(OUT), "candidate": str(cand), "transitions": len(transition_checks), "births": len(birth_checks)}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
