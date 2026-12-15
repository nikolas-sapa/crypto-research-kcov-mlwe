# Project assessment and dissemination playbook

Date: 2026-12-15. Owner actions required are marked **[YOU]**. Agent-completed items are marked done.

> **Correction 2026-12-16:** the inverse-limit theorem is now proved with corrected
> constants `4/7`, `3923/8680`, `1269/2480`. Older references below to `9/20` and
> `143/280` as inverse-limit values are superseded; `9/20` remains the relaxation constant.

## 1. Whole-project ratings (honest, not promotional)

| Category | Rating /10 | Basis |
|---|---:|---|
| Mathematical rigor | 8.5 | Self-correction process works: hostile review caught the deep-quotient gap; Theorem U, refutations, cap unconditional with exact machine verification; one erratum found and fixed by self-audit before any referee did |
| Reproducibility | 9.5 | Exact enumerations, integer-exact artifacts, negative controls, JSON outputs, pinned environment, consolidated verification scripts |
| Novelty within niche | 8 | First exact asymptotic theory of this consistency test; polarization collapse and fiber transitivity are new techniques here |
| Novelty in broader field | 3.5 | Sums of squares/norms over 2-adic rings are classical territory; the application context is what is new |
| Cryptographic impact | 2.5 | No attack, no key recovery, no deployed-scheme consequence; calibration/boundary science |
| Scientific completeness | 7 | The research line is closed at its natural questions; remaining opens are precisely stated with evidence |
| Exposition/paper readiness | 6.5 | Paper drafts correct but the new results are not yet written into any paper manuscript — currently only in research notes |
| Visibility/dissemination | 3 | Repo public and archived, but no community awareness yet; ePrint revision in flight |
| Citation potential (long-run) | 5 | Cap theorem and Theorem U are the citable pieces; niche audience caps the ceiling |
| Overall | ~6/10 | Excellent specialized science, honest small impact |

## 2. What is already live (answering "haven't we published other things")

| Artifact | State | URL/location |
|---|---|---|
| Public repository | live, all merged to main | github.com/nikolas-sapa/crypto-research-kcov-mlwe |
| ePrint 2026/3290 | live, revision system active, revision submitted today awaiting posting | eprint.iacr.org/2026/3290 |
| Zenodo software archive | live BUT stale: archives `kcov-ii r1`, not yet the kcov-iii release | doi.org/10.5281/zenodo.25239563 |
| Release `kcov-iii-inverse-limit-20261215` | live, non-draft | repo releases page |
| Four earlier releases | live | repo releases page |
| Blog post / press kit | drafts updated today, NOT published (correctly: waiting for ePrint posting) | notes/kcov2/ |

**Gap found:** Zenodo has not ingested the new release. Either it syncs with delay or needs a manual trigger — check the Zenodo-GitHub integration. **[YOU]**

## 3. Exact steps and ready-to-use prompts

### Step 1 — confirm the ePrint revision posts [YOU]

Watch for the ePrint confirmation email. If the revision does not appear within ~2 days, use the contact-author confirmation code to check status. Nothing else below happens before this posts.

### Step 2 — apply the erratum if the revision predates it [YOU]

If the posted revision still has the norm-image proof line, follow
`notes/kcov3/EPRINT_ERRATUM.md` exactly: replacement text and impact note are copy-paste ready.

### Step 3 — decide split vs fold [YOU]

Recommended: split. Keep 2026/3290 as the relaxation/boundary paper, write the inverse-limit
solution as a standalone follow-up. Two citable artifacts, no timeline risk to the in-flight
revision. The follow-up paper skeleton can be generated from notes when you decide.

### Step 4 — Zenodo sync check [YOU]

Prompt for investigation:

```text
Check whether the GitHub-Zenodo integration archived release
kcov-iii-inverse-limit-20261215 of nikolas-sapa/crypto-research-kcov-mlwe. The concept
DOI is 10.5281/zenodo.25239563. If it did not sync, walk me through forcing a re-sync
or cutting a fresh release so the archived software state includes Theorem U artifacts.
```

### Step 5 — blog post publication [YOU, after ePrint posts]

Publish `notes/kcov2/BLOG_POST_DRAFT.md` to your usual channel. It is already written in
your voice with honest caveats. Red lines in the press kit apply.

### Step 6 — measured community outreach [YOU, after blog]

Draft announcement for lattice/pqc community channels — copy-paste and edit:

```text
Subject: exact asymptotic laws for covariance-leakage consistency tests at even moduli

A revision of ePrint 2026/3290 and its follow-up analysis are now public. The short
version for specialists: the random-branch acceptance of the rank-one exact
quadratic-consistency test is now a closed exact theory in the uniform-bit model.
Fixed-sample inverse limit: 1269/2480 total, with strata 4/7 (unit) and 3923/8680 (nonunit),
no distributional assumptions — the digit-uniformity input is proved via multiplicative
transitivity of truncated norm fibers. A structural consequence that may be the most
useful single statement: the exact test's distinguishing advantage is capped at 11/20
regardless of precision or sample count, so this leakage line provably cannot be
strengthened by resources alone. Everything is exact integer enumeration with public
reproducible artifacts. No deployed-scheme impact is claimed — this is boundary science
telling you exactly where the line stops.
```

### Step 7 — independent expert check [YOU, before heavy press]

Ask one lattice/2-adic algebraist you respect to hostile-read
`notes/kcov3/CONJECTURE_U_PROOF.md` specifically. It is two pages, self-contained, and it
is the linchpin. Suggested ask:

```text
Would you be willing to hostile-read a two-page self-contained proof? It claims exact
equiregularity of truncated norm fibers in a ramified 2-adic quadratic algebra, and the
entire asymptotic analysis of a leakage-consistency test now rests on it. I want to know
if the bijection argument has a hole before I publicize further.
```

### Step 8 — venue submissions [YOU, medium term]

- Follow-up paper to IACR Communications in Cryptology at the next 2027 round.
- CRYPTO 2027 (deadline Feb 11, 2027) only if the follow-up manuscript is complete and you
  accept high rejection risk — fit is marginal because there is no attack.
- Skeleton generation prompt for when you are ready:

```text
Read notes/kcov3/CONJECTURE_U_PROOF.md, INVERSE_LIMIT_NONUNIT_STRATUM.md,
JOINT_SCALING.md and paper/main.tex in the crypto-research-kcov-mlwe repo. Draft a
follow-up paper manuscript skeleton in the same LaTeX style: title, abstract, section
structure, theorem statements in final form, proof sketches with expansion marks, and
a related-work section outline. Preserve every integrity non-claim exactly.
```

## 4. What NOT to do

- No press before ePrint posting (community ordering norm).
- No claims of attack or deployed impact — ever. The red lines are load-bearing.
- No astroturf/multi-account promotion. The theorems are real; hype would only hurt.
- Do not fold the inverse-limit material into the in-flight revision if it delays posting.
