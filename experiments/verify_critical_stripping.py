"""Exact audit of q-stripping recurrence for stateless critical witness states."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    bb = b
    m = (1 << k) - 1
    while a:
        if a & 1:
            r ^= bb & m
        a //= 2
        bb *= 2
    return r


def norm(x, y, k):
    return qmul(x, x, k) ^ qmul(2, qmul(x, y, k), k) ^ qmul(2, qmul(y, y, k), k)


def valuation(x, k):
    return (x & -x).bit_length() - 1 if x else k


def critical_rows(k, scramble=False):
    wl = k - 1
    mw = (1 << wl) - 1
    out = []
    for H in range(1 << k):
        hv = valuation(H, k)
        for A in range(1 << wl):
            for B in range(1 << wl):
                for D in range(1 << k):
                    zs = []
                    for zi in range(1 << (2 * wl)):
                        x = zi & mw
                        y = (zi >> wl) & mw
                        cross = qmul(A, y, k) ^ qmul(B, x, k)
                        if scramble:
                            cross = qmul(A, y, k) ^ qmul(B, x, k) ^ qmul(A, x, k)
                        if (D ^ qmul(H, norm(x, y, k), k) ^ qmul(2, cross, k)) == 0:
                            zs.append((x, y))
                    if not zs:
                        continue
                    any_lift = False
                    for x, y in zs:
                        cross_hi = qmul(A, y, k + 1) ^ qmul(B, x, k + 1)
                        if scramble:
                            cross_hi ^= qmul(A, x, k + 1)
                        base = D ^ qmul(H, norm(x, y, k + 1), k + 1) ^ qmul(2, cross_hi, k + 1)
                        obs = (base >> k) & 1
                        c0 = (qmul(H, y, k + 1) ^ B) & 1
                        c1 = (qmul(H, x, k + 1) ^ A) & 1
                        if any((obs ^ (c0 & e1) ^ (c1 & e0)) == 0 for e0 in (0, 1) for e1 in (0, 1)):
                            any_lift = True
                    if not any_lift:
                        out.append((H, hv, A, B, D, zs))
    return out


def audit_pair(k, scramble=False):
    """Test stripping recurrence from precision k to k-1 for states with v>=1."""
    cur = critical_rows(k, scramble)
    low = critical_rows(k - 1, scramble)
    lowmap = {(H, hv, A, B, D): zs for H, hv, A, B, D, zs in low}
    failures = []
    checked = 0
    fiber_matches = 0
    even_failures = 0
    nonunit_count = 0
    for H, hv, A, B, D, zs in cur:
        if hv < 1:
            continue
        nonunit_count += 1
        if (H | A | B | D) & 1:
            even_failures += 1
            failures.append({"state": [H, hv, A, B, D], "kind": "non-even coefficients"})
            continue
        key = (H >> 1, hv - 1, A >> 1, B >> 1, D >> 1)
        lowzs = lowmap.get(key)
        if lowzs is None:
            failures.append({"state": [H, hv, A, B, D], "kind": "stripped state not critical", "stripped": list(key)})
            continue
        checked += 1
        red = {(x & ((1 << (k - 2)) - 1), y & ((1 << (k - 2)) - 1)) for x, y in zs}
        if red == set(lowzs):
            fiber_matches += 1
        else:
            failures.append({"state": [H, hv, A, B, D], "kind": "fiber reduction mismatch"})
    return {
        "precision_pair": [k, k - 1],
        "nonunit_critical_states": nonunit_count,
        "stripped_critical_matches": checked,
        "fiber_reduction_matches": fiber_matches,
        "even_coefficient_failures": even_failures,
        "failures": failures[:4],
        "pass": nonunit_count > 0 and checked == nonunit_count and fiber_matches == nonunit_count,
    }


def run_compiled_l5():
    """Compile and run the exhaustive precision 5->4 audit; parse its output."""
    import subprocess, tempfile, os, re
    src = ROOT / "experiments" / "critical_stripping_l5.c"
    if not src.exists():
        return None
    with tempfile.TemporaryDirectory() as td:
        binary = os.path.join(td, "cs5")
        cc = subprocess.run(["cc", "-O3", "-o", binary, str(src)], capture_output=True)
        if cc.returncode != 0:
            cc = subprocess.run(["gcc", "-O3", "-o", binary, str(src)], capture_output=True)
            if cc.returncode != 0:
                return None
        run = subprocess.run([binary], capture_output=True, text=True)
    out = run.stdout

    def grab(pat, cast=int):
        m = re.search(pat, out)
        return cast(m.group(1)) if m else None

    row = {
        "precision_pair": [5, 4],
        "method": "compiled exhaustive C audit (experiments/critical_stripping_l5.c)",
        "l5_critical_by_valuation": dict(zip(["v0", "v1", "v2", "v3", "v4", "v5"], [grab(r"v%d=(\d+)" % v) for v in range(6)])),
        "nonunit_critical_states": grab(r"nonunit5 (\d+)"),
        "stripped_critical_matches": grab(r"stripped_ok (\d+)"),
        "even_coefficient_failures": grab(r"even_bad (\d+)"),
        "strip_failures": grab(r"strip_bad (\d+)"),
        "characterization_states_checked": grab(r"accepted_checked (\d+)"),
        "characterization_mismatches": grab(r"mismatches (\d+)"),
    }
    fib_bad = grab(r"fib_bad (\d+)")
    row["fiber_reduction_failures"] = fib_bad
    row["pass"] = bool(
        run.returncode == 0
        and row["nonunit_critical_states"]
        and row["stripped_critical_matches"] == row["nonunit_critical_states"]
        and row["even_coefficient_failures"] == 0
        and row["strip_failures"] == 0
        and fib_bad == 0
        and row["characterization_mismatches"] == 0
    )
    return row


def main():
    rows = [audit_pair(4), audit_pair(3)]
    l5row = run_compiled_l5()
    if l5row is not None:
        rows.append(l5row)
    boundary = {
        "note": "L3->L2 pair fails because the width-1 witness boundary is degenerate; recurrence is only claimed for stripped target precision >= 3.",
        "l3_to_l2": rows[1],
    }
    recurrence_rows = [rows[0]] + ([rows[2]] if len(rows) > 2 else [])
    control = audit_pair(4, scramble=True)
    ok = all(r["pass"] for r in recurrence_rows) and not control["pass"]
    out = {
        "experiment": "q-stripping recurrence of stateless critical witness states",
        "method": "exhaustive exact enumeration; strip H,A,B,D by one q digit; test criticality and fiber reduction at one lower precision",
        "law": "for v>=1 and stripped target precision >=3, every critical state has even coefficients, strips to a critical state at valuation v-1, and its witness fiber reduces exactly onto the stripped fiber",
        "rows": rows,
        "claimed_rows": recurrence_rows,
        "boundary": boundary,
        "scrambled_negative_control": control,
        "all_pass": ok,
    }
    (ROOT / "results" / "critical_stripping.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok, "l4l3": rows[0]["pass"], "control_fails": not control["pass"]}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
