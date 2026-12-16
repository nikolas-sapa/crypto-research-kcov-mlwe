"""Exact audit artifacts for precision-uniform joint Fourier mixing.

No randomness. All counts are exact integers in q-pair coordinates for
B_K=F2[q]/(q^K), A_K=B_K[tau]/(tau^2+q tau+q).
"""
import json
import subprocess
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def mask(L):
    return (1 << L) - 1


def qmul(x, y, L):
    out = 0
    xx = x
    yy = y
    i = 0
    while xx:
        if xx & 1:
            out ^= yy & mask(L)
        xx >>= 1
        yy <<= 1
        i += 1
    return out


def pair_mul(z1, z2, L):
    x, y = z1
    u, v = z2
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return (
        qmul(x, u, L) ^ qyv,
        qmul(x, v, L) ^ qmul(y, u, L) ^ qyv,
    )


def wrong_pair_mul_no_qterm(z1, z2, L):
    x, y = z1
    u, v = z2
    return (qmul(x, u, L), qmul(x, v, L) ^ qmul(y, u, L))


def pair_sigma(z, L):
    x, y = z
    return x ^ qmul(2, y, L), y


def pair_norm(z, L):
    x, y = z
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def pair_add(z1, z2):
    return z1[0] ^ z2[0], z1[1] ^ z2[1]


def gf2_rank(rows):
    basis = {}
    for value in rows:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def highbit(x):
    return x.bit_length() - 1 if x else -1


def multiplication_rank(K, s0, s1, multiplier=pair_mul):
    width = 2 * K
    rows = []
    for ix in range(width):
        component, degree = divmod(ix, K)
        x = [0, 0]
        x[component] = 1 << degree
        row = 0
        for ib in range(width):
            cb, db = divmod(ib, K)
            b = [0, 0]
            b[cb] = 1 << db
            y0, y1 = multiplier(tuple(x), tuple(b), K)
            if ((s0 & y0) ^ (s1 & y1)).bit_count() & 1:
                row |= 1 << ib
        rows.append(row)
    return gf2_rank(rows)


def expected_multiplication_rank(s0, s1):
    j = max(highbit(s0), highbit(s1))
    return 2 * j + (2 if (s1 >> j) & 1 else 1)


def audit_multiplication_ranks(max_K=4):
    rows = []
    failures = []
    for K in range(1, max_K + 1):
        tested = 0
        for s0 in range(1 << K):
            for s1 in range(1 << K):
                if s0 == 0 and s1 == 0:
                    continue
                actual = multiplication_rank(K, s0, s1)
                expected = expected_multiplication_rank(s0, s1)
                tested += 1
                if actual != expected and len(failures) < 8:
                    failures.append({"K": K, "s0": s0, "s1": s1, "actual": actual, "expected": expected})
        rows.append({"K": K, "nonzero_characters_tested": tested})
    wrong_failures = 0
    K = 2
    for s0 in range(1 << K):
        for s1 in range(1 << K):
            if s0 == 0 and s1 == 0:
                continue
            if multiplication_rank(K, s0, s1, wrong_pair_mul_no_qterm) != expected_multiplication_rank(s0, s1):
                wrong_failures += 1
    return {
        "rows": rows,
        "failures": failures,
        "negative_control": {
            "mutation": "omit q x1 b1 multiplication terms",
            "wrong_law_rank_mismatches": wrong_failures,
            "fails_as_expected": wrong_failures > 0,
        },
        "all_pass": not failures and wrong_failures > 0,
    }


def expected_norm_polar_rank(cr):
    h = highbit(cr)
    return 0 if h == 0 else 2 * h


def audit_norm_polar_ranks(max_K=4):
    rows = []
    failures = []
    for K in range(1, max_K + 1):
        tested = 0
        for cr in range(1, 1 << K):
            def func(inputs, K=K, cr=cr):
                x = pair_value(inputs, K)
                return (cr & pair_norm(x, K)).bit_count() & 1

            actual = polar_rank(2 * K, func)
            expected = expected_norm_polar_rank(cr)
            tested += 1
            if actual != expected and len(failures) < 8:
                failures.append({"K": K, "character": cr, "actual": actual, "expected": expected})
        rows.append({"K": K, "nonzero_characters_tested": tested})
    wrong_mismatches = 0
    for cr in range(1, 4):
        def wrong_func(inputs, cr=cr):
            x = pair_value(inputs, 2)
            wrong = qmul(x[0], x[0], 2) ^ qmul(2, qmul(x[1], x[1], 2), 2)
            return (cr & wrong).bit_count() & 1

        if polar_rank(4, wrong_func) != expected_norm_polar_rank(cr):
            wrong_mismatches += 1
    return {
        "rows": rows,
        "failures": failures,
        "negative_control": {
            "mutation": "omit q x0 x1 cross term from the norm",
            "wrong_law_rank_mismatches": wrong_mismatches,
            "fails_as_expected": wrong_mismatches > 0,
        },
        "all_pass": not failures and wrong_mismatches > 0,
    }


def pair_value(bits, K):
    return bits & mask(K), (bits >> K) & mask(K)


def exponent_value(K, cr, cs0, cs1, cu, inputs):
    a = pair_value(inputs, K)
    b = pair_value(inputs >> (2 * K), K)
    h = pair_norm(pair_sigma(a, K), K)
    y0, y1 = pair_mul(a, b, K)
    d = pair_norm(b, K)
    return ((cr & h) ^ (cs0 & y0) ^ (cs1 & y1) ^ (cu & d)).bit_count() & 1


def polar_rank(dim, func):
    f0 = func(0)
    fbasis = [func(1 << i) for i in range(dim)]
    rows = []
    for i in range(dim):
        row = 0
        ei = 1 << i
        for j in range(dim):
            if i == j:
                continue
            ej = 1 << j
            if func(ei ^ ej) ^ fbasis[i] ^ fbasis[j] ^ f0:
                row |= 1 << j
        rows.append(row)
    return gf2_rank(rows)


def audit_full_increment_ranks(K):
    dim = 4 * K
    total_chars = 1 << dim
    lower_failures = []
    rank_counts = defaultdict(int)
    checked = 0
    for packed in range(total_chars):
        cr = packed & mask(K)
        cs0 = (packed >> K) & mask(K)
        cs1 = (packed >> (2 * K)) & mask(K)
        cu = (packed >> (3 * K)) & mask(K)

        def func(inputs, cr=cr, cs0=cs0, cs1=cs1, cu=cu):
            return exponent_value(K, cr, cs0, cs1, cu, inputs)

        rank = polar_rank(dim, func)
        rank_counts[rank] += 1
        lower = 0
        hr = highbit(cr)
        hu = highbit(cu)
        if hr >= 1:
            lower = max(lower, 2 * hr)
        if hu >= 1:
            lower = max(lower, 2 * hu)
        if cs0 or cs1:
            lower = max(lower, expected_multiplication_rank(cs0, cs1))
        if rank < lower and len(lower_failures) < 8:
            lower_failures.append({
                "character": [cr, cs0, cs1, cu],
                "rank": rank,
                "required_lower_bound": lower,
            })
        checked += 1
    return {
        "K": K,
        "characters_checked": checked,
        "rank_counts": {str(k): rank_counts[k] for k in sorted(rank_counts)},
        "lower_bound_failures": lower_failures,
        "all_pass": not lower_failures,
    }


def fwht(values):
    width = 1
    size = len(values)
    while width < size:
        for base in range(0, size, width * 2):
            for i in range(base, base + width):
                x = values[i]
                y = values[i + width]
                values[i] = x + y
                values[i + width] = x - y
        width *= 2


def increment_fourier_spectrum(K):
    dim = 4 * K
    size = 1 << dim
    dist = [0] * size
    for a in range(1 << (2 * K)):
        ap = pair_value(a, K)
        na = pair_norm(ap, K)
        for b in range(1 << (2 * K)):
            bp = pair_value(b, K)
            y0, y1 = pair_mul(pair_sigma(ap, K), bp, K)
            d = pair_norm(bp, K)
            dist[na | (y0 << K) | (y1 << (2 * K)) | (d << (3 * K))] += 1
    total = 1 << dim
    transform = dist[:]
    fwht(transform)
    magnitude_counts = defaultdict(int)
    nontrivial_unit = []
    max_proper = Fraction(0)
    inconsistent = []
    height_violations = []
    for character, value in enumerate(transform):
        magnitude = Fraction(abs(value), total)
        magnitude_counts[str(magnitude)] += 1
        if character and magnitude == 1:
            nontrivial_unit.append(character)
        elif magnitude < 1 and magnitude > max_proper:
            max_proper = magnitude
        if magnitude not in (Fraction(0), Fraction(1)):
            exponent = magnitude.denominator.bit_length() - 1
            if magnitude.numerator != 1 or magnitude.denominator != 1 << exponent:
                inconsistent.append({"character": character, "magnitude": str(magnitude)})
        if character:
            cr = character & mask(K)
            cs0 = (character >> K) & mask(K)
            cs1 = (character >> (2 * K)) & mask(K)
            cu = (character >> (3 * K)) & mask(K)
            height = max(highbit(cr), highbit(cs0), highbit(cs1), highbit(cu))
            allowed = Fraction(1, 2) if height == 0 else Fraction(1, 1 << height)
            if magnitude > allowed and len(height_violations) < 8:
                height_violations.append({
                    "character": character,
                    "height": height,
                    "magnitude": str(magnitude),
                    "allowed": str(allowed),
                })
    return {
        "K": K,
        "input_pairs": total,
        "magnitude_counts": dict(sorted(magnitude_counts.items(), key=lambda item: Fraction(item[0]), reverse=True)),
        "nontrivial_unit_characters": nontrivial_unit[:8],
        "nontrivial_unit_count": len(nontrivial_unit),
        "max_proper_magnitude": str(max_proper),
        "non_power_of_two_inconsistencies": inconsistent[:8],
        "height_bound_violations": height_violations,
        "all_pass": not nontrivial_unit and not inconsistent and not height_violations and max_proper <= Fraction(1, 2),
    }


def trace_base(y, z, K):
    first = pair_mul(y, pair_sigma(z, K), K)
    second = pair_mul(pair_sigma(y, K), z, K)
    return first[0] ^ second[0], first[1] ^ second[1]


def audit_uniform_acceptance(max_K=3):
    rows = []
    failures = []
    expected = {1: Fraction(3, 4), 2: Fraction(19, 32), 3: Fraction(267, 512)}
    for K in range(1, max_K + 1):
        accepts = 0
        total = 0
        tau_failures = 0
        for h in range(1 << K):
            for y0 in range(1 << K):
                for y1 in range(1 << K):
                    y = (y0, y1)
                    for d in range(1 << K):
                        accepted = False
                        for z0 in range(1 << K):
                            for z1 in range(1 << K):
                                z = (z0, z1)
                                t0, t1 = trace_base(y, z, K)
                                if t1:
                                    tau_failures += 1
                                if (d ^ qmul(h, pair_norm(z, K), K) ^ t0) == 0:
                                    accepted = True
                                    break
                            if accepted:
                                break
                        accepts += accepted
                        total += 1
        ratio = Fraction(accepts, total)
        rows.append({
            "K": K,
            "accepts": accepts,
            "states": total,
            "acceptance": str(ratio),
            "expected_stationary": str(expected[K]),
            "trace_tau_coefficient_failures": tau_failures,
        })
        if ratio != expected[K] or tau_failures:
            failures.append(rows[-1])
    return {"rows": rows, "failures": failures, "all_pass": not failures}


def audit_uniform_acceptance_c4():
    source = ROOT / "experiments" / "uniform_gram_accept.c"
    binary = ROOT / "work" / "uniform_gram_accept_bin"
    binary.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc", "-O3", "-o", str(binary), str(source)], check=True)
    output = subprocess.check_output([str(binary), "4"], text=True).strip().split()
    accepts, total = int(output[0]), int(output[1])
    ratio = Fraction(accepts, total)
    expected = Fraction(3979, 8192)
    return {
        "K": 4,
        "accepts": accepts,
        "states": total,
        "acceptance": str(ratio),
        "expected_stationary": str(expected),
        "method": "independent optimized C enumeration compiled from experiments/uniform_gram_accept.c",
        "all_pass": ratio == expected,
    }


def main():
    multiplication = audit_multiplication_ranks()
    norm_ranks = audit_norm_polar_ranks()
    ranks = [audit_full_increment_ranks(2), audit_full_increment_ranks(3)]
    spectra = [increment_fourier_spectrum(1), increment_fourier_spectrum(2), increment_fourier_spectrum(3)]
    uniform = audit_uniform_acceptance()
    uniform_c4 = audit_uniform_acceptance_c4()
    result = {
        "experiment": "precision-uniform joint Fourier mixing audit",
        "method": "exact integer enumeration, exact GF(2) polar ranks, integer Walsh-Hadamard transforms; no randomness",
        "parameters": {"q_precision_rank_audit_max": 4, "full_rank_precisions": [2, 3], "spectrum_precisions": [1, 2, 3]},
        "multiplication_rank_law": multiplication,
        "norm_polar_rank_law": norm_ranks,
        "full_increment_rank_lower_bounds": ranks,
        "increment_fourier_spectra": spectra,
        "uniform_gram_state_acceptance": uniform,
        "uniform_gram_state_acceptance_c4": uniform_c4,
        "negative_controls": {
            "wrong_multiplication_law_fails": multiplication["negative_control"]["fails_as_expected"],
            "t_coordinate_warning": "flattened t-bit coordinates create spurious norm parity constraints; q-pair coordinates are the canonical inverse-limit coordinates",
        },
    }
    result["all_pass"] = (
        multiplication["all_pass"]
        and norm_ranks["all_pass"]
        and all(row["all_pass"] for row in ranks)
        and all(row["all_pass"] for row in spectra)
        and uniform["all_pass"]
        and uniform_c4["all_pass"]
    )
    out = ROOT / "results" / "joint_fourier_mixing.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"], "artifact": str(out)}))
    return 0 if result["all_pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
