# Hostile verification: invlim(2) unit-W reduction

Date: 2026-12-16.

## Surviving checks

1. Completion mismatch is exactly zero in the compressed exact m=2 state distribution at transitions `3->4`, `4->5`, and `5->6`.
2. Unit critical mass is exactly concentrated in the predicted boundary cell `v_q(W)=L-1`, critical bit one, at those transitions.
3. The valuation masses match geometric powers exactly through the audited nonzero range.
4. The critical-bit deficits match `2^-(4v+5)` exactly, including `v=4` at transition `5->6`.
5. The compressed-state polar-lifting controls separately show zero lifting-rule mismatch in the same linear regime.

## Attack points that remain open

1. The audit covers finite precision only. It does not prove valuation geometricity or the depth recurrence for all `v`.
2. The compressed polar coordinates omit top digits that are inert at the relevant output precision. This finiteization must be stated explicitly in a final proof.
3. The zero-boundary tail is collapsed at finite precision. Inverse-limit cylinder compatibility remains a separate obligation.
4. The unit result does not solve the nonunit strata, where congruence-constrained norm fibers and the `(8^v-1)/7` coefficient family remain.
5. No operational cryptographic attack or deployed-scheme consequence follows.

## Verdict

The reduction is real and materially simplifies the problem: the unit ladder now depends on two named distribution lemmas about `W=HD+N(y)`. Those lemmas are still unproved, so `invlim(2)` and even its unit-stratum constant remain conditional in the m=2 campaign.


## 2026-12-16 sharpened hostile check: exact-H fiber identity

The regenerated critical-states artifact now compares every exact odd unit fiber of
`W mod q^L` with the exact xor-five norm distribution. Through output precision 6 all
fibers match; even-H fibers have zero mass and the xor-four negative control mismatches.
This is strong exact evidence but not a proof. Exact-y invariance is false and remains a
rejected shortcut. An earlier exploratory claim that fixed-`(a1,a2)` equivalence was also
false has been retracted: the implementation used an incorrect multiplication component.
After correction, all q-length-2 fixed-`a` unit pairs pass, and representative q-length-3
pairs pass. Fixed-`a` quadratic completion is therefore a live proof lead, but still not a
proved theorem.

Theorem X5 proves the xor-five valuation/critical-bit law independently. It does not close
the unit ladder because the fixed-H identity linking `W` to that convolution remains
unproved.
