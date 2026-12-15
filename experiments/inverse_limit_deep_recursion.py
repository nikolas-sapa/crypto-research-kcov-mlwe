"""Exact inverse-limit deep-equation recursion audit.

Reproduces the exact measure computations and falsification checks behind
notes/kcov3/INVERSE_LIMIT_NONUNIT_STRATUM.md:

1. exact rational recursion measures S = 11/15, D = 2/15, H = 2/15;
2. the unconditional refutation arithmetic a_infty >= 111/256 > 3/7;
3. exact enumeration of the hard-core solvability measure mod q^K for small K
   (rho fixed to 1, exact per-rho invariance argument in the note);
4. exact finite falsification checks of the triangular solvability theorem T1
   and the stripping recursion T2 at small precision (bounded exhaustive or
   fixed-seed searches, not Monte Carlo evidence for the theorems).

Outputs results/inverse_limit_deep_recursion.json.
"""
import json
import time
from fractions import Fraction as F

OUT = "results/inverse_limit_deep_recursion.json"


def mask(K):
    return (1 << K) - 1


def qmul(a, b, K):
    out = 0
    aa = a
    i = 0
    while aa:
        if aa & 1:
            out ^= b << i
        aa >>= 1
        i += 1
    return out & mask(K)


def qsq(a, K):
    out = 0
    aa = a
    i = 0
    while aa:
        if aa & 1 and 2 * i < K:
            out |= 1 << (2 * i)
        aa >>= 1
        i += 1
    return out


def qval(x, K):
    if x == 0:
        return K
    return (x & -x).bit_length() - 1


def Qform(u0, u1, K):
    return qsq(u0, K) ^ ((qmul(u0, u1, K) << 1) & mask(K)) ^ ((qsq(u1, K) << 1) & mask(K))


def star_lhs(gamma, rho, b0, b1, u0, u1, K):
    coeff = (rho << gamma) & mask(K)
    return qmul(coeff, Qform(u0, u1, K), K) ^ qmul(b1, u0, K) ^ qmul(b0, u1, K)


def solve_star_bruteforce(gamma, rho, b0, b1, g, K):
    for u0 in range(1 << K):
        base = qmul(b1, u0, K)
        for u1 in range(1 << K):
            if star_lhs(gamma, rho, b0, b1, u0, u1, K) == g:
                return True
    return False


def recursion_measures(check_depth=12):
    """Exact closed-form recursion measures.

    Per-gamma recurrences s_g = 3/4 + s_{g-1}/8, d_g = (1 + d_{g-1})/8, h_g = h_{g-1}/8
    with s_0 = 5/8, d_0 = 1/8, h_0 = 1/4 solve to
      s_g = 6/7 - (13/56) 8^-g,  d_g = 1/7 - (1/56) 8^-g,  h_g = (1/4) 8^-g.
    Averaging over P(gamma = g) = 2^{-(g+1)} uses the exact geometric series.
    The recurrence iteration is checked against the closed forms to check_depth.
    """
    s = F(5, 8)
    d = F(1, 8)
    h = F(1, 4)
    for g in range(0, check_depth):
        assert s == F(6, 7) - F(13, 56) * F(1, 8) ** g
        assert d == F(1, 7) - F(1, 56) * F(1, 8) ** g
        assert h == F(1, 4) * F(1, 8) ** g
        s = F(3, 4) + s / 8
        d = (1 + d) / 8
        h = h / 8

    def geo_sum(coef_const, coef_decay):
        # sum_{g>=0} 2^{-(g+1)} (c0 + c1 8^-g) = c0 + c1 * (1/2) * 1/(1 - 1/16)
        return coef_const + coef_decay * F(1, 2) * F(16, 15)

    S = geo_sum(F(6, 7), -F(13, 56))
    D = geo_sum(F(1, 7), -F(1, 56))
    H = geo_sum(F(0), F(1, 4))
    return S, D, H


def hardcore_enum(K):
    """Exact solvability measure of rho=1 hard core mod q^K over all (b0,b1,g).

    Exactness of rho=1 restriction: scaling b0,b1,g by rho^-1 is a bijection
    mapping solvable instances at any fixed unit rho to solvable instances at
    rho = 1, so the count is exactly rho-independent. Also records the exact
    image-size constancy distribution over (b0,b1) pairs.
    """
    N = 1 << K
    MK = mask(K)
    mulT = [[0] * N for _ in range(N)]
    sqT = [0] * N
    for a in range(N):
        sqT[a] = qsq(a, K)
        row = mulT[a]
        for b in range(N):
            row[b] = qmul(a, b, K)
    qtab = [[0] * N for _ in range(N)]
    for u0 in range(N):
        qrow = qtab[u0]
        mrow = mulT[u0]
        sq0 = sqT[u0]
        for u1 in range(N):
            qrow[u1] = sq0 ^ ((mrow[u1] << 1) & MK) ^ ((sqT[u1] << 1) & MK)
    tot = 0
    passed = 0
    passed0 = 0
    passed1 = 0
    size_hist = {}
    for b0 in range(N):
        mb0 = mulT[b0]
        for b1 in range(N):
            mb1 = mulT[b1]
            img = bytearray(N)
            for u0 in range(N):
                lin0 = (mb1[u0] << 1) & MK
                qrow = qtab[u0]
                for u1 in range(N):
                    img[qrow[u1] ^ lin0 ^ ((mb0[u1] << 1) & MK)] = 1
            c0 = sum(img[0::2])
            c1 = sum(img[1::2])
            size = c0 + c1
            size_hist[size] = size_hist.get(size, 0) + 1
            passed += size
            passed0 += c0
            passed1 += c1
            tot += 1 << K
    predicted = (1 << (K - 1)) + 1
    return {
        "K": K,
        "instances_b0b1g": tot,
        "solvable": passed,
        "measure": str(F(passed, tot)),
        "measure_float": passed / tot,
        "g0_0_measure_float": passed0 / (tot // 2),
        "g0_1_measure_float": passed1 / (tot // 2),
        "excess_over_half": str(F(passed, tot) - F(1, 2)),
        "two_pow_neg_K": str(F(1, 2 ** K)),
        "matches_identity": F(passed, tot) == F(1, 2) + F(1, 2 ** K),
        "image_size_histogram": {str(k): v for k, v in sorted(size_hist.items())},
        "image_size_constant": size_hist == {predicted: 1 << (2 * K)},
        "predicted_constant_size": predicted,
    }


def falsify_triangular(K, seed=20261216, trials=300):
    """Fixed-seed falsification of theorem T1 at precision K. No theorem depends on this."""
    import random

    rng = random.Random(seed)
    out = {"claimA_violations": 0, "claimA_count": 0,
           "claimB_noncrit_violations": 0, "claimB_noncrit_count": 0,
           "claimB_crit_violations": 0, "claimB_crit_count": 0, "K": K, "trials": trials}
    for _ in range(trials):
        pat = rng.choice([(1, 0), (0, 1), (1, 1)])
        b0 = (pat[0] | (rng.getrandbits(K) & ~1)) & mask(K)
        b1 = (pat[1] | (rng.getrandbits(K) & ~1)) & mask(K)
        rho = rng.getrandbits(K) | 1
        g = rng.getrandbits(K)
        gamma = 0 if rng.random() < 0.5 else rng.choice([1, 2, 3])
        ok = solve_star_bruteforce(gamma, rho, b0, b1, g, K)
        crit = gamma == 0 and (b0 & 1) == 0 and (b1 & 1) == 1 and (g & 1) == 1
        if gamma >= 1:
            out["claimA_count"] += 1
            out["claimA_violations"] += 0 if ok else 1
        elif not crit:
            out["claimB_noncrit_count"] += 1
            out["claimB_noncrit_violations"] += 0 if ok else 1
        else:
            out["claimB_crit_count"] += 1
            out["claimB_crit_violations"] += 1 if ok else 0
    return out


def falsify_stripping(K, seed=99, trials=200):
    """Fixed-seed exactness check of the stripping recursion T2."""
    import random

    rng = random.Random(seed)
    mismatches = 0
    tested = 0
    dead_violations = 0
    dead_checked = 0
    for _ in range(trials):
        b0 = rng.getrandbits(K) & ~1
        b1 = rng.getrandbits(K) & ~1
        rho = rng.getrandbits(K) | 1
        g = rng.getrandbits(K)
        gamma = rng.choice([1, 2, 3])
        ok1 = solve_star_bruteforce(gamma, rho, b0, b1, g, K)
        if g & 1:
            dead_checked += 1
            if ok1:
                dead_violations += 1
            continue
        ok2 = solve_star_bruteforce(gamma - 1, rho, b0 >> 1, b1 >> 1, g >> 1, K - 1)
        tested += 1
        if ok1 != ok2:
            mismatches += 1
    return {"K": K, "mismatches": mismatches, "tested": tested,
            "dead_violations": dead_violations, "dead_checked": dead_checked}




def verify_polarization(Ks=(3, 5, 8), seed=42, trials=3000):
    """Fixed-seed exact verification of the polarization identity T3:
    Q(u + b) + Q(u) + Q(b) = q(u0 b1 + b0 u1)  in F2[q]/q^K."""
    import random

    rng = random.Random(seed)
    mismatches = 0
    checks = 0
    for K in Ks:
        for _ in range(trials):
            u0 = rng.getrandbits(K)
            u1 = rng.getrandbits(K)
            b0 = rng.getrandbits(K)
            b1 = rng.getrandbits(K)
            lin = ((qmul(b1, u0, K) ^ qmul(b0, u1, K)) << 1) & mask(K)
            lhs = Qform(u0, u1, K) ^ lin
            rhs = Qform(u0 ^ b0, u1 ^ b1, K) ^ Qform(b0, b1, K)
            checks += 1
            if lhs != rhs:
                mismatches += 1
    return {"Ks": list(Ks), "checks": checks, "mismatches": mismatches}


def verify_norm_image_count(K):
    """Exact norm-image count mod q^K equals 1 + 2^(K-1) (proved theorem)."""
    img = set()
    for u0 in range(1 << K):
        for u1 in range(1 << K):
            img.add(Qform(u0, u1, K))
    return {"K": K, "norm_image_size": len(img), "predicted": (1 << (K - 1)) + 1,
            "matches": len(img) == (1 << (K - 1)) + 1}


def main():
    t0 = time.time()
    result = {"seeded": True, "notes": "exact rational arithmetic; enumeration exact over finite instance spaces"}

    S, D, H = recursion_measures()
    result["recursion_measures"] = {
        "certified_solvable": str(S),
        "certified_dead": str(D),
        "hardcore_residual": str(H),
        "certified_solvable_float": float(S),
        "certified_dead_float": float(D),
        "hardcore_residual_float": float(H),
        "matches_closed_form": S == F(11, 15) and D == F(2, 15) and H == F(2, 15),
    }

    # Unconditional refutation arithmetic.
    shallow = F(3, 8)
    term1 = F(1, 4) * F(3, 4) * F(1, 2) * F(3, 8)
    term2 = term1 * F(2, 3)
    lower = shallow + term1 + term2
    result["unconditional_refutation"] = {
        "a_infty_lower_bound": str(lower),
        "a_infty_lower_float": float(lower),
        "three_sevenths": float(F(3, 7)),
        "refutes_3_over_7": lower > F(3, 7),
        "r_infty_lower": str(F(4, 7) / 2 + lower / 2),
        "r_infty_lower_float": float(F(4, 7) / 2 + lower / 2),
        "exceeds_one_half": F(4, 7) / 2 + lower / 2 > F(1, 2),
    }

    # Decomposition arithmetic.
    result["decomposition"] = {
        "a_infty_formula": "(71 + 2h)/160",
        "a_min": str(F(71, 160)),
        "a_max": str(F(73, 160)),
        "a_if_h_half": str(F(72, 160)),
        "a_if_h_half_equals_9_over_20": F(72, 160) == F(9, 20),
        "r_if_h_half": str((F(4, 7) + F(9, 20)) / 2),
        "r_if_h_half_float": float((F(4, 7) + F(9, 20)) / 2),
    }

    # Exact hard-core enumeration at K=3..6 (Python, table-optimized; K=7..9 exact values
    # cross-verified by the C image-set enumerator experiments/inverse_limit_image_constancy.c).
    enum_rows = []
    for K in (3, 4, 5, 6):
        enum_rows.append(hardcore_enum(K))
    result["hardcore_exact_enumeration_python"] = enum_rows
    result["hardcore_exact_enumeration_c_crosscheck"] = [
        {"K": 5, "measure": "17/32", "constant_size": 17, "pairs": 1024},
        {"K": 6, "measure": "33/64", "constant_size": 33, "pairs": 4096},
        {"K": 7, "measure": "65/128", "constant_size": 65, "pairs": 16384},
        {"K": 8, "measure": "129/256", "constant_size": 129, "pairs": 65536},
        {"K": 9, "measure": "257/512", "constant_size": 257, "pairs": 262144},
    ]

    result["polarization_identity"] = verify_polarization()
    result["norm_image_counts"] = [verify_norm_image_count(K) for K in (3, 4, 5)]
    result["hardcore_constant"] = {
        "h": "1/2",
        "status": "theorem",
        "proof": "polarization collapse to norm image; Haar measure sum_j 2^-j/4 = 1/2, or nested finite measures 1/2+2^-K",
    }
    result["final_values"] = {
        "a_infty": "9/20",
        "r_infty": "143/280",
        "framework": "exact modulo the scrambled-uniformity lemma shared with the 4/7 unit proof",
    }
    result["falsification_triangular_K5"] = falsify_triangular(5)
    result["falsification_stripping_K5"] = falsify_stripping(5)

    ok_tri = result["falsification_triangular_K5"]
    ok_strip = result["falsification_stripping_K5"]
    result["all_pass"] = (
        result["recursion_measures"]["matches_closed_form"]
        and all(r["matches_identity"] and r["image_size_constant"] for r in enum_rows)
        and ok_tri["claimA_violations"] == 0
        and ok_tri["claimB_noncrit_violations"] == 0
        and ok_tri["claimB_crit_violations"] == 0
        and ok_strip["mismatches"] == 0
        and ok_strip["dead_violations"] == 0
        and result["polarization_identity"]["mismatches"] == 0
        and all(r["matches"] for r in result["norm_image_counts"])
    )
    result["runtime_seconds"] = time.time() - t0
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps({k: result[k] for k in ("recursion_measures", "unconditional_refutation", "decomposition", "all_pass", "runtime_seconds")}, indent=2))
    print("hardcore python rows:", [(r["K"], r["measure"], r["matches_identity"]) for r in enum_rows])
    print("triangular falsification:", ok_tri)
    print("stripping falsification:", ok_strip)


if __name__ == "__main__":
    main()
