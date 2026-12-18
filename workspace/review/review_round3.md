# Review round 3: RvFTM manuscript (Results in Engineering)

CONFIDENTIAL. Reviewer log, written incrementally. Offline review, local files only.

Fixed author decisions (not counted): memory only (no op counts, latency, energy); linear reservoir ablation out; code on request; validation = random 10% of training split for every dataset; matched budget TM_R omits Fashion-MNIST; 15 epoch CoTM_R covers 10 datasets.

## Part 1. Status of round 2 issues

Round 2 "required" list and N issues, in order.

- **N1 / M2 (headline TM claim rests on 5 epoch CoTM). Partially resolved.** Section 6.4 now reports the complete checks: matched budget TM_R on 19 sets and 15 epoch CoTM_R on 10 sets, and it recounts the best TM with the 15 epoch CoTM_R ("8 of these 10 and ties on 2"). Verified. Remaining: the abstract (l.28), Section 6.1 (l.278) and the conclusion (l.474) still say "most accurate Tsetlin machine on 19 of the 20 sets". With the 15 epoch CoTM_R, Face mask (782/818 correct for both) and Weather (195/224 for both) are exact ties, and Malaria cells stays a CoTM_R win. The count consistent with the paper's own best baselines is 17 wins, 2 ties, 1 loss. l.289 ("exceeds CoTM_R on 19 datasets, by 6.3%") also gives no pointer to Section 6.4, where the gap on the 10 rerun sets drops from 4.8% (5 epochs, my computation) to 1.8% (15 epochs). Fix: abstract and conclusion "the most accurate Tsetlin machine on 17 of the 20 sets and ties on 2 more" (or "matches or exceeds every other Tsetlin machine on 19 of the 20 sets"). Add one sentence after l.289: "With 15 training epochs, this gap is 1.8% on 10 datasets (Section 6.4)."
- **M5 / N7 (validation split on GTSRB and Fruits-360). Not counted.** Fixed author decision.
- **N2 (Discussion memory observation). Resolved.** l.467 now attributes literal driven memory to the sparse format. l.385 qualifies sparsity to 17 of 20 sets and names the three exceptions.
- **N3 (unsupported mechanism, l.287). Partially resolved.** "short clauses" is gone. "The pooled random filters encode such structure in a form that the clauses capture" is still an untested mechanism and is now nearly circular. Fix: delete this sentence. The preceding sentence (local shape or texture at varying positions) can stay as a description of the datasets.
- **N4 (tanh omitted in physical realization). Resolved** (l.469 names tanh as a fixed pointwise function).
- **N5 (equivalence wording). Resolved.** "statistically indistinguishable" is used at l.291, l.376, l.467 and l.474. No "reaches the accuracy of" remains.
- **N6 (ranges behind geometric mean memory ratios). Resolved in the body** (l.376 LogReg_R 0.29x to 2.9x; l.434 TM_R 0.10x to 9.2x, CoTM_R 0.27x to 2.5x). Minor remainder: the abstract and conclusion state "1.7x less memory" without "geometric mean". Fix: "1.7x less memory on geometric mean".
- **N8 (matched budget details).** (a) **Unresolved.** T = 50 for the matched TM_R (budget_check.csv) is stated neither in the Table 7 caption nor in Table S1. (b) **Unresolved.** l.434 "RvFTM exceeds CoTM_R on 8 of 10 datasets, ties on 2, by 1.8% on average" keeps the hard to parse form. Fix: "With 15 epochs, RvFTM exceeds CoTM_R on 8 of 10 datasets and ties on 2. The mean difference over the 10 datasets is 1.8%." (c) Macro-F1 column, optional, not added.
- **N9 ("at no training cost", l.467). Unresolved.** Fix: "without training the reservoir".
- **N10 (training time, l.376). Unresolved, and a new error found.** "0.77x ... on average" is a geometric mean (stats.json) and is still not labeled as such. It is still not stated whether the reservoir pass and threshold fitting are included. New: the causal clause "because the reservoir code has fewer bits than the pixel code" is false on Fashion-MNIST, where the reservoir code has 3,456 bits and the pixel code 3,136 bits (Table S4, mem.json), yet RvFTM is reported faster on all 20 sets. Fix: "An RvFTM training epoch takes 0.77x the time of an FPTM epoch (geometric mean, excluding the single reservoir pass). On 19 of the 20 datasets the reservoir code has fewer bits than the pixel code." or drop the "because" clause.
- **N11 (class count remark, l.291). Unresolved.** "which have 37 to 199 classes" still implies class count explains the LogReg_R lead, while RvFTM leads on GTSRB (43) and PlantVillage (38). Fix: delete the clause.
- **N12 (supplementary journal name). Resolved** (Results in Engineering in .tex and PDF).
- **N13 (multiseed dataset selection rule). Unresolved.** Fix: one sentence at l.232 stating the rule (e.g., the 10 sets with the shortest training time, if that is the rule).
- **N14 (Table S3 Fashion-MNIST bold). Unresolved.** LogReg_R is still bold with three n/a cells. The FPTM family macro-F1 on Fashion-MNIST (M6b) is still missing. Fix: remove the bold in that row, or compute the three values.

Other round 1 remainders:
- M1 resolved (ranges stated). M3, M4, M7 resolved as in round 2. M6 resolved except M6b (see N14). M9 acceptable. M10 acceptable for this venue (l.385 explains the three large clause sets by few images per class and class imbalance). M11: multiseed rule still missing (N13).
- Minor 2 (s = d/S, s = 23.5 for 4,704 bits): no change, still to be confirmed by the author against the FPTM code. Minor 6 (CUB birds distribution source), 7 (HAM10000 subset rule), 8 (dataset URLs), 12 (processor model), 13 (Table 8 memory), 14 (Fig. 4 points at 20 and 512 clauses, RvFTM-H 90.84% at both 200 and 512): unchanged, optional.
- Minor 17 (references): unchanged. CTM, CoTM, TM Composites, FPTM still cited as arXiv preprints, parkhi2012pets has no pages. Published accuracies not verifiable offline. Must be verified before submission.
- Style remainders from round 2: semicolon in Table S1 still present; l.127 and l.463 defensive phrasing unchanged; introduction l.44 and l.46 still repeat the Background descriptions.

## Part 2. Referee review of the revision

### Summary assessment

The revision completes the baseline checks requested in round 2. The matched clause budget TM_R now covers 19 sets and the 15 epoch CoTM_R 10 sets, both with sparse memory from the included literals. The main conclusions hold: the reservoir lifts every TM type; RvFTM is the strongest TM readout at equal epochs and matched clause budget; RvFTM is statistically indistinguishable from logistic regression on the same bits at a smaller geometric mean memory. Every number I checked reproduces from the data files. The remaining issues are textual: one headline count that ignores the ties the paper itself reports, a false causal clause on training time, a few unstated settings, and leftover items from round 2. The paper fits Results in Engineering.

### Soundness and fairness

- The 15 epoch CoTM_R has the same epoch count as RvFTM, so the Section 6.4 comparison is fair. Note for the author: the best validation epoch of CoTM_R is 13 to 15 on 7 of the 10 sets (budget_check.csv), so its curve is still rising. This does not change the conclusion at equal epochs. Not a required change.
- The matched TM_R uses T = 50 with 200 clauses per class, s = 10, and 8 epochs on Fruits-360. These settings are reasonable but must be stated (see R3 below).
- Under training explains most of the 5 epoch CoTM_R gap: on the 10 rerun sets the mean RvFTM advantage falls from 4.8% to 1.8%. The paper now reports the 1.8%, but Section 6.1 and the abstract still lead with the 5 epoch numbers (R1).
- "RvFTM thus combines the highest TM accuracy with the smallest geometric mean memory among the TMs on the reservoir bits" (l.434) is correct for both subsets (TM_R 1.32x over 19 sets, CoTM_R 1.47x over 10 sets). Per dataset, the sparse TM_R is smaller than RvFTM on 5 of 19 sets (Magnetic tile, Carbon defects, Oxford-IIIT Pet, CUB birds, HAM10000). The ranges are stated, so this is adequately disclosed.

### Statistics

Unchanged from round 2 and adequate for this venue (Friedman, Holm corrected Wilcoxon, three seed repeats on 10 sets). The selection rule for the 10 multiseed sets is still missing (N13).

### Remaining required changes (ordered by importance)

- **R1. Headline count (abstract l.28, l.278, conclusion l.474).** Replace "most accurate Tsetlin machine on 19 of the 20 sets" by a count that uses the 15 epoch CoTM_R where it exists: 17 wins, 2 ties (Face mask, Weather), 1 loss (Malaria cells, 5 epoch). Add after l.289: "With 15 training epochs, this gap is 1.8% on 10 datasets (Section 6.4)."
- **R2. False causal clause on training time (l.376).** On Fashion-MNIST the reservoir code is wider (3,456 bits) than the pixel code (3,136 bits). Drop "because the reservoir code has fewer bits than the pixel code" or restrict it to the 19 sets where it holds. Label 0.77x as a geometric mean and state whether the reservoir pass is included.
- **R3. Unstated or inaccurate settings of the matched budget runs.** (a) l.434 and the Table 7 caption say TM_R "trains for 15 epochs", but on Fruits-360 it trains for 8 (budget_check.csv). Write "15 epochs (8 on Fruits-360)". (b) State T = 50 for the matched TM_R in the Table 7 caption. (c) Add the matched TM_R (200 clauses per class, T = 50, s = 10) and the 15 epoch CoTM_R as rows in Table S1. (d) The Table S1 caption "Fixed settings, identical for all datasets" contradicts its own exceptions (Fashion-MNIST, Fruits-360). Write "Fixed settings. Exceptions in parentheses."
- **R4. "at no training cost" (l.467).** Replace by "without training the reservoir".
- **R5. Unsupported mechanism (l.287).** Delete "The pooled random filters encode such structure in a form that the clauses capture."
- **R6. Class count clause (l.291).** Delete "which have 37 to 199 classes".
- **R7. Parse of l.434.** Split "RvFTM exceeds CoTM_R on 8 of 10 datasets, ties on 2, by 1.8% on average" into two sentences and state that 1.8% averages all 10 sets including the ties.
- **R8. Abstract and conclusion memory ratio.** Write "1.7x less memory on geometric mean". In the conclusion, "the vanilla machine needs 1.3x more memory" can read as 2.3x. Write "1.3x the memory of RvFTM".
- **R9. Supplementary leftovers.** Remove the bold in the Table S3 Fashion-MNIST row (or add the three FPTM family values). State the multiseed dataset selection rule.
- **R10. References.** Verify every published accuracy (89.56, 89.66, 92.5, 93.0, 93.19, 94.68, 88.70, 89.13) and every bibliography entry against the sources, and update arXiv entries with a published version where one exists. This offline review could not do it.

Optional: macro-F1 column in Table 7; HAM10000 subset rule; dataset URLs and licenses; processor model; Fig. 4 data at 20 and 512 clauses in the supplementary; clarify in the abstract that the "19 of 20" count covers RvFTM and its hybrid variant (RvFTM alone, without RvFTM-H, is not the best TM on the 11 sets where RvFTM-H wins).

### Numerical checks (paper vs data files)

Bulk checks (scripted):
- Table 3, all 180 accuracy cells vs image_comparison.csv: all match (tolerance 0.01 for half up rounding).
- Table 6, all 180 memory cells vs mem.json: all match. Geometric mean row recomputed: 86, 128, 161, 1,468, 1,193, 3,089, 2,474, 74, 222. Match.
- Table 7, all 19 x 8 filled cells recomputed from budget_check.csv (literals, K, d, clauses) with the Table 1 formulas and the 28,544 B reservoir: every accuracy, sparse KB and dense KB matches. RvFTM columns match Table 3 and Table 6.
- Table 5, all 30 cells recomputed from fptm_newimg.csv (seed 1) and multiseed_fptm.csv (seeds 2, 3): all match (Sign digits FPTM 74.165 rounds half up to 74.17).
- Table S5 vs fmnist_stage1.csv: all match.
- PDF text vs .tex: consistent.

Individual claims:

| # | Location | Paper | Data | Status |
|---|---|---|---|---|
| 1 | Abstract, l.278, l.474 | most accurate TM on 19 of 20 | stats.json best TM counts 8 + 11 = 19 (5 epoch CoTM_R); with 15 epoch CoTM_R: 17 wins, 2 exact ties, 1 loss | Correct for Table 3, inconsistent with Section 6.4 (R1) |
| 2 | Abstract, l.287, l.474 | gain over FPTM 7.6% | 7.643 | OK |
| 3 | Abstract, l.376, l.474 | 1.7x less memory than LogReg_R | geomean 1.735, range 0.294 to 2.930 | OK (say geometric mean, R8) |
| 4 | l.278 | 13 sets best overall, Malaria 0.18%, ranks 1.95, 2.05, 2.80, RvFTM_V H on 14, 71.77% | 2 + 11 = 13; 82.40 - 82.22; 1.95, 2.05, 2.80; 14; 71.771 | OK |
| 5 | l.278 | Friedman p = 2.5e-23 | 2.53e-23 | OK |
| 6 | l.287 | 20 of 20, Holm 1.5e-5, max 33.0% GTSRB, TM_R +5.2%, CoTM_R +6.8% | 20, 1.526e-5, 32.963 gtsrb, 5.189, 6.772 | OK |
| 7 | l.289 | TM_R 20 sets 15.0%, CoTM_R 19 sets 6.3%, both Holm 1.5e-5; 7.1%, 15.5% | 15.027, 6.327, 1.526e-5 x2, 7.083, 15.493 | OK (5 epoch, R1) |
| 8 | l.291 | Ridge 17 sets 4.9%, Holm 9.7e-4; LogReg 14/6, 0.15%, Holm 0.82 | 17, 4.873, 9.67e-4; 14/6, 0.153, 0.818 | OK |
| 9 | l.293, Table 4 | F1 +10.8% vs CoTM_R, +10.7% vs FPTM, LogReg +0.9%, 11 of 19, p = 0.95; Mtile 71.16%, 13.9 to 17.0%, RvFTM 88.02%, 77.1% | 10.84, 10.67, 0.867, 11, 0.953; 71.161, 13.86 to 16.99, 88.015, 77.05 | OK |
| 10 | l.336 | 10 of 10, 6.5%, Wilcoxon p = 2.0e-3, std 0.06% to 2.27%, 29 of 30, Carbon exception | recomputed: 10, 6.483, 0.00195, 0.058 to 2.269, 29/30, Carbon only | OK |
| 11 | l.376 | epoch time 0.77x on average, faster on 20 | stats.json geomean 0.772, 20 | Value OK. "on average" is a geometric mean. Causal clause false on Fashion-MNIST (3,456 vs 3,136 bits) (R2) |
| 12 | l.385 | 17 sets with 10.6 to 17.0 literals per clause; CUB 37 images per class; 5.1 M literals > dense CoTM_R | 10.59 (FER) to 17.03 (Weather); 7,371/199 = 37.0; 5,067,131; 10,002 > 3,879 KB | OK |
| 13 | l.434 | TM_R matched: 19 of 19, 13.9% | 19/19, 13.883 | OK |
| 14 | l.434 | TM_R "15 epochs on 19 datasets" | Fruits-360 matched TM_R: 8 epochs | Inaccurate (R3a) |
| 15 | l.434 | CoTM_R 15 ep: 8 of 10, ties 2, 1.8% | 8, 2 (Face mask 0.95599 = 0.95599; Weather 0.87054 = 0.87054), 1.788 | OK |
| 16 | l.434 | sparse TM_R 1.3x (0.10x to 9.2x), CoTM_R 1.5x (0.27x to 2.5x) | 1.322 (0.099 to 9.240); 1.471 (0.270 to 2.459) | OK |
| 17 | l.434 | best TM on 8 of 10 with 15 epoch CoTM_R, ties on 2 | recomputed vs TM, TM_R (both versions), CoTM, CoTM_R 15 ep | OK |
| 18 | l.474 | matched TM_R 13.9%, 1.3x more memory | 13.883, 1.322 | Value OK ("1.3x the memory", R8) |
| 19 | l.178 | reservoir and thresholds 27.9 KB | 28,544 B | OK |
| 20 | Table 8 | 1152 states | 32 x 6 x 6 | OK |
| 21 | Fig. 4 | 200 clause points | Table 3 and Table S4 | OK. 20 and 512 clause points not in the data files |

No numerical mismatch found. One textual inaccuracy (row 14) and one false causal clause (row 11).

## Part 3. House style

- Em/en dashes in sentences: none in main.tex, supplementary.tex or either PDF text. "--" occurs only in TikZ paths. OK.
- Hyphens: only in proper names and tool names (Fuzzy-Pattern, Fashion-MNIST, RvFTM-H, Oxford-IIIT, Fruits-360, FER-2013, macro-F1, López-Ortiz, scikit-learn) and in \cmidrule ranges. OK.
- Semicolons: one remains in Table S1, row "Pixel booleanization" ("(32x32x3 sets);"). Replace with a line break.
- Long sentences (26 words or more): l.474 conclusion (33 words: "With a matched clause budget, it exceeds ... in the same sparse format") must be split. l.232 (two sentences of 27), l.336 (26), l.185 (26, a list) are acceptable.
- "pp" or "percentage points": none. OK.
- Limitations section or apologetic language: none. OK.
- Defensive tone: unchanged from round 2 at l.127 ("..., which is the defining structure of reservoir computing") and l.463 ("The published TM results use ... RvFTM uses a uniform setting across 20 datasets."). l.463 is also inaccurate, since Fashion-MNIST uses n = 200 and Fruits-360 uses 8 epochs. Suggested: l.127 "The reservoir is feed forward and maps each image in a single pass." (delete the second sentence). l.463 "RvFTM uses one reservoir and one readout setting for all 20 datasets, without augmentation."
- References in abstract or contributions: none. OK.
- "extends", "building on", "following [X]", "closest to": none. "In the following" (l.67) and "are the following" (Supplementary l.31) are not of that form. OK.
- Prior work described once, in Background: not yet. Intro l.44 (TM, four variants cited) and l.46 (reservoir computing, physical realization) repeat Section 2. l.469 re-cites [10, 13] and [2], which is acceptable as support for a forward statement. Fix: reduce l.44 and l.46 to the problem statement without method descriptions.
- Judgmental remarks on prior work: none. OK.
- Metrics defined at first use: accuracy (l.67), macro-F1, F1, rank, mean rank (l.232), model memory and KB (l.154), sparse and dense format (l.156). OK. Note: "accuracy" is used in the abstract and l.28 before its definition at l.67. Acceptable for the abstract. In the body, consider moving the definition to Section 5.4.
- AI statement: exactly "AI was used in preparation of this work." OK.
- Colors: all 22 pages of main.pdf and 6 pages of supplementary.pdf rendered and scanned. No chromatic pixels. hyperref uses hidelinks. OK.
- "??", TBD, TODO: none in either PDF. OK.
- Journal name: both PDFs say Results in Engineering. OK.
- Figures: Fig. 3 legend sits above the axes, no overlap. Fig. 4 legend above the axes, no overlap. OK.

## Part 4. Recommendation

All round 2 numerical claims and all new Section 6.4 numbers reproduce from the data files. Resolved since round 2: N2, N4, N5, N6 (body), N12, and the completion of budget_check.csv. Not counted: M5/N7 and all other fixed author decisions. Remaining issues are textual and can be fixed in one pass: R1 (headline "19 of 20" count must reflect the two exact ties with the 15 epoch CoTM_R), R2 (false causal clause on training time), R3 (unstated T = 50 and 8 epochs on Fruits-360, Table S1), R4 to R9 (wording and supplementary leftovers), and R10 (reference verification, not possible offline).

RECOMMENDATION: minor revision
