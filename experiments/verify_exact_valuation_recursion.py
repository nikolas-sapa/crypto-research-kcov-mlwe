"""Exact q-adic valuation recursion repair artifact.

This is a model-internal exact symbolic computation. It replaces the false
fresh-uniform layer law by the exact valuation/collision law of
E/q^2 + Q(c). Truncated rows are exact rational partial sums; the memo states
the infinite series and error-control interpretation.
"""
import json
from fractions import Fraction as F
from decimal import Decimal, getcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
getcontext().prec = 60


def dec(x):
    return str(Decimal(x.numerator) / Decimal(x.denominator))


def valuation_tail(s):
    return F(1, 2) ** (s - 1) - 2 * F(1, 4) ** s


def hardcore_hit(s):
    return F(1, 2) + F(1, 28 * (2**s - 1))


def compute(gamma_max=48, val_max=90, cancel_max=50):
    p = [F(1, 2) ** (j + 1) for j in range(val_max)]
    # X=v(E)-2 conditioned on v(E)>=2.  Exact inverse-limit law derived in
    # INVERSE_LIMIT_VALUATION_REPAIR.md.
    den = 1 - F(1, 4)
    px = [p[w] * (1 - F(3, 2) * F(1, 2) ** (2 + w)) / den for w in range(val_max)]

    def outcome(L, gamma, eps, vg):
        if vg < min(L, gamma):
            return "D"
        if L < gamma:
            return "S"
        if L > gamma:
            return "H"
        if vg > gamma:
            return "S"
        return "S" if eps == 0 else "D"

    per_gamma = []
    for gamma in range(gamma_max):
        cat = {k: F(0) for k in ("S", "D", "H")}
        hardhit = F(0)
        for x in range(val_max):
            if not px[x]:
                continue
            for j in range(val_max):
                L, eps = divmod(j, 2)
                base = px[x] * p[j]
                if x != j:
                    events = ((base, min(x, j)),)
                else:
                    events = [(base / 2, j + 1)]
                    events.extend((base / 2 * F(1, 2) ** (l + 1), j + 2 + l) for l in range(cancel_max))
                for weight, vg in events:
                    out = outcome(L, gamma, eps, vg)
                    cat[out] += weight
                    if out == "H":
                        hardhit += weight * hardcore_hit(gamma + 2)
        per_gamma.append({"gamma": gamma, **cat, "hard_hit": hardhit})

    totals = {k: F(0) for k in ("S", "D", "H", "hard_hit")}
    for row in per_gamma:
        wg = F(1, 2) ** (row["gamma"] + 1)
        for k in totals:
            totals[k] += wg * row[k]
    return per_gamma, totals


def main():
    per, tot = compute()
    deep_pass = tot["S"] + tot["hard_hit"]
    a = F(3, 8) + F(3, 32) * deep_pass
    r = (F(4, 7) + a) / 2
    mass = tot["S"] + tot["D"] + tot["H"]
    tail_bound = F(1, 2) ** 40
    finite_rows = {
        "K8_nonunit": F(7461, 16384),
        "K9_nonunit": F(237853, 524288),
    }
    result = {
        "experiment": "exact q-adic valuation recursion repair",
        "scope": "superseded model-internal valuation repair series; final theorem is inverse-limit invariance with restricted primitive norm draw",
        "valuation_tail_formula_examples": {str(s): str(valuation_tail(s)) for s in range(2, 9)},
        "hardcore_hit_formula_examples": {str(s): str(hardcore_hit(s)) for s in range(2, 9)},
        "conditional_rho1_scaling_invariant_series": {
            "gamma_terms": 48,
            "valuation_terms": 90,
            "cancellation_terms": 50,
            "mass": str(mass),
            "mass_decimal": dec(mass),
            "S": str(tot["S"]),
            "S_decimal": dec(tot["S"]),
            "D": str(tot["D"]),
            "D_decimal": dec(tot["D"]),
            "H": str(tot["H"]),
            "H_decimal": dec(tot["H"]),
            "hard_hit_decimal": dec(tot["hard_hit"]),
            "hbar_decimal": dec(tot["hard_hit"] / tot["H"]),
            "deep_pass_decimal": dec(deep_pass),
            "a_decimal": dec(a),
            "r_decimal": dec(r),
            "conservative_truncation_interval_halfwidth": str(tail_bound),
        },
        "negative_controls": {
            "fresh_uniform_recursion": {"S": "11/15", "D": "2/15", "H": "2/15", "a": "9/20", "r": "143/280"},
            "unconditional_valuation_hardcore_hit": "4/7",
            "corrected_conditional_hbar_decimal": dec(tot["hard_hit"] / tot["H"]),
            "old_constants_differ_from_repaired_series": a != F(9, 20) and r != F(143, 280),
        },
        "finite_sequence_comparison": {
            "K8_nonunit": str(finite_rows["K8_nonunit"]),
            "K9_nonunit": str(finite_rows["K9_nonunit"]),
            "K8_minus_repaired_decimal": dec(finite_rows["K8_nonunit"] - a),
            "K9_minus_repaired_decimal": dec(finite_rows["K9_nonunit"] - a),
            "residual_ratio_decimal": dec((finite_rows["K8_nonunit"] - a) / (finite_rows["K9_nonunit"] - a)),
            "two_point_extrapolate_decimal": dec(2 * finite_rows["K9_nonunit"] - finite_rows["K8_nonunit"]),
        },
        "per_gamma_first_rows": [
            {
                "gamma": row["gamma"],
                "S_decimal": dec(row["S"]),
                "D_decimal": dec(row["D"]),
                "H_decimal": dec(row["H"]),
            }
            for row in per[:8]
        ],
    }
    ok = (
        valuation_tail(2) == F(3, 8)
        and hardcore_hit(2) == F(43, 84)
        and hardcore_hit(3) == F(99, 196)
        and result["negative_controls"]["old_constants_differ_from_repaired_series"]
        and abs(float(mass) - 1.0) < 1e-12
    )
    result["all_pass"] = ok
    out = ROOT / "results" / "exact_valuation_recursion.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok, "a_decimal": result["conditional_rho1_scaling_invariant_series"]["a_decimal"], "r_decimal": result["conditional_rho1_scaling_invariant_series"]["r_decimal"]}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
