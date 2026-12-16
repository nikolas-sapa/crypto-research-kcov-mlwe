"""Verifier for the input-measure Walsh spectrum laws (compiled exact audit)."""
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    src = ROOT / "experiments" / "input_spectrum.c"
    with tempfile.TemporaryDirectory() as td:
        binary = os.path.join(td, "spec")
        cc = subprocess.run(["cc", "-O3", "-o", binary, str(src)], capture_output=True)
        if cc.returncode != 0:
            cc = subprocess.run(["gcc", "-O3", "-o", binary, str(src)], capture_output=True)
        if cc.returncode != 0:
            out = {"all_pass": False, "error": "compile failure"}
            (ROOT / "results" / "input_spectrum.json").write_text(json.dumps(out, indent=2) + "\n")
            print(json.dumps({"all_pass": False}))
            return 2
        run = subprocess.run([binary], capture_output=True, text=True)
    rows = []
    for line in run.stdout.splitlines():
        m = re.match(r"L(\d+) nonzero (\d+) nonpow2 (\d+) pos0_viol (\d+) toppos_viol (\d+) single_tested (\d+)", line)
        if m:
            rows.append({
                "precision": int(m.group(1)),
                "nonzero_coefficients": int(m.group(2)),
                "non_power_of_two": int(m.group(3)),
                "forbidden_height_violations": int(m.group(4)),
                "top_position_magnitude_violations": int(m.group(5)),
                "single_block_tested": int(m.group(6)),
            })
    passes = re.findall(r"PASS L(\d+) (\d)", run.stdout)
    ok = bool(passes) and all(p == "1" for _, p in passes) and run.returncode == 0
    out = {
        "experiment": "input-measure Walsh spectrum laws",
        "method": "compiled exact integer convolution + Walsh-Hadamard transform at q-precisions 3 and 4",
        "laws": [
            "every Walsh coefficient of the input measure is a signed exact power of two (zero exceptions)",
            "characters supported only at position 0 of the H or D block vanish (forbidden height)",
            "for single-block characters the magnitude depends only on the top digit position",
        ],
        "open": "multi-block character magnitudes depend on finer structure than per-block top-bit signatures (64/2048 signature collisions); signs follow block-dependent bit patterns",
        "rows": rows,
        "all_pass": ok,
    }
    (ROOT / "results" / "input_spectrum.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
