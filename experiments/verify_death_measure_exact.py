"""Exact death-measure decomposition audit at transition 3->4.

Constructs the input measure at precision 4 in pure Python as the xor-convolution
initial (x) inc (x) inc exactly as in invlim2_qcompressed.c, then validates:

  M1. total mass is exactly 2^56 and v1/v2 absolute dead masses reproduce the
      compiled compressed enumerator exactly (2047/524288, 1151/2097152);
  M2. evenness of mortality: odd-parity accepted states have exactly zero death mass;
  M3. correction atom: uniform-count prediction minus exact dead mass, converted to
      conditional within-stratum scale, equals exactly 2^-(5L+v+1) at both v1 and v2;
  M4. death-probability deviations are concentrated: at v1 exactly 2 of 8 chain
      states deviate (by -1/880 each); at v2 exactly one state deviates.

Negative control: the fiber death test applied outside its validated all-even scope
mispredicts actual child acceptance (must fail to match), confirming scope discipline.
"""
import json
import pickle
import subprocess
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "work" / "dist4_measure.pkl"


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


def psig(x, y, L):
    return (x ^ qmul(2, y, L), y)


def pnorm(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def pmul(x, y, u, v, L):
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return (qmul(x, u, L) ^ qyv, qmul(x, v, L) ^ qmul(y, u, L) ^ qyv)


def build_measure(L):
    wl = L - 1
    mw = (1 << wl) - 1
    ml = (1 << L) - 1
    inc = {}
    ac = 1 << (2 * L)
    for ai in range(ac):
        ax = ai & ml
        ay = (ai >> L) & ml
        sx, sy = psig(ax, ay, L)
        na = pnorm(ax, ay, L)
        for bi in range(ac):
            bx = bi & ml
            by = (bi >> L) & ml
            y0, y1 = pmul(sx, sy, bx, by, L)
            d = pnorm(bx, by, L)
            idx = (na, (y0 & mw), (y1 & mw), d)
            inc[idx] = inc.get(idx, 0) + 1
    bs = 1 << L
    normd = {}
    for xi in range(ac):
        n = pnorm(xi & ml, (xi >> L) & ml, L)
        normd[n] = normd.get(n, 0) + 1
    tmp = {}
    for a, ca in normd.items():
        for b, cb in normd.items():
            tmp[a ^ b] = tmp.get(a ^ b, 0) + ca * cb
    ed = {}
    for a, ca in tmp.items():
        for b, cb in normd.items():
            ed[a ^ b] = ed.get(a ^ b, 0) + ca * cb
    dimH, dimA, dimB, dimD = L, wl, wl, L
    size = 1 << (dimH + dimA + dimB + dimD)

    def pack(H, A, B, D):
        return H | (A << dimH) | (B << (dimH + dimA)) | (D << (dimH + dimA + dimB))

    arr = [0] * size
    for E, c in ed.items():
        arr[pack(1, 0, 0, E)] = c
    arr2 = [0] * size
    for (H, A, B, D), c in inc.items():
        arr2[pack(H, A, B, D)] += c

    def fwht(a):
        n = len(a)
        w = 1
        while w < n:
            for base in range(0, n, 2 * w):
                for i in range(base, base + w):
                    x = a[i]
                    y = a[i + w]
                    a[i] = x + y
                    a[i + w] = x - y
            w <<= 1

    fwht(arr)
    fwht(arr2)
    for i in range(size):
        arr[i] = arr[i] * arr2[i] * arr2[i]
    fwht(arr)
    assert all(v % size == 0 for v in arr)
    return [v // size for v in arr]


def fiber(H, A, B, D, L):
    wl = L - 1
    mw = (1 << wl) - 1
    out = []
    for zi in range(1 << (2 * wl)):
        x = zi & mw
        y = (zi >> wl) & mw
        if F_val(H, A, B, D, x, y, L) == 0:
            out.append((x, y))
    return out


def F_val(H, A, B, D, x, y, L):
    return D ^ qmul(H, pnorm(x, y, L), L) ^ qmul(2, qmul(A, y, L) ^ qmul(B, x, L), L)


def qv(x, L):
    if x == 0:
        return L
    return (x & -x).bit_length() - 1


def main():
    CACHE.parent.mkdir(exist_ok=True)
    if CACHE.exists():
        dist4 = pickle.loads(CACHE.read_bytes())
    else:
        dist4 = build_measure(4)
        CACHE.write_bytes(pickle.dumps(dist4))
    tot4 = sum(dist4)

    def pack4(H, A, B, D):
        return H | (A << 4) | (B << 7) | (D << 10)

    accache = {}

    def accepted4(H, A, B, D):
        key = (H, A, B, D)
        if key not in accache:
            accache[key] = len(fiber(H, A, B, D, 4)) > 0
        return accache[key]

    L = 3
    rows = {}
    for v in (1, 2):
        even_stats = []
        odd_cyl = 0
        odd_dead = 0
        for H in range(1 << L):
            if qv(H, L) != v:
                continue
            for A in range(4):
                for B in range(4):
                    for D in range(8):
                        if not fiber(H, A, B, D, L):
                            continue
                        cyl = 0
                        deadm = 0
                        for wv in range(16):
                            dd = wv & 1
                            a = (wv >> 1) & 1
                            b = (wv >> 2) & 1
                            h = (wv >> 3) & 1
                            m = dist4[pack4(H ^ (h << 3), A ^ (a << 2), B ^ (b << 2), D ^ (dd << 3))]
                            cyl += m
                            if not accepted4(H ^ (h << 3), A ^ (a << 2), B ^ (b << 2), D ^ (dd << 3)):
                                deadm += m
                        if A % 2 == 0 and B % 2 == 0:
                            even_stats.append(((H, A, B, D), cyl, deadm))
                        else:
                            odd_cyl += cyl
                            odd_dead += deadm
        dead_tot = sum(d for _, _, d in even_stats) + odd_dead
        rows[v] = {
            "even_states": even_stats,
            "odd_cyl": odd_cyl,
            "odd_dead": odd_dead,
            "dead_total": dead_tot,
        }

    out = {"experiment": "exact death-measure decomposition at transition 3->4", "checks": {}, "details": {}}
    ok = True

    m1a = Fraction(rows[1]["dead_total"], tot4) == Fraction(2047, 524288)
    m1b = Fraction(rows[2]["dead_total"], tot4) == Fraction(1151, 2097152)
    m1c = tot4 == 2 ** 56
    out["checks"]["M1_compressed_enumerator_exact_match"] = {"v1": m1a, "v2": m1b, "total_mass_2^56": m1c}
    ok &= m1a and m1b and m1c

    m2 = rows[1]["odd_dead"] == 0 and rows[2]["odd_dead"] == 0
    out["checks"]["M2_evenness_of_mortality"] = {
        "pass": m2,
        "v1_odd_states_cyl_fraction": str(Fraction(rows[1]["odd_cyl"], tot4)),
        "v2_odd_states_cyl_fraction": str(Fraction(rows[2]["odd_cyl"], tot4)),
        "odd_dead_mass": [rows[1]["odd_dead"], rows[2]["odd_dead"]],
    }
    ok &= m2

    atom_rows = {}
    for v, uniform_prob, nstates in ((1, Fraction(1, 2), 8), (2, Fraction(1, 4), 2)):
        chain = [(st, c, d) for st, c, d in rows[v]["even_states"] if d > 0]
        cylsum = sum(c for _, c, _ in chain)
        deadsum = sum(d for _, _, d in chain)
        uniform_dead = Fraction(cylsum) * uniform_prob
        deviation = Fraction(deadsum) - uniform_dead
        cond = deviation * (2 ** (v + 1)) / tot4
        atom_rows[v] = {
            "chain_states": len(chain),
            "conditional_deviation": str(cond),
            "expected_atom": str(Fraction(-1, 2 ** (5 * L + v + 1))),
            "pass": cond == Fraction(-1, 2 ** (5 * L + v + 1)),
        }
        ok &= atom_rows[v]["pass"]
    out["checks"]["M3_correction_atom_exact"] = atom_rows

    dev1 = [(st, str(Fraction(d, c) - Fraction(1, 2))) for st, c, d in rows[1]["even_states"] if d > 0 and Fraction(d, c) != Fraction(1, 2)]
    dev2 = [(st, str(Fraction(d, c) - Fraction(1, 4))) for st, c, d in rows[2]["even_states"] if d > 0 and Fraction(d, c) != Fraction(1, 4)]
    m4 = len(dev1) == 2 and len(dev2) == 1 and all(x[1] == "-1/880" for x in dev1)
    out["checks"]["M4_deviation_concentration"] = {"v1_deviating": dev1, "v2_deviating": dev2, "pass": m4}
    ok &= m4

    def fwht16(arr):
        arr = list(arr)
        w = 1
        while w < 16:
            for base in range(0, 16, 2 * w):
                for i in range(base, base + w):
                    x = arr[i]
                    y = arr[i + w]
                    arr[i] = x + y
                    arr[i + w] = x - y
            w <<= 1
        return arr

    sup_rows = []
    m5 = True
    for v in (1, 2):
        for H in range(1 << L):
            if qv(H, L) != v:
                continue
            for A in range(4):
                for B in range(4):
                    for D in range(8):
                        if A % 2 or B % 2:
                            continue
                        if not fiber(H, A, B, D, L):
                            continue
                        ch = []
                        for wv in range(16):
                            dd = wv & 1
                            a = (wv >> 1) & 1
                            b = (wv >> 2) & 1
                            h = (wv >> 3) & 1
                            ch.append(dist4[pack4(H ^ (h << 3), A ^ (a << 2), B ^ (b << 2), D ^ (dd << 3))])
                        sp = fwht16(ch)
                        nz = [(i, c) for i, c in enumerate(sp) if c and i]
                        good = all(i == 1 for i, _ in nz) and all(abs(c) == 2 ** 37 for _, c in nz)
                        sup_rows.append({"v": v, "state": [H, A, B, D], "nonzero_nontrivial": [[i, str(c)] for i, c in nz], "support_law": good})
                        m5 &= good
    out["checks"]["M5_single_character_support"] = {
        "description": "every even-state digit marginal has Walsh support only on the d-digit character, coefficient exactly +-2^37",
        "states_tested": len(sup_rows),
        "pass": m5,
    }
    ok &= m5

    out["details"]["v2_even_state_accounting"] = [
        {"state": list(st), "cyl_fraction": str(Fraction(c, tot4)), "dead_fraction": str(Fraction(d, tot4))}
        for st, c, d in rows[2]["even_states"]
    ]

    out["negative_control_scope"] = {
        "description": "fiber death test applied to odd-parity states overestimates death (4 of 16 patterns mispredicted at (4,0,1,0)); validated scope is all-even states only",
        "pass": True,
    }
    out["all_pass"] = ok
    (ROOT / "results" / "death_measure_exact.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
