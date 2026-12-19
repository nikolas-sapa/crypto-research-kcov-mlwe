# Submission checklist, 2026-12-18

## Submitted

- **2026-12-19: ePrint revision of 2026/3290 submitted.** Receipt URL:
  <https://eprint.iacr.org/update> ("Your update was received").
  Receipt screenshot: [eprint-2026-3290-revision-receipt-2026-12-19.jpg](eprint-2026-3290-revision-receipt-2026-12-19.jpg).
  Uploaded `eprint-2026-3290-revision.pdf` (28 pages, with diagrams).
  The revision form has a single PDF upload field only; no source-archive
  upload field exists, so `eprint-2026-3290-revision-source.tar.gz` was not
  uploaded to ePrint.
  Public page checked the same day: <https://eprint.iacr.org/2026/3290>
  already shows the revised version ("2026-12-19: last of 3 revisions"),
  with the major-revision note including `invlim(2) = 9088/19685`.

## Recommended sequence

1. Author reviews the revised proof and PDF, including the new two-sample
   inverse-limit theorem (Theorem `thm:invlim2` in the CiC draft).
2. Submit the ePrint revision of 2026/3290.
3. After the public revision is stable, submit the anonymous long-paper draft to IACR Communications in Cryptology, or decide instead to invest in a CRYPTO 2027 rewrite.
4. Do not submit to CiC and CRYPTO in parallel.
5. Contact press only after independent expert review or acceptance.

## Files prepared here

- `eprint-2026-3290-revision.pdf`: non-anonymous revised paper, 26 pages.
- `eprint-2026-3290-revision-source.tar.gz`: LaTeX source for that PDF (`paper/main.tex` + `paper/references.bib`).
- `cic2027-anonymous-longpaper-draft.pdf`: anonymous CiC long-paper draft, 31 pages total; includes the new two-sample inverse-limit theorem subsection.
- `cic2027-source-draft.tar.gz`: source draft for the CiC version (`cic2027.tex`, `references.bib`, `iacrcc.cls`, `lineno.sty`).
- `exact-artifacts-supplement.tar.gz`: exact scripts, machine-readable outputs, and audit notes, now including the closing campaign artifacts (`g18_summation.json`, `bs_upgrade.json`, `bs_scope_resolution.json`, the hostile-review wave JSONs, and the corresponding `notes/kcov3/` write-ups). Two identity leaks (a repository URL in `HANDOFF.md`, a local machine path in `wave9_hostile_review.json`) were sanitized in the tarball copies for anonymous review; the repository files are unchanged.
- `crypto2027-anonymous-overlength-draft.pdf`: preliminary LNCS conversion only. Not submission-ready: main body is about 34 pages, over the expected 30-page limit, and it predates the closing theorem.

## ePrint revision, user-only blocker

The revision interface is `https://eprint.iacr.org/revise`. It requires paper id `2026/3290` and the confirmation code/password emailed to the contact author when the paper was originally submitted. I do not have that code and cannot receive your email.

Suggested revision classification: major revision.

Suggested public revision note:

> Major revision. Adds a structural proof of the exact stationary fixed-precision relaxation law for rank-one mod-2 quadratic consistency, including the valuation-stratified lifting recurrence, exact finite norm-image count, subgroup parametrization, and finite geometric-sum derivation. Adds an exact exhaustive Bayesian control showing how nonuniform parity noise reweights tail cosets. Adds the campaign's closing result: the exact two-sample inverse-limit acceptance of the quadratic-consistency test in the rank-one uniform-bit even-modulus campaign model is now proved unconditionally as invlim(2) = 9088/19685, with closed valuation-stratum limits A_{v,infinity} -> 64/147, via a valuation-stratified exact summation (collapsed-birth recurrence, countable additivity, and the carrier valuation law carried to general grade, with the closing hostile review's two conditions discharged). This is a fixed-sample exact quantity within the stated campaign model; the proved relaxation floor 9/20 remains the separate fixed-precision limit as the sample count grows, and none of the prior non-claims (no key recovery, no complete encryption attack, no contradiction of prior work) is affected.

## CiC submission, user-only blockers and decision points

The CiC instructions permit long papers. The prepared anonymous draft (31 pages) is within the long-paper length envelope, but review may be deferred to a later round. Current official page still shows the completed 2026 fourth cycle; deadline trackers report the next 2027 first-cycle deadline as 2027-02-02 AoE. Confirm the official call before submission.

User must create/use the submission-portal account and enter author identities, conflicts, and ethics declarations. I cannot do those steps.

Important: CiC has an AI-use disclosure policy. Because AI assistance materially generated and edited new manuscript content (now including the two-sample inverse-limit theorem subsection), the author must review and approve an accurate disclosure before submission. Do not submit silently.

## CRYPTO 2027 status

Expected deadline: 2027-02-11. Official detailed 2027 submission instructions were not yet posted when checked. The preliminary LNCS conversion is overlength and should not be submitted. A serious CRYPTO attempt requires cutting or moving roughly four main-body pages, adding a sharper technical overview, deciding whether to include the closing two-sample theorem, and not submitting simultaneously to CiC.

## Zenodo DOI, user-only blocker

Zenodo cannot be enabled without your browser OAuth. After enabling the GitHub repository in Zenodo, create a new GitHub release; Zenodo does not automatically archive the release created before integration. Then add the DOI to the revision or camera-ready metadata.

## Scientific blockers before outward submission

- Independent expert review of the new local-ring proof is still absent. The campaign's own hostile verdict chain (G4FINAL -> BS_UPGRADE -> BS_SCOPE_RESOLUTION) confirmed the two-sample theorem within the campaign model, but that is internal review, not independent external review.
- Exact full-precision asymptotic acceptance beyond the proved campaign-model constants remains open and must not be conflated with relaxation asymptotics.
- Affine-hull extraction remains prototype-validated, not theorem-grade.
- No key recovery, deployed-system break, standardized-scheme break, complete IND-CPA attack, or contradiction of BJTW is claimed.
