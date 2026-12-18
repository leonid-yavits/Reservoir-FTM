# Review round 2: RvFTM manuscript (Results in Engineering)

CONFIDENTIAL. Reviewer log, written incrementally. Offline review, local files only.

Note: target venue changed from FGCS (round 1) to Results in Engineering. Round 1 issue M8 (edge systems fit of FGCS) is reassessed for the new venue.

## Part 1. Status of round 1 issues

### Major issues

- **M1 (dense vs sparse memory). Largely resolved.** The 9.4x and 19.4x claims are gone from the abstract and conclusion. Section 6.4 and Table 7 report TM_R and CoTM_R in the sparse format, and Table 6 and Fig. 5 label the dense format. Remaining: (a) the sparse comparison covers only the matched budget subset (running, accepted). (b) Only geometric means are given ("about the same", "1.3x"). The per dataset ratio spans 0.14x to 3.2x for TM_R and 0.27x to 2.1x for CoTM_R (budget_check.csv, mem.json). On Magnetic tile RvFTM needs 470 KB versus 64 KB for TM_R and 127 KB for CoTM_R. State the range. (c) The 1.7x memory advantage over LogReg_R is also a geometric mean. RvFTM is larger than LogReg_R on Magnetic tile (3.4x) and CUB birds (2.7x). The ratio spans 0.29x to 2.9x. State this next to the 1.7x claim.
- **M2 (budgets, under training). Partially resolved.** Section 6.4 adds a matched clause budget TM_R and a 15 epoch CoTM_R. Remaining: (a) Table 3, the abstract ("most accurate Tsetlin machine on 19 of the 20 sets") and the conclusion still rest on the 5 epoch CoTM. On the seven sets with 15 epoch CoTM_R, the RvFTM advantage drops from 6.1% (5 epochs, same seven sets, my computation from Table 3) to 2.3%, and RvFTM ties CoTM_R on Face mask and Weather. Under training thus explains about two thirds of the CoTM gap on these sets. (b) The 15 epoch CoTM_R still peaks at epoch 13 to 15 on 4 of 7 sets (Sign digits 15, Face mask 14, Weather 14, HAM10000 13), so it may still be improving. (c) The published CoTM Fashion-MNIST setting (89.66%) is still not reproduced (own CoTM 85.69%). (d) T and s remain untuned for all TMs. Once budget_check.csv is complete, replace the CoTM and TM_R columns of Table 3 with the longer and matched runs, or report both, and qualify the "19 of 20" claim accordingly.
- **M3 (weak pixel FPTM baseline). Resolved by rewording.** The abstract and conclusion now say "over the same machine on thermometer coded pixels". The unsupported sentence "these techniques apply to its readout as well" is removed. Remaining (not blocking): Table 8 still shows the published FPTM with convolutional booleanization at 93.19% with 20 clauses per class and polarity, 3.2% above RvFTM with 10x fewer clauses. A practitioner will ask which front end to use. One sentence on why the reservoir front end is preferable (for example, one fixed setting across 20 domains, or fewer input bits) would help, without defensive tone.
- **M4 (test data used for selection). Resolved.** Table S5 now has a validation column, and the chosen configuration has the highest validation accuracy (90.75%, fmnist_stage1.csv). RvFTM_V selects by validation accuracy (stats.json: H on 14 sets, mean 71.77%). The oracle "best of" numbers (7.3%, 15.7%) are replaced by the validation selected 7.1% and 15.5%.
- **M5 (validation leakage on GTSRB and Fruits-360). Unresolved.** The test split of GTSRB is drawn by track, but the validation split is still a random 10% of the training split (main.tex l.185, Supplementary S1). The gaps persist: GTSRB RvFTM validation 99.09% versus test 88.45%, FPTM 77.84% versus 55.49%, Fruits-360 TM_R 84.80% versus 40.08%. Epoch and regularization selection on these sets thus still optimize on near copies of training images. The official GTSRB test set is still unused, and no reason is given. Draw validation by track and by object, or state the selection consequence plainly in the supplementary.
- **M6 (equivalence claim, macro-F1). Partially resolved.** The abstract now says "statistically indistinguishable", Holm p=0.82 is reported, the macro-F1 means are on a common 19 set basis, and the false ordering sentence is removed. Remaining: (a) l.291 "The FPTM readout thus reaches the accuracy of a trained real valued readout" and l.456 "the FPTM reaches the accuracy of logistic regression" are equivalence claims that a non significant test does not support. Replace with "is statistically indistinguishable from" or add an equivalence test (TOST) with a stated margin. (b) The FPTM family macro-F1 on Fashion-MNIST is still missing (n/a in Table S3). The predictions exist, so this is a post processing step.
- **M7 (imbalanced sets). Largely resolved.** Macro-F1 now appears in the main paper (Table 4) with an explicit paragraph on the Magnetic tile majority class predictors. Remaining (minor): l.287 lists Magnetic tile among the five largest gains, where the baseline is a majority class predictor. A pointer to the macro-F1 paragraph would close this. HAM10000 macro-F1 is below 38% for every model, which the text does not mention.
- **M8 (edge systems significance). Not applicable.** The venue is now Results in Engineering, and model memory only (no operation counts, latency or energy) is a fixed author decision. Not counted. Training time per epoch is added (0.77x of the FPTM, geometric mean, faster on all sets, stats.json).
- **M9 (novelty, reservoir framing). Partially resolved.** The defensive "no recurrence" sentence is rephrased (l.127). The tanh ablation is kept out by the author's choice (not counted). Remaining: the analysis of why the reservoir helps rests on one unsupported sentence (l.287, see new issue N3) and on four Fashion-MNIST configurations (Table S5). For Results in Engineering this is acceptable.
- **M10 (literal budget versus clause size). Partially resolved.** L and the include limit are now defined (l.143). The text says a single update can push several automata past the include limit. That does not obviously explain a mean of 187.8 literals per clause on Magnetic tile and 127.3 on CUB birds, 12x and 8x the budget of 16. Give the clause size distribution (median and maximum) for these sets, or state which feedback type grows the clauses beyond L.
- **M11 (statistical design). Partially resolved.** The Friedman test and Holm corrected Wilcoxon tests are added. Seeds now cover 10 datasets for the FPTM family, and the per dataset Wilcoxon on means (p=2.0e-3) replaces the dependent paired run test. Remaining: baselines are still single seed. The rule that selects the 10 multiseed datasets is not stated. No critical difference diagram. Acceptable for this venue if the selection rule is stated.

### Minor issues (round 1)

1. Clause wording. **Resolved.** n is per class and polarity throughout, n_v and N_c are separate symbols (Table 1, l.137, Fig. 4, Table 8).
2. s versus S. **Partially resolved.** l.143 now defines S and states s = d/S. The relation must be checked against the FPTM reference implementation. It implies s = 23.5 for the reservoir bits (d = 4704), versus s = 10 for the vanilla TM. Confirm that this is intended.
3. Exceptions to the fixed setting. **Resolved** (l.226).
4. KB definition. **Resolved** (l.154, 1 KB = 1024 bytes).
5. Mean rank rounding. **Resolved** (5.23, consistent half up rounding).
6. CUB-200-2011 distribution. **Partially resolved.** Renamed "CUB birds" and described as a 199 class, 9,417 image distribution. "About 37 images per class" is corrected. The source of this distribution is still not given.
7. HAM10000 subset. **Unresolved.** The 5,008 image subset still has no stated selection rule.
8. Sources of Face mask, Pavement types, Animals (6), Carbon defects. **Partially resolved.** Class lists added. No URL, version or license.
9. "Largest gains" list. **Resolved** (l.287 now names GTSRB, EuroSAT, Magnetic tile, PlantVillage and Sign digits, which matches stats.json). See new issue N3 on the explanation that follows.
10. Seed sentence. **Resolved** (l.336).
11. "No multiplications". **Resolved** (l.291 now says "the FPTM readout").
12. CPU. **Partially resolved.** Clock, cores and memory are given. The processor model is still missing.
13. Table 8 budgets. **Partially resolved.** Clause counts are given. Model memory of the RvFTM entries (120 KB and 123 KB, Table 6) is not, although it is available.
14. Fig. 4 values. **Partially verifiable.** The 200 clause points match Table S4 and Table 3 (FPTM 88.74% at 47.5 thousand, RvFTM 90.02% at 48.7 thousand, RvFTM-H 90.84% at 50.2 thousand literals). The 20 and 512 clause points (89.70% at 35.9 thousand, 89.69% at 120.6 thousand) are still not in the supplied data. RvFTM-H again shows the same 90.84% at 200 and 512 clauses. Confirm.
15. Ridge standardization. **Resolved** (l.156).
16. Optical claim. **Partially resolved.** l.458 now keeps thresholds and clauses in digital logic. See new issue N4 on tanh.
17. References. **Partially resolved.** jaeger2001esn (GMD Report 148) and wah2011cub (CNS-TR-2011-001) are complete. parkhi2012pets still lacks pages. CTM, CoTM, TM Composites and FPTM are still cited as arXiv preprints. The published accuracies (89.56, 89.66, 92.5, 93.0, 93.19, 94.68, 88.70, 89.13) were again NOT verified here, because this review ran offline. Verify them against the sources before submission.
18. Data availability. **Not counted** (fixed author decision).

### Style items (round 1)

- Supplementary "--" for missing entries. **Resolved** (now "n/a").
- Long sentences at l.28, l.287, l.412 (old numbering). **Resolved.** New long sentences listed in Part 3.
- "Absolute differences" statement. **Resolved** (l.232).
- Limitations paragraph ("Scope ... future work"). **Resolved** (removed).
- Defensive phrasing at old l.129, l.176, l.399, l.361. **Mostly resolved.** l.127 and l.452 retain a mild defensive tone (see Part 3).
- Prior work described once. **Partially resolved.** The per method descriptions left the introduction. l.44 still describes the TM (repeated at l.65) and cites the four TM variants. l.46 still describes reservoir computing with the same citations as l.75. l.458 re-cites physical reservoirs and TM hardware.
- Judgmental remarks (old l.28, l.46, l.48). **Resolved.**
- Accuracy and KB defined at first use. **Resolved** (l.67, l.154).
- "9.4x less". **Resolved** (claim removed from abstract and conclusion).

## Part 2. Referee review of the revision

### Summary assessment

The revision is substantially better. Selection on test data is removed, the statistics now use a Friedman test with Holm corrected Wilcoxon tests, the macro-F1 analysis sits in the main paper, and the dense memory headline is replaced by a like for like sparse comparison. All tables I checked reproduce the data files exactly. The main claims (reservoir lifts every TM type; RvFTM is the strongest TM readout; RvFTM is statistically indistinguishable from logistic regression on the same bits at a smaller geometric mean memory) are supported, with the qualifications below. The paper fits Results in Engineering: a broad, reproducible empirical study with a clear engineering message.

### New and remaining issues (ordered by importance)

**N1. Headline TM claim rests on the 5 epoch CoTM (must fix once budget_check.csv is complete).** The abstract and conclusion state that RvFTM is "the most accurate Tsetlin machine on 19 of the 20 sets", and Table 3 and l.289 report a 6.3% advantage over CoTM_R. Table 7 shows that with 15 epochs CoTM_R ties RvFTM on Face mask (95.60%) and Weather (87.05%) and comes within 0.24% on Sign digits (83.13% vs 83.37%). On the same seven sets the gap falls from 6.1% to 2.3%. The paper must state which CoTM numbers the headline uses, and the abstract count must reflect the final 15 epoch runs (ties are not wins). Ideally Table 3 uses the 15 epoch CoTM and matched budget TM throughout, so that no main result rests on a baseline the paper itself shows to be under trained.

**N2. The third Discussion observation contradicts Section 6.4.** l.456: "the FPTM keeps the model small, because its memory follows the complexity of the learned rules rather than the input width." Section 6.4 shows that in the sparse format the memory of all three TMs follows the included literals, and TM_R is about as small as RvFTM. The property belongs to the sparse format, not to the FPTM. l.145 ("Most clauses include few literals, so the model is sparse") also sits uneasily with 187.8 literals per clause on Magnetic tile, 127.3 on CUB birds, and about 90 on Fashion-MNIST with 20 clauses per class and polarity (35.9 thousand literals over 400 clauses, Fig. 4). Rephrase the observation to what the data show: at matched memory format, RvFTM is the most accurate TM.

**N3. Unsupported mechanism sentence (l.287).** "The pooled random filters encode such structure in a form that short clauses capture." No experiment tests this. Magnetic tile, one of the five sets named, has the longest clauses in the study (187.8 literals on average). Remove the sentence or support it, for example with the literals per clause of RvFTM versus the FPTM on these five sets.

**N4. The physical realization paragraph omits tanh (l.458).** "The reservoir is fixed, and its convolution and pooling are linear operations." Eq. (1) contains tanh between them. Without the tanh ablation in the paper (author choice, accepted), the reader cannot tell how the nonlinearity is realized. State it precisely, for example "The reservoir is a fixed filter bank, a fixed pointwise nonlinearity and pooling", and cite a physical realization that covers a nonlinearity, or keep the sentence to what Eq. (1) contains.

**N5. Equivalence wording (l.291, l.456).** See M6. "Reaches the accuracy of" implies equivalence. Use "is statistically indistinguishable from" consistently, as in the abstract and conclusion.

**N6. Ranges behind the geometric mean memory ratios.** See M1. Give the per dataset range next to 1.7x (LogReg_R, 0.29x to 2.9x), "about the same" (TM_R sparse, 0.14x to 3.2x) and 1.3x (CoTM_R sparse, 0.27x to 2.1x). Without the ranges, "comparable memory" (l.423, l.463) reads stronger than the data.

**N7. Validation leakage on GTSRB and Fruits-360.** See M5. Still unresolved and the main remaining methodological issue.

**N8. Matched budget section, details.** (a) TM_R with the matched budget uses T = 50 (budget_check.csv), which the caption of Table 7 does not state. (b) l.423 "RvFTM exceeds CoTM_R on 5 of 7 datasets, ties on 2, by 2.3% on average" is hard to parse. Split it, and state that 2.3% is the mean over all seven sets including the ties. (c) Macro-F1 strengthens this section and is in budget_check.csv: on Magnetic tile the 15 epoch CoTM_R reaches 41.8% macro-F1 versus 77.1% for RvFTM. Consider adding a macro-F1 column.

**N9. "At no training cost" (l.456).** The reservoir adds a forward pass and threshold fitting. The measured effect is a shorter training epoch (0.77x). Write "without training the reservoir" or cite the 0.77x.

**N10. Training time claim (l.376).** "0.77x ... on average" is a geometric mean (stats.json). Say so, and state whether the reservoir pass and threshold fitting are included in the epoch time.

**N11. Class count remark (l.291).** "LogReg_R leads on Fruits-360, Oxford-IIIT Pet and CUB birds, which have 37 to 199 classes" suggests that class count explains the lead, yet RvFTM leads on PlantVillage (38 classes) and GTSRB (43 classes). Drop the class count clause or qualify it.

**N12. Supplementary carries the old journal.** supplementary.tex sets \journal{Future Generation Computer Systems}, and supplementary.pdf prints "Preprint submitted to Future Generation Computer Systems". Change to Results in Engineering.

**N13. Multiseed dataset selection.** State the rule that selected the 10 datasets of Table 5.

**N14. Table S3, Fashion-MNIST row.** LogReg_R is bold as the best model although three models have no value. Remove the bold or fill the missing values (see M6).

### Numerical spot checks (paper vs data files)

Bulk checks:
- Table 3, all 180 accuracy cells vs image_comparison.csv: all match. Nine cells differ by 0.01 in the last digit (for example Fruits-360 RvFTM-H 93.57 vs 93.56, Sign digits TM 56.24 vs 56.23). The raw values in tm_compare.csv end in 5 (0.56235, 0.86675, 0.78125, ...), and the paper rounds half up, the CSV rounds the binary float. Not an error. Fruits-360 RvFTM-H could not be traced to a raw file.
- Table 3 mean and mean rank rows: recomputed from the table, all match.
- Table 6, all 180 memory cells and the geometric mean row vs mem.json: all match.
- Table 7, all 54 filled cells vs budget_check.csv, fptm_newimg.csv and mem.json, with sparse and dense memory recomputed from the formulas of Table 1: all match.
- Table 5, all 30 mean and standard deviation cells vs fptm_newimg.csv plus multiseed_fptm.csv: all match (Sign digits FPTM 74.165 rounds to 74.17).
- Table S3, the 80 TM and CoTM macro-F1 cells vs tm_compare.csv: all match. Mean row (19 sets) recomputed: all match.
- Table S4, all 60 literal counts vs mem.json: all match.
- Table S5, all 4 validation and test values vs fmnist_stage1.csv: all match.

Individual claims:

| # | Location | Paper | Data | Status |
|---|---|---|---|---|
| 1 | Abstract, l.278 | most accurate TM on 19 of 20 | stats.json best TM counts: RvFTM 8 + RvFTM-H 11 | OK (5 epoch CoTM, see N1) |
| 2 | Abstract, l.287 | mean gain over FPTM 7.6% | 7.643 | OK |
| 3 | Abstract, l.376 | 1.7x less memory than LogReg_R | geomean 1.735 | OK (range 0.29x to 2.9x, see N6) |
| 4 | l.278 | Friedman p = 2.5e-23 | 2.53e-23 | OK |
| 5 | l.278 | RvFTM_V selects H on 14, mean 71.77% | 14, 71.771 | OK |
| 6 | l.287 | 20 of 20, Holm p = 1.5e-5, max 33.0% GTSRB | 20/0/0, 1.526e-5, 32.963 gtsrb | OK |
| 7 | l.287 | TM_R over TM 5.2%, CoTM_R over CoTM 6.8% | 5.189, 6.772 | OK |
| 8 | l.289 | over TM_R 20 sets 15.0%, over CoTM_R 19 sets 6.3%, Holm 1.5e-5 | 15.027, 6.327, both 1.526e-5 | OK |
| 9 | l.289 | RvFTM_V over best CoTM 7.1%, best TM 15.5% | 7.083, 15.493 | OK |
| 10 | l.291 | Ridge 17 sets, 4.9%, Holm p = 9.7e-4 | 17, 4.873, 9.67e-4 | OK |
| 11 | l.291 | LogReg 14/6, 0.15%, Holm p = 0.82 | 14/6, 0.153, 0.818 | OK |
| 12 | l.291 | LogReg leads on 3 of 4 smallest training sets | Weather, Mtile, Sign yes, Carbon no | OK |
| 13 | l.293 | F1 over CoTM_R 10.8%, over FPTM 10.7%, LogReg +0.9%, 11 of 19, p = 0.95 | 10.84, 10.67, 0.867, 11, 0.953 | OK |
| 14 | l.293 | Mtile majority predictors 71.16%, F1 13.9% to 17.0%; RvFTM 88.02%, 77.1% | 71.161, 13.86 to 16.99; 88.015, 77.05 | OK |
| 15 | l.336 | 10 of 10, 6.5%, p = 2.0e-3, std 0.06% to 2.27%, 29 of 30, Carbon exception | 10, 6.483, 1.95e-3, 0.058 to 2.269, 29/30, Carbon only | OK |
| 16 | l.376 | epoch time 0.77x, faster on 20 | geomean 0.772, 20 | OK (say geometric mean, N10) |
| 17 | l.385 | 17 sets with 10.6 to 17.0 literals per clause | 10.59 (FER) to 17.03 (Weather) | OK |
| 18 | l.385 | CUB 37 images per class, 5.1 M literals > dense CoTM_R | 7371/199 = 37.0; 5,067,131; 10,002 vs 3,879 KB | OK |
| 19 | l.423 | TM_R matched: 8 of 8, 11.3% | 8/8, 11.312 | OK |
| 20 | l.423 | CoTM_R 15 ep: 5 of 7, 2 ties, 2.3% | 5 wins, 2 ties, 2.305 | OK |
| 21 | l.423 | sparse TM_R about the same, CoTM_R 1.3x (geomean) | 0.995 (0.14 to 3.20); 1.306 (0.27 to 2.11) | OK (ranges, N6) |
| 22 | l.178 | reservoir plus thresholds 27.9 KB | 28,544 B = 27.875 KB | OK |
| 23 | Table S5 | selected config has highest validation | 90.75 > 89.22, 89.17, 89.10 | OK |
| 24 | l.463 | conclusion: 11.3% at comparable memory | as 19 and 21 | OK (wording, N6) |
| 25 | Fig. 4 | 200 clause points | Table 3 and Table S4 | OK; 20 and 512 clause points unverifiable |

No numerical mismatch was found.

## Part 3. House style

- Em/en dashes in sentences: none in main.tex or supplementary.tex ("--" only in TikZ paths). Fig. 2 legend uses a minus sign ("RvFTM − FPTM"), which is a math operator. OK.
- Hyphens: only in proper names (Fuzzy-Pattern, Fashion-MNIST, RvFTM-H, Oxford-IIIT, Fruits-360, FER-2013, macro-F1, Bar-Ilan). OK.
- Semicolons: none in text. One in Table S1, row "Pixel booleanization" ("(32x32x3 sets);"). Replace with a period or a line break.
- Long sentences (27 words or more): l.53 (31 words, contribution 2), l.376 (30, training time), l.463 (29, conclusion), l.232 (two sentences of 27), l.336 (27). Split l.53, l.376 and l.463.
- "pp" or "percentage points": none. Differences are in % and declared absolute (l.232). OK.
- Limitations section: none. "Future work will realize the fixed reservoir in optics" (l.463) is a forward statement, not a limitation. OK.
- Defensive or apologetic tone: mild at l.127 ("It is a fixed random high dimensional map followed by a trained readout, which is the defining structure of reservoir computing") and at l.452 ("The published TM results use convolutional clause evaluation, image transforms, a convolutional booleanization or data augmentation. RvFTM uses a uniform setting across 20 datasets."). Both justify rather than state. Suggest l.127: "The reservoir is feed forward and maps each image in a single pass." and l.452: "RvFTM uses one setting for all 20 datasets, without augmentation." l.385 volunteers that RvFTM on CUB birds exceeds the dense CoTM_R. It is factual and supports the reader, but the author may prefer to state only the clause size observation.
- References in abstract or contributions: none. OK.
- "extends", "building on", "following [X]", "closest to": none ("In the following" at l.67 is not of that form). OK.
- Prior work described once, in Background: partially. Intro l.44 and l.46 repeat the TM and reservoir computing descriptions of l.65 and l.75. l.458 re-cites [10, 13] and [2]. Reduce the introduction to the problem statement and cite each work's description only in Section 2.
- Judgmental remarks on prior work: none. OK.
- Metrics defined at first use: accuracy (l.67), KB (l.154), macro-F1, F1, rank and mean rank (l.232), model memory (l.154), sparse and dense format (l.156). OK. Precision and recall are not defined, which is acceptable for this readership.
- AI statement: exactly "AI was used in preparation of this work." OK.
- Colors: all 21 pages of main.pdf and 6 pages of supplementary.pdf rendered and scanned. No chromatic pixels. hyperref uses hidelinks. OK.
- "??", TBD, TODO: none in either PDF. OK.
- Journal name: main.pdf says Results in Engineering. supplementary.pdf still says Future Generation Computer Systems (N12).

## Part 4. Recommendation

Round 1 status: resolved M3, M4 and minor 1, 3, 4, 5, 9, 10, 11, 15. Largely resolved M1 and M7. Partially resolved M2, M6, M9, M10, M11. Unresolved M5. M8 and minor 18 not counted (venue change and fixed author decisions). All numbers checked against the data files match.

Required before acceptance:
1. N1/M2: base the "19 of 20" claim, Table 3 and the CoTM gap on the final 15 epoch CoTM_R and matched budget TM_R, or state plainly which runs they use. Count ties as ties.
2. M5/N7: draw the GTSRB validation split by track and the Fruits-360 validation split by object, and re-run model selection on these two sets.
3. N2, N3, N4, N5: correct the Discussion memory observation, remove or support the "short clauses" mechanism, describe the reservoir including tanh in l.458, and use "statistically indistinguishable" consistently.
4. N6: give per dataset ranges next to every geometric mean memory ratio.
5. N12: correct the journal name in the supplementary.
6. Verify all published accuracies and references against the sources (offline review could not).

Optional: Fashion-MNIST macro-F1 for the FPTM family, HAM10000 subset rule, dataset URLs, processor model, multiseed selection rule, prior work repetition in the introduction, long sentences.

RECOMMENDATION: minor revision
