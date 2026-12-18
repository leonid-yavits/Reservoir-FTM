# Review round 1: RvFTM manuscript (FGCS)

CONFIDENTIAL. Reviewer log, written incrementally.

## Summary

The manuscript proposes RvFTM: a fixed random convolutional feature extractor (32 filters, 5x5, tanh, 4x4 average pooling), a 3 bit quartile thermometer code, and a Fuzzy-Pattern Tsetlin Machine readout. A hybrid variant (RvFTM-H) adds 2 bit pixel codes. The evaluation covers 20 public image sets at 32x32, nine models, a storage based memory model, Wilcoxon tests, and a three seed repeat on four sets.

Strengths: clear and short writing; a broad, diverse benchmark; consistent use of one reservoir and one setting; numbers in the tables match the supplied data exactly (all 180 accuracy cells, all 180 memory cells, the supplementary literal and F1 tables); an honest comparison with ridge and logistic readouts of the same reservoir. The finding that a random convolutional front end lifts all TM types (FPTM +7.6%, TM +5.2%, CoTM +6.8% on average) is useful and well supported.

Main concerns: (1) the headline memory ratios (9.4x, 19.4x) come from dense storage of TM/CoTM versus sparse storage of the FPTM; (2) baseline budgets and training are not matched, the CoTM is still improving at its last epoch in 23 of 40 runs, and the pixel FPTM baseline is weaker than the published FPTM (93.19% vs 88.74% on Fashion-MNIST); (3) test data are used for reservoir selection (Table S5) and for picking the better of RvFTM and RvFTM-H; (4) validation splits on GTSRB and Fruits-360 leak near duplicates; (5) "matches logistic regression" rests on a non significant test, and macro-F1 favors logistic regression, with macro-F1 means computed over 19 sets for the FPTM family and 20 for the others; (6) no latency, energy, operation count or non TM edge baseline, which weakens the fit to FGCS; (7) incremental novelty and one seed for the main study.

## Major issues

### M1. Memory comparison with TM and CoTM compares storage formats, not models
Lines 28, 156, 167-169, 352, 412. RvFTM is stored as sparse literal lists (16 bit index per included literal). The vanilla TM and CoTM are stored densely, one include bit per automaton (2d bits per clause), regardless of how many literals are actually included. Data check: TM_R / RvFTM geomean 9.35x and CoTM_R / RvFTM 19.38x reproduce exactly from mem.json, so the numbers are correct, but the ratio is driven by the dense format. A trained vanilla TM or CoTM can also be exported as include lists. The headline "9.4x and 19.4x less model memory" (abstract, conclusion) is therefore an artifact of the accounting and a referee will attack it first.
Fix: report TM and CoTM memory in the same sparse format (count their included literals; TMU exposes the TA states, so this is a post processing step on the trained models), or report both formats and base the abstract claim on the like for like comparison. Also report the per dataset ratio range (CoTM_R/RvFTM spans 0.39x to 61.9x in stats.json; RvFTM is larger on CUB-200-2011).

### M2. Baseline budgets and tuning are not matched, and the TM baselines are under trained
Lines 220-226, Supplementary Table S1. (a) FPTM models use 100 clauses per class and polarity, i.e. 200 per class. The vanilla TM uses 100 clauses per class in total (mem.json: 2dnK/8 reproduces only with n=100). The FPTM thus has 2x the clause budget. (b) CoTM trains for 5 epochs versus 15 for the FPTM. In tm_compare.csv the CoTM best validation epoch is the last epoch in 23 of 40 runs, and the vanilla TM in 10 of 40 runs. Both are still improving when training stops. (c) The authors' own CoTM on Fashion-MNIST reaches 85.69%, while Table 5 cites 89.66% for the published CoTM with 50 clauses per class. This 4.0% gap shows that the baseline setting is weaker than the published one. (d) TM baselines use one fixed untuned setting, while the linear readouts tune their regularization on validation.
Fix: give all TM models the same clause budget per class, train until the validation accuracy saturates (or use the same epoch count with early stopping), and tune T and s (and T, S, L for the FPTM) on the validation split with the same small grid for every TM model. At minimum reproduce the published CoTM Fashion-MNIST setting and report it.

### M3. The pixel FPTM baseline is weaker than the published FPTM, so the 7.6% headline gain is overstated
Lines 28, 71, 220, 285, 387-388, 399. The FPTM baseline uses a 2 bit fixed threshold pixel code (4 bit on Fashion-MNIST). Line 71 and Table 5 state that the FPTM with 20 clauses per class and a convolutional booleanization reaches 93.19% on Fashion-MNIST, i.e. 3.2% above RvFTM (90.02%) with 10x fewer clauses. The baseline in Table 3 (88.74%) is thus not the FPTM state of practice. Line 399 asserts that "these techniques apply to its readout as well" without evidence.
Fix: add the FPTM with its published booleanization as a baseline, at least on Fashion-MNIST and preferably on all sets, and add an experiment that combines that booleanization (or augmentation) with the reservoir to support line 399. Otherwise phrase the 7.6% claim as gain over a thermometer coded pixel FPTM.

### M4. Model and hyperparameter selection uses test data
(a) Supplementary Section S5 (Table S5) selects the reservoir configuration (F, k, p) by Fashion-MNIST test accuracy. Fashion-MNIST is then a headline result (Table 5). (b) Lines 276, 287 and stats.json ("best(RvFTM,RvFTM-H)", "best Rv over best CoTM", 7.3% and 15.7%) pick the better of RvFTM and RvFTM-H per dataset by test accuracy. This is an oracle choice. RvFTM-H is worse than RvFTM by 4.9% on Magnetic tile and 4.6% on Sign digits, so the choice matters.
Fix: select the reservoir configuration on the Fashion-MNIST validation split and report Table S5 on validation. Select between RvFTM and RvFTM-H per dataset on validation accuracy and report that single model, or report the two variants separately without a "best of" row.

### M5. Validation splits leak near duplicates, which corrupts epoch and regularization selection
Lines 183, 224; Supplementary S1. GTSRB is split by physical track for test, but the validation split is a random 10% of the training images, so frames of the same track sit in both training and validation. Fruits-360 has the same structure (consecutive frames of a rotating object). The data show it: GTSRB RvFTM validation 99.09% versus test 88.45%; GTSRB FPTM 77.84% versus 55.49%; Fruits-360 vanilla TM_R 84.80% versus 40.08% (fptm_newimg.csv, tm_compare.csv). Epoch selection and the linear readout C/alpha selection then optimize on a near copy of the training set. Also, line 183 says official test splits are used where provided, yet GTSRB has an official test set and the paper splits the official training set instead (28,728+3,191+7,290 = 39,209 images, the size of the official training set).
Fix: draw validation by track (GTSRB) and by object/sequence (Fruits-360), and either use the official GTSRB test set or state why it is not used.

### M6. "Matches logistic regression" is not supported by the statistics, and macro-F1 favors logistic regression
Lines 28, 289, 291, 403, 412. A non significant Wilcoxon test (p=0.41, n=20) does not show equivalence. On macro-F1, LogReg_R has the best mean (67.7%) and RvFTM trails by 2.0%. In Table S3, the FPTM family has no Fashion-MNIST macro-F1 ("--"), so their means (55.03, 65.70, 65.39) are over 19 datasets while all other means are over 20 (recomputed from Table S3). The comparison in line 291 mixes two dataset sets, and the S3 mean ranks are not comparable across columns. Line 291 also states "The ordering of the TM models matches the accuracy ordering", which is false: by accuracy RvFTM-H > RvFTM and CoTM > TM_R, by macro-F1 RvFTM > RvFTM-H and TM_R > CoTM.
Fix: supply the missing Fashion-MNIST macro-F1 values. Use an equivalence test (e.g. TOST with a stated margin) or replace "matches" with "is statistically indistinguishable from (p=0.41)" and state the macro-F1 result. Correct the ordering sentence.

### M7. Accuracy on imbalanced sets hides degenerate baselines
Magnetic tile and HAM10000 have majority classes of 71% and 67% (line 361). The pixel FPTM on Magnetic tile scores 71.16% accuracy with 16.99% macro-F1, and CoTM and CoTM_R both score 71.16% with 13.86% macro-F1 (tm_compare.csv), i.e. majority class predictors. The vanilla TM on Magnetic tile and HAM10000 selects epoch 1. The 16.9% RvFTM gain on Magnetic tile (Fig. 2, line 285 "industrial defects") is therefore a gain over a constant predictor. On HAM10000 every TM has macro-F1 below 36%.
Fix: report balanced accuracy or macro-F1 as a primary metric next to accuracy in the main paper, flag majority class baselines, and base the domain level claims of line 285 on the balanced metric.

### M8. Significance for an edge systems venue is not demonstrated
The paper motivates edge deployment (lines 28, 42, 405) but reports only accuracy and a storage model. There is no inference latency, energy, operation count, or hardware estimate, and the reservoir requires 32 filter convolutions of 5x5xC with tanh per image (28 x 28 x 32 x 75 = 1.88 million multiply accumulate operations and 25,088 tanh evaluations for a 32x32x3 image, by my count from Section 3.1; the authors should state it). Line 289 claims "no multiplications at inference", but the reservoir itself is a real valued convolution. There is also no comparison with standard memory efficient image classifiers at the same memory (e.g. a small int8 or binarized CNN of about 100 KB). FGCS readers will ask why an edge designer should choose RvFTM over such a model.
Fix: add (i) the operation count of reservoir and readout per image, (ii) measured CPU inference time and training time (the logs already contain wall times; RvFTM trains faster than the pixel FPTM on most sets, e.g. GTSRB 320 s vs 457 s), and (iii) at least one non TM edge baseline at matched memory. If hardware data are out of scope, the paper fits a machine learning venue better than FGCS.

### M9. Novelty is incremental and the "reservoir" framing is loose
The method is a fixed random convolution + tanh + pooling feature extractor (a random feature model in the sense of ELM and Saxe et al., cited at line 79) followed by an existing FPTM. Line 129 concedes there is no recurrence and no dynamics. The scientific contribution is the empirical finding that random convolutional features help TMs. The paper does not analyze why (e.g. which reservoir properties matter, the effect of F, k, p beyond the four Fashion-MNIST points of Table S5, or of the number of thermometer bits). The optional tanh ablation exists in supplementary.tex (switched off by \ablationfalse) and shows a mean change of only -0.28% for RvFTM, which suggests the nonlinearity contributes little. That is a useful finding and supports a physical (linear optical) implementation.
Fix: frame the contribution as a random convolutional feature front end for TMs, add a reservoir ablation (filters, kernel, pooling, bits, tanh versus linear) on several datasets with validation based selection, and include the tanh ablation in the paper.

### M10. Literal budget contradicts the measured clause sizes
Line 71 says the literal budget L limits clause growth, and line 224 sets L=16. Yet mem.json gives 17.0 literals per clause on average for Weather, 42.4 for HAM10000, 127.3 for CUB-200-2011 and 187.8 for Magnetic tile (literals / (2nK)). Supplementary Table S1 lists an "include limit 200". The reader cannot tell what L does, and the memory claims depend on it.
Fix: define L and the include limit precisely, explain how clauses exceed L, and report the clause size distribution.

### M11. Statistical design is thin
Main results use one seed per model and dataset. Seed repeats cover only FPTM models on the four smallest sets. On Carbon defects the RvFTM gain over FPTM (1.2%) is below either standard deviation (2.27%, 2.19%), so line 312 "The reservoir gain thus exceeds the variation between reservoir draws" does not hold for that set. Twelve paired runs are nested in four datasets, so the p=3.4e-3 treats dependent runs as independent. Many pairwise Wilcoxon tests are reported without correction.
Fix: run at least 3 seeds for all nine models on all 20 sets (the sets are small at 32x32), report mean and standard deviation, use a Friedman test with a Holm corrected post hoc (Demsar 2006, already cited), and add a critical difference diagram.

## Minor issues

1. Clause count wording is inconsistent. Line 224 and Table S1: "100 clauses per class and polarity (200 for Fashion-MNIST)". Table 5 (lines 393-394) and line 399: "200 clauses per class". Line 370: "20, 200 and 512 clauses per class"; Fig. 4 caption: "per class and polarity". In Table 1, n is per polarity for the FPTM but per class in total for the vanilla TM. Use one convention and separate symbols.
2. Specificity is written s (line 67, 224) and S (line 143, 224) for different implementations. Define both or unify.
3. Line 224 states "one fixed hyperparameter setting for all datasets", but the vanilla TM uses 200 clauses and T=50 on Fashion-MNIST (Table S1, tm_compare.csv) and Fruits-360 uses 8 epochs. State the exceptions in the main text.
4. KB is not defined. The data use 1 KB = 1024 bytes (e.g. 28,544 B = 27.9 KB, line 176). Define it at first use or use KiB.
5. Mean rank rounding in Table 3 (line 271) is inconsistent: FPTM 5.225 is printed as 5.22, while TM 8.675, TM_R 7.525 and CoTM 7.025 are printed as 8.68, 7.53 and 7.03. Print 5.23.
6. CUB-200-2011 is used in a non standard distribution with 199 classes and 9,417 images (Table S1 text). The official set has 200 classes and its own train/test split. Use the official version or rename the set. Line 361 "about 40 training images per class" is 7,371/199 = 37.
7. HAM10000 is a 5,008 image subset (Supplementary S1) with no stated selection rule. State how the subset was drawn.
8. Face mask, Pavement types, Animals (6) and Carbon defects have no source reference, URL or license (Table 2, Supplementary S1). Add them for reproducibility.
9. Line 285: "The largest gains occur on traffic signs, satellite images, street surfaces, industrial defects and crop disease." For RvFTM the five largest gains are GTSRB, EuroSAT, Magnetic tile, PlantVillage and Sign digits. Pavement types (9.8%) ranks seventh, below Malaria (10.5%). The sentence holds only for RvFTM-H or for the better of the two. Also see M7 on Magnetic tile.
10. Line 312: "and the better of RvFTM and RvFTM-H on 4" is hard to parse. Rewrite as two sentences.
11. Line 289: "it uses no multiplications at inference" applies to the readout only. The reservoir is a real valued convolution. State this explicitly.
12. Line 226: "a two core CPU" is not reproducible. Give processor model, clock and memory.
13. Table 5 compares models of very different clause budgets and memory. Add the clause count and model memory of each entry, or at least of RvFTM and the 20 clause FPTM.
14. Fig. 4 and Table 4 values (89.70%, 35.9 thousand, 89.69%, 120.6 thousand literals, seed means) are not in the supplied data files, so they could not be verified. In Fig. 4, RvFTM-H shows the same 90.84% at 200 and 512 clauses. Please confirm.
15. Ridge_S standardizes the states (Table S1), but the memory model omits the mean and scale parameters. State that they are folded into the ridge weights and bias.
16. Line 405: an optical realization would still require 18.8 KB of digital thresholds (12 N_s bytes) and an optical tanh and pooling. Make the claim specific.
17. References: jaeger2001esn and wah2011cub lack institution and report number. parkhi2012pets lacks pages. Four core TM references (CTM, CoTM, TM Composites, FPTM) are cited as arXiv preprints; cite peer reviewed versions where they exist. The published accuracies in Table 5 and lines 69-71 (89.56, 89.66, 92.5, 93.0, 93.19, 94.68, 88.70, 89.13) and the reference list were NOT verified in this review, because the review was run offline under the confidentiality constraint. They must be checked against the sources before submission.
18. Data availability (line 421): FGCS encourages public code. "On reasonable request" weakens reproducibility.

## Style violations (house rules, line numbers in main.tex)

- Em/en dashes: none in main.tex (only TikZ "--" path syntax at lines 105-107, not text). Supplementary.tex line 110 uses "--" for missing table entries, which renders as an en dash. Replace with "n/a" or fill the values (see M6).
- Hyphens: only in proper names (Fuzzy-Pattern, Fashion-MNIST, RvFTM-H, Macro-F1, Oxford-IIIT, Fruits-360, FER-2013, CUB-200-2011, Bar-Ilan). OK.
- Long sentences (28+ words), split them: line 28 (last sentence of abstract, 35 words), line 287 (two sentences, 31 and 38 words), line 412 (32 words).
- "pp" / "percentage points": none. OK. Note: all differences are absolute accuracy differences written as "%". To prevent a reviewer from reading 7.6% as relative, say once (line 230) that differences are absolute accuracy differences in %.
- Semicolons: none. OK.
- Limitations or apologetic language: line 407 ("Scope ... Hardware implementation and operation counts belong to future work") is a limitations paragraph. Remove it. Defensive phrasing also at line 129 ("It has no recurrence because ..."), line 176 ("We report memory and not operation counts ..."), line 399 ("The published TM results use ... these techniques apply to its readout as well") and line 361 ("RvFTM ... needs more memory than CoTM_R"). Rephrase neutrally or move to the response letter. Line 289 (where LogReg_R leads) is a factual analysis and may stay.
- References in abstract or contributions: none (lines 28, 54-57). OK.
- Forbidden phrases ("extends", "building on", "following [X]", "closest to"): none. OK. ("follows the opposite principle", line 48, and "follow the same principle", line 79, are not of that form.)
- Prior work described once, in Background: violated. Line 44 describes the TM (repeated at line 67). Line 46 lists CTM, CoTM, Composites and FPTM with citations (repeated at lines 69-71). Line 48 describes reservoir computing and photonic reservoirs with the same citations (repeated at line 77). Line 399 re-describes the published TM methods. Line 405 re-cites physical reservoirs and TM hardware. Keep the introduction at the problem level, without the per method descriptions.
- Judgmental remarks on prior work: line 28 ("a Tsetlin machine that operates on booleanized pixels needs many clauses and large memory to reach competitive accuracy"), line 46 ("Natural images challenge the TM"), line 48 ("The readout, however, is usually a linear regression ... It stores full precision weights and computes dot products"). These are mild but read as criticism. State the RvFTM property instead.
- Metrics defined at first use: accuracy is used from line 28 and reported numerically at lines 69-71 but defined only at line 230. KB is never defined. Macro-F1, rank and mean rank are defined at first use (line 230). Move the accuracy definition forward or define it at line 69.
- "First" claims: none. OK.
- AI statement (line 424): exactly "AI was used in preparation of this work." OK.
- Colors: no chromatic pixels in main.pdf or supplementary.pdf (all pages rendered and scanned). Figures use black and gray only. hyperref uses hidelinks. OK.
- No "??" and no TBD/TODO in main.pdf, supplementary.pdf or the sources. OK.
- Minor wording: "9.4x less memory" (lines 28, 352, 412); "9.4x smaller" is more standard.

## Numerical checks (paper vs data)

Bulk checks:
- Table 3, all 180 accuracy cells (20 datasets x 9 models) vs image_comparison.csv: all OK. Bold marks: all OK.
- Table 3 mean row (9 values) vs stats.json "mean acc": all OK.
- Table 6 (memory), all 180 cells and K column vs mem.json (bytes/1024): all OK. Bold marks: all OK. Geometric mean row recomputed: all OK.
- Supplementary Table S4 (literals and input bits) vs mem.json: all 120 cells OK.
- Supplementary Table S3, TM, TM_R, CoTM, CoTM_R macro-F1 vs tm_compare.csv: all 80 cells OK.

Individual claims:

| # | Location | Paper | Data | Status |
|---|---|---|---|---|
| 1 | Abstract, l.28; l.412 | RvFTM most accurate TM on 19 of 20 | RvFTM >= all five non RvFTM TMs on 19 (loses Malaria to CoTM_R) | OK |
| 2 | Abstract, l.285 | mean gain over FPTM 7.6% | 7.643 | OK |
| 3 | Abstract, l.352 | 9.4x less than TM_R | geomean ratio 9.350 | OK (but see M1) |
| 4 | Abstract, l.352 | 19.4x less than CoTM_R | 19.384 | OK (but see M1) |
| 5 | l.276 | RvFTM or RvFTM-H best on 13 | 2 + 11 = 13 | OK |
| 6 | l.276 | CoTM_R exceeds RvFTM by 0.18% on Malaria | 82.40 - 82.22 = 0.18 | OK |
| 7 | l.276 | mean ranks 1.95, 2.05, 2.80 | 1.95, 2.05, 2.80 | OK |
| 8 | l.271 | FPTM mean rank 5.22 | 5.225 | Rounding inconsistent (others rounded up) |
| 9 | l.285 | 20/20 wins, p = 1.9e-6 | 20/0/0, p = 1.907e-6 | OK |
| 10 | l.285 | max gain 33.0% on GTSRB | 32.963, gtsrb | OK |
| 11 | l.285 | TM_R over TM 5.2%; CoTM_R over CoTM 6.8% | 5.189; 6.772 | OK |
| 12 | l.287 | RvFTM over TM_R 15.0% on 20; over CoTM_R 6.3% on 19 | 15.027, 20 wins; 6.327, 19 wins | OK |
| 13 | l.287 | best Rv over best CoTM 7.3%, over best TM 15.7% | 7.303; 15.713 | OK (oracle selection, see M4) |
| 14 | l.289 | Ridge: 17 wins, 4.9%, p = 3.2e-4 | 17, 4.873, 3.22e-4 | OK |
| 15 | l.289 | LogReg: 14/6, 0.15%, p = 0.41 | 14/6, 0.153, 0.409 | OK |
| 16 | l.289 | LogReg leads on Fruits, Pets, CUB and 3 of 4 smallest sets | leads on Fruits, Mtile, Sign, Pets, CUB, Weather; smallest 4 = Weather, Mtile, Carbon, Sign | OK |
| 17 | l.289 | all models below 15% on Pets and CUB | max 13.74 | OK |
| 18 | l.291 | macro-F1 65.7, 65.4, 67.7, 60.8, 56.5 | 65.70*, 65.39*, 67.67, 60.81, 56.45 (*over 19 sets, others over 20) | MISMATCH in basis (see M6) |
| 19 | l.291 | TM ordering by F1 matches accuracy ordering | it does not (RvFTM/RvFTM-H and CoTM/TM_R swap) | MISMATCH |
| 20 | l.312 | RvFTM std 0.76% to 2.27% | 0.763 to 2.269 | OK |
| 21 | l.312 | 11 of 12 paired runs, p = 3.4e-3 | 11, 3.418e-3 | OK (independence issue, see M11) |
| 22 | l.352 | 1.7x less than LogReg_R | 1.735 | OK |
| 23 | l.352 | FPTM and Ridge 7.6% and 4.9% less accurate | 7.643, 4.873 | OK |
| 24 | l.176 | reservoir plus thresholds 27.9 KB | 28,544 B = 27.875 KiB | OK |
| 25 | l.361 | 17 sets with 10.6 to 17.0 literals per clause | 10.59 (FER) to 17.03 (Weather) | OK |
| 26 | l.361 | three larger sets; majority 71% and 67% | Mtile 187.8, CUB 127.3, HAM 42.4; majority class predictors at 71.16% and 67.57% | OK |
| 27 | l.361 | CUB: 5.1 M literals, more memory than CoTM_R | 5,067,131; 10,002 vs 3,879 KB | OK |
| 28 | l.361 | CUB about 40 training images per class | 7,371 / 199 = 37.0 | Approximate, write "about 37" |
| 29 | l.127, l.133, l.135 | 1568 states, 4704 bits, 6144 pixel bits, 10,848 total | mem.json bits | OK |
| 30 | l.399 | Fashion-MNIST reservoir 1152 states | 32 x 6 x 6 = 1152; 3456 bits | OK |
| 31 | Table 2 | val = 10% of train split | consistent for all 20 sets | OK |
| 32 | l.370 | 89.70% at 35.9 k literals; FPTM 89.69% at 120.6 k | not in supplied data | UNVERIFIABLE |
| 33 | Table 4 | seed means and std | only RvFTM std range in stats.json | PARTLY UNVERIFIABLE |
| 34 | l.285 | "largest gains" domain list | for RvFTM, Pavement ranks 7th (9.8%) below Sign digits 11.0% and Malaria 10.5% | MISMATCH (minor) |

RECOMMENDATION: major revision
