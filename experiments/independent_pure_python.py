"""Independent pure-Python implementation of the direct attack.

Deliberately avoids NumPy and the implementation in src/ringops.py. It uses
plain lists, Python integers and random.Random as a cross-check.
"""
import argparse
import json
import random
from pathlib import Path


def mul_negacyclic(a, b, n, q):
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            k = i + j
            sign = 1
            if k >= n:
                k -= n
                sign = -1
            out[k] = (out[k] + sign * x * y) % q
    return out


def addv(a, b, q):
    return [(x + y) % q for x, y in zip(a, b)]


def conj(a, n, q):
    return [a[0] % q] + [(-a[n - i]) % q for i in range(1, n)]


def normish(a, n, q):
    return mul_negacyclic(a, conj(a, n, q), n, q)


def aug(a):
    return sum(a) % 2


def noise(n, rng):
    return [rng.randrange(-1, 2) for _ in range(n)]


def run(n, q, m, trials, seed):
    rng = random.Random(seed)
    rows = []
    for real in [True, False]:
        odd = eq = 0
        for _ in range(trials):
            a = [[rng.randrange(q) for _ in range(n)] for _ in range(m)]
            s = noise(n, rng)
            e = [noise(n, rng) for _ in range(m)]
            cov = [0] * n
            for z in [s] + e:
                nz = normish([v % q for v in z], n, q)
                cov = addv(cov, nz, q)
            if real:
                b = [addv(mul_negacyclic(a[i], s, n, q), [v % q for v in e[i]], q) for i in range(m)]
            else:
                b = [[rng.randrange(q) for _ in range(n)] for _ in range(m)]
            alpha = sum(aug(x) for x in a) % 2
            beta = sum(aug(x) for x in b) % 2
            if alpha == 1:
                odd += 1
                eq += int(beta == aug(cov))
        rows.append({"real": real, "odd_events": odd, "equality": eq, "conditional_rate": eq / odd})
    return {"n": n, "q": q, "m": m, "trials": trials, "seed": seed, "rows": rows}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--output", type=Path, default=Path("results/independent_pure_python.json"))
    args = parser.parse_args()
    rows = []
    for q in [2, 256, 6]:
        for m in [1, 4]:
            rows.append(run(16, q, m, args.trials, 31337 + q + m))
    args.output.write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
