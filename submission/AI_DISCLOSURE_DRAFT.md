# Draft AI-use disclosure for author review

Do not submit verbatim without author approval. CiC policy requires accurate disclosure when generative AI creates or edits manuscript content.

Draft text:

> Generative AI assistance (Devin CLI, SWE-2.1 Max, Cognition; and Mistral Vibe, Mistral AI, for the later research campaign that proved the two-sample inverse-limit theorem) was used during the research and writing process to derive and formalize portions of the exact stationary relaxation proof, prove the two-sample inverse-limit result and its supporting chain, implement and run exact validation artifacts, draft the posterior-noise exposition, edit the manuscript, and prepare submission-format conversions. The authors are responsible for the correctness and presentation of the final paper. No generative AI system is an author.

Additional appendix-level disclosure may be required if reviewers or editors consider entire sections machine-generated. Relevant material:

- Exact stationary relaxation law subsection and proof expansion in `paper/main.tex`.
- Two-sample inverse-limit theorem subsection (`thm:invlim2`) and its proof sketch in the CiC draft, integrating the closing campaign result (`invlim(2) = 9088/19685`) from the repository notes.
- Posterior reweighting subsection.
- Validation scripts and machine-readable artifacts in `experiments/` and `results/`.
- Editorial integration in abstract, contributions, limitations, and conclusion.
- LaTeX conversion and submission packaging.

The high-level prompts were the user-directed mission to audit ePrint 2026/3290, determine the exact boundary of mod-2 covariance leakage, formalize the six-rung law, test realistic noise, and prepare submission artifacts. All mathematical claims require author review before submission.
