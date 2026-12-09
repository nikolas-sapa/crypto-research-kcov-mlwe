"""Precision-13/14 residual random-walk analysis.

New computation extending the ladder.  Byte packing, numpy-vectorized
increment enumeration, chunked group enumeration for stationary acceptance.
Internal validations: low-bit invariance, norm-closure subspace structure,
paired-precision agreement (r=13 vs r=14), zero-increment laziness,
initial-state subgroup membership.  Runtime is long (tens of minutes);
the increment enumeration alone tabulates 2^24 sample pairs per precision.
"""
import sys, time, json
from pathlib import Path
import numpy as np
from collections import Counter
from fractions import Fraction
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from local_units import norm, tmul


def ring_data(r):
    k = None
    for cand in range(1, r + 1):
        m = (1 << cand) - 1
        if all(norm(x, r) == norm(x & m, r) for x in range(1 << r)):
            k = cand
            break
    assert k is not None
    lowmask = (1 << k) - 1
    image = {norm(x, r) for x in range(1 << r)}
    basis = {}
    for v in image:
        x = v
        while x:
            i = x.bit_length() - 1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    rows = [basis[i] for i in sorted(basis, reverse=True)]
    dim = len(rows)
    closure = []
    for c in range(1 << dim):
        v = 0
        for j, row in enumerate(rows):
            if (c >> j) & 1:
                v ^= row
        closure.append(v)
    cidx = {v: i for i, v in enumerate(closure)}
    # low-bit invariance checks
    inv_norm = all(norm(x, r) == norm(x & lowmask, r) for x in range(1 << r))
    inv_prod = all(
        (tmul(a, z, r) & lowmask) == (tmul(a & lowmask, z & lowmask, r) & lowmask)
        for a in range(0, 1 << r, 7)  # sampled strided check for speed
        for z in range(0, 1 << r, 7)
    )
    return k, lowmask, closure, cidx, dim, inv_norm, inv_prod


def _inc_worker(args):
    """Tabulate increments for a chunk of `a` rows.

    Each worker rebuilds its own multiplication rows so no large table is
    pickled across processes.
    """
    a_start, a_stop, side, r, lowmask, normtab_bytes = args
    normtab = np.frombuffer(normtab_bytes, dtype=np.uint8)
    counts = Counter()
    for a in range(a_start, a_stop):
        prow = np.empty(side, dtype=np.uint16)
        for z in range(side):
            prow[z] = tmul(a, z, r) & lowmask
        for b in range(side):
            idx = normtab[np.bitwise_xor(prow, b)]
            counts[idx.tobytes()] += 1
    return counts


def enumerate_increments(r, k, lowmask, cidx, nworkers=8):
    ncand = 1 << k
    side = 1 << k
    # coordinate-indexed norm table for low elements, as numpy
    normtab = np.zeros(side, dtype=np.uint8)
    for x in range(side):
        normtab[x] = cidx[norm(x, r)]

    import multiprocessing as mp
    nworkers = min(nworkers, mp.cpu_count())
    bounds = []
    step = (side + nworkers - 1) // nworkers
    for w in range(nworkers):
        a0 = w * step
        a1 = min(side, a0 + step)
        if a0 < a1:
            bounds.append((a0, a1, side, r, lowmask, normtab.tobytes()))
    counts = Counter()
    with mp.Pool(len(bounds)) as pool:
        for part in pool.imap_unordered(_inc_worker, bounds):
            counts.update(part)
            print(f"inc chunk done ({len(counts)} distinct) t={time.time():.0f}", flush=True)
    return counts, normtab, None


def state_ints(increments):
    return {int.from_bytes(s, 'little'): c for s, c in increments.items()}


def xor_basis(vectors):
    basis = {}
    for v in vectors:
        x = v
        while x:
            i = x.bit_length() - 1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return basis


def main():
    t0 = time.time()
    out = {}
    for r in (13, 14):
        print(f"--- precision {r}", flush=True)
        k, lowmask, closure, cidx, dim, inv_norm, inv_prod = ring_data(r)
        print(f"k={k} closure={len(closure)} dim={dim} inv_norm={inv_norm} inv_prod(strided)={inv_prod} t={time.time()-t0:.0f}s", flush=True)
        ncand = 1 << k
        side = 1 << k

        increments, normtab, prod = enumerate_increments(r, k, lowmask, cidx)
        print(f"increments: support={len(increments)} total={sum(increments.values())} t={time.time()-t0:.0f}s", flush=True)

        inc_ints = state_ints(increments)
        gbasis = xor_basis(inc_ints)
        grank = len(gbasis)
        gsize = 1 << grank
        zero_state_bytes = bytes(ncand)
        laziness = increments.get(zero_state_bytes, 0)
        print(f"group rank={grank} size={gsize} zero-mult={laziness} t={time.time()-t0:.0f}s", flush=True)

        # stationary acceptance count over the group, chunked in numpy.
        # rows as uint64 arrays of length ncand//8 bytes/8 = ncand/8 words? state is ncand bytes.
        words = ncand // 8
        rows_int = list(gbasis.values())
        # split rows: first 10 rows for inner block (1024 states), rest outer
        n_inner = min(10, grank)
        inner_rows = rows_int[:n_inner]
        outer_rows = rows_int[n_inner:]
        # build inner block as numpy matrix of big-endian uint64 chunks
        def to_words(x):
            b = x.to_bytes(ncand, 'little')
            return np.frombuffer(b, dtype=np.uint64).copy()
        inner_states = np.zeros((1 << n_inner, words), dtype=np.uint64)
        inner_list = [0]
        for row in inner_rows:
            inner_list += [g ^ row for g in list(inner_list)]
        for i, g in enumerate(inner_list):
            inner_states[i] = to_words(g)
        # acceptance test: byte == 0 anywhere. use uint8 view.
        accepting_count = 0
        group_stateset = set()
        n_outer = 1 << len(outer_rows)
        # iterate outer combinations with binary incremental update
        outer_state = 0
        prev = 0
        # verify membership of initial states later via python set of ints; too big to store (2M x 1KB ints).
        # instead: since initials in group iff xor with group basis reduces to 0
        def in_group(x):
            y = x
            bb = dict(gbasis)
            while y:
                i = y.bit_length() - 1
                if i not in gbasis:
                    return False
                y ^= gbasis[i]
            return True
        # count accepting over all outer combos
        for combo in range(n_outer):
            outer_state = 0
            for bit, row in enumerate(outer_rows):
                if (combo >> bit) & 1:
                    outer_state ^= row
            ow = to_words(outer_state)
            chunk = inner_states ^ ow
            bytes_view = chunk.view(np.uint8)
            acc = (bytes_view == 0).any(axis=1).sum()
            accepting_count += int(acc)
            if combo % 128 == 0:
                print(f"combo {combo}/{n_outer} acc={accepting_count} t={time.time()-t0:.0f}s", flush=True)

        # initial states per covariance class
        init_results = []
        znorms = np.array([cidx[norm(z, r)] for z in range(ncand)], dtype=np.uint8)
        for cval in closure:
            ci = cidx[cval]
            init_bytes = bytes((ci ^ znorms).tolist())
            init_int = int.from_bytes(init_bytes, 'little')
            init_results.append({'covariance': cval, 'in_group': in_group(init_int)})

        out[r] = {
            'k': k, 'closure_size': len(closure), 'dim': dim,
            'group_rank': grank, 'group_size': gsize,
            'zero_increment_multiplicity': laziness,
            'increment_support': len(increments),
            'accepting_count': accepting_count,
            'fraction': str(Fraction(accepting_count, gsize)),
            'rate': accepting_count / gsize,
            'all_initials_in_group': all(x['in_group'] for x in init_results),
            'inv_norm': inv_norm, 'inv_prod_strided': inv_prod,
        }
        print(f"r={r} accepting {accepting_count}/{gsize} = {accepting_count/gsize:.10f} t={time.time()-t0:.0f}s", flush=True)

    out['paired_match'] = out[13]['fraction'] == out[14]['fraction'] if 14 in out else None
    out['seconds'] = time.time() - t0
    with open(str(ROOT / 'results' / 'precision13_random_walk.json'), 'w') as f:
        json.dump(out, f, indent=2, default=str)
    print(json.dumps({r: {kk: out[r][kk] for kk in ('fraction','rate','group_rank','zero_increment_multiplicity','all_initials_in_group')} for r in (13,14) if r in out}, indent=2))


if __name__ == '__main__':
    main()
