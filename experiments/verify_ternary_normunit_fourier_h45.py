"""Larger exact hostile audit for the ternary norm-unit Fourier theorem."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "experiments" / "ternary_normunit_fourier_h45.c"
BIN = ROOT / "work" / "ternary_normunit_fourier_h45"
OUT = ROOT / "results" / "ternary_normunit_fourier_h45.json"


def main():
    BIN.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-w", "-o", str(BIN), str(SRC)], check=True)
    output = subprocess.check_output([str(BIN)], text=True).strip()
    ok = "h4 total=1024 bad=0" in output and "h5 representative total=224 bad=0" in output
    result = {
        "experiment": "larger ternary norm-unit Fourier hostile audit",
        "rows": [
            {"height": 4, "scope": "all q^2 residue coefficient pairs and all height characters", "expected_output": "h4 total=1024 bad=0"},
            {"height": 5, "scope": "representative coefficient pairs and all height characters", "expected_output": "h5 representative total=224 bad=0"},
        ],
        "output": output,
        "all_pass": ok,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
