# Submission checklist, 2026-12-15

## Recommended sequence

1. Author reviews the revised proof and PDF.
2. Submit the ePrint revision of 2026/3290.
3. After the public revision is stable, submit the anonymous long-paper draft to IACR Communications in Cryptology, or decide instead to invest in a CRYPTO 2027 rewrite.
4. Do not submit to CiC and CRYPTO in parallel.
5. Contact press only after independent expert review or acceptance.

## Files prepared here

- `eprint-2026-3290-revision.pdf`: non-anonymous revised paper, 25 pages.
- `eprint-2026-3290-revision-source.tar.gz`: LaTeX source for that PDF.
- `cic2027-anonymous-longpaper-draft.pdf`: anonymous CiC long-paper draft, 29 pages total; bibliography starts at page 28.
- `cic2027-source-draft.tar.gz`: source draft for the CiC version.
- `exact-artifacts-supplement.tar.gz`: exact scripts, machine-readable outputs, and audit notes.
- `crypto2027-anonymous-overlength-draft.pdf`: preliminary LNCS conversion only. Not submission-ready: main body is about 34 pages, over the expected 30-page limit.

## ePrint revision, user-only blocker

The revision interface is `https://eprint.iacr.org/revise`. It requires paper id `2026/3290` and the confirmation code/password emailed to the contact author when the paper was originally submitted. I do not have that code and cannot receive your email.

Suggested revision classification: major revision.

Suggested public revision note:

> Major revision. Adds a structural proof of the exact stationary fixed-precision relaxation law for rank-one mod-2 quadratic consistency, including the valuation-stratified lifting recurrence, exact finite norm-image count, subgroup parametrization, and finite geometric-sum derivation. Adds an exact exhaustive Bayesian control showing how nonuniform parity noise reweights tail cosets. Clarifies throughout that these are relaxation asymptotics in sample count, not exact full-precision acceptance asymptotics. The affine-hull construction remains explicitly prototype-validated, and all prior non-claims are preserved.

## CiC submission, user-only blockers and decision points

The CiC instructions permit long papers. The prepared anonymous draft is within the long-paper length envelope, but review may be deferred to a later round. Current official page still shows the completed 2026 fourth cycle; deadline trackers report the next 2027 first-cycle deadline as 2027-02-02 AoE. Confirm the official call before submission.

User must create/use the submission-portal account and enter author identities, conflicts, and ethics declarations. I cannot do those steps.

Important: CiC has an AI-use disclosure policy. Because AI assistance materially generated and edited new manuscript content, the author must review and approve an accurate disclosure before submission. Do not submit silently.

## CRYPTO 2027 status

Expected deadline: 2027-02-11. Official detailed 2027 submission instructions were not yet posted when checked. The preliminary LNCS conversion is overlength and should not be submitted. A serious CRYPTO attempt requires cutting or moving roughly four main-body pages, adding a sharper technical overview, and deciding not to submit simultaneously to CiC.

## Zenodo DOI, user-only blocker

Zenodo cannot be enabled without your browser OAuth. After enabling the GitHub repository in Zenodo, create a new GitHub release; Zenodo does not automatically archive the release created before integration. Then add the DOI to the revision or camera-ready metadata.

## Scientific blockers before outward submission

- Independent expert review of the new local-ring proof is still absent.
- Exact full-precision asymptotic acceptance remains open and must not be conflated with relaxation asymptotics.
- Affine-hull extraction remains prototype-validated, not theorem-grade.
- No key recovery, deployed-system break, standardized-scheme break, complete IND-CPA attack, or contradiction of BJTW is claimed.
