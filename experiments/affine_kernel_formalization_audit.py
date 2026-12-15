"""Exact adversarial audit of finite-chain Smith and exponent-kernel use.

The important distinction audited here is residue-class exponent kernels versus
raw integer-lattice kernels.  Deterministic edge cases plus a fixed-seed exact
small matrix corpus; no Monte Carlo theorem evidence is used.
"""
import json
import random
import sys
import time
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from affine_hull import (  # noqa: E402
    _smith_2adic,
    gf2_basis,
    integer_kernel_projection,
    mask,
    norm,
    norm_preimage_in_coset_affine_hull,
    same_subspace,
    unit_norm_coset_system,
    valuation,
)


def matmul_mod(A, B, modulus):
    return [
        [
            sum(A[i][k] * B[k][j] for k in range(len(B))) % modulus
            for j in range(len(B[0]))
        ]
        for i in range(len(A))
    ]


def is_rectangular_diagonal(product_matrix, diagonal, rank):
    rows = len(product_matrix)
    cols = len(product_matrix[0])
    for i in range(rows):
        for j in range(cols):
            expected = diagonal[i] if i == j and i < rank else 0
            if product_matrix[i][j] != expected:
                return False
    return True


def solution_set(columns, row_moduli, domain_orders):
    ranges = [range(order) for order in domain_orders]
    out = set()
    for x in product(*ranges):
        ok = True
        for i, modulus in enumerate(row_moduli):
            if sum(x[j] * columns[j][i] for j in range(len(x))) % modulus:
                ok = False
                break
        if ok:
            out.add(tuple(x))
    return out


def generated_set(vectors, domain_orders):
    n = len(domain_orders)
    cur = {tuple(0 for _ in range(n))}
    changed = True
    vectors = [tuple(v[i] % domain_orders[i] for i in range(n)) for v in vectors]
    while changed:
        changed = False
        for x in list(cur):
            for v in vectors:
                y = tuple((x[i] + v[i]) % domain_orders[i] for i in range(n))
                if y not in cur:
                    cur.add(y)
                    changed = True
    return cur


def compatible_domain_orders(columns, row_moduli, domain_orders):
    for j, order in enumerate(domain_orders):
        for i, modulus in enumerate(row_moduli):
            if (order * columns[j][i]) % modulus:
                return False
    return True


def quotient_kernel_case(columns, row_moduli, domain_orders):
    vectors = integer_kernel_projection(columns, row_moduli)
    exact = solution_set(columns, row_moduli, domain_orders)
    generated = generated_set(vectors, domain_orders)
    return {
        "columns": columns,
        "row_moduli": row_moduli,
        "domain_orders": domain_orders,
        "returned_vectors": vectors,
        "exact_size": len(exact),
        "generated_size": len(generated),
        "generated_equals_exact": generated == exact,
        "missing": sorted(exact - generated)[:8],
        "extra": sorted(generated - exact)[:8],
    }


def audit_actual_coset_system_compatibility(max_precision=8):
    rows = []
    for r in range(2, max_precision + 1):
        for p in range(0, r + 1):
            gens, orders, columns, row_moduli, _target = unit_norm_coset_system(1, 1, p, r)
            common = max(row_moduli) if row_moduli else 1
            rows.append({
                "r": r,
                "p": p,
                "generator_count": len(gens),
                "orders_divide_common_modulus": all(common % order == 0 for order in orders),
                "columns_annihilated_by_orders": compatible_domain_orders(columns, row_moduli, orders),
            })
    return {
        "rows": rows,
        "all_compatible": all(row["orders_divide_common_modulus"] and row["columns_annihilated_by_orders"] for row in rows),
    }


def brute_norm_preimage_hull(w, y, h, r):
    points = []
    for v in range(1 << r):
        if norm(v, r) != w:
            continue
        if h == 0:
            in_coset = v == y
        elif h & 1:
            in_coset = True
        else:
            in_coset = ((v ^ y) & mask(valuation(h, r))) == 0
        if in_coset:
            points.append(v)
    if not points:
        return None
    base = points[0]
    directions = gf2_basis([base ^ v for v in points[1:]]).vectors()
    return base, directions, points


def audit_norm_preimage_geometry(max_precision=5):
    rows = []
    failure = None
    for r in range(1, max_precision + 1):
        total = nonempty = checked = 0
        for w in range(1 << r):
            for y in range(1 << r):
                for h in range(1 << r):
                    total += 1
                    brute = brute_norm_preimage_hull(w, y, h, r)
                    got = norm_preimage_in_coset_affine_hull(w, y, h, r)
                    if (brute is None) != (got is None):
                        failure = {"kind": "existence", "r": r, "w": w, "y": y, "h": h}
                        break
                    if brute is None:
                        continue
                    nonempty += 1
                    base, directions, points = brute
                    v0, got_directions, _meta = got
                    if v0 not in points or not same_subspace(directions, got_directions):
                        failure = {
                            "kind": "hull", "r": r, "w": w, "y": y, "h": h,
                            "returned_base": v0, "brute_directions": directions,
                            "returned_directions": got_directions,
                        }
                        break
                    checked += 1
                if failure:
                    break
            if failure:
                break
        rows.append({
            "precision": r,
            "input_triples": total,
            "nonempty_fibers": nonempty,
            "hulls_checked": checked,
            "failure": failure,
        })
        if failure:
            break
    return {"rows": rows, "all_checked_rows_pass": failure is None, "first_failure": failure}


def main():
    started = time.time()
    random.seed(0xA77E)

    smith_failures = []
    smith_cases = 0
    edge_matrices = [
        ([[0]], 1), ([[1]], 1), ([[2]], 2), ([[0, 0], [0, 0]], 2),
        ([[1, 2], [3, 4]], 3), ([[1, 0, 0]], 1), ([[1], [0], [0]], 1),
        ([[1, 0, 2], [2, 0, 0]], 2),
    ]
    for matrix, exponent in edge_matrices:
        modulus = 1 << exponent
        diagonal, transform, rank, row_transform = _smith_2adic(matrix, exponent)
        product_matrix = matmul_mod(matmul_mod(row_transform, matrix, modulus), transform, modulus)
        smith_cases += 1
        if not is_rectangular_diagonal(product_matrix, diagonal, rank):
            smith_failures.append({"matrix": matrix, "modulus": modulus, "diagonal": diagonal, "rank": rank, "product": product_matrix})

    for _trial in range(500):
        rows = random.randint(1, 4)
        cols = random.randint(1, 4)
        exponent = random.randint(1, 4)
        modulus = 1 << exponent
        matrix = [[random.randrange(modulus) for _ in range(cols)] for _ in range(rows)]
        diagonal, transform, rank, row_transform = _smith_2adic(matrix, exponent)
        product_matrix = matmul_mod(matmul_mod(row_transform, matrix, modulus), transform, modulus)
        smith_cases += 1
        if not is_rectangular_diagonal(product_matrix, diagonal, rank):
            smith_failures.append({"matrix": matrix, "modulus": modulus, "diagonal": diagonal, "rank": rank, "product": product_matrix})
            break

    quotient_failures = []
    quotient_cases = 0
    covered_cases = 0
    for _trial in range(1000):
        nin = random.randint(1, 3)
        nout = random.randint(1, 3)
        exponent = random.randint(1, 3)
        common = 1 << exponent
        row_moduli = [1 << random.randint(0, exponent) for _ in range(nout)]
        columns = [[random.randrange(common) for _ in range(nout)] for _ in range(nin)]
        domain_orders = [1 << random.randint(0, exponent) for _ in range(nin)]
        case = quotient_kernel_case(columns, row_moduli, domain_orders)
        quotient_cases += 1
        max_row_modulus = max(row_moduli)
        if all(max_row_modulus % order == 0 for order in domain_orders) and compatible_domain_orders(columns, row_moduli, domain_orders):
            covered_cases += 1
            if not case["generated_equals_exact"]:
                quotient_failures.append(case)
                break

    raw_integer_counterexample = {
        "columns": [[1]],
        "row_moduli": [2],
        "returned_vectors": integer_kernel_projection([[1]], [2]),
        "ideal_integer_kernel": "2Z",
        "returned_integer_span": "{0}",
        "deviation": "raw integer lattice kernel is not generated unless modulus vectors are adjoined or exponents are interpreted modulo domain orders",
    }
    outside_quotient_counterexample = quotient_kernel_case([[1]], [2], [4])

    actual_system_compatibility = audit_actual_coset_system_compatibility(8)
    geometry = audit_norm_preimage_geometry(5)

    out = {
        "experiment": "affine_kernel_formalization_audit",
        "seed": "0xA77E",
        "smith": {
            "cases": smith_cases,
            "failures": smith_failures,
            "rectangular_diagonal_identity_holds": not smith_failures,
        },
        "quotient_kernel": {
            "cases": quotient_cases,
            "covered_input_cases": covered_cases,
            "failures_inside_covered_class": quotient_failures,
            "covered_class": "power-of-two row moduli with common maximum 2^E, every domain exponent order dividing 2^E, and order_j annihilating column j in every row modulus",
        },
        "counterexamples": {
            "raw_integer_kernel": raw_integer_counterexample,
            "outside_quotient_input_class": outside_quotient_counterexample,
        },
        "actual_coset_system_compatibility": actual_system_compatibility,
        "norm_preimage_geometry_exhaustive": geometry,
        "runtime_seconds": round(time.time() - started, 3),
    }
    path = ROOT / "results" / "affine_kernel_formalization_audit.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "smith_ok": out["smith"]["rectangular_diagonal_identity_holds"],
        "covered_quotient_failures": len(quotient_failures),
        "outside_class_matches": outside_quotient_counterexample["generated_equals_exact"],
        "actual_systems_compatible": actual_system_compatibility["all_compatible"],
        "geometry_pass": geometry["all_checked_rows_pass"],
        "runtime_seconds": out["runtime_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
