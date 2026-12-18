# j3_numbers log
## Check 1: Table 3 (accuracy) recompute
- Means, mean ranks, Friedman p=7.1e-23, all Wilcoxon/Holm p (1.3e-5, 2.1e-3, 0.038, 0.017, 0.019), win counts (16/20 vs 5 baselines, 19/12, CUB +0.22), gains (7.1, 25.2 GTSRB, top five), TMR/CoTMR lifts (18/4.9/4.8e-5; 19/6.8/3.8e-6), 16.1, 2.7, LogReg t-CI 0.3..2.2: ALL REPRODUCED.
- RvFTM-V 73.54 / 15 selections: not verifiable (validation accuracies not reported). Upper bound with oracle selection 73.65, consistent.
## Check 2: macro-F1 (S3, Table 4): means, ranks, 3.5/10.0/1.7, 15 wins, p=8.3e-3 reproduced. Magnetic tile 14.7-21.3 range correct.
## Check 3: S8/S9: means 67.51/67.16/71.38, 16/4.9/p=0.012, 17/6.0/4.2e-3, 17/5.3/1.4e-3, 0.097, 0.091 reproduced.
- RvFTM vs Edge+pixel: 14 wins + 1 TIE (Magnetic tile 95.88=95.88), tie not reported.
- Edge-only FPTM is best of all models on GTSRB (94.36 vs RvFTM 83.51, -10.85%; also above every Table 3 model, max 86.87) and on Magnetic tile. Text says only 'more accurate than RvFTM on ...' and never quantifies. Material omission.
## Check 4: S7 seeds: means match Table 3; SD range 0.02-1.55, median 0.535 (text 0.54) ok; Oxford exception ok. 58/60 paired runs and per-seed 18/19/19 not verifiable (per-seed data absent).
## Check 5: memory (Table 1 formulas -> Table 5): every cell of all 9 columns reproduced from S4 literal counts and formulas; geo means ok; 39.9 KB, 21.5, 18.4, 588 B, 768 B, 5.4 KB working mem, 1.9M+2.35M MAC, 25,088 tanh, x16 pooling reproduced. 4/14/16 thresholds ok (Brain MRI 64.2 KB > 64, so 4 correct). 8-bit Table 6 reproduced (77, 97, 1163, 2951, 2322, 23, 60, 10.0 KB, 15 fit, LogReg smaller on 19).
## Check 6: Table 7 / Sec 6.4: TM2n dense column reproduced; RvFTM-TM2n 14.1%/20 wins; ratios 2.7x (1.05x-10.6x from table KB; text 1.06x, rounding), CoTMR 1.7x (0.80-2.7x), 8-bit CoTMR 1.31x smaller on 6: reproduced. CoTMR sparse geo 205 KB reproduced. TM, TMR, CoTM sparse geo means (288/201/417) NOT verifiable: their literal counts not reported.
## Check 7: timing S6: 0.76x, 19 faster (exception Fashion-MNIST), median 4.0 s, 0.4-69.0, 90.4, inference median 12.65->12.7, 1.0-2037 reproduced. Reservoir per image is 0.53-1.02 ms (Sign digits 1.018), text says 0.53-1.00: minor. Inference us/image inconsistent with literal counts (Magnetic tile 76.8 us with 22k literals vs EuroSAT 3.3 us with 25k; Sign digits 79.5 vs Fashion 3.8) and measured on epoch-2/3 models, not reported ones. LogReg fit costs 0.2-8.7% of 100 RvFTM epochs: training-cost comparison omitted.
## Check 8: Table 2 splits: val 10%, totals (HAM 5008, CUB 9417, GTSRB 39,209, Pavement 5000, Carbon 1500) consistent with S1. CUB is a 199-class 9,417-image redistribution, not the standard CUB-200-2011 split.
## Check 9: literal budget. L=16, yet mean literals per clause (S4 / nK): RvFTM 22-54, FPTM 94.6 (Magnetic tile), 191.6 (CUB); RvFTM-H 91.1 (Fruits-360), 876.6 (CUB). L does not bound model size; CUB/Fruits memory outliers follow from this.
## Check 10: public repo README (WebFetch; src/ tree could not be read, robots disallowed). README describes a fixed random CONVOLUTIONAL reservoir (no recurrence, echo state, spectral radius or leak mentioned), FPTM 15 epochs (8 for Fruits-360), Fashion sweep 30/15/30 epochs, CoTM baseline 5 epochs. Paper: recurrent leaky ESN, 100 epochs for all models and for Fig. 4. Code/README does not document the reported configuration. No result logs/per-seed CSVs in repo.
## Check 11: cover letter and abstract figures (16/20, 7.1%, 16/4.9%, 17/5.3%, 14/20 within 128 KB) consistent with tables. Table 8 deltas 3.3, 5.6, 1.0-4.6% reproduced. Fig.4 20-clause model memory 100.6 KB (text 101) ok.

# FINAL REVIEW (j3_numbers, numbers auditor)
Summary: The paper booleanizes the states of a fixed echo state reservoir and reads them out with an FPTM, evaluated on 20 image datasets with memory accounting. I recomputed every mean, rank, win count, gain, Friedman/Wilcoxon/Holm p value, confidence interval, memory cell (Tables 5, 6, 7), ratio and timing summary from the paper's own tables; almost all reproduce exactly. The main problems are a mismatch between the public code and the described method/protocol, unreported adverse results in the supplementary edge-filter table, and timing/literal figures that do not support the claims made from them.

Major issues
1. Code vs paper (Sec. 3.1, 5.3, Data availability). The public README describes a non-recurrent random convolutional reservoir and FPTM runs of 15 epochs (8 for Fruits-360), Fashion sweep 30/15/30 epochs and a 5-epoch CoTM baseline. The paper states a recurrent leaky ESN and 100 epochs for every model and for Fig. 4. Fix: release the exact code, configs and per-seed result CSVs that produced Tables 3-7 and S3-S9, and align the README.
2. Edge-filter baseline under-reported (Sec. 6.1, Table S9). A 3x3 Sobel FPTM reaches 94.36% on GTSRB, 10.85% above RvFTM (83.51%) and above every model of Table 3 (max 86.87%). It is also best on Magnetic tile. Edge+pixel FPTM is within 1.1% of RvFTM (p=0.091, not significant), and RvFTM ties it on Magnetic tile (95.88%), which the text omits ("14 datasets"). The cover letter cites only the favourable edge-only comparison. Fix: report these numbers in the text, state the tie, and run the edge baselines with three seeds like the main table.
3. Inference timing (Sec. 6.3, Table S6). The readout times come from epoch-2/3 models, not the reported ones. They do not follow the literal counts: Magnetic tile takes 76.8 us with 22k literals, while EuroSAT takes 3.3 us with 25k literals; Sign digits takes 79.5 us, while Fashion-MNIST takes 3.8 us. Fix: time the final models with a fixed batch protocol and report variance. Otherwise remove the per-image timing claims.
4. Literal budget does not bound size (Sec. 3.3, Table S4). L=16, but mean literals per clause are 22-54 for RvFTM, 91 for RvFTM-H on Fruits-360, 877 for RvFTM-H on CUB (34 MB) and 192 for FPTM on CUB. The memory claims depend on uncontrolled clause growth. Fix: report the clause size distributions, and either enforce the budget or drop "literal budget" wording.
5. Unverifiable claims. The paper gives no validation accuracies (RvFTM-V, "selects RvFTM-H on 15 datasets", 73.54%), no per-seed accuracies (58/60 paired runs, per-seed 18/19/19) and no TM, TMR or CoTM literal counts (sparse geometric means of 288/201/417 KB). Fix: add these to the supplementary tables.

Minor issues
- Sec. 6.3: the reservoir pass takes 0.53-1.02 ms per image (Sign digits 1.018 ms), not 0.53-1.00 ms.
- Sec. 6.4: the min TM2n/RvFTM ratio from the Table 7 KB values is 1.05x (Carbon defects 60/57), not 1.06x. State that the ratios use unrounded values.
- Sec. 6.3: "the reservoir shortens training" compares epoch time only. LogReg fit costs 0.2-8.7% of 100 RvFTM epochs (Table S6). Report the total training cost against LogReg.
- Table 2/S1: CUB is a 199-class, 9,417-image redistribution, not the standard CUB-200-2011 split. Rename it or use the official split.
- Fashion-MNIST was used to select the reservoir (S5) and is also an evaluation dataset. Mark it in Table 3 or exclude it from the aggregate tests.
- Table S1: LogReg uses 300 iterations. Report convergence, since some selected C values sit at extended grid edges (e.g., 100 on Face mask).

Questions
- Which code version produced the 100-epoch, recurrent-reservoir results?
- Are the Table 5 memories computed from mean literal counts over seeds? Fruits-360 seed 1 needs 1,181 KB against a mean of 1,017 KB.
- Why is the edge-only FPTM 10.9% better than RvFTM on GTSRB?

Verified correct (from the paper's own tables): Table 3 means and ranks; Friedman p=7.1e-23; all Holm p values (1.3e-5, 2.1e-3, 0.038, 0.017, 0.019); the win counts 16, 19, 12, 18, 19, 13+1 tie and 14; the gains 7.1, 25.2, 4.9, 6.8, 16.1, 2.7, 2.5 and 1.2 (CI 0.3-2.2); the macro-F1 figures 3.5, 10.0, 1.7, 15 wins and p=8.3e-3; Tables S8/S9 statistics; S7 SD range and median; every cell of Table 5 and Table 6; the Table 7 ratios (2.7x, 1.7x, 1.31x, 6 datasets) and 14.1%; 39.9/21.5/18.4 KB, 588 B, 768 B, 5.4 KB, 4.2M MAC, 25,088 tanh; the timing summaries 0.76x, 19, 4.0 s and 12.7 us; the Table 8 deltas. The abstract and cover letter figures match the tables.

Scores: Novelty 3, Soundness 3, Evaluation 3, Clarity 4, Relevance 4
Recommendation: Major revision
Confidence: 4
