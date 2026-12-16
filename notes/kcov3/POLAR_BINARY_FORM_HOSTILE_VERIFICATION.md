# Hostile verification memo: polar binary form

Date: 2026-12-16. Artifact: `results/polar_binary_form.json` (`all_pass: true`).

## Audit

1. **Polar convention.** Accepted: `B(u,v)=q(x0y1+x1y0)` agrees with the q-pair norm
   polarization used throughout the repository.
2. **Rank count.** Accepted: constraints split into independent `x0` and `x1` triangular
   systems, rank `h` each, hence kernel probability `2^-2h`.
3. **Height-zero exception.** Accepted: `B` has identically zero constant digit, so the
   nonzero height-zero character coefficient is one rather than zero.
4. **Negative control.** Accepted after strengthening it: omitting one cross term produces
   spectrum mismatches.

## Verdict

Theorem PB is accepted as proved. It is only a component lemma; no invlim(2) constant or
fixed-`a` identity follows without the separate ternary unit-invariance lemma.
