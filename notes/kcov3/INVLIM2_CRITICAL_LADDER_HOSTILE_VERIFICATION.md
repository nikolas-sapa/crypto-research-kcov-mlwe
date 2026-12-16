# Hostile verification: invlim(2) critical ladder

Date: 2026-12-16. Reviewer stance: assume the recurrence is numerology or an implementation artifact until forced otherwise.

## Checks that survived

1. **Compression validation.** q-lengths 2–5 exactly reproduce independent flattened-t exact rows. In particular q-length 5 reproduces the K=9 row bit-for-bit as a rational number.
2. **Exact integer arithmetic.** The compressed transform uses signed 128-bit integers. At q-length 7 the total transcript count is `2^98`, below the signed 128-bit range; inverse-transform divisibility is checked exactly.
3. **Independent transition validation.** The critical law was not only fitted on low strata. It matches valuations 4,5,6 in the new q-length 7 row exactly.
4. **Scope of audit.** `results/invlim2_critical_ladder.json` reports 25 exact transition checks and 5 collapsed-birth checks, all passing.
5. **Negative control.** Mutating the coefficient family from `(8^v-1)/7` to the nearby geometric family `8^(v-1)` changes the predicted critical probability, so the test is not vacuously true.
6. **No contradiction with large-m mixing.** The candidate is fixed-`m=2`; the proved `9/20` floor is the `m -> infinity` stationary floor.

## Remaining vulnerabilities

1. **Not a theorem.** Seven finite precisions cannot prove an inverse-limit statement.
2. **Collapsed boundary strata.** At `L=v`, finite valuation `v` includes deeper valuations and zero collapsed at the boundary. The birth recurrence is therefore not yet a pure fixed-valuation statement. Any proof must handle this deliberately.
3. **Local lifting and witness geometry are exact, global counting is not.** The polar high-digit expansion is machine-validated, including the low-precision quadratic boundary term. Exact transition analysis additionally shows zero lifting-rule mismatches at `3->4` and `4->5`, all-critical-witness degeneracy, and exact even-`(A,B)` concentration for nonzero `v_q(H)`. The coefficient sequence `1,9,73` is still not derived from finite-automaton mechanics.
4. **Acceptance correlation.** The result concerns acceptance probability, not merely the Gram-state distribution. Fourier mixing alone does not prove exact acceptance cancellation.
5. **Threading is not a mathematical assumption.** Parallel witness enumeration partitions exact integer weights deterministically; no random ordering or floating-point arithmetic is used.
6. **Prior conjecture retired.** The numerical pattern now points away from `9/20`. Continuing to call `9/20` the sharp `m=2` candidate would be inconsistent with the exact evidence.

## Verdict

The exact candidate `9088/19685` is unusually strong because it is derived from a simple recurrence validated across independent strata, not merely extrapolated from total acceptance. It is nevertheless a conditional candidate until the critical-ladder and collapsed-birth lemmas are proved.


Additional artifact: `results/invlim2_critical_states.json` audits critical witness geometry at transitions 3->4 and 4->5. The linear rule is exact there, while the 2->3 boundary control fails as required because the quadratic perturbation term remains in precision.


Unit-stratum update: exact finite audits now support a stronger reduction. Completion mismatch is zero, unit critical mass is concentrated exactly at `v_q(W)=L-1` with critical bit one, and the finite bit deficits obey `2^-(4v+5)` through the audited range. These remain finite distribution evidence, not yet a proof of the two `W` lemmas.
