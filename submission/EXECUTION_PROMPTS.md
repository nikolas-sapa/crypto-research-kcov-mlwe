# Execution prompts for submission browser agents

Copy-paste each block verbatim into a browser-capable agent session. Run Prompt 1 first. Prompts 1 and 2 can run in parallel. Prompt 3 optional. Prompt 4 is a decision item, do not run before the user confirms the venue choice.

Absolute repo path used throughout: `/Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe`

---

## Prompt 1: ePrint revision of 2026/3290 (highest priority)

```
You are executing a paper revision submission on IACR ePrint using my logged-in browser session. This is my own paper and my own account; I authorize you to complete the submission.

CONTEXT
- Paper id: 2026/3290, title: "Exact Covariance Leakage at Ramified Points: Decision Attacks on Known-Covariance Ring/Module-LWE at Even Moduli"
- The revision PDF is at: /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/eprint-2026-3290-revision.pdf
- Verify before uploading: the PDF has 26 pages and its first page shows author "Nikolas Sapalidis". If the file is missing or differs, stop and report.

STEPS
1. Find the confirmation code. Open my email and search for the original ePrint submission confirmation for paper 2026/3290 (search terms: "eprint 2026/3290", "IACR ePrint", "confirmation"; the paper was submitted around 2026-12-10 and approved 2026-12-13). The message contains a paper password or confirmation code needed for revision. If you cannot find it after a genuine search, stop and tell me exactly what you searched.
2. Go to https://eprint.iacr.org/revise and enter paper id 2026/3290 plus the confirmation code.
3. Upload the revision PDF from the path above.
4. In the revision-note / comments field, paste exactly this text:

Major revision. Adds a structural proof of the exact stationary fixed-precision relaxation law for rank-one mod-2 quadratic consistency, including the valuation-stratified lifting recurrence, exact finite norm-image count, subgroup parametrization, and finite geometric-sum derivation. Adds an exact exhaustive Bayesian control showing how nonuniform parity noise reweights tail cosets. Clarifies throughout that these are relaxation asymptotics in sample count, not exact full-precision acceptance asymptotics. The affine-hull construction remains explicitly prototype-validated, and all prior non-claims are preserved.

5. If the form asks for revision classification, choose the major-revision option. Do not change title, author list, or abstract unless the form requires re-entering them; if it does, copy them from the existing paper page https://eprint.iacr.org/2026/3290 exactly.
6. Submit the revision. Record the confirmation text/number shown.
7. Report back: submitted or not, confirmation identifier, any warnings shown, and the exact final state of the form.

RULES
- Do not contact anyone, do not post anywhere, do not modify the paper content.
- If any step shows an error you cannot resolve in one retry, stop and report the exact error text.
- Never invent a confirmation code; it must come from the email.
```

---

## Prompt 2: Zenodo DOI archive

```
You are setting up Zenodo archiving for my GitHub repository using my logged-in browser session. I authorize this.

CONTEXT
- Repository: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe
- Existing release: kcov-ii-revision-20261215 (created BEFORE Zenodo integration, so Zenodo will not have archived it; a new release is required after enabling)

STEPS
1. Go to https://zenodo.org and log in via GitHub OAuth if not already logged in.
2. Go to https://zenodo.org/account/settings/github/ and enable the switch for nikolas-sapa/crypto-research-kcov-mlwe. If the repo does not appear, use the sync/refresh button on that page first.
3. After enabling, create a NEW GitHub release so Zenodo archives it. Go to https://github.com/nikolas-sapa/crypto-research-kcov-mlwe/releases/new and:
   - tag: kcov-ii-revision-20261215-r1, target: research/kcov-ii-boundary-20261215
   - title: KCov-II revision candidate r1
   - description: copy the body of the existing release kcov-ii-revision-20261215 and append one line: "Re-release to trigger Zenodo archiving."
   - download the 7 assets from https://github.com/nikolas-sapa/crypto-research-kcov-mlwe/releases/tag/kcov-ii-revision-20261215 and attach the same files to the new release
   - publish (not draft)
4. Wait 2-5 minutes, then check https://zenodo.org/account/settings/github/ for the new release entry and its DOI. If it has not appeared after 5 minutes, report that; do not create duplicate releases.
5. Report back: the exact DOI (format 10.5281/zenodo.NNNNNNN), the release URL, and confirmation that the Zenodo record shows all 7 files.

RULES
- Do not delete or edit the existing release.
- Do not enable archiving for any other repository.
```

---

## Prompt 3: arXiv mirror (optional, run only if user says yes)

```
You are mirroring my cryptography preprint to arXiv using my logged-in arXiv account. I authorize this.

CONTEXT
- Source bundle: /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/eprint-2026-3290-revision-source.tar.gz (contains main.tex + references.bib, compiles with pdflatex/xelatex)
- Primary category: cs.CR (Cryptography and Security). Cross-list: none.
- Title, abstract, author: copy exactly from the PDF first page at /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/eprint-2026-3290-revision.pdf
- In the comments field put: "26 pages. Revised version of IACR ePrint 2026/3290. Reproduction artifacts: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe"

STEPS
1. Go to https://arxiv.org/submit and start a new submission.
2. If arXiv reports that endorsement is required for cs.CR, STOP and report exactly what it says; do not attempt workarounds. I will arrange an endorser.
3. Otherwise proceed: upload the source tarball, verify the auto-generated PDF compiles and looks correct, fill metadata exactly, select the non-exclusive arXiv license (or the minimal license arXiv offers), and submit.
4. Report back: arXiv identifier or exact blocker.

RULES
- This is a preprint mirror, not a journal submission; no conflict with ePrint.
- Do not submit if any compilation error appears in the arXiv preview; report the error instead.
```

---

## Prompt 4: CiC long-paper submission (DECISION REQUIRED FIRST — do not run without explicit user confirmation)

```
You are preparing a submission to IACR Communications in Cryptology using my logged-in browser session. Fill in everything but STOP before the final submit button for my explicit confirmation.

CONTEXT
- Venue: IACR Communications in Cryptology (CiC). Verify the current open round and deadline at the official site before starting; expected next deadline is approximately 2027-02-02 AoE but the official 2027 call must be confirmed.
- Paper PDF: /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/cic2027-anonymous-longpaper-draft.pdf (anonymous, 29 pages, bibliography starts page 28 — long-paper format)
- Source: /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/cic2027-source-draft.tar.gz
- Supplementary artifact: /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/exact-artifacts-supplement.tar.gz
- AI-use disclosure: the paper already contains a Generative AI disclosure section (unnumbered, before the bibliography). Detailed supplement text is in /Users/nikolassapalidis/Developer/crypto-research-kcov-mlwe/submission/CIC_AI_DISCLOSURE_SUPPLEMENT.md — paste its content into any AI-use or supplementary-comments field the form provides.
- Author: Nikolas Sapalidis (use the email and affiliation from the nonanonymous paper). Conflicts: unknown — ask me before guessing.

STEPS
1. Find the official CiC submission portal link from the current call at https://cic.iacr.org or the IACR publications page. Do not use unofficial links.
2. Create/use my account, fill title, abstract (copy from the anonymous PDF), author data, and upload the three files in their correct slots.
3. Answer ethics/dual-submission questions truthfully: the paper is a major revision of the author's own ePrint preprint 2026/3290; it is NOT under review anywhere else; generative-AI disclosure applies as provided.
4. STOP at the final review screen. Report every field value and every answer you entered. I will click the final submit myself or explicitly tell you to.

RULES
- Never submit this paper to CRYPTO or any other venue while a CiC submission is active: parallel submission is prohibited.
- If the portal requires declaring prior ePrint posting, declare it; preprint posting is permitted.
```

---

## Sequencing and what happens after

1. ePrint revision posts (1-5 days moderation) → paper number stays 2026/3290.
2. Zenodo DOI arrives → add DOI badge to README and to press kit.
3. Only then: press outreach per the `o1-press-outreach` project, using `notes/kcov2/PRESS_KIT_DRAFT.md` framing. Forbidden framing remains: no Kyber/ML-KEM break, no deployed-system impact, no key recovery, no IND-CPA attack.
4. CRYPTO 2027 vs CiC is an either/or decision. Current recommendation: CiC long-paper, because the CRYPTO conversion is ~4 pages over the limit and the work fits CiC's exact-cryptanalysis-plus-artifacts scope.
