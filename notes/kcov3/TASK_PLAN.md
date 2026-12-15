# KCov-III task plan

## Goal
Resolve exact full-precision asymptotic acceptance and formalize affine-hull kernel behavior, after hostile audit of six-rung relaxation theorem.

## Hard constraints
- No key recovery / complete encryption attack / deployed scheme impact claims.
- Relaxation asymptotics never conflated with exact-test asymptotics.
- Exact seeds, parameters, negative controls, machine-readable JSON for every experiment.
- No theorem depends on Monte Carlo.
- Work only on branch research/kcov-iii-exact-affine-20261215; no push.

## Phases
1. Read prior proof, notes, validation code/results.
2. Workstream 0: line-by-line hostile audit; computational counterexample search for suspicious steps; verification memo or stop-gap report.
3. Workstream 1: exact finite-precision state exploration at n=4,8; joint precision-correlation structural analysis; theorem/sharp conjecture/obstruction.
4. Workstream 2: affine-hull implementation audit, proof/input-class formalization or counterexample.
5. Reproducibility artifacts, notes, commits.
6. Publication assessment.

## Errors encountered
None yet.
