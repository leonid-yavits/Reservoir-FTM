# R3 (methodology, statistics, reproducibility) review log, RvFTM round 14 KBS
CONFIDENTIAL. No outbound transfers.

## Summary (final)
- Recomputed every number in the abstract, Sections 6.1 to 6.6, the conclusion, Tables 3 to 8 and Tables S2 to S6 from raw CSVs, per-epoch logs and .pred files. All reproduce. Mismatches: mean rank of RvFTM-H 2.27 (text) vs 2.28 (Table 3, exact 2.275); cosmetic half-up rounding of Fruits-360 FPTM (91.66 vs 91.67).
- Fairness: all TM models train 15 epochs (8 on Fruits-360); clauses, T, s, S, L, LF, Fashion-MNIST settings all match Table S1. Deviations: seeds 2/3 LogRegR lack the stated one-decade grid extension (5 edge selections); RidgeS grid edges never extended; TM baselines untuned and single-seed.
- Statistics: Friedman, Wilcoxon, Holm, paired-t CI and TOST computed correctly. Issues: TOST margin of 2% unjustified, equivalence holds on average only (per-dataset -2.7% to +7.5%); multi-seed RvFTM vs LogRegR hides 2 exact ties; 4 of the 17 wins have margins below 1% (3 below 0.3%).
- Timing: Table S6 reproduces and the timing pass was isolated. But inference is timed on 2 to 3 epoch models with up to 20x more literals than the reported models (median 12.7 us vs 5.1 us at the selected epoch); "full training" is an extrapolation; reservoir time is extrapolated from 2000 random images; the 6.1x CoTMR/RvFTM ratio compares 1-thread TMU with 2-thread FPTM in non-isolated runs.
- Recommendation: minor revision (3 major items on timing, baseline tuning/seed coverage and equivalence wording; 12 minor items). Details below.

## Log
- Started. Read paper.txt and supplementary.txt.
- Data provenance mapped (from paper_analysis.py, verified against CSV contents):
  FPTM pixels: fptm_newimg.csv (*_raw_F32k5p4L3, 17 sets), plantvillage.csv, fruits360.csv, fmnist_stage2.csv (fmnist_raw c200).
  RvFTM/RvFTM-H: esn_fptm.csv. TM (pixels): tm_compare.csv vanilla *_raw. TMR: esn_tm.csv ETV_*. CoTM (pixels): cotm15_raw.csv CR15_*.
  CoTMR: esn_tm.csv ETC_*. RidgeS/LogRegR: esn_baselines.csv (validation best over all rows of a tag, first row wins ties).
- Observation (linear grid): esn_baselines.csv has 8-column rows followed by 9-column extension rows (header has 8 columns). Parsable, but malformed CSV. Validation ties are resolved by row order (first row wins): RidgeS ties on Fashion-MNIST (0.1 vs 0.01), Concrete crack, GTSRB, PlantVillage, Fruits-360; LogRegR ties on Magnetic tile (1 vs 10) and Face mask (1 vs 10). Tie rule is undocumented. On Magnetic tile the tie choice changes LogRegR test accuracy 95.13 vs 94.38.
- Observation (Ridge grid edge): RidgeS selects the grid edge alpha=1000 on Carbon defects and Oxford-IIIT Pet and alpha=0.01 on Brain MRI, but the grid is not extended for RidgeS (LogRegR gets a one-decade extension). Asymmetric tuning of the two linear baselines; minor.

## Check 1: recomputation of numbers (independent scripts in /tmp/r3, not in project)
- Per-epoch logs vs CSV summaries: all E_*, MSE_*, MS_*raw*, pixel FPTM, ESW logs agree with their CSV rows (best_val = first argmax of val_acc; test at that epoch). Prediction files reproduce test_at_best_val exactly, EXCEPT logs/fmnist_raw_c200_s1.csv.pred: accuracy 88.59% vs 88.74% in the log/CSV (pred file was overwritten by the F1 rerun; disclosed in Table S3 note). VERDICT: OK, disclosed; minor wart.
- Table 3 (test accuracy, 20 x 9): all 180 cells reproduce from raw CSVs (half-up rounding of 5-digit raw values). Mean row reproduces (63.32, 70.76, 71.56, 50.75, 55.23, 61.10, 67.65, 69.63, 71.10). Mean rank reproduces (6.175, 2.575, 2.275, 8.65, 7.975, 6.55, 4.325, 3.525, 2.95).
  * MISMATCH (minor): text p.15 "RvFTM-H has the best mean rank, 2.27" vs Table 3 "2.28". Exact value 2.275. Fix: use 2.28 in text (or 2.275 in both).
  * Rounding artefact (cosmetic): Fruits-360 FPTM raw 0.91665 -> half-up 91.67, Table shows 91.66 (float repr of 100*0.91665). No other Table 3 cell affected materially. Check other .xx5 cells if exact half-up is required.
- Section 6.1 text: Friedman p = 7.3e-23 (chi2 = 123.18, df 8) OK. Best of 7 TMs on 19 (RvFTM-H 12, RvFTM 7, CoTMR 1) OK. Best of 9 on 11 (RvFTM-H 8, RvFTM 3) OK. Malaria CoTMR - best Rv = 0.236 -> 0.24 OK. RvFTM alone vs 5 baseline TMs: 17 wins, 1 tie (Weather, CoTMR 83.93), 2 losses (Carbon -7.33 vs CoTMR, Malaria -0.42 vs CoTMR) OK. RvFTMV: H on 12, mean 71.961 OK. +4.28 over best CoTM (4.3) OK, +16.28 over best TM (16.3) OK.
- Reservoir vs pixels: RvFTM > FPTM 20/20, mean 7.4355 (7.4), max 25.528 GTSRB (25.5), top-5 GTSRB, EuroSAT, Mtile, Sign digits, Pavements OK; Holm p 1.5e-5 OK. TMR > TM 14 wins/1 tie/5 losses, +4.48 OK. CoTMR > CoTM 19, +6.55 OK.
- RvFTM vs TMR 20/20 +15.53 OK; vs CoTMR 17/1/2 +3.11 OK; Holm 1.5e-5 and 8.9e-3 OK.
- RvFTM vs RidgeS 13 wins, +1.13, Holm 0.82 OK. vs LogRegR 12/8, -0.34, 95% CI [-1.47, 0.79] OK, Wilcoxon 0.808 OK, Holm 0.818 OK, TOST(2%) p = 0.0031 OK (TOST 1.5% p = 0.022, not reported). Pets/CUB max 15.17 / 5.95 (<16%) OK.
- Table 4 / Table S3 (macro-F1): all cells reproduce (FPTM/RvFTM/RvFTM-H recomputed from .pred files; others from CSV). Means (56.71, 66.55, 66.60, 45.02, 50.33, 53.75, 61.22, 64.94, 67.31) and ranks (5.90, 2.60, 2.20, 8.70, 7.60, 6.90, 4.55, 3.75, 2.80) OK. Text: RvFTM - CoTMR +5.33 (5.3) OK; RvFTM - FPTM +9.85 (9.8) OK; LogRegR - RvFTM 0.76 (paper 0.8) OK; RvFTM higher F1 on 11/20, p = 0.956 OK. Mtile majority-class F1 15.28 to 16.99 (paper "15.3% to 17.0%") OK; RvFTM 87.64 / 73.0 OK.
  * NOTE: "Magnetic tile, 71% of test images in one class ... FPTM, vanilla TM and CoTM predict mainly that class" - TMR F1 27.9 and CoTMR 44.6 also low; statement restricted to pixel models, fine.
- Table 5 (3 seeds): all 50 mean +- SD cells reproduce. Text: gain 6.61 (6.6) OK; Wilcoxon over dataset means p = 0.00195 (2.0e-3) OK; SD range 0.08 to 2.91 OK; 28/30 paired wins OK; gain < max SD on Carbon and Weather OK.
  * Rv vs LogRegR over 3 seeds: 3 wins, 2 EXACT TIES (Brain MRI and HAM10000: identical 3-seed sums to 1e-5), 5 losses; mean -0.94 (0.9) OK; Wilcoxon p = 0.640625 (zeros dropped) OK. Text "higher on 3 of the 10 datasets" is correct but hides the 2 ties; fix: "3 wins, 2 ties, 5 losses".
  * PROTOCOL DEVIATION (minor-moderate): seeds 2 and 3 LogRegR were NOT given the one-decade grid extension stated in Table S1. Edge value C = 1 selected without a C = 10 run on Mtile rs2, Mtile rs3, Brain MRI rs3, Face mask rs3, Carbon rs2; edge C = 1e-3 would need 1e-4 (none selected there). RidgeS alpha = 1000 edge on Carbon rs2 is also unextended. Fix: run the extension for seeds 2/3 or state the deviation. Direction: can only raise LogRegR, so it does not inflate the RvFTM claims.
- Table 6 (memory, 32 bit): all 180 cells reproduce from Table 1 formulas + literal counts at the selected epoch; geo. means (83, 147, 180, 1468, 1214, 3089, 2486, 91, 240) OK. Reservoir+thresholds 39.875 KB (39.9) OK; 21.5 KB filters, 18.4 KB thresholds OK; 588 B reservoir bits OK. RvFTM 49 to 14,842 KB; <=64 KB on 5, <=128 KB on 13, <=256 KB on 15 OK (abstract "13 of 20" OK).
- Table 7 (8 bit): (83, 97, 123, 1468, 1163, 2951, 2322, 23, 60) OK; reservoir 9.97 KB (10.0) OK; RvFTM <=128 KB on 14 OK; LogRegR smaller than RvFTM on 18 OK.
- Table 8: all TMR(2n) accuracies and sparse/dense KB and CoTMR sparse/dense KB reproduce. Text: RvFTM > TMR(2n) on 19/20, mean +13.57 (13.6) OK; ratio TMR/RvFTM 1.46x (1.5x), range 0.072x to 9.38x OK; CoTMR 1.40x, range 0.115x to 2.53x OK.
  * NOTE: the "smallest geometric mean memory among the TMs of Table 8" claim holds only as a geometric mean. TMR(2n) sparse is smaller than RvFTM on 6 datasets (Mtile 84 vs 426, Sign digits 109 vs 110, Carbon 53 vs 57, HAM10000 112 vs 150, Pets 182 vs 261, CUB 1,069 vs 14,842); CoTMR sparse is smaller on Mtile and CUB. Suggest stating the per-dataset count.
  * NOTE: Table 8 omits the sparse memory of the Table 3 TMR (n clauses). Only the 2n version is shown, so the sparse comparison of the like-for-like TMR is missing.
- Fig. 4 text: RvFTM c20 89.61% at 35.8k literals OK (esn_sweep); FPTM pixels c512 89.69% at 120.6k OK (fmnist_stage2); 99 KB for c20 OK.

## Check 2: fairness of epochs and hyperparameters
- Epochs: every run used in Tables 3, 4, 6, 8 matches "15 epochs (8 on Fruits-360)": FPTM pixels (fptm_newimg/plantvillage/fruits360/fmnist_stage2), RvFTM/RvFTM-H (esn_fptm), TM (tm_compare vanilla raw), TMR (ETV), CoTM (CR15), CoTMR (ETC), TMR 2n (ETV2). No run deviates. VERDICT: OK.
  * Old 5-epoch CoTM rows remain in tm_compare.csv (coalesced, epochs=5); the analysis overrides them with CR15 (pixels) and ETC (reservoir). Not used in the paper. Recommend deleting or archiving to avoid confusion in the released logs.
  * Epoch cap does not disadvantage the baselines: the selected epoch is the last epoch for RvFTM 7/20 and RvFTM-H 10/20, versus TM 6/20, TMR 3/20, CoTM 6/20, CoTMR 5/20, FPTM 3/17. If anything RvFTM is closer to undertrained.
- Hyperparameters vs Table S1 (checked in src/fptm_run.py CONFIGS, esn_main.sh, esn_extra.sh, tm_run2.py, CSV columns):
  FPTM c100 = (100, T 20, S 200, L 16, LF 8), c200 = (200, 20, 200, 16, 8), c20 = (20, 20, 200, 150, 75), c512 = (512, 32, 200, 16, 8); 256 states, include limit 200 (run_fptm.jl). MATCH.
  TM/TMR 100 clauses, T 25, s 10; Fashion-MNIST 200, T 50. MATCH. CoTM/CoTMR 2000, T 2000, s 10. MATCH. TMR 2n: 200, T 50 (400, T 100 Fashion-MNIST). MATCH.
  Pixel thermometer: d = 6144 (2 bit, 0.33/0.66) for 32x32x3, d = 3136 (4 bit) for Fashion-MNIST. MATCH. FPTM clauses: n per class, half positive (TATeam floor(n/2) each polarity). MATCH with text and memory model.
  Validation split: prep_images.py and prep_esn.py both use split_val(seed 0), so pixel and reservoir models share identical train/val/test splits. OK.
  Ridge grid {0.1..1000} + gridext 0.01 = paper grid. LogReg {0.01, 0.1, 1} + 0.001 (300 iter) + one decade at edge (5000 iter) for seed 1. MATCH for seed 1; NOT for seeds 2/3 (see Check 1).
- Fairness concerns (not mismatches):
  (F1) TM baselines are not tuned (T, s fixed, s = 10 for all input widths 3136 to 10848), while RidgeS/LogRegR get validation-tuned regularization and the reservoir was tuned with RvFTM on the Fashion-MNIST validation split. The FPTM settings come from the reference MNIST example, also untuned. Moderate. Fix: small validation sweep of T and s for TM/CoTM on 3 to 4 datasets, or state explicitly that all TMs use library default-style settings without tuning.
  (F2) Fashion-MNIST is both the reservoir-selection dataset and one of the 20 test datasets. Minor bias on 1/20. Fix: state it, or report the 19-dataset statistics without Fashion-MNIST.
  (F3) Nondeterminism: the selected reservoir configuration run in Table S5 (seed 1) gives val 90.92 / test 89.66, the main run with the same config and seed gives val 90.60 / test 89.80 (E_fmnist_res). The FPTM runs on two threads are not bit-reproducible with a fixed seed. Fix: disclose, and say the seed fixes the reservoir but not the thread schedule.
  (F4) Epoch selection ties: first epoch with maximum validation accuracy is kept (argmax). Fruits-360 validation saturates at 1.000 (RvFTM 3 tied epochs, RvFTM-H 2), GTSRB at 0.99. Epoch selection is then arbitrary on these two datasets (disclosed for the split, not for the tie rule). Fix: state the tie rule.

## Check 3: statistical tests
- Friedman (9 models x 20 datasets): chi2 = 123.18, p = 7.3e-23. Correct.
- Wilcoxon signed-rank: correct calls (scipy, two-sided). With a zero difference (RvFTM vs CoTMR on Weather) the zero is dropped and the normal approximation is used (p = 0.00223); acceptable, but the method should be named.
- Holm: step-down with monotone enforcement over the 8 comparisons of RvFTM. Reproduced exactly (FPTM, TM, TMR 1.5e-5; CoTM 3.1e-4; CoTMR 8.9e-3; RvFTM-H 0.65; RidgeS 0.82; LogRegR 0.82). Correct.
- Paired t 95% CI of RvFTM - LogRegR: [-1.47, 0.79]. Correct. TOST(2%): p = 0.0031 (larger one-sided p). Correct computation. TOST(1.5%) p = 0.022 also passes; 90% CI [-1.27, 0.59].
  * Issues: (S1) the 2% margin is not justified and not pre-specified; (S2) the paired t assumption over 20 heterogeneous datasets is weak (differences range -2.7 to +7.5); (S3) the TOST shows equivalence of the dataset-average accuracy only. Per dataset, LogRegR exceeds RvFTM by 7.49% (Magnetic tile), 4.02% (Weather), 2.03% (Pets), and RvFTM exceeds LogRegR by 2.73% (Intel), 2.45% (Malaria), 2.44% (Animals). "Its accuracy matches that of a logistic regression readout" should be qualified as "on average over the 20 datasets". Fix: justify the margin, add a nonparametric or bootstrap CI, and use "on average".
- Multi-seed: Wilcoxon over 10 dataset means p = 0.00195 (the minimum attainable with n = 10). Correct. The per-seed paired p (1.9e-8, in stats.json) is correctly NOT reported (pseudo-replication).
- Count claims vs noise: RvFTM "most accurate on 17 datasets" includes margins of 0.19% (Concrete crack), 0.20% (Pets), 0.25% (CUB), 0.98% (Sign digits); TM baselines are single-seed, and RvFTM seed SD reaches 2.9%. The aggregate Wilcoxon/Holm tests support the overall claim, but the win count is fragile. Fix: report wins with a margin (for example > 1%) or add seeds for TM baselines on the 10 small datasets.
- Rounding/reporting: mean rank 2.27 vs 2.28 (text vs Table 3).

## Check 4: timing
- Table S6 reproduces from logs/TIME_* and res_timing.json: reservoir s, FPTM and RvFTM training s, LogRegR fit s, inference us per image all match. Text: epoch-time ratio geo mean 0.757 (0.76), faster on 19 OK; RvFTM training median 60.1 s, range 6.3 to 552 s OK; reservoir max 90.4 s OK; inference median 12.7 us, range 1.0 to 2,037 us OK; reservoir 0.53 to 1.00 ms/image OK.
- Isolation: no other log or result file was written between the first TIME_ log (12-09 09:30) and esn_timing.out (12-09 10:25). Consistent with the claim of a dedicated pass. OK.
- Problems:
  (T1) Training time is extrapolated (mean of epochs 2 and 3 x E), but the text says "Its full training takes 60 s". FPTM epoch time falls strongly with training (Weather RvFTM: 4.48, 1.65, 0.96 ... 0.13 s). Extrapolation is not the full training time. From the full main runs (not isolated) the ratio is 0.66 geo mean, faster on 19; so the speed-up claim is robust, but "full training" is mislabelled. Fix: "estimated training time", or report a measured full-run time in an isolated pass.
  (T2) Inference time is measured on the epoch 2 and 3 models of the 3-epoch timing run, NOT on the selected models. Literal counts differ by up to 20x: Weather 228,666 vs 14,700 selected; Sign digits 675,726 vs 35,065; Carbon 51,010 vs 8,499; HAM10000 389,441 vs 55,886; CUB 28.6 M vs 7.56 M. At the selected epoch of the main runs, the median is 5.1 us and CUB is 606 us (main runs not isolated). The text "the trained RvFTM readout needs 12.7 us per image" therefore describes a different model than Tables 6/8. Fix: time inference of the selected models in an isolated pass.
  (T3) test_infer_s has 1 ms resolution; on the small test sets (Weather 224, Carbon 300, Mtile 267, Sign digits 409, Face mask 818 images) the per-image values are quantized (Face mask 1.2 us = one 1 ms tick). Fix: repeat inference and time with a high resolution timer.
  (T4) The "Reservoir (s)" column is not "one pass over all images" as the caption says. It is min of 3 runs on 2000 random images x N images (res_timing.py). Fix: correct the caption or measure the real pass.
  (T5) CoTMR/RvFTM training time 6.1x (Section 5.3): numerator from BC_ETC logs (TMU, CPU platform, single threaded C), denominator from E_ logs (Julia FPTM with 2 threads). Threads are not matched, so the ratio can be inflated by up to 2x. Also these main runs were NOT isolated: CR15 (CoTM on pixels) logs interleave with E_/ETV/ETC logs between 12-08 19:19 and 22:55 on the 2-core machine, contrary to the code comment "both measured in the same job stream". Fix: rerun in an isolated pass with equal thread counts, or drop the 6.1x figure, or state the thread mismatch.

## Additional spot checks (all OK)
- Section 3.1 arithmetic: 2400 filter weights, 3072 recurrent weights, 32 biases; 1.88 M input MACs (1.9 M), 2.41 M recurrent MACs (2.4 M). OK.
- Table S2 (selected alpha and C): all 40 entries match the validation-best rows. OK.
- Table S4 literal counts match CSVs; 21.7 to 36.8 literals per clause on 17 datasets OK. Class shares: Mtile 70.8% train / 71.2% test, HAM10000 66.9% / 67.1%, CUB 37 train images per class. OK.
- Table 9 differences: CoTM(50) 3.0% below RvFTM, other TM results +1.4% to +4.9%. OK.
- Multi-seed pixel FPTM runs use the same 2 bit pixel code (d = 6144). OK.

## Verdict per task item
1. Numbers: all values in abstract, Sections 6.1 to 6.6, conclusion and Tables 3 to 8 (plus S2 to S6) reproduce from raw CSVs/logs. One text/table mismatch (mean rank 2.27 vs 2.28) and one cosmetic half-up rounding case (Fruits-360 FPTM 91.66 vs 91.67 exact half-up).
2. Fairness: epochs identical for all TM models (15, 8 on Fruits-360). All hyperparameters match Table S1. Deviations: seeds 2/3 LogRegR lack the one-decade grid extension; RidgeS grid edges never extended; TM baselines untuned.
3. Statistics: computed correctly. Reporting issues: TOST margin unjustified, equivalence is average-only, multi-seed ties hidden, win counts include sub-0.3% margins.
4. Timing: timing pass isolated and Table S6 reproduces, but inference is timed on 2 to 3 epoch models (up to 20x more literals than the reported models), "full training" is an extrapolation, reservoir time is extrapolated from random images, and the 6.1x CoTMR ratio mixes 1-thread TMU with 2-thread FPTM in non-isolated runs.

## Major issues (with fixes)
M1. Inference and training-time claims do not describe the reported models (T1, T2, T5). Fix: isolated timing pass on the selected models, equal thread counts for TMU and FPTM, report measured full training time; otherwise drop the 6.1x figure and relabel the times as estimates.
M2. Baseline tuning and seed coverage (F1, check 3 counts). TM/CoTM settings untuned and single-seed, while the reservoir and linear readouts are tuned. Fix: small T/s validation sweep for TM/CoTM or explicit statement; report win counts with a margin; optionally 3 seeds for TMR/CoTMR on the 10 small datasets.
M3. Equivalence claim with LogRegR (S1 to S3). Fix: justify the 2% margin a priori, add a bootstrap or Wilcoxon-based CI, and write "matches on average over 20 datasets"; mention the per-dataset spread (-2.7% to +7.5%).

## Minor issues (with fixes)
m1. Mean rank 2.27 (text) vs 2.28 (Table 3). Use one value.
m2. Seeds 2/3 LogRegR without grid extension on 5 edge selections; RidgeS edge alpha not extended (Carbon, Pets at 1000; Brain MRI at 0.01). Run the extensions or state the deviation.
m3. Multi-seed RvFTM vs LogRegR: state 3 wins, 2 ties, 5 losses.
m4. Tie rules (validation ties in epoch and regularization selection) undocumented; Magnetic tile LogRegR changes 95.13 vs 94.38 with the tie rule. State "first/smallest value wins" or choose by a documented rule.
m5. Nondeterministic FPTM runs (Table S5 selected config 89.66% vs main run 89.80%, same seed). Disclose.
m6. Fashion-MNIST FPTM macro-F1 from a rerun (88.59% accuracy) while accuracy is from the original run (88.74%); the original .pred was overwritten. Report both metrics from one run.
m7. Table S6 caption: reservoir time is min-of-3 on 2000 random images times N, not a pass over the dataset. Correct the caption.
m8. Inference timer resolution 1 ms; small test sets quantized. Repeat and use a finer timer.
m9. Table 8 shows only the 2n TMR in sparse format; add the n-clause TMR of Table 3 in sparse format for a like-for-like comparison. Also state that TMR(2n) sparse is smaller than RvFTM on 6 datasets.
m10. Fashion-MNIST served for reservoir selection and is also a test dataset; report statistics without it or state it.
m11. Reproducibility hygiene: esn_baselines.csv mixes 8- and 9-column rows; tm_compare.csv still holds the superseded 5-epoch CoTM rows and old-reservoir TMR rows; core-grid LogReg convergence is not recorded (one extension row, EuroSAT C = 0.001, did not converge). Clean before releasing logs.
m12. Wilcoxon method (exact vs normal approximation with zero differences) should be named.

## Recommendation
Minor revision. The accuracy, macro-F1, memory and statistics are exactly reproducible from the raw results. The remaining work is a clean timing pass (or relabelled timing claims) and more careful wording of the win counts and the equivalence claim.
