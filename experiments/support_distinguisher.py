"""Prototype support/norm distinguisher for the mod-2 consistency problem.

The completed-residual branch is exact for rank-one transcripts whenever
c = sum_i aug(A_i) = 0, because H = 1 + sum_i N(A_i) is then a unit.
"""
import argparse
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from constrained_norm import norm_preimage_congruence
from norm_membership import norm_membership
from xcyclotomic import aug, gram_completion, x_to_t, xconj, xmul, xnorm


def parity_accept(A, B, E):
    return (sum(aug(b) for b in B) & 1) == aug(E)


def support_accept(A, B, E, n):
    """Hybrid augmentation/support test for module rank one."""
    if sum(aug(a) for a in A) & 1:
        return parity_accept(A, B, E)
    _, _, W = gram_completion(A, B, E, n)
    return norm_membership(x_to_t(W, n), n)[0]


def _in_gf2_span(columns, target, n):
    basis = [0] * n
    for col in columns:
        x = col
        while x:
            i = x.bit_length() - 1
            if not basis[i]:
                basis[i] = x
                break
            x ^= basis[i]
    x = target
    while x:
        i = x.bit_length() - 1
        if not basis[i]:
            return False
        x ^= basis[i]
    return True


def _affine_residual_consistent(A, B, E, n):
    """When H=0, F(z)=z*sigma(y)+sigma(z)*y+D is affine-linear."""
    y = 0
    D = E
    for a, b in zip(A, B):
        y ^= xmul(xconj(a, n), b, n)
        D ^= xnorm(b, n)
    sy = xconj(y, n)
    columns = []
    for j in range(n):
        zj = 1 << j
        columns.append(xmul(zj, sy, n) ^ xmul(xconj(zj, n), y, n))
    return _in_gf2_span(columns, D, n)


def advanced_accept(A, B, E, n):
    """Parity plus norm-image congruence, still only a necessary test on c=1."""
    Hx, yx, Wx = gram_completion(A, B, E, n)
    Ht = x_to_t(Hx, n)
    yt = x_to_t(yx, n)
    Wt = x_to_t(Wx, n)
    if sum(aug(a) for a in A) & 1:
        if Hx == 0:
            return parity_accept(A, B, E) and _affine_residual_consistent(A, B, E, n)
        return parity_accept(A, B, E) and norm_preimage_congruence(Wt, yt, Ht, n)
    return norm_membership(Wt, n)[0]


def covariance(n, m, rng):
    s = rng.randrange(1 << n)
    E = xnorm(s, n)
    for _ in range(m):
        E ^= xnorm(rng.randrange(1 << n), n)
    return s, E


def real_transcript(n, m, rng):
    s = rng.randrange(1 << n)
    E = xnorm(s, n)
    A = []
    B = []
    for _ in range(m):
        a = rng.randrange(1 << n)
        e = rng.randrange(1 << n)
        A.append(a)
        B.append(xmul(a, s, n) ^ e)
        E ^= xnorm(e, n)
    return A, B, E


def random_transcript(n, m, rng):
    _, E = covariance(n, m, rng)
    A = [rng.randrange(1 << n) for _ in range(m)]
    B = [rng.randrange(1 << n) for _ in range(m)]
    return A, B, E


def brute_exists(A, B, E, n):
    for z in range(1 << n):
        value = xnorm(z, n)
        for a, b in zip(A, B):
            value ^= xnorm(b ^ xmul(a, z, n), n)
        if value == E:
            return True
    return False


def run(n, m, trials, seed, check_brute=True):
    rng = random.Random(seed)
    counts = Counter()
    mismatches = 0
    for _ in range(trials):
        A, B, E = random_transcript(n, m, rng)
        c = sum(aug(a) for a in A) & 1
        support = support_accept(A, B, E, n)
        advanced = advanced_accept(A, B, E, n)
        parity = (c == 1 and parity_accept(A, B, E))
        counts['random_support'] += support
        counts['random_advanced'] += advanced
        counts['random_parity'] += parity
        counts['random_c0'] += not c
        if not c:
            _, _, W = gram_completion(A, B, E, n)
            predicted = norm_membership(x_to_t(W, n), n)[0]
            counts['random_c0_support'] += predicted
            if check_brute:
                exact = brute_exists(A, B, E, n)
                counts['random_c0_exists'] += exact
                mismatches += exact != predicted
    for _ in range(trials):
        A, B, E = real_transcript(n, m, rng)
        counts['real_support'] += support_accept(A, B, E, n)
        counts['real_advanced'] += advanced_accept(A, B, E, n)
        c = sum(aug(a) for a in A) & 1
        counts['real_parity'] += c == 1 and parity_accept(A, B, E)
    return counts, mismatches


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=8)
    p.add_argument('--m', type=int, default=1)
    p.add_argument('--trials', type=int, default=10000)
    p.add_argument('--seed', type=int, default=1)
    p.add_argument('--no-brute', action='store_true')
    args = p.parse_args()
    if args.n & (args.n - 1):
        raise ValueError('prototype assumes n is a power of two')
    counts, mismatches = run(args.n, args.m, args.trials, args.seed, not args.no_brute)
    print({'n': args.n, 'm': args.m, 'trials': args.trials, 'mismatches': mismatches})
    for key in sorted(counts):
        print(key, counts[key], counts[key] / args.trials)


if __name__ == '__main__':
    main()
