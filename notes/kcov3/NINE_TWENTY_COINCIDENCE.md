# The `9/20` coincidence: partial structural explanation

Date: 2026-12-15. Status: analysis memo, not a theorem.

## The coincidence

Two a priori different quantities are exactly equal:

1. The relaxation stationary floor: `lim_{s} rho_s = 9/20` (fixed-precision relaxation,
   samples to infinity, then rung to infinity).
2. The nonunit-`H` inverse-limit acceptance: `a_infty = 9/20` (exact test, `m = 1`,
   precision to infinity).

## What is shared (exact structural overlap)

Both derivations are valuation-depth geometric series of the same `q`-adic stripping type:

- The six-rung proof obtains denominator `7` from a geometric series in `8^-g` and the
  constant `6/7` in its kernel-stabilization recursion (SIX_RUNG_THEOREM.md, eq. (7)).
- The inverse-limit deep-equation recursion has exact closed form
  `s_g = 6/7 - (13/56) 8^-g`, `d_g = 1/7 - (1/56) 8^-g` — the same `6/7`, same `8^-g`,
  same denominator `7`, arising from per-layer stripping with three fresh bits per layer
  (pass probability `3/4` per layer, decay factor `1/8` per depth).
- Both final decompositions exhibit the limiting factor `4/5`:
  relaxation: `(1/2)(1/2)(4/5) = 1/5` nonunit contribution;
  inverse limit: `11/15 + (2/15)(1/2) = 12/15 = 4/5` deep-pass rate.

The shared mechanism is real: both are analyses of q-adic valuation-stratified solvability
of norm-form equations with independent uniform high digits, and the stripping recursion
`gamma -> gamma - 1` with fresh layer bits is the same algebraic object in both.

## What is genuinely different

The mixture weights differ structurally:

- relaxation `9/20 = 1/4 + 1/5`: unit half contributes `(1/2)(1/2)`, nonunit half
  `(1/2)(1/2)(4/5)` — a valuation-mixture over both strata of the *relaxation* test.
- inverse limit `9/20 = 3/8 + (3/32)(4/5)`: shallow-stratum augmentation pass `3/8` plus
  deep stratum `(1/4)(3/8)(4/5)` — a sample-count-one exact-consistency decomposition
  over the nonunit stratum only.

The equality of these two differently-structured combinations is not currently a
theorem-level identity; no bijective or algebraic correspondence between the two
acceptance events is known.

## Verdict

Partially explained coincidence. The constants `6/7`, `1/7`, `8^-g`, and the limiting
`4/5` factor are the same machinery — q-adic valuation stripping with three fresh bits per
layer — and that machinery is now proved exact in both contexts. The final numerical
equality of the two mixtures is plausibly a low-complexity rational coincidence layered on
top of genuinely shared structure. A sharper statement — for instance a proof that both
are specializations of one two-variable valuation-generating function evaluated at
different points — is the natural continuation and would be the cleanest possible
explanation. Recorded as an open question, priority below joint `(n,m)` scaling.
