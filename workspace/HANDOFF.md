# RvFTM workspace: status and how to continue (20 Dec 2026)

Private working copy of the RvFTM paper project. The public code release is github.com/leonid-yavits/Reservoir-FTM (commit 18af9c3, 18 Dec 2026).

## Paper
- "Reservoir Fuzzy-Pattern Tsetlin Machine for Memory Efficient Image Classification". Authors: Harel Shrot (first author), Leonid Yavits (corresponding), EnICS Labs, Bar-Ilan University.
- Desk rejected at FGCS. The Elsevier transfer to Knowledge-Based Systems is pending in "Submissions Sent Back to Author" and expires 8 March 2027.
- Overleaf project 6b12fec952759e0c1fe4f409 (main, supplementary, bib, highlights). It is in sync with paper/ here.
- The LaTeX is generated from templates: paper/main_template.tex and paper/supplementary_template.tex, filled by src/fill_paper.py from numbers computed by src/paper_analysis.py on results/.

## Layout
- paper/, submission/: sources, PDFs, cover letter, highlights.
- results/: all result CSVs (results/h100 holds the 100 epoch runs, round 2 and round 3).
- logs/: per run and per epoch logs.
- src/: analysis, figures, earlier experiment scripts.
- h100/, h100r2/, h100r3/: the run packages used on Harel's H100 server (rounds 1 to 3).
- review/: all internal review rounds. round21_journal is the journal style review (reviewers saw only the PDFs and the public repo).
- deliverables/: the files sent so far (PDFs, packages, archives).
- Datasets and bit sets (data/, work/, about 23 GB) are not included. Rebuild them with DATASETS.md and the public repo.

## Status after round 21 (journal style review)
- All 5 reviewers recommend Major revision. Every table number reproduces, and 23 of 24 references are confirmed.
- The public repo was stale (the old non recurrent front end, 15 epochs). It was fixed on 18 Dec by pushing the h100 code. Tag v1.0 still needs to be made from the GitHub web page.
- Open decisions:
  1. Recurrence framing. The unreported ablation shows no accuracy gain from the recurrence: norec 72.83%, nomem 72.80%, full 72.44%.
  2. New runs for the revision: compact int8 CNN/BNN baseline, CIFAR-10, equal tuning of the TM baselines, 3 seeds for the conv CoTM and edge FPTM, a W=0 ablation on all datasets.
  3. LogReg convergence: 22 of 60 runs did not converge.
  4. Interpretability analysis for KBS fit.
  5. CRediT roles.
- Do not submit without Leonid's explicit "submit".

## Round 22 (20 Dec 2026, reviewers saw only paper, supplementary and cover letter)
- Verdicts: domain, methods, editor Major revision; numbers Minor revision; references reviewer stopped.
- Fixes applied: majority class column in Table 2, Supplementary Table S10 (validation selected variant), FPTM settings source (200 clause configuration in the reference MNIST example, commit e25a51e), Table 8 CoTM label, STM32F746 named, two cellular automata reservoir references, Wilcoxon details, memory values below 100 KB with one decimal.
- Remaining items need new runs or Leonid's decision (see review/round22_journal and the 20 Dec email).
