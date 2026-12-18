# Round 19, referee B1 (lead): SUMMARY AND RECOMMENDATION
Recommendation: MAJOR REVISION.
Summary: All headline numbers (abstract, highlights, cover letter, conclusion, Tables 3, 5, 6, 7, S8; Friedman, Wilcoxon, Holm; memory counts; 8-bit flips; timing) were recomputed from results/h100 and reproduce exactly (only 0.01 rounding differences). Claims are numerically supported. The main problems are scientific: (M1) the seed 1 ablation in results/h100/r2_fptm.csv shows that the echo state recurrence adds no accuracy (RvFTM 72.44%, no recurrence 72.83%, no recurrence and no leak 72.80%; Wilcoxon p = 0.43 and 0.52), and the paper does not report it; (M2) the most direct fixed front end competitor, the FPTM on its own fixed convolutional booleanization [16], is absent from the experiments; (M3) the novelty statement must change after M1. Known items (CNN baseline, TM tuning, 8-bit accuracy) also weigh heavily on significance.

# FINAL REVIEW

## Assessment
Novelty: moderate. The pipeline combines a fixed random local filter bank (with recurrence), per-state quartile thermometer coding and an unmodified FPTM. TM Composites [15] and the FPTM paper [16] already feed TMs with fixed, untrained image transforms; random filter front ends with pooling are established [106, 107, 112].
Soundness: experiments, splits, seeds and statistics are carefully executed and every reported number reproduces. The unreported ablation (M1) changes the interpretation of what the method contributes.
Significance: consistent gains over pixel-level TMs (7.1%, 20/20 datasets) and over TMs on the same bits; small sparse logic models. Absolute accuracies stay low on natural-image tasks (EuroSAT 71%, GTSRB 84%, Intel 66%).
Clarity: good. Method, memory metric and settings are complete and reproducible.

## Claims check (abstract, highlights, cover letter, conclusion)
All supported by the result files: 16/20 vs five baseline TMs (losses: Fruits-360, Sign digits, CUB, Carbon); +7.1% over the FPTM (20/20, max 25.2% GTSRB); 14/20 within 128 KB; conv CoTM +4.9% on 16/20 (seed 1, p = 0.012); TM2n 14.1%, 2.7x; LogRegR +1.23% (CI 0.30 to 2.17, Holm p = 0.058). Exception: the conclusion sentence on LogRegR states a difference that is not significant after Holm correction (m1).

## (a) Fixable by text or by analysis of existing results

M1 (MAJOR). The contribution of the recurrence is untested in the paper and null in the existing data.
Evidence: results/h100/r2_fptm.csv (definitions in h100r2/src/prep_r2.py: norec rho = 0, a = 0.3; nomem rho = 0, a = 1). Seed 1, 20 datasets: RvFTM 72.44%, norec 72.83% (RvFTM wins 9 of 20, p = 0.43), nomem 72.80% (wins 9, loses 10, p = 0.52). GTSRB: nomem 88.72% vs RvFTM 83.51%. The recurrence costs 3072 weights (12 KB of the 21.5 KB of reservoir parameters) and 2.4 of the 4.3 million MACs per image. Sec. 3.1 (line 359 to 361) states that the recurrence enlarges the region a state depends on, and the Outlook ties the front end to delayed feedback photonic reservoirs. Neither is supported by an accuracy benefit.
Fix (text, existing data), new paragraph at the end of Sec. 6.1:
"Recurrence. With seed 1, we repeat RvFTM on all 20 datasets with two reduced reservoirs. The first removes the recurrent weights (ρ = 0, a = 0.3). The second also sets a = 1, so that each state depends only on the patches of its own column. RvFTM reaches a mean accuracy of 72.44%, and the two reduced reservoirs reach 72.83% and 72.80%. The differences are not significant (Wilcoxon p = 0.43 and p = 0.52). The accuracy gain over pixel bits thus comes from the fixed random filters, the tanh and the pooling. Without the recurrence, the reservoir stores 3072 fewer weights, or 12 KB with 32 bit weights, and needs 2.4 million fewer multiply accumulate operations per image."
In Sec. 3.1, delete "The recurrence combines each patch with the state left by the previous columns and by the neighboring positions, so a state value depends on an image region larger than the filter."
In the Outlook, replace "Photonic reservoirs realize fixed recurrent dynamics with delayed feedback loops [22, 76–78] and with multiple light scattering [75], and physical reservoirs are an active field [21]." with "Multiple light scattering computes fixed random projections [109], and diffractive optics computes convolutions before an electronic classifier [4, 5]."
Preferred route (b): drop the recurrence (rho = 0, a = 1), rerun 3 seeds, and report the smaller memory (about 12 KB less per dataset). This strengthens the memory claim. The title and the reservoir framing then need revision (see M3).

M3 (MAJOR, follows from M1). Contribution statement. Replace the first contribution bullet with:
"We present RvFTM, which trains a Fuzzy-Pattern Tsetlin Machine on the thermometer coded outputs of a fixed random local filter bank, and a hybrid variant, RvFTM-H, which adds booleanized pixels. One front end configuration serves all 20 datasets, and only the readout is trained per task."
In Sec. 2.2, after "Saxe et al. show ... translation invariant [112].", add: "RvFTM applies such a fixed random filter bank to a logic based readout."

m1 (MINOR). Conclusion, replace "Its mean accuracy exceeds that of logistic regression on the same reservoir bits by 1.23%." with "On the same reservoir bits, it is more accurate than the coalesced Tsetlin machine on 16 datasets, by 2.7% on average." (Holm p = 2.8e-3, verified.)

m2 (MINOR). Sec. 6.5 compares RvFTM means with peak values of others. Replace "The other published TM results exceed RvFTM by 1.1% to 4.6%." with "The other published TM results exceed RvFTM by 1.0% to 4.2%, peak accuracy against peak accuracy and mean against mean."

m3 (MINOR). Fig. 3 plots the vanilla TM and CoTM in the dense format while the FPTMs are sparse. Plot all TMs in the sparse format (literal counts exist in tm.csv). Caption: "All Tsetlin machines are in the sparse format of Section 4."

m4 (MINOR). Table 8 row "Convolutional CoTM [14], 64,000 clauses, 91.83": [14] Table 5 lists 91.83 ± 0.01 as "CoTM (Mean)". Confirm the clause count against the source before submission.

m5 (MINOR). Sec. 3.1 contraction figures (0.1 after 14 columns, 0.02 after 28) have no result file in results/. Add the measurement log to the result set.

## (b) Needs new experiments

M2 (MAJOR). Missing baseline: the FPTM on its own fixed convolutional booleanization (fixed edge kernels) [16]. It belongs to the comparison class of Sec. 5.2 (fixed, untrained feature extractor), and [16] reports 92.18% on Fashion-MNIST with 2 clauses per class, against 90.11% for RvFTM with 200. With 2 to 20 clauses per class and no stored reservoir, it is also the strongest memory competitor. Run it on all 20 datasets with 100 epochs, 3 seeds and the settings of Sec. 5.3, and add it to Tables 3 and 5.

M1b. Ablation with 3 seeds, or the redesigned front end with 3 seeds (see M1).

m6 (MINOR). Validation leakage disables epoch selection on Fruits-360 (validation accuracy 100% by epochs 3 to 7; RvFTM seed 1 test 93.38% at the selected epoch vs 96.31% best) and weakens it on GTSRB (validation 99.4% vs test 83.5%). Use sequence-disjoint and track-disjoint validation splits.

m7 (MINOR). Readout inference time is measured on the epoch 2 to 3 models, not on the reported models. Re-measure on the reported models (cheap).

m8 (MINOR). Fig. 4: the FPTM on pixels with 512 clauses (T = 32) selects epoch 9, which suggests an untuned T. Give all three models the same T sweep at 512 clauses.

Known items (not raised again; weight): the small quantized CNN baseline, TM baseline tuning and 8 bit reservoir accuracy are needed to establish significance and the memory claim. I support them.

# Round 19, referee B1 (lead) log
(Summary and recommendation to be placed at top when done.)

## Progress log
- Read COMMON.md, highlights, cover letter, paper lines 1-1186 (abstract to Sec 6.3 partially).
- Initial notes: abstract claim "most accurate on 16 datasets vs five baseline TMs" = RvFTM alone (consistent with Sec 6.1). 7.1% FPTM gain. 128 KB on 14 datasets. Need verification against results files.
- Possible issue: abstract says "Compared with five baseline TMs ... RvFTM is the most accurate on 16 datasets" while Table 3 shows non-TM readouts (RidgeS, LogRegR) win on several; abstract restricts to TMs: OK.
- Sec 3.1 MAC count claims (1.9M input, 2.4M recurrence) to verify.
- Sec 4 reservoir storage 39.9 KB to verify.

## Main paper read in full (lines 1-2233)
Claims to verify against data:
- C1 abstract/conclusion/highlights: RvFTM alone most accurate vs 5 baseline TMs on 16/20.
- C2 7.1% mean gain over FPTM on pixels; all 20 datasets; GTSRB 25.2%.
- C3 128 KB on 14/20; 64 KB on 4; 256 KB on 16; 49 KB to 2,167 KB.
- C4 conv CoTM: RvFTM beats on 16 by 4.9% (seed 1); cover letter repeats.
- C5 LogRegR difference 1.23%, CI 0.3-2.2, Holm p=0.058.
- C6 TM2n_R: RvFTM better on all 20 by 14.1%, 2.7x memory.
- C7 mean rank values, Friedman p.
- C8 8-bit memory 77 KB geo mean, 15 datasets within 128 KB.
- C9 reservoir storage 39.9 KB; 21.5 KB weights + 18.4 KB thresholds.
- C10 MACs 1.9M + 2.4M; 25,088 tanh.
- C11 Table 8: "Convolutional CoTM 64,000 clauses 91.83" is listed but text Sec 2.1 cites only 86.79 and 91.18; check range "other published TM results exceed RvFTM by 1.1% to 4.6%": 91.18-90.11=1.07 -> 1.1; 94.68-90.11=4.57 -> 4.6. CTM 91.5 peak vs RvFTM mean (not peak) comparisons mix peak and mean.

Early observations (text):
- O1 Sec 6.3: "RvFTM-H form the Pareto front" includes FPTM, RidgeS, RvFTM, RvFTM-H. LogRegR 71.20 at 240 KB is dominated by RvFTM (72.43, 120 KB): consistent.
- O2 Sec 3.1 line 338-344: contraction ratio statement OK descriptive.
- O3 "RvFTM-H has best mean rank" vs abstract emphasizes RvFTM: fine.
- O4 Sec 6.1 "RvFTM or RvFTM-H is most accurate of the seven TMs on 19 datasets" (exception CUB: CoTMR 4.10 > 3.88/3.83). OK per Table 3.
- O5 Memory comparison: FPTM-type sparse vs TM dense in Table 5 / Fig 3 is unfair; paper addresses with sparse format in 6.4. OK.
- O6 Selection of RvFTM-H vs RvFTM per dataset by validation (RvFTMV) fine.
- O7 Fixed hyperparameters from MNIST example for FPTM; TM baselines T, s choices need check in supplementary (fairness).

## Supplementary read in full
- Table S8 (conv CoTM, seed 1): conv CoTM beats RvFTM on Carbon (71.67 vs 58.67), Malaria (91.31 vs 81.62), Oxford (13.34 vs 13.07), Intel (67.33 vs 66.00) -> RvFTM wins 16: consistent with text. Malaria gap ~9.7% in favor of conv CoTM is notable and not discussed in text beyond "only on Carbon and Malaria".
- S5: reservoir selection used a "non recurrent random filter front end" for (F,k,p); no reported ablation of recurrence (W=0) across datasets. Potential MAJOR: contribution of recurrence/echo state dynamics unestablished; method could reduce to random conv features + pooling (Jarrett 2009, Coates 2011, Saxe 2011, which paper cites).
- Table S1: TM T=25 for 100 clauses; CoTM 2000 clauses T=2000 (TM tuning is a known item).
- Table S2: Oxford RidgeS alpha 10000 = grid extension; LogRegR Face mask seed 3 C=100 extension. OK.

## CHECK: recurrence ablation exists in results but is NOT reported (MAJOR finding M1)
- results/h100/r2_fptm.csv: seed-1 RvFTM ablations on all 20 datasets, defined in h100r2/src/prep_r2.py: norec = rho 0, a 0.3; nomem = rho 0, a 1 (pure random 5x5 filters + tanh + 4x4 avg pooling, i.e. no echo state dynamics).
- RvFTM (seed 1, fptm.csv) minus ablation: norec mean -0.39% (9 wins/11 losses, Wilcoxon p=0.43); nomem mean -0.36% (9 wins/10 losses/1 tie, p=0.52). GTSRB: nomem 88.72 vs RvFTM 83.51 (+5.2% for ablation); Malaria +2.1%; Sign digits +1.7%.
- Verdict: the recurrence / echo state dynamics contribute no measurable accuracy; the gain over pixels comes from fixed random local filters + tanh + pooling. Not reported anywhere in main.tex or supplementary.tex (only hidden \ifablation block about a different linear ablation). The recurrence costs 3072 weights (12 KB of the 21.5 KB MR) and 2.4M of 4.3M MACs per image.
- Impacts: title/framing "echo state reservoir", Sec 3.1 design rationale (recurrence enlarges receptive field), Outlook paragraph (photonic delayed feedback reservoirs), memory figures (could be 12 KB smaller at equal accuracy).
- Verified arithmetic: MR = 4(2400+3072+32)=22,016 B = 21.5 KB; Mtheta = 12*1568 = 18,816 B = 18.4 KB; total 39.9 KB OK. MACs 1.88M + 2.41M OK; tanh 25,088 OK.

## CHECK: main numbers recomputed independently from results/h100 (script /tmp/b1/an.py, mem.py)
- Table 3 means, mean ranks (FPTM 5.72 vs paper 5.73 rounding; FPTM mean 65.29 vs 65.30 rounding only), Friedman p=7.1e-23, Holm p values (1.5e-5, 2.8e-3, 0.058), RvFTM alone > 5 baselines on 16 (losses: Fruits-360, Sign digits, CUB, Carbon), Rv/RvH best TM on 19, best of all nine on 12, gain over FPTM 7.14 (max 25.24 GTSRB), LogReg diff 1.23 CI 0.30-2.17, RvFTMV H on 15 mean 73.54, 58/60 paired runs, SD 0.02-1.55 median 0.54, TM2n 14.06 on 20/20: ALL VERIFIED.
- Memory: RvFTM 49-2167 KB, 4/14/16 within 64/128/256, geo 120, 18 datasets fit 1 MB with max seed, 8-bit geo 77 and 15 within 128 KB, reservoir 8-bit 10.0 KB, TM2n/RvFTM 2.74 (1.06-10.63), CoTMR/RvFTM 1.72 (0.80-2.67), 8-bit CoTMR 1.31 and smaller on 6, Table 7 sparse columns: ALL VERIFIED.
- Note: in 8-bit format LogRegR (60 KB, 71.20%) and RidgeS (23 KB, 69.89%) are smaller than RvFTM (77 KB, 72.43%); "memory efficient" in title holds among TMs; with 32-bit, RvFTM dominates LogRegR.
- Conclusion sentence on LogRegR (+1.23%) is not significant after Holm (p=0.058); flagged as MINOR (claim in conclusion without significance qualifier).

## CHECK: further verifications
- Conv CoTM (r2_tm.csv, seed 1): RvFTM +4.93% on 16 (p=0.0121), RvFTM-H +6.00% on 17 (p=0.0042): VERIFIED. Single seed is a known item.
- Ablation means (seed 1): RvFTM 72.44, norec 72.83, nomem 72.80. Literals similar (nomem/RvFTM geo ratio 1.02).
- q8 bit flips: median 0.88% (0.65-2.67%): VERIFIED (0.9%, 0.7-2.7%).
- Reservoir pass 0.53/1.00 ms (res_timing.json) VERIFIED; epoch ratio 0.757, faster on 19 VERIFIED.
- Working memory 5.4 KB: 480+3584+896+588 = 5548 B VERIFIED. 588 vs 768 bytes VERIFIED.
- Fig. 4 claims (c20/c200/c512 seed 1) VERIFIED from S100 rows. FPTM pixels c512 selects epoch 9 (val saturation), weak point but minor.
- Mag tile macro-F1 14.7-21.3 VERIFIED (stats.json).
- ESN contraction numbers in Sec 3.1 (0.1 after 14 columns, 0.02 after 28): no results/log file found -> UNVERIFIED from files.
- Fruits-360: validation reaches 1.0 at epochs 3-7, test at that epoch 93.38 vs 96.31 best any epoch (RvFTM s1) -> validation split uninformative for epoch selection; GTSRB val 0.99 vs test 0.83 (same tracks).
- Lit spot check (arXiv 2108.07594, Table 3/5): 86.79 (50 cl/class, conv CoTM mean) and 91.18 (8K) VERIFIED; 91.83 is "CoTM (Mean)" in Table 5, clause count "64,000" not confirmed by my fetch. FPTM arXiv abstract: 92.18 / 93.19 / 94.68 VERIFIED (abstract does not state "per class").
- Table 8 / Sec 6.5 mixes peak (others) with mean (RvFTM) in "exceed by 1.1% to 4.6%"; like-for-like range is 1.0% to 4.2%.

## Verdict per issue (draft)
MAJOR M1 recurrence ablation unreported and null (a: text with existing data; b: decide architecture, rerun 3 seeds).
MAJOR M2 missing baseline: FPTM with its own fixed convolutional booleanization [16] (fixed, untrained front end; 92.18% FMNIST at 2 clauses/class), the most direct competitor in accuracy and memory (b).
MAJOR M3 novelty: with M1, method = fixed random conv features + thermometer + FPTM; contribution must be re-stated (a).
Known items weigh heavily (CNN baseline, TM tuning, 8-bit accuracy).
Recommendation: MAJOR REVISION.
