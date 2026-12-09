"""Machine-checked precision-2 bound for rank-one two-sample consistency."""
import itertools
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from local_units import tmul, norm


def build_tables(n):
    values = range(1 << n)
    multiplication = [[tmul(a, z, n) for z in values] for a in values]
    norms = [norm(x, n) for x in values]
    return multiplication, norms


def brute_exists_t(A, B, E, n, multiplication, norms):
    for z in range(1 << n):
        value = norms[z]
        for a, b in zip(A, B):
            value ^= norms[b ^ multiplication[a][z]]
        if value == E:
            return True
    return False


def covariance_mask(e0, e1):
    # At precision t^4, v=t^2/(1+t)=t^2+t^3.
    return e0 | (e1 * 0b1100)


def main():
    n = 4
    started = time.time()
    multiplication, norms = build_tables(n)
    rows = []
    transcripts = list(itertools.product(range(1 << n), repeat=4))
    b_masks = {covariance_mask(e0, e1) for e0 in (0, 1) for e1 in (0, 1)}
    for E in range(1 << n):
        accepted = 0
        for a1, b1, a2, b2 in transcripts:
            accepted += brute_exists_t([a1, a2], [b1, b2], E, n, multiplication, norms)
        total = len(transcripts)
        rows.append({
            "t_basis_mask": E,
            "in_B": E in b_masks,
            "accepted": accepted,
            "total": total,
            "rate": accepted / total,
            "rate_fraction": f"{accepted}/{total}",
        })
    maximum = max(row["rate"] for row in rows)
    result = {
        "theorem": "m=2 precision-2 random-pass maximum",
        "dimension_model": "F2[t]/(t^4), v=t^2+t^3",
        "covariance_classes": rows,
        "maximum_rate": maximum,
        "maximum_fraction": "21/32",
        "nonzero_classes": [row for row in rows if row["accepted"]],
        "outside_B_acceptances": [row["accepted"] for row in rows if not row["in_B"]],
        "bound_matches_claim": abs(maximum - 21 / 32) < 1e-15,
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "m2_precision2_bound.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
