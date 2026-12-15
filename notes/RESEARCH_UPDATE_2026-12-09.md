# Research update: exact consistency and universal multi-sample bounds

Date: 2026-12-09  
Branch: `research/nonlinear-mod2`

## Established since the original dossier

1. **Exact rank-one quadratic consistency.** The decision problem

   ```text
   exists z: N(z)+sum_i N(b_i+a_i z)=E
   ```

   in `F2[X]/(X^n+1)` is decidable in deterministic polynomial time for power-of-two `n`. The proof uses the local presentation `F2[t]/(t^r)`, Gram completion, unit/zero/nonunit `H` branches, valuation stripping, cyclic unit coordinates and exact integer lattice membership. Full proof: `notes/EXACT_CONSISTENCY_PROOF.md`.

2. **Universal multi-sample improvement.** At exactly `m=2`, precision-four reduction and exhaustive finite enumeration prove random acceptance at most `21/32`, hence advantage at least `11/32`. A new exact finite-group random-walk analysis gives finite worst-class bounds through `m=6` and proves asymptotic advantage at least `13/32` as `m` grows, uniformly over all reduced covariance classes. Notes and artifacts: `notes/M2_PRECISION2_BOUND.md`, `notes/PRECISION2_RANDOM_WALK.md`, `experiments/validate_m2_precision2.py`, `experiments/validate_precision2_random_walk.py`.

3. **Corrected finite table.** An earlier hand-derived precision-two case split had the correct maximum but incorrect intermediate rates. Independent direct enumeration gives:

   ```text
   E=0:    21/32
   E=v:    21/32
   E=1:    5/8
   E=1+v:  7/16
   outside B: 0
   ```

4. **Software validation hardening.** The exact solver agrees with brute force on all `1,048,576` rank-one two-sample instances at `n=4`, with coverage of unit, zero and nonzero-nonunit `H`. The constrained norm oracle agrees exhaustively at non-power precisions `r=5,6`; conversion, affine and precision-one edge tests pass; omitting the precision lift produces 2,812 errors in the first 20,000 checked nonunit cases. Zero-dimensional lattice cases are now guarded, modular-HNF orientation checks fail loudly, and SymPy is pinned.

5. **Independent proof review.** Two adversarial reviews found the abstract correctness and polynomial-time proof sound. Nonfatal corrections were incorporated: the `ell=0` uniqueness case, explicit input-encoding/complexity model, and a Kannan-Bachem HNF/Smith polynomial-time citation.

## Still not established

- key recovery or a complete encryption attack;
- asymptotic random-pass probability for exact consistency;
- exact high-precision random-pass rates and uniform finite-`m` worst-case bounds;
- efficient general module-rank quadratic consistency;
- paper-grade constructive witness/affine-hull leakage;
- a second independent lattice-oracle implementation.

## Canonical paper

`paper/main.tex` is now the canonical manuscript. `paper/main.md` is archival provenance only. The TeX draft builds successfully with `tectonic`; current output is 15 pages.

## Post-submission research update

The manuscript is under editorial review at the IACR Cryptology ePrint Archive as `xxxx/113991`, first submitted and confirmed on 2026-12-09. A duplicate submission `xxxx/114006` was created in error later the same day and was withdrawn before acceptance; no record of it remains. The live submission was then revised to the final version including all results through the precision-13/14 random-walk row. The changes below were made after the manuscript freeze at commit `56d686a`.

1. **Higher-precision random-walk ladder.** Exact finite-group computations now extend the relaxation analysis to precision seven and nine. The stationary random-pass upper bounds are `3979/8192` for power-of-two `n>=8` and `61323/131072` for `n>=16`, yielding asymptotic advantage lower bounds `4213/8192` and `69749/131072`. Exact two-sample maxima improve to `2299/4096` and `36107/65536`, respectively. Reproducibility artifact: `experiments/validate_residual_random_walk_ladder.py`, output `results/residual_random_walk_ladder.json`; all one-sample crosschecks pass.

2. **Affine-hull witness leakage validation.** The affine-hull prototype now has a repository-local brute-force audit: 500 targeted feasible constrained-norm instances at precisions 6, 8 and 10, exhaustive public consistency at `n=4,m=1` (4,096 cases), and 30 random real transcripts at `n=16`, all with zero failures. Corrected distribution probing covers 3,060 real transcripts at `n=8,16,32`, `m=1,2,4`, and parity laws `0.212901562805201,0.5,2/3`; no invalid witness, true-secret exclusion, or wrong functional constant was observed. Artifacts: `experiments/audit_affine_hull.py`, `results/affine_hull_audit.json`, `experiments/affine_security_probe.py`, `results/affine_security_probe_corrected.json`.

3. **Paper integration status.** `paper/main.tex` now builds as an 18-page working draft. It includes the higher-precision ladder and a carefully scoped affine-hull prototype section. The complete lattice-kernel correctness proof is still deferred; the paper presents the affine-hull algorithm as a validated prototype, not a fully proved theorem.

4. **Reproduction environment correction.** Python 3.15 is not a valid reproduction interpreter for the pinned NumPy version. Python 3.12 installs `numpy==2.4.3` and `sympy==1.14.0` cleanly. With that environment, `validate_witness_recovery.py` passes 4,296 checks with zero failures, and the exact-consistency microaudit passes with zero mismatches.

## Current research boundary

- Proved and revision-ready: parity theorem, affine-linear exhaustion, order-three theorem, exact rank-one consistency algorithm, finite precision-four bounds, higher-precision random-walk relaxation bounds.
- Strongly validated but not fully proved: exact affine-hull lattice-kernel assembly and scalable partial parity leakage.
- Partial asymptotic inverse-limit analysis: unit-`H` uniform-bit rate `4/7` and total bracket approximately `[0.473214,0.520089]`; exact total `1/2` remains conjectural because the nonunit-`H` rate is not proved.
- Module-rank boundary: invertible Gram strata have a representation dichotomy in the scratch analysis, but singular Gram strata are the obstruction. No complete polynomial-time module-rank solver is claimed.
- Still absent: key recovery, full encryption attack, and any claim about standardized deployed schemes.

## Tail translation invariance and reused-secret aggregation boundary

A new structural theorem is recorded in `notes/TAIL_TRANSLATION_INVARIANCE.md` and integrated into `paper/main.tex`. For power-of-two `n>=4`, every rank-one mod-2 consistency equation is invariant under translation of the candidate secret by the two-dimensional tail ideal `t^(n-2)A_n`. Therefore every nonempty witness set is a union of four-element cosets, every witness count is divisible by four, and affine extraction can never exceed `n-2` independent linear functionals, even across arbitrarily many reused-secret transcripts.

The proof initially used an overbroad symmetric-valuation lemma. Independent module-rank review exposed the boundary counterexample `t^(n-1)`. The proof was corrected using the exact `q=t+sigma(t)` trace representation; the final theorem itself survived exhaustive/random brute-force validation.

Validation updates:

- `experiments/validate_witness_recovery.py` now checks exact counts, divisibility by four, and closure under all tail translations: 4,296 cases, zero failures.
- `experiments/affine_reuse_probe.py` now checks that every extracted affine functional vanishes on the tail plane. Across eight parameter configurations: zero inconsistent constraints, zero wrong secrets, zero solve failures, zero tail violations.
- Reused-secret aggregation never reached full rank. Example final mean ranks: 5.93/8 at `n=8,m=1,T=12`; 19.34/32 at `n=32,m=1,T=24`; 26.07/128 at `n=128,m=1,T=48`. Longer exploratory runs approach but cannot cross the proved cap `n-2`.

Interpretation: reused-secret affine aggregation is a real partial-leakage primitive, but not full parity recovery. In the uniform-bit model the two tail directions are information-theoretically invisible. Narrow/nonuniform noise laws can reweight tail cosets, so posterior-aware recovery remains an open follow-up.

Independent module-rank analysis also clarified the higher-rank boundary: completion/adjugate lifting generalizes algebraically, invertible Gram strata appear to collapse exactly to parity under a Hermitian representation dichotomy, and all measured nonlinear module-rank excess comes from singular Gram matrices. No efficient general module-rank solver or audited representation theorem is claimed.
