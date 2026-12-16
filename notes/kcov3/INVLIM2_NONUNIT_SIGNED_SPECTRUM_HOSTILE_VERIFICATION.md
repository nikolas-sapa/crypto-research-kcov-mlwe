# Hostile verification memo: nonunit signed spectrum

Date: 2026-12-16. Artifact: `results/nonunit_signed_spectrum.json` (`all_pass: true`).

## Attacks and resolutions

1. **Transpose sign lemma.** Rechecked the convolution transpose indexing. If `r` has
   highest bit `h` and `u=1+epsilon q+...`, then `(T_u r)_(h-1)=r_(h-1)+epsilon`; higher
   unit digits cannot reach that anti-diagonal position.
2. **Valuation shift.** Accepted. Multiplication by `q^v` shifts transpose character
   indices down exactly `v` positions, with boundary behavior as stated.
3. **Forbidden height.** Accepted. At `h=v` shifted H-type characters are nonzero height
   zero, where the norm spectrum is zero.
4. **Sign cancellation arithmetic.** Recomputed independently. There are five leading
   `r_(h-1)` contributions, reducing to one modulo two. The `eta` terms occur four times
   and cancel; the `epsilon` terms occur twice and cancel.
5. **Inverse q-bit.** Accepted. For a unit in characteristic-two triangular form, the
   inverse has the same q-degree-one bit, so `[q](U/c)=[q]U+[q]c`.
6. **Negative control.** Accepted. Removing the low-height epsilon flip produces hundreds
   of exact mismatches at both audited precisions.
7. **Scope.** Accepted as distribution theorem only. Restricted-image acceptance remains
   open.

## Verdict

Theorem NSS is accepted as proved for the completed scalar distribution. It also proves
the two-class finite classification. No nonunit acceptance or total inverse-limit theorem
is implied yet.
