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

## Observations

1. **Pairing is exact.** `v(2m+1) = v(2m+2)` holds exactly at every measured pair
   (m=1,2,3). Acceptance therefore advances in 2-digit steps. Structural explanation open —
   plausibly the even-position digit structure of the norm form (squares in ramified
   2-adic rings have mod-8-type congruence behavior); not yet proved, recorded as an exact
   empirical fact.
2. **Residuals halve per pair-step.** Deviations from `143/280`:
   `+0.129911, +0.066434, +0.033872` — successive ratios `0.511, 0.510`.
3. **Three-point geometric extrapolation** (odd rows 3,5,7, model `v = L + c rho^m`):
   `rho = 0.513`, extrapolated limit `L = 0.510288` versus the scrambled-model prediction
   `143/280 = 0.510714` — agreement within `0.0004`, and far from the `1/2` alternative
   (`0.0103` away).
4. Unit-stratum exact rows (`v_q H = 0`): `0.8125, 0.6953, 0.6338` — deviations from `4/7`
   halve per pair-step with the same rate.
5. Nonunit rows (`v_q H = 4, 6` strata): `0.4688, 0.4590, 0.4534` — descending toward
   `9/20` with compatible rate.

## What this establishes and what it does not

- Establishes: the TRUE exact acceptance sequence is strongly consistent with convergence
  to `143/280` at rate `~2^-m` per digit-pair. The constants are almost certainly correct
  as constants — the hostile review invalidated the proof route, not the values.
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

## Boundary

No change to theorem status: Theorem U, refutations, squeeze cap stand unconditional.
Inverse-limit constants remain conditional candidates — now with substantially stronger
exact evidence. No key recovery, plaintext recovery, deployed/standardized scheme impact,
or contradiction of BJTW is implied by anything in this note.
