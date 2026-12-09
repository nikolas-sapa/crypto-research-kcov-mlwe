"""Measure affine-constraint aggregation when one secret parity vector is reused."""
import json
import random
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from affine_hull import affine_hull_public_x, common_linear_functionals
from xcyclotomic import xmul, xnorm


def add_constraint(basis, functional, constant):
    row = functional
    rhs = constant
    while row:
        pivot = row.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = (row, rhs)
            return "new"
        base_row, base_rhs = basis[pivot]
        row ^= base_row
        rhs ^= base_rhs
    return "inconsistent" if rhs else "dependent"


def solve_full_rank(basis, n):
    if len(basis) != n:
        return None
    value = 0
    for pivot in sorted(basis):
        row, rhs = basis[pivot]
        bit = rhs ^ ((row & ~(1 << pivot) & value).bit_count() & 1)
        value |= bit << pivot
    return value


def transcript(secret, m, rng, n):
    A = []
    B = []
    covariance = xnorm(secret, n)
    for _ in range(m):
        a = rng.getrandbits(n)
        error = rng.getrandbits(n)
        A.append(a)
        B.append(xmul(a, secret, n) ^ error)
        covariance ^= xnorm(error, n)
    return A, B, covariance


def run_case(n, m, max_transcripts, trials, seed):
    rng = random.Random(seed)
    rank_sums = [0] * (max_transcripts + 1)
    full_at = [0] * (max_transcripts + 1)
    constraints_seen = 0
    new_constraints = 0
    dependent_constraints = 0
    inconsistent_constraints = 0
    solve_failures = 0
    wrong_secrets = 0
    tail_violations = 0
    recovered = 0
    branch_counts = {}
    for _ in range(trials):
        secret = rng.getrandbits(n)
        basis = {}
        solved = False
        for step in range(1, max_transcripts + 1):
            A, B, covariance = transcript(secret, m, rng, n)
            result, meta = affine_hull_public_x(A, B, covariance, n)
            if result is None:
                inconsistent_constraints += 1
                continue
            offset, direction = result
            branch = meta.get("branch", "unknown")
            branch_counts[branch] = branch_counts.get(branch, 0) + 1
            tail_plane = [sum(1 << bit for bit in range(0, n, 2)), sum(1 << bit for bit in range(1, n, 2))]
            for functional, constant in common_linear_functionals(direction, offset, n):
                constraints_seen += 1
                if any((functional & tail).bit_count() & 1 for tail in tail_plane):
                    tail_violations += 1
                status = add_constraint(basis, functional, constant)
                if status == "new":
                    new_constraints += 1
                elif status == "dependent":
                    dependent_constraints += 1
                else:
                    inconsistent_constraints += 1
            rank_sums[step] += len(basis)
            if len(basis) == n:
                full_at[step] += 1
                if not solved:
                    candidate = solve_full_rank(basis, n)
                    if candidate is None:
                        solve_failures += 1
                    elif candidate != secret:
                        wrong_secrets += 1
                    else:
                        recovered += 1
                    solved = True
    return {
        "n": n,
        "m": m,
        "trials": trials,
        "max_transcripts": max_transcripts,
        "mean_rank_by_transcript": [rank_sums[t] / trials for t in range(1, max_transcripts + 1)],
        "full_rank_rate_by_transcript": [full_at[t] / trials for t in range(1, max_transcripts + 1)],
        "first_full_rank_recovered": recovered,
        "constraints_seen": constraints_seen,
        "new_constraints": new_constraints,
        "dependent_constraints": dependent_constraints,
        "inconsistent_constraints": inconsistent_constraints,
        "solve_failures": solve_failures,
        "wrong_secrets": wrong_secrets,
        "tail_violations": tail_violations,
        "affine_rank_cap": n - 2,
        "branch_counts": branch_counts,
    }


def main():
    started = time.time()
    configs = [
        (8, 1, 12, 200),
        (16, 1, 16, 150),
        (32, 1, 24, 100),
        (32, 2, 16, 100),
        (64, 1, 36, 40),
        (64, 2, 24, 40),
        (128, 1, 48, 15),
        (128, 4, 24, 10),
    ]
    rows = []
    for index, (n, m, max_transcripts, trials) in enumerate(configs):
        rows.append(run_case(n, m, max_transcripts, trials, 20261209 + index))
        print(rows[-1]["n"], rows[-1]["m"], "done")
    result = {
        "model": "same secret parity reused across independent real transcripts; uniform coefficient bits",
        "rows": rows,
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "affine_reuse_probe.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if any(row["inconsistent_constraints"] or row["wrong_secrets"] or row["solve_failures"] or row["tail_violations"] for row in rows):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
