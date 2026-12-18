# Refined prompt: research paper on the reservoir FPTM image study

## Goal
Write a complete, submission-ready journal paper. The paper presents a classifier that uses a fixed, untrained random convolutional reservoir and booleanizes its states. A Fuzzy-Pattern Tsetlin Machine (FPTM) reads them out. The paper also covers a hybrid variant that adds booleanized raw pixels. The paper promotes Tsetlin machines (TMs). It reports accuracy and memory cost. It does not report operation counts. The follow-up work covers hardware (optics).

## Venue
Future Generation Computer Systems (Elsevier). Results in Engineering is the alternate. Use the elsarticle class with numeric references. The manuscript is one main .tex file plus one supplementary .tex file and is Overleaf compatible. Load \usepackage{comment}.

## Inputs (measured, one seed; no fabrication)
- results/image_comparison.csv: 20 image sets × 9 models. The models are FPTM on raw bits, RvFTM, RvFTM-H, vanilla TM raw, vanilla TM on reservoir bits, CoTM raw, CoTM on reservoir bits, ridge on real reservoir states (classic RC), and logistic regression on reservoir bits.
- The per-run CSVs give included literals (FPTM), epochs, training time and macro-F1.
- Configs: conv reservoir with F=32, 5×5×C filters, tanh, 4×4 average pooling and 3-level quantile thermometer. Inputs are 32×32 RGB (Fashion-MNIST is 28×28). FPTM has 100 clauses per class (200 for Fashion-MNIST), T=20, S=200, L=16, LF=8, 15 epochs. Vanilla TM has 100 clauses per class, T=25, s=10, 15 epochs. CoTM has 2000 clauses, T=2000, s=10, 5 epochs. A 10% validation split is carved from train, the epoch is selected on validation, and test accuracy at that epoch is reported.
- sota_sources.md lists the published TM and RC numbers with their verification status.
- The no-tanh ablation is optional. Keep it out of the main paper and put it only in a clearly marked, switchable section of the supplementary.

## Constraints (from Leonid's standing rules)
- IEEE English with short sentences. No dashes mid-sentence. Minimal hyphens. No semicolons where avoidable.
- Differences are written in %, never in pp.
- No limitations section and no apologetic language. Use a "Scope" paragraph if one is needed.
- No references in the abstract or the contributions list. Never write "extends", "building on", "following" or "closest to". Describe each prior work once, in the background. Make no judgmental remarks on prior work.
- Make no novelty superlatives ("first") that cannot be verified. Do not search the web with the proposed method's idea or name.
- Every reference is web verified (arXiv, IEEE, ACM, Springer, Elsevier or the publisher page). Produce a verification table.
- Define every metric at first use. Keep the math minimal. The abstract carries only 1–2 headline results. Setup details go to the supplementary.
- Report results honestly. Linear readouts win on some sets, and the table shows this. The bold best per dataset goes in the tables, in black only, with no colored text.
- The AI statement is exactly "AI was used in preparation of this work."
- Figures follow the legend and overlay rules (GridSpec legend row, no overlaps) and contain no colors other than black in the text. Lines and bars may use grayscale or patterns.
- Before delivery, the PDF has no "??", no TBDs and no non-black text.

## Deliverables
Main PDF and .tex, supplementary PDF and .tex, figures, a zipped Overleaf project and a reference verification table. Then run independent reviewer rounds with fixes until a reviewer recommends accept or no further progress is possible. Email Leonid (leonid.yavits@nububbles.com) the final package and the review log.
