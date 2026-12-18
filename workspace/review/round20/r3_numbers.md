# Round 20 numbers audit log (r3_numbers)
Setup: scripts in /tmp/r20num (load.py + check scripts). Selection rules as instructed. Linear: highest val_acc over linear.csv then linear_ext.csv, first occurrence kept on ties.
Note: fptm.csv has no macro-F1 column, so FPTM/RvFTM/RvFTM-H macro-F1 (Table S3, Table 5) cannot be verified from the assigned CSVs.

## Check 1: Table 3 (tab:acc), 180 cells, means, ranks, Friedman
- All 180 cells reproduce. 5 cells sit on exact .xx5 halves (Brain MRI CoTM_R 95.525, Crack CoTM 96.625, GTSRB RvFTM-H 82.405, Weather RvFTM-H 88.095, FER TM_R 37.935); paper rounds half up consistently. OK.
- Mean row: all match except FPTM: exact mean of rounded cells = 65.2955 -> 65.30 with the half-up rule used for the cells; paper 65.29 (float/half-even artefact). Minor.
- Mean ranks reproduce (FPTM 5.725 -> 5.73). Friedman p = 7.10e-23 reproduces.
- Bold marks correct.

## Check 2: Section 6.1 accuracy text claims (all recomputed from Table 3 cells, rounded half up)
- 19/20 (best of 7 TMs), 12/20 (best of 9), CUB +0.22, RvFTM alone > 5 baselines 16, RvFTM_V selects H on 15, mean 73.54: all reproduce.
- Reservoir vs pixels: 20/20 wins, mean 7.14 -> 7.1, max 25.24 GTSRB, top five order GTSRB, Mtile, EuroSAT, Pavements, PlantVillage, Holm 1.5e-5: reproduce.
- TM_R>TM 18, +4.93 -> 4.9, p 4.8e-5; CoTM_R>CoTM 19, +6.79 -> 6.8, p 3.8e-6: reproduce.
- RvFTM vs TM_R 20/20, +16.10; vs CoTM_R 16, +2.71, Holm 2.8e-3; V vs best CoTM 3.81, vs best TM 17.09: reproduce.
- RvFTM vs Ridge_S: 13 wins, 1 tie, +2.54, Holm 0.058; vs LogReg_R 14/6, +1.23, CI [0.30, 2.17] -> "0.3 to 2.2", Wilcoxon 0.019, Holm 0.058: reproduce.
- Holm family = 8 comparisons incl. RvFTM-H (raw p 0.024). OK as stated.
- Seed variability: 58/60 pairs, SD 0.02..1.55, median 0.54, only Pets gain<=max SD, per-seed 18/19/19: reproduce.

## Check 3: Supplementary S7 (mean ± SD, 120 entries), S2 (regularization, 40 entries), S3/Table 5 (macro-F1)
- S7: all 120 mean/SD pairs reproduce (sample SD, ddof=1).
- S2: all 40 selected alpha / C triplets reproduce with "highest val, first evaluated kept".
- S3: all TM/CoTM/linear cells (120) reproduce. FPTM-family F1 cells not verifiable (no F1 column in fptm.csv); taken from paper.
- S3/Table 5 means: TM_R exact mean 52.465, CoTM exact 56.225; paper 52.46 and 56.22, whereas the cells use half up. Same artefact as FPTM 65.2955 -> 65.29 in Table 3. Minor rounding inconsistency.
- Mean ranks, bold marks, F1 text claims (+3.5 vs CoTM_R, +10.0 vs FPTM, +1.7 vs LogReg, 15/20, p 8.3e-3) reproduce (given the paper FPTM-family F1 cells).
- Mtile macro-F1 range 14.7..21.3: TM 14.73, CoTM 20.70 verified; FPTM 21.26 from paper only.

## Check 4: Table 4/6 memory (tab:mem, tab:int8, tab:memformula) and Section 6.3 text
- All 180 KB cells of Table 6 reproduce from the Table 2 formulas with seed-mean literal counts; bold marks correct; geometric means reproduce.
- 39.9 KB (39.875), 21.5 KB, 18.4 KB (18.375), 8 bit 10.0 KB (9.97): reproduce.
- RvFTM 49..2,167 KB; <=64 KB on 4, <=128 KB on 14, <=256 KB on 16; 18/20 fit 1 MB with max-seed model; Fruits-360 seed 1 = 1,181 KB; 5.4/320 = 1.7% <2%: reproduce.
- Table 7 (int8) geo means 69/77/97/1468/1163/2951/2322/23/60 reproduce; RvFTM8 <=128 KB on 15; LogReg8 < RvFTM8 on 19; sparse geo TM/TM_R/CoTM/CoTM_R 288/201/417/205; Pareto front {FPTM, Ridge_S, RvFTM, RvFTM-H}: reproduce.

## Check 5: Table 8 (tab:budget) and Section 6.4 text
- All 160 cells reproduce (acc to 0.01, KB to integer).
- RvFTM > TM_R^2n on 20/20, +14.06 -> 14.1; sparse ratio TM_R^2n/RvFTM geo 2.74 (1.057..10.63) -> "2.7x (1.06x..10.6x)"; CoTM_R 1.72 (0.798..2.67) -> "1.7x (0.80x..2.7x)"; 8 bit CoTM_R/RvFTM 1.306 -> 1.31x, CoTM_R smaller on 6: reproduce.
- "RvFTM highest mean acc and smallest geo memory among Table 8 TMs": 72.43 vs 58.37/69.73; 120 vs 327/205 KB. Correct.

## Check 6: Table S8 (conv CoTM), Table S9 (edge FPTM) and their text paragraphs
- S8: all 80 seed-1 cells and bold marks reproduce (half up: Mtile FPTM 72.285 -> 72.29, Brain MRI RvFTM-H 95.805 -> 95.81, Crack RvFTM 98.175 -> 98.18; note results_E100.txt prints 72.28/95.80/98.17, so the seed-1 values differ by 0.01 between S8/S9 and the raw summary; acceptable but rounding rule should be stated once).
- S8 mean row: RvFTM-H exact 73.5055 -> 73.51 under half up; paper 73.50. Minor. Text: +2.3 vs FPTM, RvFTM 16 wins +4.93 p 0.012, RvFTM-H 17 wins +6.00 p 4.2e-3, conv best only on Carbon and Malaria: reproduce.
- S9: all 100 cells and bold marks reproduce. Bits 4,050 and 1,014 reproduce (d column, and 15x15x2x3x3 / 13x13x2x1x3). Fashion-MNIST edge runs use c200 (consistent with FPTM settings).
- S9 means 65.18 / 67.16 / 71.38 / 72.44 reproduce; RvFTM-H 73.5055 -> paper 73.50 (same half-up issue).
- Text: edge +1.98 -> 2.0 vs FPTM; RvFTM > edge on 17, +5.28 -> 5.3, p 1.43e-3; RvFTM-H > edge+pixel on 14, +2.12 -> 2.1, p 0.097; edge > RvFTM only on Mtile, Malaria, GTSRB: all reproduce.
- NOT REPORTED in text (selective comparison): RvFTM vs edge+pixel is +1.05 mean, 14/20 wins, Wilcoxon p = 0.091 (n.s.); edge+pixel beats BOTH RvFTM and RvFTM-H on 5 datasets (Fashion-MNIST, Intel scenes, Malaria, GTSRB, Weather). The paragraph reports RvFTM vs edge (pixel-free) and RvFTM-H vs edge+pixel only. Fix: add the RvFTM vs edge+pixel figure and name the 5 datasets where edge+pixel is best, or justify the pairing.
- Also: the edge+pixel model has no reservoir; its memory is not reported. If memory is a headline, report it (Sobel kernels are free; 1,350 x 3 thresholds = 15.8 KB vs 39.9 KB for the reservoir + thresholds).

## Check 7: Table 9 (published) and Fig. sweep text
- RvFTM peak (mean of best_test_any_epoch) 90.457 -> 90.46, RvFTM-H 91.123 -> 91.12: reproduce. 90.11/90.77 reproduce.
- 3.3% and 5.6% below RvFTM: 3.32 and 5.57 reproduce.
- "other published TM results exceed RvFTM by 1.0% to 4.2%": minimum 1.04 (CTM peak vs RvFTM peak) OK. Maximum 4.2 only arises if FPTM 94.68 is compared with the RvFTM PEAK (94.68-90.46=4.22). Table 9 does not label that entry as peak; under the stated rule it compares with 90.11 -> 4.57. Also Drop Clause 92.5 is called "peak" in Sec. 2.1 but not labelled peak in Table 9. Fix: label the 94.68 and 92.5 entries as peak in Table 9 (if the source reports peak), or change the range to "1.0% to 4.6%".
- Sweep: RvFTM c20 89.64 @ 36,575 literals (36.6k), FPTM c200 89.48 @ 49,266 (49.3k), FPTM c512 89.27 @ 121,879 (121.9k): reproduce. c20 model memory 100.6 KB -> 101 KB reproduces.

## Check 8: Table S4, Table S6-derived text, misc. arithmetic
- S4: all 140 cells reproduce (seed-mean literals, d, literals/(nK)). Text: 22.1..37.2 literals/clause (excl. CUB), CUB 53.7, 1.07M literals (1.1 million), ~37 train images/class: reproduce.
- From S6 values: epoch ratio geo 0.756 -> 0.76x, faster on 19, median epoch 4.0 s (0.4..69.0), reservoir max 90.4 s, inference median 12.65 -> 12.7 us (1.0..2,037): reproduce. Reservoir per image 0.53..1.02 ms (Sign digits 2.1 s/2,062 images = 1.02 ms, within the 0.1 s rounding of S6); "0.53 to 1.00 ms" acceptable. Dominates on 19 (CUB 2,037 us > ~1 ms): consistent.
- Arithmetic: 588 B / 768 B / 3,072 B; 1.88M input MAC; 2.35M recurrent MAC (28 steps x 82 neighbour blocks x 1,024); 4.2M total; 25,088 tanh; 2,400/3,072/32 parameters; working memory 5,548 B = 5.4 KB; 10,848 hybrid bits; 3,136/3,456 Fashion-MNIST bits: all correct.
- Hyperparameters in CSVs (clauses, T, s, epochs, c200/c20/c512, conv CoTM patch 10) match Table S1 and the text.
- Not verifiable from the assigned CSVs: FPTM-family macro-F1 (S3), Table 1 split sizes, S5 sweep values, S6 timing values, state-convergence ratios (0.1/0.02), 8 bit bit-flip rates (0.9%, 0.7..2.7%), Magnetic tile 71% majority class, "more literals at epochs 2-3 on 19 datasets".

# FINAL VERDICT (numbers audit)
Overall: ~1,200 numbers recomputed; every table cell and every text statistic that the CSVs support reproduces, apart from the items below.

Major issues
1. Sec. 6.1 "FPTM on edge filtered pixels" / Table S9: selective pairing. The text reports RvFTM vs edge (no pixels) and RvFTM-H vs edge+pixel, but omits RvFTM vs edge+pixel: +1.05% mean, 14/20 wins, Wilcoxon p = 0.091 (n.s.). Edge+pixel is the best of the five models on 5 datasets (Fashion-MNIST, Intel scenes, Malaria, GTSRB, Weather). Fix: report the RvFTM vs edge+pixel result and list the datasets where edge+pixel wins; optionally report the edge+pixel model memory (no reservoir, ~15.8 KB thresholds).

Minor issues
2. Sec. 6.6 text "exceed RvFTM by 1.0% to 4.2%": 4.2 needs the FPTM 94.68 entry to be a peak value, but Table 9 does not label it peak; under the stated rule it is 4.57%. Drop Clause 92.5 is "peak" in Sec. 2.1 but unlabelled in Table 9. Fix: label both entries "peak" in Table 9 (if their sources report peak), or change the range to 1.0% to 4.6%.
3. Rounding of mean rows is inconsistent with the half-up rounding of cells: Table 3 FPTM mean exact 65.2955 (paper 65.29); Table 5/S3 TM_R 52.465 (52.46), CoTM 56.225 (56.22); Tables S8 and S9 RvFTM-H mean 73.5055 (73.50). Fix: use one rounding rule (half up) for all means: 65.30, 52.47, 56.23, 73.51.
4. Seed-1 cells in S8/S9 (Mtile FPTM 72.29, Brain MRI RvFTM-H 95.81, Crack RvFTM 98.18) are half-up roundings of exact .xx5 values; the raw summary results_E100.txt prints 72.28/95.80/98.17. Harmless, but state the rounding rule once in Sec. 5.4.
5. Reproducibility: fptm.csv has no macro-F1 column, so the FPTM, RvFTM and RvFTM-H macro-F1 (Table 5, Table S3, and the F1 claims in Sec. 6.1) cannot be recomputed from the result files. Fix: add test_macroF1 to the FPTM result file in the released logs.

Questions
Q1. Sec. 6.3: what is the source of the 71% Magnetic tile majority share and the 0.9% bit-flip median? Neither is in the result files. Please add them to the released logs.

Scores (numbers-audit perspective): Novelty 3, Soundness 4, Evaluation 4, Clarity 4, Relevance 4.
Recommendation: Minor revision.
