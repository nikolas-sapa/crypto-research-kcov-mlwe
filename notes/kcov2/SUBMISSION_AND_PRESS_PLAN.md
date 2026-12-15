# Submission and press plan for the KCov-II boundary work

Date: 2026-12-15. Decision owner: repository author. KCov ePrint revision 2026/3290 submitted 2026-12-15 and awaits public posting. KCov Zenodo archive published at https://doi.org/10.5281/zenodo.25239563. Press outreach has not been sent.

## Status update 2026-12-15 (kcov-iii completion)

Corrected 2026-12-16: Theorem U is proved and hostile-verified, but the inverse-limit
exact constants are conditional candidates — the deep-quotient uniformity step was
falsified in hostile review. Press and venue steps depending on the unconditional
inverse-limit claim are paused until the joint-distribution reduction closes. This materially strengthens the venue case:
the largest gap flagged below ("proof genuinely complete") is closed, and the work now has
a crisp boundary theorem (advantage cap `11/20`) plus a self-contained algebraic ingredient
(norm-fiber equiregularity) others can cite. The revision decision — fold inverse-limit
results into 2026/3290 or split into a follow-up paper — is the main open strategic choice;
splitting is recommended for timeline safety, since the revision is already in flight and
the new material is large enough to stand alone.

## Recommended scientific sequence

1. **Finish proof formalization first.** Expand the four referee-sensitive points in `SIX_RUNG_THEOREM.md` before any revision. The strongest selling point is the exact six-rung valuation theorem; it should not be submitted while labeled only a proof skeleton.
2. **Revise ePrint 2026/3290.** Fastest correct dissemination. ePrint revisions require the confirmation code emailed to the contact author. A revision does not preclude later conference or journal submission.
3. **Archive the exact repository state.** Push the audit branch and tag a release commit. Then enable Zenodo/GitHub archiving and mint a DOI. Zenodo also propagates suitable software records to Software Heritage.
4. **Try CRYPTO 2027 only if the proof is genuinely complete well before February 11, 2027.** This is the highest-upside venue. The submission must be anonymous, at most 30 pages excluding bibliography, with the main theorem fully proved in the body or clearly usable appendices.
5. **Fallback: IACR Communications in Cryptology.** CiC is a better fit if reviewers see the result as careful boundary cryptanalysis rather than a flagship-conference breakthrough. It is diamond open access and explicitly values reproducible code/data. Watch for the next 2027 submission round; the October 26, 2026 round has already closed.
6. **Journal of Cryptology is the slow prestige fallback.** Appropriate only after a fuller manuscript with the exact asymptotic or affine-hull gaps either solved or very sharply bounded.
7. **arXiv is optional, not necessary.** ePrint is the canonical cryptography preprint server. arXiv cs.CR may add visibility but new submitters may need endorsement under the January 2026 policy.

## Venue assessment

| venue | timing | fit | verdict |
|---|---|---|---|
| ePrint revision | immediate when ready | canonical cryptology preprint | yes, first |
| CRYPTO 2027 | deadline Feb 11, 2027 | high prestige, high rejection risk | yes if theorem complete |
| IACR CiC | next 2027 round | strong fit for careful exact cryptanalysis + artifacts | best fallback |
| Journal of Cryptology | rolling | needs deeper, more complete story | later fallback |
| PKC/EUROCRYPT 2027 | deadlines passed | not available | no |
| SAC 2027 | future cycle likely | good topical fit, lower visibility | backup |
| arXiv cs.CR | anytime, endorsement may be needed | visibility mirror only | optional |
| Zenodo/Software Heritage | after GitHub tag | artifact DOI/citability | yes |

## Press strategy

Use conservative positioning. The work is not a break of Kyber, ML-KEM, deployed encryption, IND-CPA security, or BJTW search hardness. Any press text that implies otherwise would be false and damage credibility.

### Correct press framing

> Mathematicians map a sharper boundary for a strong leakage model in lattice cryptography. The work proves exact binary consistency behavior and shows both where partial parity leakage occurs and why full affine key recovery cannot follow in the uniform-bit model. It is a decision-level cryptanalysis result about Known-Covariance Ring/Module-LWE, not an attack on deployed standardized encryption.

### Press assets to prepare later

1. One-page nonexpert brief.
2. Exact claims/non-claims sheet.
3. Reproduction instructions and Zenodo DOI.
4. Two diagrams: fixed-precision relaxation ladder and tail-translation obstruction.
5. Short quote-ready explanation of what KCov means and why it is stronger than ordinary LWE leakage.
6. Independent expert quote, ideally from a lattice cryptographer not involved in the work.

### Outlet order

1. Specialist/community visibility first: cryptography mailing lists, lattice/PQC community talks, Hacker News or technical blog post after ePrint revision.
2. PQC trade press: The Quantum Insider or similar outlets, only with a carefully constrained pitch.
3. Security press: The Record, SecurityWeek, or Dark Reading only if an independent expert validates significance. The lack of deployed-system impact makes this a weak hard-news story.
4. General science press: not recommended before peer review; the result is too technical and easy to misreport.

## Immediate action already appropriate for the repository

- Push the audit branch to the existing ePrint-linked repository rather than creating a duplicate repository.
- Tag the exact audit commit for archival.
- Do not merge into the default branch yet; the proof is still marked as needing referee-grade expansion.
- Do not contact press yet.

## Required before public paper submission

- Complete theorem formalization.
- Recheck all non-claims.
- Build paper PDF cleanly.
- Anonymize conference version if required.
- Decide whether ePrint revision and conference submission can use overlapping text under the target venue rules.
- Obtain explicit author confirmation for every actual submission.
