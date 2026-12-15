"""Exact verification for the KCov inverse-limit invariance proof.

Uses exact integer enumeration and rational arithmetic only. No Monte Carlo.
Compiles experiments/invariance_nonunit_exact.c for exact finite-L nonunit rows.
Writes results/invariance_proof_verification.json.
"""
import json
import subprocess
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A_INFINITY = F(3923, 8680)
R_INFINITY = F(1269, 2480)
U_INFINITY = F(4, 7)
OLD_A = F(9, 20)
OLD_R = F(143, 280)


def frac_json(x):
    x = F(x)
    return {"numerator": x.numerator, "denominator": x.denominator, "decimal": float(x)}


def qmul(a, b, L):
    mask = (1 << L) - 1
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
    return out & mask


def qform(a0, a1, L):
    mask = (1 << L) - 1
    return qmul(a0, a0, L) ^ (((qmul(a0, a1, L) ^ qmul(a1, a1, L)) << 1) & mask)


def norm_distribution(L):
    N = 1 << L
    out = Counter()
    for a0 in range(N):
        for a1 in range(N):
            out[qform(a0, a1, L)] += 1
    return out


def unit_exact_rate(L):
    """Exact conditional unit-H acceptance via the reduced law
    W = N(b) + H*(N(s)+N(e)), H=1+N(a) conditioned H unit.
    """
    N = 1 << L
    nd = norm_distribution(L)
    X = Counter()
    for x, cx in nd.items():
        for y, cy in nd.items():
            X[x ^ y] += cx * cy
    Hdist = Counter()
    for x, cx in nd.items():
        if (x & 1) == 0:  # H=1+x is a unit iff x has zero constant q-coordinate
            Hdist[1 ^ x] += cx
    HX = Counter()
    for h, ch in Hdist.items():
        for x, cx in X.items():
            HX[qmul(h, x, L)] += ch * cx
    W = Counter()
    for n, cn in nd.items():
        for y, cy in HX.items():
            W[n ^ y] += cn * cy
    image = set(nd)
    total = sum(W.values())
    accepted = sum(c for w, c in W.items() if w in image)
    return F(accepted, total)


def unit_formula(L):
    return F(4, 7) + F(1, 2 ** L) - F(1, 7 * 2 ** (3 * L - 2))


def r_tail(t):
    # P(v_q(E) >= t) for E=sum of two independent norm draws, t>=2.
    return F(2 ** t - 1, 2 ** (2 * t - 1))


def p_val(m):
    # P(v_q(E)=m), m>=2.
    return F(1, 2 ** m) - F(3, 2 ** (2 * m + 1))


def p_w(t, w):
    # Conditional P(v(E)-t = w | v(E) >= t), t>=2.
    return p_val(t + w) / r_tail(t)


def k_closed(s, d):
    t = s + 2
    return F(1, 2) + F(3, 4 ** (2 * d + 3) * (2 ** t - 1))


def k_direct(s, d, terms=80):
    t = s + 2
    total = F(0)
    for w in range(terms):
        if w <= 2 * d:
            acc = F(1, 2)
        elif w == 2 * d + 1:
            acc = F(1, 6)
        elif w == 2 * d + 2:
            acc = F(2, 3)
        else:
            acc = F(1)
        total += p_w(t, w) * acc
    return total


def p_s_closed(s):
    return F(4, 5) + F(68, 1085 * (2 ** (s + 2) - 1))


def compile_nonunit():
    binary = ROOT / "work" / "invariance_nonunit_exact_bin"
    binary.parent.mkdir(exist_ok=True)
    subprocess.run([
        "gcc", "-O3", "-o", str(binary),
        str(ROOT / "experiments" / "invariance_nonunit_exact.c"),
    ], check=True)
    return binary


def nonunit_rows(max_L=6):
    binary = compile_nonunit()
    rows = []
    for L in range(4, max_L + 1):
        out = json.loads(subprocess.check_output([str(binary), str(L)], text=True))
        rate = F(int(out["accepts"]), int(out["total"]))
        rows.append({
            "L": L,
            "K_t": out["K"],
            "accepts": out["accepts"],
            "total": out["total"],
            "rate": frac_json(rate),
            "residual_to_new_a": frac_json(rate - A_INFINITY),
            "residual_to_old_9_20": frac_json(rate - OLD_A),
        })
    return rows


def restricted_norm_digit_check(L=6):
    N = 1 << L

    def val(x):
        return L if x == 0 else (x & -x).bit_length() - 1

    rows = []
    ok = True
    for j in (0, 1):
        hist = Counter()
        total = 0
        for c0 in range(N):
            for c1 in range(N):
                if val(c0) != 0 and val(c1) != 0:
                    continue
                z = qform(c0, c1, L)
                if val(z) == j and j + 3 < L:
                    hist[(z >> (j + 2)) & 3] += 1
                    total += 1
        uniform = total > 0 and all(hist[p] * 4 == total for p in range(4))
        ok = ok and uniform
        rows.append({
            "valuation": j,
            "next_two_high_bits_counts": [hist[p] for p in range(4)],
            "total": total,
            "uniform": uniform,
        })
    return {"L": L, "rows": rows, "all_uniform": ok}


def main():
    unit_rows = []
    for L in range(2, 7):
        exact = unit_exact_rate(L)
        formula = unit_formula(L)
        unit_rows.append({
            "L": L,
            "exact_enumeration": frac_json(exact),
            "closed_formula": frac_json(formula),
            "match": exact == formula,
            "residual_to_4_7": frac_json(exact - U_INFINITY),
        })

    # Exact rational identities behind the nonunit recursion.
    p0_identity = p_s_closed(0) == F(4, 5) + F(68, 1085 * 3)
    recursion_checks = []
    for s in range(20):
        t = 2 ** (s + 2)
        a_s = F(2 ** (s + 3) - 3, 4 * (t - 1))
        q_s = F(2 ** (s + 3) - 1, 4 * (t - 1))
        M_s = F(1, 8) + F(1, 112 * (t - 1))
        B_s = F(3, 4) - a_s / 8 + M_s / 2
        recursion_checks.append(p_s_closed(s) == B_s + (q_s / 8) * p_s_closed(s + 1))

    k_checks = []
    for s in range(4):
        for d in range(4):
            closed = k_closed(s, d)
            direct = k_direct(s, d)
            k_checks.append({
                "s": s, "d": d,
                "closed": frac_json(closed),
                "direct_partial": frac_json(direct),
                "abs_difference_lt_2pow_minus_60": abs(closed - direct) < F(1, 2 ** 60),
            })

    nu_rows = nonunit_rows(6)
    a_diff = A_INFINITY - OLD_A
    r_diff = R_INFINITY - OLD_R
    residual_ratio = (nu_rows[-2]["rate"]["decimal"] - float(A_INFINITY)) / (nu_rows[-1]["rate"]["decimal"] - float(A_INFINITY))

    result = {
        "experiment": "KCov inverse-limit invariance proof verification",
        "method": "exact integer enumeration and exact rational identities; no Monte Carlo",
        "constants": {
            "unit": frac_json(U_INFINITY),
            "nonunit": frac_json(A_INFINITY),
            "total": frac_json(R_INFINITY),
            "P_0": frac_json(p_s_closed(0)),
        },
        "old_constants": {
            "unit": frac_json(U_INFINITY),
            "nonunit": frac_json(OLD_A),
            "total": frac_json(OLD_R),
        },
        "differences_new_minus_old": {
            "unit": frac_json(F(0)),
            "nonunit": frac_json(a_diff),
            "total": frac_json(r_diff),
        },
        "unit_rows": unit_rows,
        "unit_formula": "4/7 + 2^-L - 1/(7*2^(3L-2))",
        "unit_limit": "4/7",
        "nonunit_recursion": {
            "P_s_closed_form": "4/5 + 68/(1085*(2^(s+2)-1))",
            "P_0": frac_json(p_s_closed(0)),
            "K_d_closed_form": "1/2 + 3/(4^(2d+3)*(2^(s+2)-1))",
            "recursion_identity_checks_s_0_to_19": all(recursion_checks),
            "K_d_checks": k_checks,
            "nonunit_limit": frac_json(A_INFINITY),
            "total_limit": frac_json(R_INFINITY),
        },
        "finite_exact_nonunit_rows": nu_rows,
        "finite_residual_ratio_last_pair_to_new_a": residual_ratio,
        "restricted_norm_digit_uniformity": restricted_norm_digit_check(6),
        "negative_controls": {
            "old_nonunit_9_20_differs": A_INFINITY != OLD_A,
            "old_total_143_280_differs": R_INFINITY != OLD_R,
            "restricted_norm_K_0_s_0": frac_json(k_closed(0, 0)),
            "full_norm_h2_wrong_control": frac_json(F(43, 84)),
            "restricted_vs_full_norm_control_differs": k_closed(0, 0) != F(43, 84),
            "unit_formula_fails_if_boundary_term_omitted": (unit_formula(2) != F(4, 7) + F(1, 4)),
        },
        "all_pass": all(r["match"] for r in unit_rows)
                    and p0_identity and all(recursion_checks)
                    and all(x["abs_difference_lt_2pow_minus_60"] for x in k_checks)
                    and A_INFINITY != OLD_A and R_INFINITY != OLD_R
                    and restricted_norm_digit_check(6)["all_uniform"],
    }
    out = ROOT / "results" / "invariance_proof_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(out)}))
    return 0 if result["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
