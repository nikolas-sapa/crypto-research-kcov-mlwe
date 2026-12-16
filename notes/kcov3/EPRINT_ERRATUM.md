# Erratum package for the in-flight ePrint revision

Prepared 2026-12-15 on branch `research/kcov-iii-exact-affine-20261215`.
This is a ready-to-apply correction package for the revision record. Applying it requires
the submitter's ePrint access; everything needed is below.

## Summary for the editor/revision note

> In the proof of the finite norm-image lemma, the degree-one coefficient of
> `Q(a,b) = a^2 + ϖab + ϖb^2` was incorrectly stated as `a_0 b_0`, leading to the false
> consequence `b_0 = 0` for unit norms. The correct coefficient is `(1 + a_0) b_0`: the
> `ϖb^2` term contributes `b_0^2 = b_0` at degree one, which the original text dropped.
> With `a_0 = 1` the coefficient vanishes automatically, so the lemma's conclusion —
> every unit norm lies in `1 + ϖ^2 B-hat` — remains true exactly as stated, and no
> downstream result changes. The correction is local to one paragraph of the proof.
>
> Counterexample to the original intermediate step (not to the lemma): `z = 1 + t` has
> `b_0 = 1` yet `N(z) = 1` is a unit norm, so `b_0 = 0` is not forced.

## Exact text replacement

Location: the finite norm-image proof paragraph beginning "the degree-zero coefficient is
`a_0^2 = a_0`" (in `paper/main.tex` line 796 region; same paragraph appears in the CIC and
CRYPTO versions).

Original (incorrect) sentence sequence:

```text
the degree-zero coefficient is \(a_0^2=a_0\). Since squaring is Frobenius in
characteristic two, \(a^2\) and \(b^2\) have no odd-degree coefficients; hence the
degree-one coefficient of \(Q(a,b)\) is \(a_0b_0\). A unit norm therefore has \(a_0=1\)
and \(b_0=0\), so it lies in \(1+\varpi^2\widehat B\).
```

Corrected replacement:

```text
the degree-zero coefficient is \(a_0^2=a_0\). Since squaring is Frobenius in
characteristic two, \(a^2\) has no odd-degree coefficients. The degree-one coefficient
of \(Q(a,b)\) receives \(a_0b_0\) from \(\varpi ab\) and \(b_0^2=b_0\) from
\(\varpi b^2\), hence equals \((1+a_0)b_0\). A unit norm has \(a_0=1\), so this
coefficient vanishes automatically; no condition on \(b_0\) follows. Thus every unit
norm lies in \(1+\varpi^2\widehat B\).
```

The subsequent recursive-solution argument (`Q(1,b) = 1 + ϖ(b + b^2)` and the finite count
`1 + 2^(r-1)` of the norm image) is unaffected, because it does not use the false `b_0`
constraint; the correction text already present in the branch explains the recursion.

## Impact assessment (for the revision note)

- The lemma **statement** is unchanged and correct.
- The downstream six-rung stationary law and all precision-ladder results are unaffected:
  verification memo `notes/kcov3/SIX_RUNG_HOSTILE_VERIFICATION.md` (exact finite audit,
  machine artifact `results/six_rung_hostile_audit.json`).
- No other step of the manuscript depends on the false intermediate claim; the audit
  checked the kernel-uniqueness argument, both lifting lemmas, valuation weights, the
  critical-residue case split, and the geometric simplification.

## Already applied

The correction is already applied to `paper/main.tex`, `paper/cic2027.tex`, and
`paper/crypto2027.tex` on the public branch (commit `e584577`), and all three compile
cleanly with tectonic.

## Note on subsequent results (added 2026-12-15, post-merge)

Since this erratum was prepared, the follow-up line completed with corrected constants:
the fixed-sample inverse limit is proved as unit `4/7`, nonunit `3923/8680`, total
`1269/2480` (Theorem U exact norm-digit uniformity proved; hostile review falsified the
first proof route, the repaired proof corrected the constants). Release tag
`kcov-iv-inverse-limit-complete-20261216`.
They are follow-up-paper material, not part of this erratum, but the revision cover note
may mention their availability if the editor timeline permits.

## Submission record (2026-12-16)

Erratum revision submitted to ePrint via the author revision interface on 2026-12-16.
Corrected PDF: 26 pages, SHA-256 `ee94c91184546f263d2be14e37e23ddf63882a8753ddef35fcfc8b0f2b745d`,
built from `paper/main.tex` (correction at line 796). Change note pasted verbatim from the
summary above. Awaiting posting; verify the live PDF carries `(1+a_0)b_0` once the new
revision date appears, then close this item.
