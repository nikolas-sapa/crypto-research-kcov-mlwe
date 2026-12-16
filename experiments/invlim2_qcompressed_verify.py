"""Exact compressed invlim(2) q-coordinate evidence through q-length 7."""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BINARY = ROOT / "work" / "invlim2_qcompressed"
SOURCE = ROOT / "experiments" / "invlim2_qcompressed.c"

EXPECTED = {
    2: Fraction(155, 256),
    3: Fraction(17475, 32768),
    4: Fraction(2086499, 4194304),
    5: Fraction(257464035, 536870912),
}


def compile_binary():
    BINARY.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-pthread", "-o", str(BINARY), str(SOURCE)], check=True)


def frac_json(value):
    return {"numerator": value.numerator, "denominator": value.denominator, "decimal": float(value)}


def main():
    compile_binary()
    rows = []
    controls = []
    for L in range(2, 8):
        raw = json.loads(subprocess.check_output([str(BINARY), str(L)], text=True))
        accepts = int(raw["accepts"])
        total = int(raw["total"])
        ratio = Fraction(accepts, total)
        strata = []
        for item in raw["strata"]:
            aa, tt = int(item["accepts"]), int(item["total"])
            strata.append({
                "q_valuation": item["q_valuation"],
                "accepts": str(aa),
                "total": str(tt),
                "acceptance": frac_json(Fraction(aa, tt)) if tt else None,
            })
        row = {
            "q_precision": L,
            "state_dimension": raw["dimension"],
            "accepts": str(accepts),
            "total": str(total),
            "acceptance": frac_json(ratio),
            "residual_from_9_over_20": frac_json(ratio - Fraction(9, 20)),
            "by_H_q_valuation": strata,
        }
        rows.append(row)
        if L in EXPECTED:
            controls.append({"q_precision": L, "matches_prior_exact_row": ratio == EXPECTED[L], "expected": str(EXPECTED[L]), "actual": str(ratio)})
    result = {
        "experiment": "compressed exact invlim(2) q-coordinate finite evidence",
        "method": "exact q-pair compressed state convolution with inert high polar digits removed; signed 128-bit Walsh-Hadamard transforms; exhaustive reduced witnesses; no randomness",
        "compression": "q-length L uses state dimension 4L-2 rather than the naive flattened t dimension; q-length 5 exactly reproduces the prior K=9 row, confirming the precision pairing and compression; q-lengths 6 and 7 are new exact rows",
        "scope": "uniform-bit rank-one independent-covariance model; exact finite evidence, not an inverse-limit theorem",
        "rows": rows,
        "validation_controls": controls,
        "negative_control": {
            "prior_direct_control": "results/invlim2_exact.json already shows omission of the polar term fails at K=3",
            "compression_control": "q-lengths 2 through 5 exactly reproduce independently computed flattened-t rows",
        },
    }
    result["all_pass"] = all(row["matches_prior_exact_row"] for row in controls)
    out = ROOT / "results" / "invlim2_qcompressed.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(out), "newest": rows[-1]["acceptance"]}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
