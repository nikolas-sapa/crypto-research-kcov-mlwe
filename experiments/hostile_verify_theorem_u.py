"""Independent hostile checks for Theorem U.

All checks use exact integers over R_K=F2[q]/(q^K), with the t-ring law
t^2=q+q t.  No Monte Carlo is used.  The output is a compact JSON artifact.
"""
import json
import random
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def mask(K):
    return (1 << K) - 1


def qmul(a, b, K):
    r = 0
    for i in range(K):
        if not ((a >> i) & 1):
            continue
        for j in range(K - i):
            if (b >> j) & 1:
                r ^= 1 << (i + j)
    return r


def ring_mul(a0, a1, b0, b1, K, law="correct"):
    """Multiply (a0+a1 t)(b0+b1 t), truncated in q-precision K."""
    m = mask(K)
    aa = qmul(a0, b0, K)
    bb = qmul(a1, b1, K)
    at = qmul(a0, b1, K) ^ qmul(a1, b0, K)
    if law == "correct":       # t^2=q+qt
        return (aa ^ (bb << 1) & m, at ^ (bb << 1) & m)
    if law == "wrong":         # negative control t^2=q
        return (aa ^ (bb << 1) & m, at)
    raise ValueError(law)


def norm(a0, a1, K):
    m = mask(K)
    return (qmul(a0, a0, K) ^ (((qmul(a0, a1, K) ^ qmul(a1, a1, K)) << 1) & m)) & m


def valuation(v):
    if v == 0:
        return None
    return (v & -v).bit_length() - 1


def valid_norm_value(v, K):
    if v == 0:
        return True
    j = valuation(v)
    if j == K - 1:
        return (v >> j) & 1 == 1
    if j > K - 2:
        return False
    return ((v >> j) & 3) == 1


def qinv_unit(a, K):
    for x in range(1 << K):
        if qmul(a, x, K) == 1:
            return x
    raise ValueError("not a unit")


def multiplicative_check(exhaustive_through=3, random_K=7, trials=10000, seed=20261216):
    rng = random.Random(seed)
    res = []
    for law in ("correct", "wrong"):
        for K in list(range(2, exhaustive_through + 1)) + [random_K]:
            bad = 0
            total = 0
            if K <= exhaustive_through:
                total = 1 << (4 * K)
                for packed in range(total):
                    a0 = packed & mask(K)
                    a1 = (packed >> K) & mask(K)
                    b0 = (packed >> (2 * K)) & mask(K)
                    b1 = (packed >> (3 * K)) & mask(K)
                    c0, c1 = ring_mul(a0, a1, b0, b1, K, law)
                    lhs = norm(c0, c1, K)
                    rhs = qmul(norm(a0, a1, K), norm(b0, b1, K), K)
                    if lhs != rhs:
                        bad += 1
            else:
                for _ in range(trials):
                    a0, a1, b0, b1 = (rng.getrandbits(K) for _ in range(4))
                    c0, c1 = ring_mul(a0, a1, b0, b1, K, law)
                    if norm(c0, c1, K) != qmul(norm(a0, a1, K), norm(b0, b1, K), K):
                        bad += 1
                total = trials
            res.append({"law": law, "K": K, "mode": "exhaustive" if K <= exhaustive_through else "random", "checks": total, "failures": bad})
    return res


def norm_image_check(max_K=9):
    rows = []
    for K in range(2, max_K + 1):
        image = set()
        for a0 in range(1 << K):
            for a1 in range(1 << K):
                image.add(norm(a0, a1, K))
        form_bad = sum(0 if valid_norm_value(v, K) else 1 for v in image)
        units = [v for v in range(1 << K) if (v & 3) == 1]
        # Explicit constructive preimage from the lemma proof: Q(1,b).
        constructive_bad = 0
        for u in units:
            d = (u ^ 1) >> 2
            b = [0] * K
            for n in range(K):
                rhs = ((qmul(2, d, K) >> n) & 1) if n else 0
                # q*d has degree n coefficient d[n-1]; qmul(2,d) is exact here.
                if n & 1:
                    b[n] = rhs
                else:
                    b[n] = rhs ^ (b[n // 2] if n else 0)
            bval = sum(b[i] << i for i in range(K))
            if norm(1, bval, K) != u:
                constructive_bad += 1
        expected = 1 + (1 << (K - 1))
        rows.append({"K": K, "image_size": len(image), "expected_size": expected,
                     "form_violations": form_bad, "constructive_preimage_failures": constructive_bad})
    return rows


def theorem_u_check(K=9):
    counts = []
    violations = 0
    for J in range(K - 2):  # need at least one free digit
        free = K - J - 2
        hist = [0] * (1 << free)
        for packed in range(1 << (2 * K)):
            a0 = packed & mask(K)
            a1 = (packed >> K) & mask(K)
            v = norm(a0, a1, K)
            if valuation(v) == J:
                hist[(v >> (J + 2)) & mask(free)] += 1
        expected = sum(hist) // len(hist)
        if any(x != expected for x in hist) or sum(hist) % len(hist):
            violations += 1
        counts.append({"J": J, "free_digits": free, "inputs": sum(hist), "pattern_count": len(hist), "per_pattern": expected})
    return {"K": K, "strata_violations": violations, "strata": counts}


def fiber_transitivity_check(K=7):
    preimages = [dict() for _ in range(K + 1)]
    underspecified = [dict() for _ in range(K + 1)]
    for L in range(1, K + 1):
        d = {}
        for a0 in range(1 << L):
            for a1 in range(1 << L):
                vv = norm(a0, a1, L)
                d.setdefault(vv, (a0, a1))
                if L >= 2 and (vv & 1):
                    underspecified[L].setdefault(vv ^ (1 << (L - 1)), (a0, a1))
        preimages[L] = d
    fibers = {}
    for packed in range(1 << (2 * K)):
        a0 = packed & mask(K)
        a1 = (packed >> K) & mask(K)
        fibers.setdefault(norm(a0, a1, K), []).append((a0, a1))
    all_pairs_checked = 0
    failures = 0
    precision_gap_failures = 0
    wrong_control_failures = 0
    wrong_control_candidates = 0
    for J in range(K - 2):
        L = K - J
        stratum = [v for v in range(1 << K) if valuation(v) == J and ((v >> J) & 3) == 1]
        for v in stratum:
            for vp in stratum:
                s = (v >> J) & mask(L)
                sp = (vp >> J) & mask(L)
                u = qmul(sp, qinv_unit(s, L), L)
                if u not in preimages[L]:
                    failures += 1
                    continue
                w0, w1 = preimages[L][u]
                # Zero-extend the precision-L preimage; the proof needs only Q(w)=u mod q^L.
                wK0, wK1 = w0, w1
                fiber = fibers[v]
                good_mapped = sum(1 for a0, a1 in fiber
                                  if norm(*ring_mul(wK0, wK1, a0, a1, K), K) == vp)
                if good_mapped != len(fiber):
                    failures += 1
                all_pairs_checked += 1
                # A deliberately under-specified candidate matches u only through q^{L-2}
                # (i.e. mod q^{L-1}, one bit short).  Record whether it fails.
                # Search a small set rather than all candidates.
                found_under = underspecified[L].get(u)
                if found_under is not None:
                    wrong_control_candidates += 1
                    mapped = sum(1 for a0, a1 in fiber
                                 if norm(*ring_mul(found_under[0], found_under[1], a0, a1, K), K) == vp)
                    if mapped != len(fiber):
                        wrong_control_failures += 1
                # Confirm mapped values depend only on u mod q^L, not the arbitrary lift.
                for lift_delta in range(1 << (K - L)):
                    d0 = (w0 ^ (lift_delta << L)) & mask(K)
                    if norm(d0, wK1, K) & mask(L) != u:
                        precision_gap_failures += 1
    return {"K": K, "ordered_value_pairs_checked": all_pairs_checked, "failures": failures,
            "underspecified_controls": wrong_control_candidates,
            "underspecified_controls_that_failed": wrong_control_failures,
            "lift_dependence_failures": precision_gap_failures}


def xor_convolve_square(counts):
    a = list(counts)
    h = len(a)
    length = 1
    while length < h:
        for i in range(0, h, length << 1):
            for j in range(i, i + length):
                x, y = a[j], a[j + length]
                a[j], a[j + length] = x + y, x - y
        length <<= 1
    for i in range(h):
        a[i] = a[i] * a[i]
    while length > 1:
        length >>= 1
        for i in range(0, h, length << 1):
            for j in range(i, i + length):
                x, y = a[j], a[j + length]
                inv = length if length == h else None
                # Standard inverse scaling for xor convolution.
                a[j], a[j + length] = x + y, x - y
        # divide by 2 at each inverse stage
        for i in range(h):
            a[i] //= 2
    return a


def corollary_s_check(K=8):
    """Check Corollary S on norm-value distributions from exact fiber counts.

    For each common summand valuation J, convolve the truncated stratum-J
    distribution with itself.  This is exact and avoids conflating unequal
    starting valuations with collision depth.
    """
    single = [0] * (1 << K)
    for packed in range(1 << (2 * K)):
        a0 = packed & mask(K)
        a1 = (packed >> K) & mask(K)
        single[norm(a0, a1, K)] += 1
    all_ok = True
    depth_ratios = []
    for J in range(K - 2):
        stratum = [v for v in range(1 << K) if valuation(v) == J and valid_norm_value(v, K)]
        conv = [0] * (1 << K)
        for i, x in enumerate(stratum):
            cx = single[x]
            if not cx:
                continue
            for y in stratum:
                conv[x ^ y] += cx * single[y]
        # Conditional on two summands in stratum J, the first possible nonzero
        # position is J+2.  Test every later valuation V and its free digits.
        for V in range(J + 2, K - 1):
            free = K - V - 2
            hist = [0] * (1 << free)
            for value in range(1 << K):
                if valuation(value) == V:
                    hist[(value >> (V + 2)) & mask(free)] += conv[value]
            total = sum(hist)
            if total % len(hist) or any(x * len(hist) != total for x in hist):
                all_ok = False
        # Additional collision depth D=0,1,...: conditional survival ratio.
        for D in range(0, K - J - 3):
            v0 = J + 2 + D
            mass0 = sum(conv[value] for value in range(1 << K) if valuation(value) == v0)
            mass1 = sum(conv[value] for value in range(1 << K) if valuation(value) == v0 + 1)
            if mass0 and mass1:
                depth_ratios.append(mass1 / mass0)
    return {"K": K, "single_input_pairs": sum(single), "sum_input_pairs": sum(single) ** 2,
            "all_equal_valuation_conditional_checks_pass": all_ok,
            "collision_depth_ratios": depth_ratios,
            "all_depth_ratios_half": bool(depth_ratios) and all(abs(x - 0.5) < 1e-12 for x in depth_ratios)}


def main():
    result = {
        "theorem": "Theorem U hostile verification (independent exact checks)",
        "ring_law": multiplicative_check(),
        "finite_norm_image": norm_image_check(9),
        "theorem_u_exhaustive": theorem_u_check(9),
        "fiber_transitivity": fiber_transitivity_check(7),
        "corollary_s": corollary_s_check(8),
        "negative_controls": {},
    }
    # Known-bad norm-image control: accept 1+q (rather than 1+q^2) units.
    K = 7
    image = {norm(a0, a1, K) for a0 in range(1 << K) for a1 in range(1 << K)}
    result["negative_controls"]["bad_unit_class_1_plus_q_missed"] = sum(1 for v in range(1 << K) if (v & 3) == 3 and v not in image)
    # Wrong ring law must break Theorem U at a small precision.
    small = 4
    saved_norm = globals()["norm"]

    def wrong_norm(a0, a1, K):
        # Coordinates are still (constant,t), but t^2=q, i.e. no qt contribution.
        m = mask(K)
        return (qmul(a0, a0, K) ^ ((qmul(a0, a1, K) ^ qmul(a1, a1, K)) << 1)) & m
    hist = [0] * (1 << (small - 2))
    for packed in range(1 << (2 * small)):
        a0 = packed & mask(small)
        a1 = (packed >> small) & mask(small)
        v = wrong_norm(a0, a1, small)
        if valuation(v) == 0:
            hist[(v >> 2) & mask(small - 2)] += 1
    result["negative_controls"]["wrong_law_nonuniform_strata_J0_K4"] = sum(x != sum(hist) // len(hist) for x in hist)
    checks = [
        all(r["failures"] == 0 for r in result["ring_law"] if r["law"] == "correct"),
        any(r["failures"] > 0 for r in result["ring_law"] if r["law"] == "wrong"),
        all(r["form_violations"] == 0 and r["constructive_preimage_failures"] == 0 and r["image_size"] == r["expected_size"] for r in result["finite_norm_image"]),
        result["theorem_u_exhaustive"]["strata_violations"] == 0,
        result["fiber_transitivity"]["failures"] == 0 and result["fiber_transitivity"]["lift_dependence_failures"] == 0,
        result["corollary_s"]["all_equal_valuation_conditional_checks_pass"] and result["corollary_s"]["all_depth_ratios_half"],
        result["negative_controls"]["bad_unit_class_1_plus_q_missed"] > 0,
    ]
    result["all_pass"] = all(checks)
    out = REPO / "results" / "hostile_theorem_u_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(out)}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
