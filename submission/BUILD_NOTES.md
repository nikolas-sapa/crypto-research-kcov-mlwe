# Build notes, 2026-12-18

## What changed in this revision round

The submission packages were updated with the campaign's closing result: the
two-sample inverse-limit theorem
`invlim(2) = 9088/19685`, **unconditional within the campaign model**
(the rank-one uniform-bit independent-covariance xor-digit setting at even
moduli), via the verdict chain `G4FINAL` -> `BS_UPGRADE` ->
`BS_SCOPE_RESOLUTION` (all UNCONDITIONAL-CONFIRMED / conditions discharged).
Closed forms now in the paper: birth column
`B_v = 64/147 + (32/49)8^{-v} - (160/147)64^{-v}`, stratum limits
`A_{v,infty} -> 64/147`, aggregates `Dsum = 1129/975360` and
`Tsum = 4403/1889760`. The relaxation floor `9/20` remains the separate
fixed-precision quantity and is labeled as such wherever the two could be
confused.

- `paper/cic2027.tex`: abstract sentence, extended contributions item, new
  subsection "The two-sample inverse-limit theorem in the campaign model"
  with Theorem `thm:invlim2` and a proof sketch (valuation-stratified
  lifting, collapsed-birth recurrence, countable additivity, carrier
  valuation law; full proofs in the repository notes), and consistency
  updates to the non-claims paragraph, limitations, and conclusion.
- `paper/main.tex` (ePrint revision) already carried the result; it was
  rebuilt unchanged and its PDF refreshed.

## ePrint revision

Built with:

```sh
cd paper
tectonic main.tex
```

Verified output: `submission/eprint-2026-3290-revision.pdf`, 26 pages.

Source tarball `eprint-2026-3290-revision-source.tar.gz` mirrors the
existing structure: `paper/main.tex` + `paper/references.bib`. (`main.tex`
is a standalone `article`; it does not use `iacrcc.cls`/`lineno.sty`, so
those are not in this tarball.) Extraction-tested in a clean scratch
directory: `tectonic main.tex` rebuilds the PDF with the same size as the
shipped file.

## CiC anonymous draft

Built with:

```sh
cd paper
tectonic cic2027.tex
```

Verified output: `submission/cic2027-anonymous-longpaper-draft.pdf`, 31
pages total (was 29; the new theorem subsection adds two pages). PDF
metadata author is `hidden for submission`; text scan found no name, email,
or repository identity leak. Still within the CiC long-paper envelope.

`paper/iacrcc.cls` is the upstream 2025-12-29 v0.78 class with one local
compatibility workaround: the optional PDF reference-anchor use of the
pdfTeX-style `\pdfdest` primitive was removed because this machine builds
through Tectonic/XeTeX. It has no visual or scientific effect. Before final
submission, rebuild with official TeX Live and the unmodified upstream class
if available.

`paper/lineno.sty` is the current upstream CTAN/GitHub `lineno` package,
vendored because the Tectonic bundle's version did not support the `sep=11pt`
option required by the class.

Source tarball `cic2027-source-draft.tar.gz` contains `paper/cic2027.tex`,
`paper/references.bib`, `paper/iacrcc.cls`, `paper/lineno.sty`.
Extraction-tested in a clean scratch directory: `tectonic cic2027.tex`
rebuilds the PDF with the same size as the shipped file.

## Exact-artifacts supplement

`exact-artifacts-supplement.tar.gz` was refreshed with the new campaign
artifacts: `results/o1_collapse_lemma.json`, `o4_r_laws.json`,
`bs_upgrade.json`, `bs_scope_resolution.json`, `g4_critical_final.json`,
`g4final_hostile_review.json`, `wave7/8/9/10_hostile_review.json`,
`g18_summation.json`, `countable_additivity_g17.json`, and
`notes/kcov3/G18_SUMMATION.md`, `O1_COLLAPSE_LEMMA.md`, `O4_R_LAWS.md`,
`BS_UPGRADE.md`, `BS_SCOPE_RESOLUTION.md`, `G4_CRITICAL_FINAL.md`,
`UNIFIED_PROOF_DRAFT.md`, `HANDOFF.md` (33 files total). All 16 result JSONs
parse cleanly after extraction.

Anonymity sanitization applied to the tarball copies only (the repository
files are untouched): `notes/kcov3/HANDOFF.md` contained the public
repository URL and `results/wave9_hostile_review.json` embedded the local
machine path; both were replaced with withheld-for-review placeholders in
the staged copies packed into the tarball.

## CRYPTO draft

`submission/crypto2027-anonymous-overlength-draft.pdf` is a preliminary LNCS
conversion only. It is not submission-ready because its main body is over
the expected 30-page limit, and it predates the closing theorem. Do not
submit this file as-is.

## 2026-12-18 diagrams + refreeze

- `paper/diagrams.tex` (NEW, shared by all papers): four TikZ/pgfplots figures —
  valuation-strata ladder (exact fractions at every rung), relaxation-law plot
  (rho_s series vs the 9/20 floor vs the exact 9088/19685), game pipeline
  (real/uniform branches), and the G1-G18 proof-dependency graph (main.tex only;
  excluded from the anonymous CiC draft). Every number in every figure is exact
  (computed with fractions.Fraction; nothing rounded).
- All four papers rebuilt; page counts: ePrint revision 28 pp, CiC draft 33 pp
  (bib from p. 32), crypto2027 LNCS draft 37 pp (still overlength, not
  submission-ready), skeleton 4 pp.
- Both source tarballs regenerated WITH diagrams.tex (paper/ prefix structure
  preserved) and extraction-tested: both rebuild to byte-identical-size PDFs.
- SHA256SUMS regenerated over all 10 package files after the rebuild freeze;
  independently re-verified (all OK).
- Anonymity re-scan on the copied cic2027 PDF: clean (metadata hidden, zero
  identity-leak hits).
