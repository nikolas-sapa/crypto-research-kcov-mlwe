"""Exact invlim(1) finite-precision evidence with a direct K=3 control."""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from local_units import norm, sigma, tmul  # noqa: E402


def compile_c():
    out = ROOT / "work" / "invlim1_exact_bin"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-o", str(out), str(ROOT / "experiments" / "invlim1_exact.c")], check=True)
    return out


def frac_json(x):
    f = Fraction(x)
    return {"numerator": f.numerator, "denominator": f.denominator, "decimal": float(f)}


def c_rows(binary, max_k):
    rows = []
    for k in range(3, max_k + 1):
        d = json.loads(subprocess.check_output([str(binary), str(k)], text=True))
        rows.append({
            "precision": k,
            "accepts": str(d["accepts"]),
            "total": str(d["total"]),
            "acceptance": frac_json(Fraction(int(d["accepts"]), int(d["total"]))),
            "by_H_valuation": [
                {
                    "H_valuation": r["h"],
                    "accepts": str(r["accepts"]),
                    "total": str(r["total"]),
                    "acceptance": frac_json(Fraction(int(r["accepts"]), int(r["total"]))) if int(r["total"]) else None,
                }
                for r in d["by_H"] if int(r["total"])
            ],
        })
    return rows


def direct_k3_control():
    k = 3
    n = 1 << k

    def polar(y, z):
        return tmul(y, sigma(z, k), k) ^ tmul(sigma(y, k), z, k)

    direct = 0
    omitted_polar = 0
    total = 2 ** (4 * k)
    for s in range(n):
        for e in range(n):
            cov = norm(s, k) ^ norm(e, k)
            for a in range(n):
                na, sa = norm(a, k), sigma(a, k)
                for b in range(n):
                    h = 1 ^ na
                    y = tmul(sa, b, k)
                    d = cov ^ norm(b, k)
                    ok = no_polar = False
                    for z in range(n):
                        if d ^ tmul(h, norm(z, k), k) ^ polar(y, z) == 0:
                            ok = True
                            break
                        if d ^ tmul(h, norm(z, k), k) == 0:
                            no_polar = True
                    direct += int(ok)
                    omitted_polar += int(no_polar)
    return {
        "precision": k,
        "total": str(total),
        "direct_accepts": str(direct),
        "direct_acceptance": frac_json(Fraction(direct, total)),
        "omitted_polar_accepts": str(omitted_polar),
        "omitted_polar_acceptance": frac_json(Fraction(omitted_polar, total)),
    }


def main(max_k=7):
    rows = c_rows(compile_c(), max_k)
    control = direct_k3_control()
    result = {
        "experiment": "invlim(1) exact finite evidence",
        "method": "exact state convolution over (H,y,D) plus exhaustive witness enumeration; no Monte Carlo",
        "model": "t-adic local precision K; covariance E=N(s)+N(e); one uniform sample; H=1+N(A)",
        "negative_control_passed": control["direct_accepts"] == rows[0]["accepts"],
        "negative_control": control,
        "rows": rows,
        "interpretation": "finite exact evidence only; not a proof of the inverse-limit constants",
    }
    out = ROOT / "results" / "invlim1_exact.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["negative_control_passed"], "artifact": str(out)}))
    return 0 if result["negative_control_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 7))
