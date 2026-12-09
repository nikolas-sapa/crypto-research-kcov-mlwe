"""Brute-force validation of affine-hull extraction at small dimension."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from affine_hull import affine_hull_public_x, common_linear_functionals
from witness_recovery import evaluate_t, recover_witness, to_t_basis
from xcyclotomic import x_to_t


def rank(rows):
    basis = {}
    for x in rows:
        y = x
        while y:
            i = y.bit_length() - 1
            if i not in basis:
                basis[i] = y
                break
            y ^= basis[i]
    return len(basis)


def check(A, B, E, n):
    At = to_t_basis(A, n)
    Bt = to_t_basis(B, n)
    Et = x_to_t(E, n)
    witnesses = [z for z in range(1 << n) if evaluate_t(At, Bt, Et, z, n) == 0]
    result, _meta = affine_hull_public_x(A, B, E, n)
    if (result is not None) != bool(witnesses):
        return 'existence_mismatch'
    if result is None:
        return None
    z0, direction = result
    expected = rank([z ^ witnesses[0] for z in witnesses]) if witnesses else 0
    got = len(direction)
    if got != expected:
        return f'dimension {got} != {expected}'
    return None


def main():
    rng = random.Random(811)
    bad = []
    checked = 0
    for _ in range(300):
        A = [rng.randrange(16)]
        B = [rng.randrange(16)]
        E = rng.randrange(16)
        err = check(A, B, E, 4)
        checked += 1
        if err:
            bad.append((A, B, E, err))
    print({'checked': checked, 'failures': len(bad), 'first_failures': bad[:3]})
    if bad:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
