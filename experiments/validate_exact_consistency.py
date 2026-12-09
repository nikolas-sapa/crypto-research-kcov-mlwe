"""Brute-force validation and distribution measurements for exact mod-2 consistency."""
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from exact_consistency import brute_exists, exact_consistency
from xcyclotomic import xmul, xnorm


def sample_noise_bits(n, rng, distribution):
    if distribution == 'binary':
        return rng.getrandbits(n)
    out = 0
    for i in range(n):
        if distribution == 'ternary':
            bit = rng.choice((-1, 0, 1)) & 1
        elif distribution == 'rounded_gaussian':
            bit = round(rng.gauss(0.0, 2.0)) & 1
        elif distribution == 'zero':
            bit = 0
        else:
            raise ValueError(distribution)
        out |= bit << i
    return out


def covariance_transcript(n, m, rng, distribution, real):
    s = sample_noise_bits(n, rng, distribution)
    covariance = xnorm(s, n)
    A = []
    B = []
    for _ in range(m):
        a = rng.getrandbits(n)
        e = sample_noise_bits(n, rng, distribution)
        A.append(a)
        covariance ^= xnorm(e, n)
        B.append(xmul(a, s, n) ^ e if real else rng.getrandbits(n))
    return A, B, covariance


def exhaustive_check(n, m):
    if n == 2 and m == 1:
        total = 0
        mismatches = 0
        for a in range(1 << n):
            for b in range(1 << n):
                for cov in range(1 << n):
                    total += 1
                    mismatches += exact_consistency([a], [b], cov, n) != brute_exists([a], [b], cov, n)
        return total, mismatches
    raise ValueError('exhaustive check currently wired for n=2,m=1')


def random_bruteforce_check(n, m, trials, seed):
    rng = random.Random(seed)
    mismatches = 0
    for _ in range(trials):
        A = [rng.getrandbits(n) for _ in range(m)]
        B = [rng.getrandbits(n) for _ in range(m)]
        cov = rng.getrandbits(n)
        mismatches += exact_consistency(A, B, cov, n) != brute_exists(A, B, cov, n)
    return trials, mismatches


def measure_distribution(n, m, distribution, trials, seed):
    rng = random.Random(seed)
    rows = {}
    for real in (True, False):
        accepts = 0
        for _ in range(trials):
            A, B, cov = covariance_transcript(n, m, rng, distribution, real)
            accepts += exact_consistency(A, B, cov, n)
        rows['real' if real else 'random'] = accepts / trials
    rows['advantage'] = rows['real'] - rows['random']
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--trials', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=20261209)
    args = parser.parse_args()
    started = time.time()
    exhaustive_total, exhaustive_bad = exhaustive_check(2, 1)
    brute_trials, brute_bad = random_bruteforce_check(8, 2, min(args.trials, 300), args.seed)
    rows = []
    for n in (8, 16, 32):
        for distribution in ('binary', 'ternary', 'rounded_gaussian', 'zero'):
            trials = args.trials if n <= 16 else max(100, args.trials // 3)
            row = {
                'n': n,
                'm': 1,
                'distribution': distribution,
                'trials_per_branch': trials,
                **measure_distribution(n, 1, distribution, trials, args.seed + 1000 * n + len(distribution)),
            }
            rows.append(row)
            print(row)
    output = {
        'exhaustive_n2_m1': {'cases': exhaustive_total, 'mismatches': exhaustive_bad},
        'random_bruteforce_n8_m2': {'trials': brute_trials, 'mismatches': brute_bad},
        'rows': rows,
        'runtime_seconds': time.time() - started,
    }
    (Path(__file__).resolve().parents[1] / 'results' / 'exact_consistency_probe.json').write_text(json.dumps(output, indent=2) + '\n')
    if exhaustive_bad or brute_bad:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
