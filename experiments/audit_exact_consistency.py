"""Decisive correctness audits for exact mod-2 consistency."""
import argparse
import json
import sys
import time
from collections import Counter
from itertools import product
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from constrained_norm import norm_preimage_congruence, brute_preimage_congruence
from exact_consistency import exact_consistency, affine_H0_consistent_t, t_gram_completion
from local_units import norm as tnorm, sigma as tsigma, tmul, valuation
from xcyclotomic import x_to_t, xmul, xnorm, xconj, t_to_x


def fast_brute_exists(A, B, E, n, mul_table, norm_table):
    for z in range(1 << n):
        value = norm_table[z]
        for a, b in zip(A, B):
            value ^= norm_table[b ^ mul_table[a][z]]
        if value == E:
            return True
    return False


def integrated_n4_m2():
    n, m = 4, 2
    vals = range(1 << n)
    mul_table = [[xmul(a, z, n) for z in vals] for a in vals]
    norm_table = [xnorm(x, n) for x in vals]
    counters = Counter()
    mismatches = []
    started = time.time()
    for flat in product(vals, repeat=2 * m + 1):
        A = list(flat[:m])
        B = list(flat[m:2 * m])
        E = flat[-1]
        got = exact_consistency(A, B, E, n)
        want = fast_brute_exists(A, B, E, n, mul_table, norm_table)
        At = [x_to_t(a, n) for a in A]
        Bt = [x_to_t(b, n) for b in B]
        Et = x_to_t(E, n)
        H, y, D, W = t_gram_completion(At, Bt, Et, n)
        if H & 1:
            branch = "unit_H"
        elif H == 0:
            branch = "zero_H"
        else:
            branch = "nonunit_H"
            counters[f"valuation_{valuation(H, n)}"] += 1
        counters[branch] += 1
        counters["W_zero" if W == 0 else "W_nonzero"] += 1
        counters["consistent" if want else "inconsistent"] += 1
        counters["total"] += 1
        if got != want:
            mismatches.append({"A": A, "B": B, "E": E, "got": got, "want": want, "branch": branch})
            if len(mismatches) >= 10:
                break
    return {
        "test": "exhaustive integrated n=4,m=2",
        "cases": counters["total"],
        "mismatches": len(mismatches),
        "first_mismatches": mismatches,
        "coverage": dict(counters),
        "seconds": time.time() - started,
    }


def constrained_audit(r):
    counters = Counter()
    mismatches = []
    started = time.time()
    values = range(1 << r)
    for w, y, h in product(values, repeat=3):
        got = norm_preimage_congruence(w, y, h, r)
        want = brute_preimage_congruence(w, y, h, r)
        hv = r if h == 0 else valuation(h, r)
        wv = r if w == 0 else valuation(w, r)
        counters["total"] += 1
        counters[f"h_valuation_{hv}"] += 1
        counters["w_zero" if w == 0 else f"w_valuation_{wv}"] += 1
        if w and not (wv & 1):
            ell = wv // 2
            if h and not (h & 1):
                k = valuation(h, r)
                counters["ell_lt_k" if ell < k else "ell_ge_k"] += 1
        if got != want:
            mismatches.append({"r": r, "w": w, "y": y, "h": h, "got": got, "want": want})
            if len(mismatches) >= 10:
                break
    return {
        "test": f"exhaustive constrained norm r={r}",
        "cases": counters["total"],
        "mismatches": len(mismatches),
        "first_mismatches": mismatches,
        "coverage": dict(counters),
        "seconds": time.time() - started,
    }


def conversion_and_affine_microtests():
    started = time.time()
    conversion_failures = []
    affine_failures = []
    for n in (4,):
        vals = range(1 << n)
        for a, b in product(vals, repeat=2):
            at = x_to_t(a, n)
            bt = x_to_t(b, n)
            if x_to_t(xmul(a, b, n), n) != tmul(at, bt, n):
                conversion_failures.append(("mul", n, a, b))
            if x_to_t(xconj(a, n), n) != tsigma(at, n):
                conversion_failures.append(("conj", n, a))
            if x_to_t(xnorm(a, n), n) != tnorm(at, n):
                conversion_failures.append(("norm", n, a))
            if t_to_x(at, n) != a:
                conversion_failures.append(("inverse", n, a))
        for y, D in product(vals, repeat=2):
            got = affine_H0_consistent_t(0, x_to_t(y, n), x_to_t(D, n), n)
            want = False
            yt = x_to_t(y, n); Dt = x_to_t(D, n)
            for z in vals:
                zt = x_to_t(z, n)
                if tmul(zt, tsigma(yt, n), n) ^ tmul(tsigma(zt, n), yt, n) == Dt:
                    want = True
                    break
            if got != want:
                affine_failures.append({"y": y, "D": D, "got": got, "want": want})
    return {
        "test": "basis conversion and affine microtests",
        "conversion_failures": conversion_failures[:10],
        "conversion_failure_count": len(conversion_failures),
        "affine_failures": affine_failures[:10],
        "affine_failure_count": len(affine_failures),
        "seconds": time.time() - started,
    }


def wrong_no_lift(A, B, E, n):
    At = [x_to_t(a, n) for a in A]
    Bt = [x_to_t(b, n) for b in B]
    Et = x_to_t(E, n)
    H, y, D, W = t_gram_completion(At, Bt, Et, n)
    if H & 1:
        return False, "unit_H"
    if H == 0:
        return False, "zero_H"
    return norm_preimage_congruence(W, y, H, n), "nonunit_H"


def precision1_edge_test():
    from exact_consistency import brute_exists
    started = time.time()
    mismatches = []
    cases = 0
    for m in (0, 1, 2):
        for bits in product((0, 1), repeat=2 * m + 1):
            A = list(bits[:m])
            B = list(bits[m:2 * m])
            E = bits[-1]
            got = exact_consistency(A, B, E, 1)
            want = brute_exists(A, B, E, 1)
            cases += 1
            if got != want:
                mismatches.append({"m": m, "A": A, "B": B, "E": E, "got": got, "want": want})
    return {
        "test": "precision-one edge cases",
        "cases": cases,
        "mismatches": len(mismatches),
        "first_mismatches": mismatches[:10],
        "seconds": time.time() - started,
    }


def mutation_control():
    n, m = 4, 2
    vals = range(1 << n)
    mul_table = [[xmul(a, z, n) for z in vals] for a in vals]
    norm_table = [xnorm(x, n) for x in vals]
    checked = 0
    nonunit = 0
    mismatches = 0
    first = []
    started = time.time()
    for flat in product(vals, repeat=2 * m + 1):
        A = list(flat[:m]); B = list(flat[m:2 * m]); E = flat[-1]
        got, branch = wrong_no_lift(A, B, E, n)
        if branch != "nonunit_H":
            continue
        nonunit += 1
        want = fast_brute_exists(A, B, E, n, mul_table, norm_table)
        checked += 1
        if got != want:
            mismatches += 1
            if len(first) < 5:
                first.append({"A": A, "B": B, "E": E, "wrong": got, "correct": want})
        if checked >= 20000 and mismatches >= 10:
            break
    return {
        "test": "negative control: nonunit H without precision lift",
        "nonunit_cases_checked": checked,
        "mismatches_from_correct": mismatches,
        "first_mismatches": first,
        "seconds": time.time() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["integrated", "constrained", "micro", "mutation", "all"], default="all")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = []
    if args.mode in ("micro", "all"):
        rows.append(conversion_and_affine_microtests())
        rows.append(precision1_edge_test())
    if args.mode in ("constrained", "all"):
        rows.append(constrained_audit(5))
        rows.append(constrained_audit(6))
    if args.mode in ("integrated", "all"):
        rows.append(integrated_n4_m2())
    if args.mode in ("mutation", "all"):
        rows.append(mutation_control())
    output = {"rows": rows, "generated_at": time.time()}
    output_name = "exact_consistency_correctness_audit.json" if args.mode == "all" else f"exact_consistency_{args.mode}_audit.json"
    output_path = args.output or ROOT / "results" / output_name
    output_path.write_text(json.dumps(output, indent=2) + "\n")
    for row in rows:
        failures = row.get(
            "mismatches",
            row.get(
                "mismatches_from_correct",
                row.get("conversion_failure_count", 0) + row.get("affine_failure_count", 0),
            ),
        )
        print(row["test"], "mismatches/failures", failures, "seconds", row["seconds"])


if __name__ == "__main__":
    main()
