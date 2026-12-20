# k3_numbers log
## Checks 1 (Table 3, stats)
- Table 3 means, mean ranks, Friedman p=7.1e-23, Holm p values (1.3e-5, 2.1e-3, 0.038, 0.038; H: 0.017, 0.019), win counts (16/20 alone, 19 of 7 TMs, 12 of 9, CUB 0.22), TMR/CoTMR lifts (18/4.9%/4.8e-5; 19/6.8%/3.8e-6), CI 0.3-2.2: all reproduced.
- RvFTMV 73.54 not reproducible from tables (needs validation acc); consistent with bound max=73.65. Derived 3.8%/17.1% reproduced given 73.54.
- Macro-F1 Table 4/S3 means, ranks, 3.5/10.0/1.7%, 15 wins, p=8.3e-3: reproduced.
- S7: sd range 0.02-1.55, median 0.535 (text 0.54 ok), Oxford exception ok. 58/60 and per-seed 18/19/19 not verifiable (no per-seed tables).
- S8/S9: means, win counts, mean gains, Wilcoxon p (0.012, 4.2e-3, 1.4e-3, 0.097, 0.091) reproduced. RvFTM vs Edge+pixel: 14 wins AND 1 tie (Magnetic tile) not mentioned.
- NOTE: Edge FPTM on GTSRB 94.36 vs RvFTM 83.56 / RidgeS 86.87 and Magnetic tile 97.75: a fixed Sobel front end beats the reservoir by 10.8% on GTSRB; text mentions only "more accurate on GTSRB" without magnitude.
## Checks 2 (memory, timing, datasets)
- Section 4 constants: MR=22016 B (21.5 KB), Mtheta=18816 B (18.4 KB), sum 39.9 KB; 8 bit 10.0 KB; 588 B vs 768 B; working memory 5.4 KB; MACs 1.88M + 2.35M = 4.2M; 25,088 tanh: all reproduced.
- Table 5: all 180 cells recomputed from Table 1 formulas + Table S4 literals; all match to rounding. Geo means match. Table 6 8-bit row reproduced (77, 97, 1163, 2951, 2322, 23, 60). 15 datasets <=128 KB at 8 bit; LogRegR smaller on 19 (not FER-2013): reproduced.
- "fits within 64 KB on 4": correct (Brain MRI 64.22 KB), but Table 5 prints 64, reader counts 5. Minor.
- Table 7: 14.1%, 20 wins, 2.7x (1.05-10.6x; 1.06 within rounding bounds 1.045-1.062), 1.7x (0.80-2.7x), 8-bit CoTMR 1.31x, smaller on 6: reproduced.
- S6: 0.76x, 19 faster, median 4.0 s, 0.4-69.0 s, 90.4 s, 12.7 us, 1.0-2037 us reproduced. Reservoir per image 0.53-1.02 ms from table (text 0.53-1.00, rounding of 1-decimal seconds; non-issue).
- Table 2: totals and 10%/20% split fractions consistent; S4 literals/clause column consistent.
- Table 8 deltas 3.3%, 5.6%, 1.0-4.6% reproduced.
- Not reported: memory of RvFTMV, conv CoTM, edge and edge+pixel FPTM.

## FINAL REVIEW (k3_numbers, numbers auditor)
Summary: The manuscript proposes a fixed echo state reservoir with a thermometer code and an FPTM readout, evaluated on 20 image datasets. I recomputed from the printed tables nearly every quantitative claim: means, ranks, win counts, Friedman/Wilcoxon/Holm p values, the paired t CI, all 180 memory cells of Table 5, Tables 6-7 ratios, timing figures and Table 8 deltas. Almost all of them reproduce exactly or within stated rounding. The remaining problems are claims that cannot be verified from what is printed, and one baseline that weakens the main claim.

Major issues
1. Sec. 6.1 "FPTM on edge filtered pixels", Table S9: the edge+pixel FPTM (seed 1) reaches 71.38% mean, against 72.44% for RvFTM. RvFTM wins on 14 datasets with 1 tie (Magnetic tile 95.88 = 95.88), by 1.05%, Wilcoxon p = 0.091 (recomputed). The Sobel-only FPTM exceeds RvFTM on GTSRB by 10.8% (94.36 vs 83.56) and also exceeds every Table 3 model there. So a deterministic, weight-free front end performs about as well as the reservoir, but it appears only in single-seed supplementary results. The cover letter reports only the edge-only comparison (17 datasets, 5.3%). Fix: run the edge and edge+pixel FPTMs with 3 seeds, move them into Table 3 with Holm correction, report their model memory (no filter weights, only thresholds and literals), state the tie and the non-significance in the text, and make the cover letter consistent.
2. Sec. 6.1, RvFTMV (73.54%, "highest of all models", picks RvFTM-H on 15 datasets): this cannot be reproduced, because no validation accuracies are reported. The figure is consistent with the upper bound of 73.65% (per-dataset max of RvFTM and RvFTM-H). The derived 3.8% and 17.1% reproduce, given 73.54. RvFTMV has no memory figure, and RvFTM-H memory reaches 34,149 KB on CUB and 2,396 KB on Fruits-360. Fix: list per-dataset validation means and the selected variant (supplement), and add RvFTMV to Tables 5 and 6.

Minor issues
1. Sec. 6.3, "within 64 KB on 4 datasets": correct (Brain MRI is 64.22 KB), but Table 5 prints 64, so a reader counts 5. Fix: print one decimal near the thresholds, or footnote it.
2. Sec. 6.2: the claims "58 of 60 paired runs" and "18, 19 and 19 for seeds 1, 2 and 3" cannot be verified. Per-seed accuracies exist only for seed 1 of the FPTM models (S8). Fix: add per-seed tables for all nine models.
3. Sec. 6.3 cites 1,181 KB for Fruits-360 with seed 1, against 1,017 KB as the mean. Per-seed memory is not given for any dataset, so the 18/20 STM32F746 claim cannot be checked. Fix: report the maximum over seeds per dataset.
4. Sec. 6.1, convolutional CoTM (Table S8): no model memory is reported. Fix: add it.
5. Sec. 6.3: from Table S6 (dataset time divided by image count), the reservoir time per image is 0.53 to 1.02 ms. The text states 0.53 to 1.00 ms. The difference comes from 1-decimal rounding, so write "about 1.0 ms".
6. The exact FPTM mean ranks are 5.575 (Table 4) and 5.725 (Table 3). They print as 5.58 and 5.73 (half-up rounding). This is consistent and needs no change.
7. Dates: the cover letter and the supplement are dated Dec 18, the manuscript Dec 20. Fix: align them.
8. Sec. 3.3 sets L = 16, but Table S4 gives 22-37 literals per RvFTM clause on 19 datasets and 53.7 on CUB. The mechanism is explained, but the size of the overshoot should be stated next to L.

Verified, no issue: Friedman p = 7.1e-23. Holm p values 1.3e-5, 2.1e-3, 0.038, 0.038, 0.017, 0.019. The 16/20, 19/20, 12/20 win counts and the CUB 0.22% gap. The 7.1% mean and 25.2% maximum gains, and the top-5 dataset list. TMR and CoTMR lifts (18 and 19 datasets, 4.9% and 6.8%, p = 4.8e-5 and 3.8e-6). CI 0.3-2.2%. Macro-F1 means, ranks, 3.5%, 10.0% and 1.7%, 15 wins, p = 8.3e-3. The S7 SD range and median. The S8/S9 means, wins and p values. MR, Mtheta, 39.9 KB, 10.0 KB, 588 B, 5.4 KB working memory, 4.2M MACs, 25,088 tanh. All Table 5 cells and geometric means, and the Table 6 rows. Table 7 ratios. All S6 timing summaries. Table 2 split sizes. Table 8 deltas. Abstract, cover letter and conclusion numbers match the body.

Questions
1. How are the 3 seeds of the edge-based FPTMs expected to compare with RvFTM, given p = 0.091 at seed 1?
2. Which variant does RvFTMV select on each dataset, and with what validation margins?
3. Are Wilcoxon p values exact (n = 20, zero differences dropped)? The recomputed values match exact tests. Please state this.

Scores: Novelty 3, Soundness 4, Evaluation 3, Clarity 4, Relevance 4
Recommendation: Minor revision
Confidence: 4
