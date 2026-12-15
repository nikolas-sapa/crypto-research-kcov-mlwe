"""Exact invlim(2) finite-precision evidence, with a K=3 direct control."""
import json
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from local_units import norm, sigma, tmul  # noqa: E402


def compile_c():
    out = ROOT / "work" / "invlim2_exact_bin"
    out.parent.mkdir(exist_ok=True)
    if not out.exists():
        subprocess.run(["gcc", "-O3", "-o", str(out), str(ROOT / "experiments" / "invlim2_exact.c")], check=True)
    return out


def frac_json(x):
    f = Fraction(x)
    return {"numerator": f.numerator, "denominator": f.denominator, "decimal": float(f)}


def c_rows(binary, max_K):
    rows = []
    for K in range(3, max_K + 1):
        d = json.loads(subprocess.check_output([str(binary), str(K)], text=True))
        rows.append({
            "precision": K,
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


def direct_K3_control():
    K = 3
    N = 1 << K
    one = [0] * N
    for x in range(N):
        one[norm(x, K)] += 1
    three = [0] * N
    for a, wa in enumerate(one):
        for b, wb in enumerate(one):
            for c, wc in enumerate(one):
                three[a ^ b ^ c] += wa * wb * wc
    direct = 0
    no_polar = 0
    total = 2 ** (7 * K)
    for E, ew in enumerate(three):
        if not ew:
            continue
        for a1 in range(N):
            na1, sa1 = norm(a1, K), sigma(a1, K)
            for b1 in range(N):
                nb1, y1, d1 = norm(b1, K), tmul(sa1, b1, K), E ^ norm(b1, K)
                for a2 in range(N):
                    na2, sa2 = norm(a2, K), sigma(a2, K)
                    for b2 in range(N):
                        H = 1 ^ na1 ^ na2
                        y = y1 ^ tmul(sa2, b2, K)
                        D = d1 ^ norm(b2, K)
                        ok = no = False
                        for z in range(N):
                            polar = tmul(y, sigma(z, K), K) ^ tmul(sigma(y, K), z, K)
                            if D ^ tmul(H, norm(z, K), K) ^ polar == 0:
                                ok = True
                                break
                            if D ^ tmul(H, norm(z, K), K) == 0:
                                no = True
                        direct += ew if ok else 0
                        no_polar += ew if no else 0
    return {"precision": K, "total": str(total),
            "direct_accepts": str(direct), "direct_acceptance": frac_json(Fraction(direct, total)),
            "omitted_polar_accepts": str(no_polar),
            "omitted_polar_acceptance": frac_json(Fraction(no_polar, total))}


def main(max_K=9):
    rows = c_rows(compile_c(), max_K)
    control = direct_K3_control()
    result = {
        "experiment": "invlim(2) exact finite evidence",
        "method": "exact state convolution over (H,y,D) plus exhaustive witness enumeration; no Monte Carlo",
        "model": "t-adic local precision K; covariance E=N(s)+N(e1)+N(e2); two uniform samples",
        "negative_control_passed": control["direct_accepts"] == rows[0]["accepts"],
        "negative_control": control,
        "rows": rows,
        "conjecture": {"invlim_2": "9/20", "basis": "monotone trend through K=9; exact, non-load-bearing"},
    }
    out = ROOT / "results" / "invlim2_exact.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["negative_control_passed"], "artifact": str(out)}))
    return 0 if result["negative_control_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 9))
