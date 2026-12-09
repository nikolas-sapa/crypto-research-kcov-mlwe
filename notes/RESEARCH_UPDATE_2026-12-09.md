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
