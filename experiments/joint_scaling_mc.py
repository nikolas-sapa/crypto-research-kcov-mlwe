import sys, time, random, json
sys.path.insert(0, 'src')
from exact_consistency import exact_consistency
from xcyclotomic import xmul, xnorm

def rand_transcript(n, m, rng):
    s = rng.getrandbits(n)
    cov = xnorm(s, n)
    A, B = [], []
    for _ in range(m):
        a = rng.getrandbits(n)
        e = rng.getrandbits(n)
        cov ^= xnorm(e, n)
        A.append(a)
        B.append(rng.getrandbits(n))
    return A, B, cov

out = {}
rng = random.Random(20261215)
grid = []
for n in (32, 64):
    for m in (1, 2, 4, 8, 16):
        T = 1500 if (n == 32 and m <= 8) else 800
        grid.append((n, m, T))
for n, m, T in grid:
    acc = 0
    t0 = time.time()
    for _ in range(T):
        A, B, cov = rand_transcript(n, m, rng)
        acc += exact_consistency(A, B, cov, n)
    p = acc / T
    half = 1.96 * (p * (1 - p) / T) ** 0.5
    out[f"n{n}_m{m}"] = {"n": n, "m": m, "trials": T, "accepts": acc,
                        "rate": p, "ci95": [p - half, p + half],
                        "seconds": round(time.time() - t0, 1)}
    print(f"n={n} m={m}: {acc}/{T} = {p:.4f} +- {half:.4f}", flush=True)
    json.dump(out, open('/tmp/joint_mc_results.json', 'w'), indent=2)
print("DONE")
