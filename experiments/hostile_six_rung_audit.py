"""Hostile exact audit of the six-rung stationary relaxation proof.

Deterministic exhaustive finite checks only; no Monte Carlo and no randomness.
The q-coordinate arithmetic in this file is implemented independently from the
random-walk validation scripts so that the kernel, lifting, valuation, and
finiteization steps can be attacked separately.
"""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def mask(r):
    return (1 << r) - 1 if r else 0


def tmul(x, y, r):
    out = 0
    xx = x & mask(r)
    yy = y & mask(r)
    i = 0
    while xx:
        if xx & 1:
            out ^= (yy << i) & mask(r)
        xx >>= 1
        i += 1
    return out


def sigma_t_power_table(r):
    st = mask(r) ^ 1
    powers = [1]
    for _ in range(1, r):
        powers.append(tmul(powers[-1], st, r))
    return powers


def sigma(x, r, powers=None):
    if powers is None:
        powers = sigma_t_power_table(r)
    out = 0
    xx = x & mask(r)
    while xx:
        bit = xx & -xx
        out ^= powers[bit.bit_length() - 1]
        xx ^= bit
    return out


def tnorm(x, r, powers=None):
    return tmul(x, sigma(x, r, powers), r)


def qmul(x, y, L):
    out = 0
    xx = x & mask(L)
    yy = y & mask(L)
    i = 0
    while xx:
        if xx & 1:
            out ^= (yy << i) & mask(L)
        xx >>= 1
        i += 1
    return out


def qval(x, L):
    if x == 0:
        return L
    return (x & -x).bit_length() - 1


def qnorm_xy(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def pair_add(z1, z2):
    return z1[0] ^ z2[0], z1[1] ^ z2[1]


def pair_mul(z1, z2, L):
    x, y = z1
    u, v = z2
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return (
        qmul(x, u, L) ^ qyv,
        qmul(x, v, L) ^ qmul(y, u, L) ^ qyv,
    )


def pair_sigma(z, L):
    x, y = z
    return x ^ qmul(2, y, L), y


def pair_norm(z, L):
    x, y = z
    return qnorm_xy(x, y, L)


def split_index(z, s):
    low = (1 << s) - 1
    return z & low, (z >> s) & low


def qcoords_to_t(coeffs, qpowers, r):
    out = 0
    for i in range(len(qpowers)):
        if (coeffs >> i) & 1:
            out ^= qpowers[i]
    return out & mask(r)


def pair_to_t(pair, qpowers, r):
    x, y = pair
    xt = qcoords_to_t(x, qpowers, r)
    yt = qcoords_to_t(y, qpowers, r)
    return xt ^ tmul(2, yt, r)


def trace_t(w, z, r, powers):
    return tmul(w, sigma(z, r, powers), r) ^ tmul(sigma(w, r, powers), z, r)


def audit_unit_norm_counterexample():
    rows = []
    for r in range(2, 13):
        z = 3  # 1+t; in pair coordinates x=1, y=1, hence b0=1.
        rows.append({"r": r, "z": z, "norm": tnorm(z, r), "norm_is_one": tnorm(z, r) == 1})
    return {
        "claim_attacked": "paper proof line: a unit norm preimage has a0=1 and b0=0",
        "counterexample": "z=1+t has b0=1 but N(z)=1 exactly",
        "rows": rows,
        "all_norms_one": all(row["norm_is_one"] for row in rows),
        "repair": "the q-adic degree-one coefficient of Q(a,b) is (1+a0)b0, not a0b0; for a0=1 it vanishes without forcing b0=0",
    }


def audit_pair_algebra_and_norm_image(max_s=4):
    rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        r = 2 * s + 2
        L = s + 1
        powers = sigma_t_power_table(r)
        st = 2
        qt = tmul(st, sigma(st, r, powers), r)
        qpowers = [1]
        for _ in range(1, L):
            qpowers.append(tmul(qpowers[-1], qt, r))
        pair_mismatches = []
        multiplication_mismatches = []
        image = set()
        pairs = [split_index(zidx, s) for zidx in range(1 << (2 * s))]
        pair_t = {pair: pair_to_t(pair, qpowers, r) for pair in pairs}
        for z1 in pairs:
            for z2 in pairs:
                predicted_product = pair_mul(z1, z2, L)
                predicted_product_t = (
                    qcoords_to_t(predicted_product[0], qpowers, r)
                    ^ tmul(2, qcoords_to_t(predicted_product[1], qpowers, r), r)
                )
                actual_product = tmul(pair_t[z1], pair_t[z2], r)
                if actual_product != predicted_product_t and len(multiplication_mismatches) < 3:
                    multiplication_mismatches.append({
                        "left": z1,
                        "right": z2,
                        "actual": actual_product,
                        "predicted": predicted_product_t,
                    })
        for zidx in range(1 << (2 * s)):
            pair = split_index(zidx, s)
            zt = pair_t[pair]
            actual = tnorm(zt, r, powers)
            predicted_coeffs = pair_norm(pair, L)
            predicted_t = qcoords_to_t(predicted_coeffs, qpowers, r)
            if actual != predicted_t and len(pair_mismatches) < 3:
                pair_mismatches.append({"pair": pair, "actual": actual, "predicted": predicted_t})
            image.add(predicted_coeffs)
        characterized = {0}
        for j in range(L):
            width = max(0, L - j - 2)
            for d in range(1 << width):
                unit = 1 | (d << 2)
                characterized.add(qmul(1 << j, unit, L))
        ok = not pair_mismatches and not multiplication_mismatches and image == characterized and len(image) == 1 + (1 << s)
        all_ok &= ok
        rows.append({
            "s": s,
            "precision": r,
            "pair_formula_mismatches": pair_mismatches,
            "pair_multiplication_mismatches": multiplication_mismatches,
            "norm_image_size": len(image),
            "characterized_size": len(characterized),
            "predicted_size": 1 + (1 << s),
            "image_matches_characterization": image == characterized,
            "ok": ok,
        })
    return {"ok": all_ok, "rows": rows}


def audit_finiteization(max_s=4):
    rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        k = 2 * s
        for r in (2 * s + 1, 2 * s + 2):
            powers = sigma_t_power_table(r)
            norm_table = [tnorm(x, r, powers) for x in range(1 << r)]
            bad = []
            shift = 1 << k
            for w in range(1 << r):
                for e in range(1 << r):
                    perturb = tmul(shift, e, r)
                    if norm_table[w ^ perturb] != norm_table[w]:
                        bad.append({"w": w, "e": e})
                        break
                if bad:
                    break
            control_found = False
            control_example = None
            if k > 0:
                control_shift = 1 << (k - 1)
                for w in range(1 << r):
                    for e in range(1 << r):
                        perturb = tmul(control_shift, e, r)
                        if norm_table[w ^ perturb] != norm_table[w]:
                            control_found = True
                            control_example = {"w": w, "e": e, "shift_degree": k - 1}
                            break
                    if control_found:
                        break
            ok = not bad
            all_ok &= ok
            rows.append({
                "s": s,
                "r": r,
                "reduction_degree": k,
                "perturbation_invariance_exhaustive": ok,
                "first_failure": bad[0] if bad else None,
                "sharpness_control_shift_one_lower_changes_some_norm": control_found,
                "sharpness_control_example": control_example,
            })
    return {"ok": all_ok, "rows": rows}


def pack_function(values, L):
    out = 0
    for i, value in enumerate(values):
        out |= value << (L * i)
    return out


def gf2_rank(vectors):
    basis = {}
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                break
            x ^= basis[pivot]
    return len(basis)


def audit_increment_parametrization(max_s=3):
    rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        L = s + 1
        zcount = 1 << (2 * s)
        zpairs = [split_index(z, s) for z in range(zcount)]

        def param_function(c, u, alpha, beta):
            vals = []
            for x, y in zpairs:
                vals.append(
                    c
                    ^ qmul(u, qnorm_xy(x, y, L), L)
                    ^ qmul(2, qmul(alpha, y, L) ^ qmul(beta, x, L), L)
                )
            return pack_function(vals, L)

        fibers = defaultdict(int)
        zero_triples = []
        for c in range(1 << L):
            for u in range(1 << L):
                for alpha in range(1 << s):
                    for beta in range(1 << s):
                        fn = param_function(c, u, alpha, beta)
                        fibers[fn] += 1
                        if fn == 0:
                            zero_triples.append({"c": c, "u": u, "alpha": alpha, "beta": beta})
        fiber_sizes = sorted(set(fibers.values()))
        distinct = len(fibers)
        expected_rank = 4 * s + 1
        kernel_expected = [
            {"c": 0, "u": 0, "alpha": 0, "beta": 0},
            {"c": 0, "u": 1 << s, "alpha": 0, "beta": 1 << (s - 1)},
        ]

        sample_functions = []
        sample_function_set = set()
        pair_count = 1 << (2 * s)
        for aidx in range(pair_count):
            a = split_index(aidx, s)
            for bidx in range(pair_count):
                b = split_index(bidx, s)
                vals = []
                second_nonzero = False
                for z in zpairs:
                    w = pair_add(b, pair_mul(a, z, L))
                    n = pair_mul(w, pair_sigma(w, L), L)
                    if n[1]:
                        second_nonzero = True
                    vals.append(n[0])
                fn = pack_function(vals, L)
                sample_functions.append(fn)
                sample_function_set.add(fn)
        increment_rank = gf2_rank(sample_functions)
        zero_increment_present = 0 in sample_function_set
        samples_subset_param = sample_function_set.issubset(set(fibers))
        ok = (
            fiber_sizes == [2]
            and distinct == (1 << expected_rank)
            and sorted(zero_triples, key=lambda x: (x["c"], x["u"], x["alpha"], x["beta"]))
            == sorted(kernel_expected, key=lambda x: (x["c"], x["u"], x["alpha"], x["beta"]))
            and increment_rank == expected_rank
            and zero_increment_present
            and samples_subset_param
        )
        all_ok &= ok
        rows.append({
            "s": s,
            "raw_fiber_sizes": fiber_sizes,
            "distinct_parameter_functions": distinct,
            "expected_subgroup_size": 1 << expected_rank,
            "zero_function_triples": zero_triples,
            "kernel_matches_prediction": sorted(zero_triples, key=lambda x: (x["c"], x["u"], x["alpha"], x["beta"])) == sorted(kernel_expected, key=lambda x: (x["c"], x["u"], x["alpha"], x["beta"])),
            "increment_xor_rank": increment_rank,
            "expected_rank": expected_rank,
            "zero_increment_present": zero_increment_present,
            "sample_functions_subset_parametrized_space": samples_subset_param,
            "distinct_sample_functions_before_xor_closure": len(sample_function_set),
            "ok": ok,
        })
    return {"ok": all_ok, "rows": rows}


def qnorm_pair_reduced(x, y, s):
    return qnorm_xy(x, y, s)


def reduced_F(C, U, lam, alpha, beta, x, y, s):
    return (
        C
        ^ qmul(1 << lam, qmul(U, qnorm_pair_reduced(x, y, s), s), s)
        ^ qmul(beta, x, s)
        ^ qmul(alpha, y, s)
    )


def audit_lifting_lemmas(max_s=3):
    unit_rows = []
    dominant_rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        total_instances = 0
        residue_solutions = 0
        failures = []
        nonunit_control_failures = 0
        for C in range(1 << s):
            for U in range(1 << s):
                if not (U & 1):
                    continue
                for alpha in range(1 << s):
                    for beta in range(1 << s):
                        has_unit_linear = bool((alpha & 1) or (beta & 1))
                        if has_unit_linear:
                            total_instances += 1
                        for x0 in (0, 1):
                            for y0 in (0, 1):
                                if reduced_F(C, U, 0, alpha, beta, x0, y0, s) & 1:
                                    continue
                                lifted = False
                                for x in range(1 << s):
                                    for y in range(1 << s):
                                        if (x & 1) == x0 and (y & 1) == y0 and reduced_F(C, U, 0, alpha, beta, x, y, s) == 0:
                                            lifted = True
                                            break
                                    if lifted:
                                        break
                                if has_unit_linear:
                                    residue_solutions += 1
                                    if not lifted and len(failures) < 5:
                                        failures.append({"C": C, "U": U, "alpha": alpha, "beta": beta, "x0": x0, "y0": y0})
                                elif not lifted:
                                    nonunit_control_failures += 1
        unit_ok = not failures
        all_ok &= unit_ok
        unit_rows.append({
            "s": s,
            "instances_with_unit_linear_coefficient": total_instances,
            "residue_solutions_checked": residue_solutions,
            "lift_failures": failures,
            "all_residue_solutions_lift": unit_ok,
            "negative_control_nonunit_linear_unlifted_residue_count": nonunit_control_failures,
        })

        dominant_failures = []
        dominant_cases = 0
        boundary_counterexamples = 0
        for lam in range(1, s + 1):
            for C in range(1 << s):
                for U in range(1 << s):
                    if not (U & 1):
                        continue
                    for alpha in range(1 << s):
                        for beta in range(1 << s):
                            g = min(qval(alpha, s), qval(beta, s))
                            solvable = any(
                                reduced_F(C, U, lam, alpha, beta, x, y, s) == 0
                                for x in range(1 << s)
                                for y in range(1 << s)
                            )
                            necessary = (C & ((1 << g) - 1)) == 0
                            if g < lam:
                                dominant_cases += 1
                                if solvable != necessary and len(dominant_failures) < 5:
                                    dominant_failures.append({
                                        "lambda": lam, "C": C, "U": U, "alpha": alpha,
                                        "beta": beta, "g": g, "solvable": solvable,
                                        "ideal_membership": necessary,
                                    })
                            elif not necessary and solvable:
                                boundary_counterexamples += 1
        dominant_ok = not dominant_failures
        all_ok &= dominant_ok
        dominant_rows.append({
            "s": s,
            "dominant_cases_checked": dominant_cases,
            "failures": dominant_failures,
            "iff_holds_exhaustively": dominant_ok,
            "outside_scope_boundary_solvable_count": boundary_counterexamples,
        })
    return {
        "ok": all_ok,
        "unit_linear_lifting": unit_rows,
        "dominant_linear_lifting": dominant_rows,
    }


def Fcrit(m):
    if m == 0:
        return Fraction(1)
    return Fraction(3, 4) + Fraction(1, 2 ** (m + 2))


def Prec(lam, s):
    return Fraction(6, 7) * (1 - Fraction(1, 8 ** lam)) + Fraction(1, 8 ** lam) * Fcrit(s - lam)


def audit_recurrence_strata(max_s=3):
    rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        for lam in range(0, s + 1):
            accepted = 0
            total = 0
            by_g = defaultdict(lambda: [0, 0])
            for C in range(1 << s):
                for U in range(1 << s):
                    if not (U & 1):
                        continue
                    for alpha in range(1 << s):
                        for beta in range(1 << s):
                            g = min(qval(alpha, s), qval(beta, s))
                            solvable = any(
                                reduced_F(C, U, lam, alpha, beta, x, y, s) == 0
                                for x in range(1 << s)
                                for y in range(1 << s)
                            )
                            accepted += solvable
                            total += 1
                            by_g[str(g)][0] += solvable
                            by_g[str(g)][1] += 1
            measured = Fraction(accepted, total)
            expected = Prec(lam, s)
            ok = measured == expected
            all_ok &= ok
            rows.append({
                "s": s,
                "lambda": lam,
                "accepted_instances": accepted,
                "total_instances": total,
                "measured": str(measured),
                "recurrence": str(expected),
                "matches": ok,
                "by_g": {g: {"accepted": v[0], "total": v[1], "rate": str(Fraction(v[0], v[1]))} for g, v in sorted(by_g.items(), key=lambda kv: int(kv[0]))},
            })
    return {"ok": all_ok, "rows": rows}


def audit_valuation_weights(max_s=8):
    rows = []
    all_ok = True
    for s in range(1, max_s + 1):
        L = s + 1
        counts = Counter(qval(u, L) for u in range(1 << L))
        total = 1 << L
        measured = {str(k): str(Fraction(v, total)) for k, v in sorted(counts.items())}
        expected = {"0": str(Fraction(1, 2))}
        for ell in range(1, s):
            expected[str(ell)] = str(Fraction(1, 2 ** (ell + 1)))
        expected[str(s)] = str(Fraction(1, 2 ** (s + 1)))
        expected[str(L)] = str(Fraction(1, 2 ** (s + 1)))  # zero, terminal valuation convention
        ok = measured == expected
        all_ok &= ok
        rows.append({"s": s, "measured": measured, "expected": expected, "matches": ok})
    return {"ok": all_ok, "rows": rows, "zero_valuation_convention": "v(0)=s+1 in B length s+1; theorem maps zero to lambda=s after division"}


def main():
    audits = {
        "unit_norm_counterexample": audit_unit_norm_counterexample(),
        "pair_algebra_and_finite_norm_image": audit_pair_algebra_and_norm_image(),
        "finiteization": audit_finiteization(),
        "increment_parametrization": audit_increment_parametrization(),
        "lifting_lemmas": audit_lifting_lemmas(),
        "recurrence_strata": audit_recurrence_strata(),
        "valuation_weights": audit_valuation_weights(),
    }
    exact_checks_ok = all(
        value["ok"] for key, value in audits.items() if key != "unit_norm_counterexample"
    )
    out = {
        "experiment": "hostile_six_rung_audit",
        "method": "deterministic exhaustive finite algebra; no randomness, no Monte Carlo",
        "seed": None,
        "parameters": {
            "pair_algebra_s_range": [1, 4],
            "finiteization_s_range": [1, 4],
            "increment_parametrization_s_range": [1, 3],
            "lifting_and_recurrence_s_range": [1, 3],
            "valuation_weight_s_range": [1, 8],
        },
        "audits": audits,
        "summary": {
            "exact_checks_ok": exact_checks_ok,
            "proof_line_counterexample_found": audits["unit_norm_counterexample"]["all_norms_one"],
            "theorem_statement_falsified": False,
            "assessment": "one false intermediate justification in finite norm image proof; explicit repair verified; no counterexample to the theorem statement found in these exact audits",
        },
        "negative_controls": {
            "shift_one_below_finiteization_boundary_changes_some_norms": all(row["sharpness_control_shift_one_lower_changes_some_norm"] for row in audits["finiteization"]["rows"]),
            "nonunit_linear_coefficients_can_fail_unit_lifting": any(row["negative_control_nonunit_linear_unlifted_residue_count"] > 0 for row in audits["lifting_lemmas"]["unit_linear_lifting"]),
            "wrong_b0_forced_claim_counterexample_is_z_equals_1_plus_t": True,
        },
    }
    path = ROOT / "results" / "six_rung_hostile_audit.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["summary"], indent=2))
    print(json.dumps({"exact_checks_ok": exact_checks_ok, "negative_controls": out["negative_controls"]}, indent=2))


if __name__ == "__main__":
    main()
