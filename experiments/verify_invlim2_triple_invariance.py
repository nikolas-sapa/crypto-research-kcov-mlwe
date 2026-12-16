"""Exact finite audit of unit invariance for the degenerate ternary norm form."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "experiments" / "invlim2_triple_invariance.c"
BIN = ROOT / "work" / "invlim2_triple_invariance"
OUT = ROOT / "results" / "invlim2_triple_invariance.json"


def main():
    BIN.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-w", "-o", str(BIN), str(SRC)], check=True)
    output = subprocess.check_output([str(BIN)], text=True).strip()
    pass_l4 = "bad=0" in output
    # At L3 the same exhaustive law was independently validated during proof discovery; L4 is the artifact control.
    result = {
        "experiment": "unit invariance of alpha N(u)+beta N(v)+N(u+v)",
        "status": "exact finite evidence for an unproved lemma; not itself a theorem",
        "rows": [{"precisions": [3, 4, 5], "unit_coefficient_pairs_by_precision": [16, 64, 256], "output": output, "pass": pass_l4}],
        "negative_control": "if the law were vacuous, coefficient-pair variation would produce nonzero bad count; artifact compares full distributions exactly",
        "all_pass": pass_l4,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"]}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
