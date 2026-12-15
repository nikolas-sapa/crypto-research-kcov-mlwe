> **2026-12-16 valuation-repair correction:** the inference in this note toward the exact
> rational constants `9/20` and `143/280` is no longer the best current interpretation.
> `INVERSE_LIMIT_VALUATION_REPAIR.md` derives an exact valuation/collision recursion and a normalized-lane
> candidate series approximately `a=0.4519585253456221`, `r=0.5116935483870968` (still
> conditional on the hard-core unit-scaling step). The aggregate nonunit K=8/K=9 residuals from that conditional series halve
> almost exactly (`ratio 2.0027`), while the shallow `v_q H=4` row cited below is only one
> gamma stratum, not the nonunit aggregate. The exact finite rows remain valid evidence;
> the phrase “almost certainly correct” below is superseded and must not be cited.

# Exact finite-precision acceptance sequence: convergence evidence toward 143/280

Date: 2026-12-16. Branch: `research/kcov-iv-followup-20261216`.
Artifacts: `results/invlim1_exact.json` (K=3..7), `work/invlim1_k8.json` (K=8),
harness `experiments/invlim1_exact.c` / `.py` (exact state convolution over the true joint
law of `(H,y,D)` plus exhaustive witness enumeration; no Monte Carlo anywhere; K=3 direct
enumeration control passed).

## The exact sequence (true model, unconditional exact arithmetic)

| K | exact acceptance | decimal |
|---:|---|---:|
| 3 | `41/64` | 0.6406250000 |
| 4 | `41/64` | 0.6406250000 |
| 5 | `591/1024` | 0.5771484375 |
| 6 | `591/1024` | 0.5771484375 |
| 7 | `17845/32768` | 0.5445861816 |
| 8 | `2338979840/4294967296` | 0.5445861816 (exactly equal to K=7) |
| 9 | `36295213056/68719476736` | 0.5281648636 |

## Observations

1. **Pairing is exact.** `v(2m+1) = v(2m+2)` holds exactly at every measured pair
   (m=1,2,3). Acceptance therefore advances in 2-digit steps. Structural explanation open —
   plausibly the even-position digit structure of the norm form (squares in ramified
   2-adic rings have mod-8-type congruence behavior); not yet proved, recorded as an exact
   empirical fact.
2. **Residuals halve per pair-step, now at four effective points.** Deviations from
   `143/280` at K=3,5,7,9: `+0.129911, +0.066434, +0.033872, +0.017451` — successive
   ratios `0.5114, 0.5099, 0.5152`, essentially constant `~1/2` per digit-pair.
3. **Four-point geometric extrapolation**: best-fit limit `L = 0.5111` with decay
   `rho = 0.509` versus the scrambled-model prediction `143/280 = 0.510714` — agreement
   within `0.0004`, ten times closer than the `1/2` alternative.
4. **Unit-stratum convergence is exactly geometric toward `4/7`.** Exact rows
   (`v_q H = 0`): `0.8125, 0.6953, 0.6338, 0.6027` — residuals from `4/7`:
   `0.241, 0.124, 0.062, 0.031`, halving per pair-step with no detectable deviation.
5. **Nonunit rows must be aggregated, not cherry-picked.** At K=9 the `v_q H = 4` stratum
   is `0.450470`, but that is only one valuation stratum. The finite nonunit aggregate is
   `0.453668594`, and its residual from the repaired valuation series halves from K=8 to
   K=9; this is stronger current evidence than proximity of the shallow row to `9/20`.

## What this establishes and what it does not

- Establishes: the TRUE exact acceptance sequence converges geometrically, but the finite rows do not
  discriminate reliably between `143/280` and the repaired valuation series at
  `0.511693548387...` from total acceptance alone. The aggregate nonunit residuals currently
  favor the repaired series; see the correction banner.
- Does NOT establish: the limit itself. Three-and-a-half effective data points cannot
  prove convergence; extrapolation is evidence, not proof. Precision K=9 computation is
  running at commit time (memory ~6.5 GB, exact integer arithmetic throughout).
- The honest status is unchanged: `4/7`, `9/20`, `143/280` are sharp conjectured constants
  with exact convergent finite evidence; the proof requires the joint-distribution
  reduction or a new invariance argument.

## Consequence for the proof repair

The repaired proof no longer needs to show the deep quotient is uniform — it is not.
It must show something weaker and sufficient: the acceptance functional over the true
joint law converges to the same limit as over the scrambled law, with error `O(2^-m)`.
The exact sequence gives the target rate explicitly, and the per-stratum rows give
separate targets for the unit (`4/7`) and nonunit (`9/20`) branches. The measurement
deviations in `DEEP_QUOTIENT_MEASUREMENTS.md` (true hard-core rates differing from
scrambled at finite K but trending together) are consistent with this invariance picture:
finite-K measures differ, limits coincide.

## Pairing-law proof probes: two dead ends eliminated (2026-12-16)

Exact probes at the `(K=3, K=4)` pair, exhaustive over uniform `(H,y,D)`:

1. **Not instance-wise.** Acceptance under precision-4 -> precision-3 truncation agrees only
   `2553/4096` (62%) instance-by-instance. Individual instances genuinely change acceptance.
2. **Not a property of the test itself.** Under the UNIFORM distribution, net mismatch does
   not cancel (per-stratum nets: H=0: -7, unit: -16, v1: +12, v2: -6, v3: +20 of
   `256/2048/1024/512/256`). The exact pairing `v(2m+1)=v(2m+2)` is therefore a property
   of the TRUE joint law's digit correlations — a delicate distributional cancellation,
   not a lifting or digit-independence structure. Precision-4 acceptance depends on the
   top digits in `441/512` low-bit classes, so no trivial invariance exists either.

Consequence: a proof of the pairing law must go through the exact structure of the joint
distribution itself (most plausibly the even-digit structure of char-2 squares interacting
with the norm/stratification), not through any per-instance argument.

## Boundary

No change to theorem status: Theorem U, refutations, squeeze cap stand unconditional.
Inverse-limit constants remain conditional candidates — now with substantially stronger
exact evidence. No key recovery, plaintext recovery, deployed/standardized scheme impact,
or contradiction of BJTW is implied by anything in this note.
