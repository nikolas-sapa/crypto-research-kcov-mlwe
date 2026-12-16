"""Exact finite validation of the invlim(2) polar high-digit lifting lemma."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "invlim2_polar_lifting.json"


def qmul(x, y, L):
    out = 0
    yy = y
    m = (1 << L) - 1
    while x:
        if x & 1:
            out ^= yy & m
        x >>= 1
        yy <<= 1
    return out


def qaddmul3(a, b, c, L):
    return a ^ b ^ c


def pnorm(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def residual(H, A, B, D, x, z1, L):
    tr = qmul(2, qmul(A, z1, L) ^ qmul(B, x, L), L)
    return D ^ qmul(H, pnorm(x, z1, L), L) ^ tr


def shiftpair(x, y, r):
    return (x << r, y << r)


def check_transition(L, mutate=False):
    # At output precision L+1, perturb a lower witness modulo q^(L-1)
    # by q^(L-1)e, where e0,e1 are single q-digits.
    outL = L + 1
    checks = 0
    failures = []
    ml = (1 << L) - 1
    mw = (1 << (L - 1)) - 1
    for H in range(1 << L):
        for A in range(1 << L):
            for B in range(1 << L):
                # Low precision residuals are enough: D cancels in the difference.
                D = 0
                for x0 in range(1 << (L - 1)):
                    for z0 in range(1 << (L - 1)):
                        for e0 in range(2):
                            for e1 in range(2):
                                dx, dz = shiftpair(e0, e1, L - 1)
                                xp, zp = (x0 + dx) & ml, (z0 + dz) & ml
                                before = residual(H, A, B, D, x0, z0, outL)
                                after = residual(H, A, B, D, xp, zp, outL)
                                delta = before ^ after
                                bracket = qmul(H, (x0 * e1 + e0 * z0) & 1, outL) ^ ((A * e1 + e0 * B) & 1)
                                expected = qmul(2 ** L, bracket, outL)
                                quadratic = qmul(H, pnorm(e0, e1, outL), outL)
                                expected ^= qmul(2 ** (2 * (L - 1)), quadratic, outL)
                                if mutate:
                                    expected ^= qmul(2 ** L, 1, outL)
                                checks += 1
                                if delta != expected and len(failures) < 5:
                                    failures.append({"L": L, "H": H, "A": A, "B": B, "x": x0, "z1": z0, "e0": e0, "e1": e1, "delta": delta, "expected": expected})
    return checks, failures


def main():
    rows = []
    for L in (2, 3, 4):
        checks, failures = check_transition(L)
        rows.append({"output_precision": L + 1, "lower_witness_precision": L - 1, "checks": checks, "failures": failures, "pass": not failures, "linear_regime": L >= 3})
    mutant_checks, mutant_failures = check_transition(2, mutate=True)
    result = {
        "experiment": "invlim(2) polar high-digit lifting lemma finite validation",
        "lemma": "B_N(z,e)=q(x_z e1+e0 z1); perturbing z by q^(L-1)e changes the residual by q^L[H(xe1+e0z1)+(Ae1+e0B)] + q^(2(L-1))H N(e) modulo q^(L+1); for L>=3 the quadratic term vanishes",
        "consequence": "a lower witness lifts across the next output bit whenever its linear coefficient vector (H z1+B, H x+A) is nonzero; critical obstruction requires degeneracy of that vector",
        "rows": rows,
        "negative_control": {
            "mutation": "flip the predicted bracket bit",
            "checks": mutant_checks,
            "fails_as_required": len(mutant_failures) > 0,
            "failure_count_capped": len(mutant_failures),
        },
        "scope": "local exact algebra lemma only; does not yet prove the valuation-critical ladder or invlim(2)",
    }
    result["all_pass"] = all(r["pass"] for r in rows) and result["negative_control"]["fails_as_required"]
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(OUT), "rows": [(r["output_precision"], r["checks"]) for r in rows]}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
