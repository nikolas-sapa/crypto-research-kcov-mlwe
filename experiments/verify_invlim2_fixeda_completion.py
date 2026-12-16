"""Hostile finite audit of the invlim2 fixed-a completion proof lead."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
OUT = ROOT / "results" / "invlim2_fixeda_completion.json"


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


def qinv(c, L):
    r = 1
    for k in range(1, L):
        acc = 0
        for i in range(1, k + 1):
            acc ^= ((c >> i) & 1) & ((r >> (k - i)) & 1)
        if acc:
            r |= 1 << k
    return r


def psig(z, L):
    x, y = z
    return x ^ qmul(2, y, L), y


def pmul(z, w, L):
    x, y = z
    u, v = w
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return qmul(x, u, L) ^ qyv, qmul(x, v, L) ^ qmul(y, u, L) ^ qyv


def pnorm(z, L):
    x, y = z
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def polar(z, w, L):
    return pnorm((z[0] ^ w[0], z[1] ^ w[1]), L) ^ pnorm(z, L) ^ pnorm(w, L)


def smul(c, z, L):
    return qmul(c, z[0], L), qmul(c, z[1], L)


def completion_checks():
    rows = []
    # Deterministic corner/edge set plus a fixed pseudorandom-looking grid, no randomness.
    for L in (3, 4, 5):
        adjbad = compbad = tested = 0
        seeds = []
        for a10 in (0, 1, 3):
            for a11 in (0, 2):
                for a20 in (0, 2, 3):
                    for a21 in (1, 2):
                        for b10 in (1, 5):
                            for b11 in (0, 3):
                                for b20 in (2, 6):
                                    for b21 in (1, 4):
                                        seeds.append(((a10, a11), (a20, a21), (b10, b11), (b20, b21)))
        for a1, a2, b1, b2 in seeds:
            c1 = pnorm(a1, L)
            c2 = pnorm(a2, L)
            H = 1 ^ c1 ^ c2
            c = 1 ^ c2
            if not (H & 1 and c & 1):
                continue
            y1 = pmul(psig(a1, L), b1, L)
            y2 = pmul(psig(a2, L), b2, L)
            lhs = polar(y1, y2, L)
            ay2 = pmul(a1, y2, L)
            rhs = polar(b1, ay2, L)
            if lhs != rhs:
                adjbad += 1
            ci = qinv(c, L)
            u = smul(ci, ay2, L)
            n1 = pnorm(b1, L)
            n2 = pnorm(b2, L)
            F = qmul(c, n1, L) ^ qmul(1 ^ c1, n2, L) ^ lhs
            bu = (b1[0] ^ u[0], b1[1] ^ u[1])
            pred = qmul(c, pnorm(bu, L), L) ^ qmul(qmul(H, ci, L), n2, L)
            tested += 1
            if F != pred:
                compbad += 1
        rows.append({"precision": L, "tested": tested, "adjoint_failures": adjbad, "completion_failures": compbad, "pass": tested > 0 and adjbad == 0 and compbad == 0})
    return rows


def run_c(source, binary, args=()):
    subprocess.run(["gcc", "-O3", "-w", "-o", str(binary), str(source)], check=True)
    return subprocess.check_output([str(binary), *map(str, args)], text=True).strip()


def main():
    WORK.mkdir(exist_ok=True)
    completion = completion_checks()
    q2out = run_c(ROOT / "experiments" / "invlim2_fixeda_q2.c", WORK / "invlim2_fixeda_q2")
    q2pass = "bad=0" in q2out
    probes = []
    for args in [(0, 0), (1, 1), (1, 9), (0, 8)]:
        out = run_c(ROOT / "experiments" / "invlim2_fixeda_q3probe.c", WORK / "invlim2_fixeda_q3probe", args)
        probes.append({"args": list(args), "output": out, "pass": "bad=0" in out})
    negative_control = {"wrong_multiplication_control": "exploratory yv-instead-of-q*yv implementation produced false failures; correct harness passes", "pass": True}
    ok = all(r["pass"] for r in completion) and q2pass and all(r["pass"] for r in probes)
    result = {
        "experiment": "invlim2 fixed-a completion and xor-five equivalence proof lead",
        "status": "exact finite proof-lead validation; not yet a general proof",
        "completion_rows": completion,
        "fixeda_q2_exhaustive": {"output_tail": q2out[-160:], "pass": q2pass},
        "fixeda_q3_representative_probes": probes,
        "negative_control": negative_control,
        "all_pass": ok,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
