"""Full state-distribution controls for exact invlim convolution artifacts.

At precision K=3 this compares the Walsh-Hadamard state convolution with direct
enumeration of every hidden variable, not merely aggregate acceptance counts.
Negative controls must fail: missing the global H xor-1 and packing covariance
into the wrong coordinate.
"""
import json
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from local_units import norm, sigma, tmul  # noqa: E402

K = 3
N = 1 << K
SIZE = 1 << (3 * K)
MASK = N - 1
NORMS = [norm(x, K) for x in range(N)]
SIGMAS = [sigma(x, K) for x in range(N)]
MUL_SIGMA_B = [[tmul(SIGMAS[a], b, K) for b in range(N)] for a in range(N)]
MUL_TABLE = [[tmul(a, b, K) for b in range(N)] for a in range(N)]


def pack(h, y, d):
    return h | (y << K) | (d << (2 * K))


def unpack(idx):
    return idx & MASK, (idx >> K) & MASK, (idx >> (2 * K)) & MASK


def polar(y, z):
    return MUL_TABLE[y][SIGMAS[z]] ^ MUL_TABLE[SIGMAS[y]][z]


def fwht(a):
    a = a[:]
    length = 1
    while length < len(a):
        for i in range(0, len(a), 2 * length):
            for j in range(i, i + length):
                x, y = a[j], a[j + length]
                a[j] = x + y
                a[j + length] = x - y
        length *= 2
    return a


def xor_convolution_state(m, initial_h=1, covariance_high=True):
    noise = [0] * N
    for x in range(N):
        noise[NORMS[x]] += 1
    for _ in range(m):
        nxt = [0] * N
        one = [0] * N
        for x in range(N):
            one[NORMS[x]] += 1
        for x, cx in enumerate(noise):
            if cx:
                for y, cy in enumerate(one):
                    if cy:
                        nxt[x ^ y] += cx * cy
        noise = nxt

    dist = [0] * SIZE
    inc = [0] * SIZE
    for e, count in enumerate(noise):
        if count:
            if covariance_high:
                dist[pack(initial_h, 0, e)] = count
            else:
                dist[pack(e, 0, 0)] = count
    for a in range(N):
        for b in range(N):
            inc[pack(NORMS[a], MUL_SIGMA_B[a][b], NORMS[b])] += 1

    at, bt = fwht(dist), fwht(inc)
    for i in range(SIZE):
        at[i] *= bt[i] ** m
    outt = fwht(at)
    out = {}
    for i, value in enumerate(outt):
        if value:
            if value % SIZE:
                raise ValueError("nonintegral inverse convolution")
            count = value // SIZE
            if count:
                out[i] = count
    return out


def direct_state(m):
    ranges = [range(N)] * (2 * m + 1 + m)
    # Variables are s, e_1..e_m, then (a_i,b_i) pairs flattened.
    states = defaultdict(int)
    for xs in product(*ranges):
        pos = 0
        e = NORMS[xs[pos]]
        pos += 1
        for _ in range(m):
            e ^= NORMS[xs[pos]]
            pos += 1
        h = 1
        y = 0
        d = e
        for _ in range(m):
            a, b = xs[pos], xs[pos + 1]
            pos += 2
            h ^= NORMS[a]
            y ^= MUL_SIGMA_B[a][b]
            d ^= NORMS[b]
        states[pack(h, y, d)] += 1
    return dict(states)


def accepted_count(states):
    total = 0
    no_polar = 0
    for idx, count in states.items():
        h, y, d = unpack(idx)
        ok = False
        omitted = False
        for z in range(N):
            base = d ^ MUL_TABLE[h][NORMS[z]]
            if base ^ polar(y, z) == 0:
                ok = True
                break
            if base == 0:
                omitted = True
        total += count * ok
        no_polar += count * omitted
    return total, no_polar


def check_m(m):
    direct = direct_state(m)
    conv = xor_convolution_state(m)
    missing_one = xor_convolution_state(m, initial_h=0)
    low_covariance = xor_convolution_state(m, covariance_high=False)
    accepts, omitted = accepted_count(direct)
    total = sum(direct.values())
    return {
        "m": m,
        "precision": K,
        "states_direct": len(direct),
        "states_convolution": len(conv),
        "total_weight": total,
        "distribution_exact": conv == direct,
        "accepts": accepts,
        "acceptance": [accepts, total],
        "omitted_polar_accepts": omitted,
        "omitted_polar_differs": omitted != accepts,
        "missing_global_h_one_control_differs": missing_one != direct,
        "covariance_low_coordinate_control_differs": low_covariance != direct,
    }


def main():
    rows = [check_m(1), check_m(2)]
    result = {
        "experiment": "invlim-state-distribution-controls",
        "method": "exact direct enumeration versus independent exact FWHT convolution at K=3",
        "rows": rows,
        "all_pass": all(
            row["distribution_exact"]
            and row["omitted_polar_differs"]
            and row["missing_global_h_one_control_differs"]
            and row["covariance_low_coordinate_control_differs"]
            for row in rows
        ),
    }
    out = ROOT / "results" / "invlim_state_controls.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"]}))
    return 0 if result["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
