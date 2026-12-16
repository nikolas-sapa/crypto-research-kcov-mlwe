"""Hostile exact audit of invlim(2) critical witness geometry."""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "experiments" / "invlim2_critical_states.c"
BIN = ROOT / "work" / "invlim2_critical_states"
OUT = ROOT / "results" / "invlim2_critical_states.json"


def run(L):
    return json.loads(subprocess.check_output([str(BIN), str(L)], text=True))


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


def norm_xor_distribution(k, power=5):
    n = 1 << k
    base = [0] * n
    for a0 in range(n):
        for a1 in range(n):
            base[qnorm(a0, a1, k)] += 1
    out = [1] + [0] * (n - 1)
    for _ in range(power):
        out = xor_convolve(out, base)
    return out


def nonzero_entries(arr):
    return {i: int(x) for i, x in enumerate(arr) if x is not None and int(x)}


def main():
    BIN.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-w", "-o", str(BIN), str(SRC)], check=True)
    rows = []
    for lowL in (3, 4, 5):
        x = run(lowL)
        critical = int(x["critical"])
        matrix = x["critical_valuation_ab_matrix"]
        nonunit_odd_mass = 0
        for v in range(1, lowL + 2):
            nonunit_odd_mass += sum(int(matrix[v][j]) for j in (1, 2, 3))
        witness_entries = nonzero_entries(x["critical_by_witness_count"])
        witness_law_checks = []
        # Exact nonzero valuation strata v<=lowL sit in count 2^(lowL+v-2).
        # Boundary/deep collapsed strata are checked only for power-of-two support.
        for v in range(0, lowL + 1):
            expected = 2 ** (lowL + v - 2)
            witness_law_checks.append({"valuation": v, "expected_witness_count": expected, "support_present": expected in witness_entries})
        support_powers = all(v > 0 and (v & (v - 1)) == 0 for v in witness_entries)
        row = {
            "lower_L": lowL,
            "upper_L": lowL + 1,
            "critical": x["critical"],
            "lifting_rule_mismatch": x["lifting_rule_mismatch"],
            "all_critical_witnesses_degenerate": int(x["critical_all_degenerate"]) == critical,
            "no_critical_nondegenerate": int(x["critical_with_nondegenerate"]) == 0,
            "no_critical_zero_obstruction": int(x["critical_with_zero_obstruction"]) == 0,
            "nonunit_odd_AB_critical_mass": str(nonunit_odd_mass),
            "nonunit_critical_mass_requires_even_AB": nonunit_odd_mass == 0,
            "witness_support_powers_of_two": support_powers,
            "witness_law_checks": witness_law_checks,
            "critical_by_valuation": x["critical_by_valuation"],
            "critical_valuation_ab_matrix": matrix,
        }
        uw = int(x["unit_weight"])
        unit_checks = []
        completion_pass = int(x["unit_completion_mismatch"]) == 0
        for v in range(0, lowL):
            aa, bb = map(int, x["unit_W_valuation_criticalbit"][v])
            val_ok = Fraction(aa + bb, uw) == Fraction(1, 2 ** (v + 1))
            deficit = Fraction(1, 2) - Fraction(bb, aa + bb)
            deficit_ok = deficit == Fraction(1, 2 ** (4 * v + 5))
            unit_checks.append({"valuation": v, "geometric_valuation": val_ok, "critical_bit_deficit": str(deficit), "deficit_formula": deficit_ok})
        crit_entries = []
        for v, rr in enumerate(x["unit_critical_W_valuation_criticalbit"]):
            for cb in range(2):
                if int(rr[cb]):
                    crit_entries.append((v, cb))
        critical_concentrated = crit_entries == [(lowL - 1, 1)]
        upperL = lowL + 1
        n = 1 << upperL
        reference = norm_xor_distribution(upperL, 5)
        reference_total = sum(reference)
        exacth_rows = x["unit_W_counts_exacth"]
        exacth_failures = []
        exacth_fibers = 0
        for h in range(1, n, 2):
            counts = list(map(int, exacth_rows[h][:n]))
            total = sum(counts)
            if not total:
                exacth_failures.append({"h": h, "reason": "missing unit fiber"})
                continue
            exacth_fibers += 1
            bad_positions = [z for z, (a, b) in enumerate(zip(counts, reference)) if Fraction(a, total) != Fraction(b, reference_total)]
            if bad_positions:
                exacth_failures.append({"h": h, "bad_positions": bad_positions[:8], "count": len(bad_positions)})
        even_h_mass = sum(sum(map(int, exacth_rows[h][:n])) for h in range(0, n, 2))
        control4 = norm_xor_distribution(upperL, 4)
        control4_total = sum(control4)
        aggregate_counts = list(map(int, x["unit_W_counts"][:n]))
        aggregate_total = sum(aggregate_counts)
        xor4_mismatches = sum(
            Fraction(a, aggregate_total) != Fraction(b, control4_total)
            for a, b in zip(aggregate_counts, control4)
        )
        exacth_identity_pass = not exacth_failures and exacth_fibers == n // 2 and even_h_mass == 0
        row["unit_W_counts_exacth"] = exacth_rows
        row["unit_completion_exact"] = completion_pass
        row["unit_W_exacth_xor5_identity"] = {
            "fibers_checked": exacth_fibers,
            "expected_odd_unit_fibers": n // 2,
            "failures": exacth_failures[:5],
            "even_h_mass": str(even_h_mass),
            "xor4_negative_control_mismatches": xor4_mismatches,
            "pass": exacth_identity_pass and xor4_mismatches > 0,
        }
        row["unit_W_distribution_checks"] = unit_checks
        row["unit_critical_concentrated_at_boundary"] = critical_concentrated
        row["pass"] = (
            int(x["lifting_rule_mismatch"]) == 0
            and row["all_critical_witnesses_degenerate"]
            and row["no_critical_nondegenerate"]
            and row["no_critical_zero_obstruction"]
            and row["nonunit_critical_mass_requires_even_AB"]
            and support_powers
            and all(c["support_present"] for c in witness_law_checks)
            and completion_pass
            and row["unit_W_exacth_xor5_identity"]["pass"]
            and critical_concentrated
            and all(c["geometric_valuation"] and c["deficit_formula"] for c in unit_checks)
        )
        rows.append(row)
    boundary = run(2)
    negative_control = {
        "transition": [2, 3],
        "reason": "quadratic perturbation term q^(2(L-1))H N(e) remains inside precision L+1",
        "lifting_rule_mismatch": boundary["lifting_rule_mismatch"],
        "fails_as_required": int(boundary["lifting_rule_mismatch"]) != 0,
    }
    result = {
        "experiment": "invlim(2) critical witness geometry exact audit",
        "status": "exact finite mechanism validation; not yet a finite-automaton proof of the critical ladder",
        "rows": rows,
        "negative_control": negative_control,
    }
    result["all_pass"] = all(r["pass"] for r in rows) and negative_control["fails_as_required"]
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(OUT), "rows": [(r["lower_L"], r["pass"]) for r in rows]}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
