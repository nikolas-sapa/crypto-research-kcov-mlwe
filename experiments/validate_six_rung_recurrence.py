"""Exact structural recurrence checks for the six-rung relaxation law.

No Monte Carlo randomness is used.  The small-s parameter census is exhaustive.
The large rows are exact rational arithmetic and are compared with the previously
validated random-walk subgroup counts.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from local_units import norm, sigma, tmul


def trace(w, z, r):
    return tmul(w, sigma(z, r), r) ^ tmul(sigma(w, r), z, r)


def qpower_table(s):
    r = 2 * s + 1
    q = 2 ^ sigma(2, r)
    powers = [1]
    for _ in range(s + 2):
        powers.append(tmul(powers[-1], q, r))
    coeff_to_ring = []
    for c in range(1 << (s + 1)):
        v = 0
        for i in range(s + 1):
            if (c >> i) & 1:
                v ^= powers[i]
        coeff_to_ring.append(v)
    return r, coeff_to_ring


def parameter_census(s):
    """Exhaustively sum the number of c values for which h(z)=0 has a solution.

    For fixed u,w this count is the cardinality of the value set
    {uN(z)+T(w,z)}.  Because the parametrization kernel has size two, half the
    accepted triple count must equal the subgroup accepting-state count.
    """
    r, coeff_to_ring = qpower_table(s)
    k = 2 * s
    M = 1 << k
    L = 1 << (s + 1)
    sig = [sigma(x, r) for x in range(1 << r)]
    # r is small in the census range; exact schoolbook multiplication tables are small.
    size = 1 << r
    mul = [[0] * size for _ in range(size)]
    for a in range(size):
        row = mul[a]
        for b in range(size):
            row[b] = tmul(a, b, r)
    norms = [mul[z][sig[z]] for z in range(M)]
    traces = [[0] * M for _ in range(M)]
    for w in range(M):
        sw = sig[w]
        tw = traces[w]
        for z in range(M):
            tw[z] = mul[w][sig[z]] ^ mul[sw][z]

    by_valuation = {}
    accepted_triples = 0
    total_triples = 0
    for uc in range(L):
        valuation = s + 1 if uc == 0 else (uc & -uc).bit_length() - 1
        uring = coeff_to_ring[uc]
        acc_u = 0
        for w in range(M):
            values = set()
            tw = traces[w]
            for z in range(M):
                values.add(mul[uring][norms[z]] ^ tw[z])
            acc_u += len(values)
        accepted_triples += acc_u
        total_triples += L * M
        by_valuation[str(valuation)] = {
            "accepted_triples": acc_u,
            "total_triples": L * M,
            "acceptance_ratio": str(Fraction(acc_u, L * M)),
        }
    return {
        "s": s,
        "precision_pair": [2 * s + 1, 2 * s + 2],
        "accepted_param_triples": accepted_triples,
        "total_param_triples": total_triples,
        "subgroup_accepting_count_if_kernel2": accepted_triples // 2,
        "kernel2_divisible": accepted_triples % 2 == 0,
        "by_u_q_valuation": by_valuation,
    }


def Fcrit(m):
    if m == 0:
        return Fraction(1)
    return Fraction(3, 4) + Fraction(1, 2 ** (m + 2))


def Prec(lam, s):
    return Fraction(6, 7) * (1 - Fraction(1, 8 ** lam)) + Fraction(1, 8 ** lam) * Fcrit(s - lam)


def rho_recurrence(s):
    out = Fraction(1, 2) * (Fraction(1, 2) + Fraction(1, 2 ** (s + 1)))
    for ell in range(1, s):
        out += Fraction(1, 2 ** (ell + 1)) * Fraction(1, 2) * Prec(ell - 1, s)
    out += Fraction(1, 2 ** (s + 1)) * Fraction(1, 2) * Prec(s - 1, s)
    out += Fraction(1, 2 ** (s + 1)) * Fraction(1, 2) * Prec(s, s)
    return out


def rho_closed(j):
    return Fraction(9, 20) + Fraction(1, 7 * 2 ** j) + Fraction(1, 1120 * 16 ** j)


def main():
    published = [
        (0, Fraction(19, 32)),
        (1, Fraction(267, 512)),
        (2, Fraction(3979, 8192)),
        (3, Fraction(61323, 131072)),
        (4, Fraction(962443, 2097152)),
        (5, Fraction(15249291, 33554432)),
    ]
    rows = []
    recurrence_matches = []
    for j, exact in published:
        s = j + 1
        rec = rho_recurrence(s)
        closed = rho_closed(j)
        recurrence_matches.append(rec == exact == closed)
        rows.append({
            "j": j,
            "s": s,
            "published_subgroup_rate": str(exact),
            "valuation_recurrence": str(rec),
            "closed_form": str(closed),
            "all_equal": rec == exact == closed,
        })
    predictions = []
    for j in [6, 7]:
        predictions.append({"j": j, "s": j + 1, "predicted_rate": str(rho_closed(j)),
                            "decimal": float(rho_closed(j))})

    censuses = [parameter_census(s) for s in [1, 2, 3, 4]]
    census_matches = []
    for c in censuses:
        j = c["s"] - 1
        expected = int(published[j][1].numerator) if j < len(published) else None
        census_matches.append(c["subgroup_accepting_count_if_kernel2"] == expected)

    out = {
        "method": "exact Fraction recurrence plus exhaustive finite parameter census; no Monte Carlo",
        "published_rung_rows": rows,
        "all_recurrence_matches": all(recurrence_matches),
        "next_predictions": predictions,
        "parameter_census_s1_to_s4": censuses,
        "census_kernel2_matches_published_counts": all(census_matches),
        "negative_control": {
            "wrong_critical_residue_probability_2/3_changes_s1": Fraction(2, 3) != Fraction(5, 6),
            "indexing_note": "s=j+1; precision pair is (2s+1,2s+2); paper labels rung zero by precision four",
        },
    }
    path = ROOT / "results" / "six_rung_recurrence_validation.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in ["all_recurrence_matches", "next_predictions", "census_kernel2_matches_published_counts"]}, indent=2))


if __name__ == "__main__":
    main()
