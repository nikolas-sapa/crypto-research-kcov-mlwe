"""Hostile exact audit of invlim(2) critical witness geometry."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "experiments" / "invlim2_critical_states.c"
BIN = ROOT / "work" / "invlim2_critical_states"
OUT = ROOT / "results" / "invlim2_critical_states.json"


def run(L):
    return json.loads(subprocess.check_output([str(BIN), str(L)], text=True))


def nonzero_entries(arr):
    return {i: int(x) for i, x in enumerate(arr) if x is not None and int(x)}


def main():
    BIN.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-w", "-o", str(BIN), str(SRC)], check=True)
    rows = []
    for lowL in (3, 4):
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
        row["pass"] = (
            int(x["lifting_rule_mismatch"]) == 0
            and row["all_critical_witnesses_degenerate"]
            and row["no_critical_nondegenerate"]
            and row["no_critical_zero_obstruction"]
            and row["nonunit_critical_mass_requires_even_AB"]
            and support_powers
            and all(c["support_present"] for c in witness_law_checks)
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
