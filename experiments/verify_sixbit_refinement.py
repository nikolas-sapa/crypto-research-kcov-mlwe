"""Verifier for the six-bit affine refinement theorem (compiled exact audit)."""
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_compiled():
    src = ROOT / "experiments" / "sixbit_refinement.c"
    with tempfile.TemporaryDirectory() as td:
        binary = os.path.join(td, "sixbit")
        cc = subprocess.run(["cc", "-O3", "-o", binary, str(src)], capture_output=True)
        if cc.returncode != 0:
            cc = subprocess.run(["gcc", "-O3", "-o", binary, str(src)], capture_output=True)
        if cc.returncode != 0:
            return {"pass": False, "error": "compile failure"}
        run = subprocess.run([binary], capture_output=True, text=True)
    out = run.stdout

    def grab(pat):
        m = re.search(pat, out)
        return int(m.group(1)) if m else None

    return {
        "states_tested": grab(r"states_tested (\d+)"),
        "affine_failures": grab(r"aff_fail (\d+)"),
        "inheritance_failures": grab(r"inherit_fail (\d+)"),
        "coefficient_failures": grab(r"coef_fail (\d+)"),
        "coefficient_rows": grab(r"coef_rows (\d+)"),
        "acceptance_model_comparisons": grab(r"compared (\d+)"),
        "acceptance_model_mismatches": grab(r"model_mismatch (\d+)"),
        "mutated_control_failures": grab(r"control_fail (\d+)"),
        "pass": run.returncode == 0,
        "raw": out.strip().splitlines(),
    }


def main():
    row = run_compiled()
    ok = bool(row.get("pass"))
    out = {
        "experiment": "six-bit affine refinement theorem",
        "method": "compiled exhaustive exact audit at precision pair 3->4",
        "theorem": "bit_L(F') = obs(z) ^ d ^ a*z1[0] ^ b*z0[0] ^ h*n0(z) ^ e0*(B0^H0*z1[0]) ^ e1*(A0^H0*z0[0]); lower output digits inherited exactly",
        "row": row,
        "all_pass": ok,
    }
    (ROOT / "results" / "sixbit_refinement.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
