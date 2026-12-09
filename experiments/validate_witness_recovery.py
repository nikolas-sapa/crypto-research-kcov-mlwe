"""Small brute-force validation of constructive mod-2 witness recovery."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from witness_recovery import evaluate_t, recover_witness_t, to_t_basis, witness_count_t
from xcyclotomic import x_to_t


def all_witnesses(A, B, E, n):
    return [z for z in range(1 << n) if evaluate_t(A, B, E, z, n) == 0]


def check_case(A, B, E, n):
    At = to_t_basis(A, n)
    Bt = to_t_basis(B, n)
    Et = x_to_t(E, n)
    z, _meta = recover_witness_t(At, Bt, Et, n)
    brute = all_witnesses(At, Bt, Et, n)
    if (z is not None) != bool(brute):
        return 'existence_mismatch'
    if z is not None and z not in brute:
        return 'invalid_witness'
    count = witness_count_t(At, Bt, Et, n)
    if count != len(brute):
        return f'count_mismatch:{count}:{len(brute)}'
    if brute and len(brute) % 4:
        return 'count_not_divisible_by_four'
    tail = [0, 1 << (n - 1), 1 << (n - 2), (1 << (n - 1)) | (1 << (n - 2))]
    for witness in brute:
        for delta in tail:
            if witness ^ delta not in brute:
                return 'tail_translation_failure'
    return None


def main():
    bad = []
    checked = 0
    for a in range(16):
        for b in range(16):
            for cov in range(16):
                checked += 1
                err = check_case([a], [b], cov, 4)
                if err:
                    bad.append((a, b, cov, err))
    rng = random.Random(944)
    for _ in range(200):
        A = [rng.randrange(256) for _ in range(2)]
        B = [rng.randrange(256) for _ in range(2)]
        cov = rng.randrange(256)
        checked += 1
        err = check_case(A, B, cov, 8)
        if err:
            bad.append((A, B, cov, err))
    print({'checked': checked, 'failures': len(bad), 'first_failures': bad[:3]})
    if bad:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
