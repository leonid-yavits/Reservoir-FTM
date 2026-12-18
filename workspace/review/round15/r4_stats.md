# R4 stats audit log (round 15)
# SUMMARY AND RECOMMENDATION (written at end; see details above)
Recommendation: minor revision (numbers essentially reproduce; several labelling and claim support fixes are mandatory before submission).
Reproduced exactly: every cell of Table 3, Table 4, Table 5, Table 6, Table 7, Tables S3, S4, S6 (timing pass) and all 6.1 to 6.5 counts, means, Friedman, Wilcoxon and Holm values, from the raw CSVs, per epoch logs and .pred files (scripts in /tmp/r4).
MAJOR
1. Holm corrected p for RvFTM vs LogRegR and vs RidgeS is 0.0515 (authors' own stats.json too), printed as "p = 0.05". Not significant at 0.05. Print "p = 0.052"; keep "more accurate on average" wording; never "significant".
2. Cover letter uses stale seed 1 numbers: 18 of 20 -> 19 of 20; 7.3% -> 7.1%; 1.41% -> 1.24%.
3. Seed description contradicts the runs: Sec. 3.1 "the seed is 1", "One reservoir configuration and one seed serve all 20 datasets", Table S1 "reservoir seed 1", "FPTM seed 1". Each seed draws its own reservoir.
4. Hardware: Sec. 5.3 "All experiments run on an Intel Xeon ... two cores" is false for the 100 epoch runs (h100 package). Table S6 LogRegR column comes from the h100 seed 1 run, not the 2 core timing pass.
5. Timing/inference values come from 3 epoch models with up to 35x the literals of the reported models; "trained RvFTM readout needs 12.7 us" is mislabelled. Re-measure on the final models or label "after three training epochs".
MINOR: literals per clause text (19 of 20, only CUB larger); FER-2013 exact tie RvFTM = RidgeS (13 wins, 1 tie; ranks 2.58 and 3.85); Table S7 four mis-rounded cells; Table S2 is seed 1 only; Table S1 linear grid description does not match code, upper edge never extended (C=1 in 13 of 60 runs); unstated tie rules (linear val ties, Fruits-360 RvFTMV tie); F1 p=8.3e-3 uncorrected; 95% CI unadjusted; Sec. 6.5 and Table 8 seed labels; outdated contribution bullet.

---
# DETAILED LOG

## Read: highlights, cover letter, abstract
- Abstract: RvFTM best on 16 datasets vs five baseline TMs; +7.1% over FPTM pixel bits; more accurate than LogReg on same reservoir bits; memory <=128 KB on 14/20.
- Highlights: 16 of 20; 7.1%.
- Cover letter: "RvFTM or its hybrid variant is most accurate on 18 of 20"; "+7.3% on average"; "1.41% more accurate than logistic regression". 7.3% conflicts with abstract/highlights 7.1% (to verify).
- Cover letter "1.41% more accurate than logistic regression" conflicts with paper results/conclusion "1.24%". Cover letter "18 of 20" (RvFTM or hybrid best of TMs) conflicts with paper 6.1 "19 datasets" (to verify).
## Read: paper sections 5-7 (claims list extracted for recomputation)
## Read: supplementary
- Table S1 row FPTM says "FPTM seed 1" while main text says three seeds (check).
- Table S2 gives one alpha/C per dataset, but selection is per seed (check which seed or whether all agree).
- Table S7 Weather RvFTM-H 88.09 vs Table 3 88.10 (acc.json 88.095: half-rounding inconsistency between generators).
## Check 1: Table 3 recomputation (own script /tmp/r4/load.py, selection = TM CSV selected epoch, linear = max val row per seed, first row on val ties)
- All 180 Table 3 cells and the Mean row match my recomputation to 2 decimals. paper/gen/acc.json matches my means to 1e-14.
- .pred files of all 180 FPTM runs reproduce test_at_best_val exactly.
- Validation ties in linear grid (9 cases, e.g. LogRegR animals6 s3 C=0.01 vs 0.001 equal val .58091, test .57886 vs .56152): paper takes first (base grid) row. Tie rule is unstated. MINOR.
- EXACT TIE found: FER-2013 RvFTM and RidgeS both 9797/21534 correct = 45.4955%. CSV 5-digit rounding makes RvFTM look 0.0004% higher. With exact counts mean ranks: RvFTM 2.575 (paper 2.55), RidgeS 3.85 (paper 3.88). Affects "RvFTM exceeds RidgeS on 14 datasets" (check). Weather FPTM = RidgeS exact tie too (85.42).
- Table S3 (macro-F1) all cells, Mean and Mean rank match recomputation (FPTM macro-F1 recomputed from .pred).
## Check 2: text claims, section 6.1 (recomputed in /tmp/r4/claims.py)
- Friedman p: 9.44e-23 (CSV values) / 1.0e-22 (exact counts). Paper 9.4e-23: OK.
- Best of 7 TMs on 19 (only CUB fails), best of 9 on 12, CUB CoTMR margin 0.217: OK.
- RvFTM strictly > five baselines on 16 (fails: Fruits-360, Sign digits, CUB, Carbon): OK.
- Mean ranks OK with CSV values; with exact counts RvFTM 2.575, RidgeS 3.85 (FER-2013 exact tie). MINOR.
- RvFTMV: H on 15, mean 73.543: OK. Fruits-360 mean validation is an exact tie (RvFTM vs RvFTM-H); tie went to RvFTM; unstated. Per-seed selection would give 73.50. MINOR.
- RvFTM-FPTM: 20/20, mean 7.140, max 25.245 GTSRB, top 5 order OK.
- TMR>TM 18, 4.93; CoTMR>CoTM 19, 6.79: OK.
- RvFTM vs TMR 20/20, 16.10; vs CoTMR 16, 2.71; Holm 1.53e-5 and 2.83e-3: OK.
- RvFTMV vs better CoTM 3.81, better TM 17.09: OK.
- **RvFTM vs RidgeS: Holm adjusted p = 0.0515; vs LogRegR Holm adjusted p = 0.0515 (raw 0.0296 and 0.0172).** Paper prints "Holm corrected p = 0.05". 0.0515 > 0.05, so neither is significant at alpha 0.05 after the paper's own correction. Printing 0.05 hides this. MAJOR (claim support).
- RvFTM vs RidgeS wins: 14 with CSV values, but exact counts give 13 wins, 6 losses, 1 tie (FER-2013). Paper "exceeds ... on 14": MINOR fix to "13 datasets, with one tie".
- LogRegR: 14/6, mean 1.238, paired t CI 0.305 to 2.171, Wilcoxon raw 0.0172: OK.
- Macro-F1 claims (3.5, 10.0, 1.7, 15/20, p=8.3e-3, Mtile 14.7 to 21.3, 92.5): OK. p=8.3e-3 is uncorrected and not labelled so. MINOR.
## Check 3: section 6.2 and Table S7
- RvFTM std range 0.019 to 1.547, median 0.536; 58/60 paired wins (exceptions Pets s2, Weather s3); gain <= max std only on Pets; seed-by-seed best TM 18/19/19: all OK.
- Table S7 uses sample std (ddof=1). Four cells mis-rounded (generated from 5 digit CSV values, not exact counts):
  - Brain MRI FPTM std: exact 0.635138, printed 0.63, should be 0.64.
  - Intel scenes RvFTM-H std: exact 0.554777, printed 0.56, should be 0.55.
  - GTSRB RvFTM-H std: exact 0.544796, printed 0.55, should be 0.54.
  - Weather RvFTM-H mean: exact 88.095238 (197,197,198 of 224), printed 88.09, should be 88.10 (Table 3 prints 88.10, so the two tables disagree).
  MINOR.
## Check 4: epoch selection
- All 480 per-epoch logs (180 FPTM, 300 TM incl. doubled TMR) have 100 epochs; CSV selected epoch = first argmax of validation accuracy; test and literal count at that epoch match the CSV. OK.
## Check 5: memory (Tables 5, 6, 7; own formula implementation /tmp/r4/mem.py)
- Table 5: all 180 cells and geometric means match (literal counts = mean over seeds). Table 6 8-bit row matches (69, 77, 97, 1468, 1163, 2951, 2322, 23, 60).
- RvFTM 49.4 to 2166.9 KB; <=64 KB on 4, <=128 on 14, <=256 on 16; 8-bit <=128 on 15; reservoir 8-bit 9.97 KB; LogRegR 8-bit smaller on 19: all OK.
- Table 7: all cells match; RvFTM > doubled TMR on 20/20 by 14.06; sparse ratios 2.74 (1.057 to 10.63) and 1.72 (0.798 to 2.667): OK.
## Check 6: seed and platform labelling
- Each seed uses its own reservoir draw (prep logs: seed 1,2,3). But Sec. 3.1 says "the seed is 1" and "One reservoir configuration and one seed serve all 20 datasets"; Table S1 says "reservoir seed 1" and "FPTM seed 1". These contradict Sec. 5.4 and the actual runs. MAJOR (reproducibility description).
- Sec. 5.3 "All experiments run on an Intel Xeon ... two cores and 7 GB": main 100 epoch runs were made with the h100 run package (README: H100 machine, FPTM_JOBS=4 x 8 threads, CSV/log paths /data/harelsh/...). Only the timing pass (results/esn_timing.csv, res_timing.json) is from the 2 core machine. MAJOR (wrong hardware statement for the main results).
- Table S6 LogRegR fit time column is taken from the h100 linear.csv seed 1 rows (paper_analysis.py line 148: FIT from RH linear.csv, sd==1), e.g. Fashion-MNIST 94.9 s = L_fmnist_s1 fit_s, not from the 2 core timing pass. Caption says all times are on the 2 core Xeon. Mislabelled. Seeds 2 and 3 of the same fit took 246.3 s and 344.4 s (shared machine load), so this column is not a controlled timing.
- Table S2 lists the seed 1 selection only (code: PARAM set only for sd==1). Selection differs across seeds on 18 of 20 datasets. Caption must say seed 1 or list all seeds.
- Table S1 linear grids vs h100 code: ridge base grid {0.1..1000} plus 0.01 always; LogRegR base {0.01,0.1,1} plus 0.001 always, max_iter=300 in both (gridext.py). "one more decade, with up to 5000 iterations, where an edge value is selected" does not describe these runs. Upper edge never extended although C=1 is selected in 13 of 60 seed runs (Mtile x3, CUB x3, Face mask x2, Brain MRI x2, Carbon, Crack, Weather) and alpha=1000 in 5. Baseline may be under tuned exactly where the claim vs LogRegR is decided.
## Check 7: Table S4, literals, timing (Table S6 and Sec. 6.3)
- Table S4 all cells match (means over seeds). Literals per RvFTM clause: FER 22.08 min; Mtile 37.06, Fruits 37.19, CUB 53.73 max.
- MISMATCH: text "On 17 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average ... The clauses grow larger on three datasets ... CUB ... Magnetic tile and HAM10000". With 3 seed means, 19 of 20 datasets lie in 22.1 to 37.2; only CUB (53.7) is larger. HAM10000 is 27.9 and Magnetic tile 37.1 (below Fruits-360 37.2). Stale text from an older run.
- Timing pass (results/esn_timing.csv, logs/TIME_*): 0.757x geomean, faster on 19 (not Fashion-MNIST), median 4.006 s, 0.422 to 69.05 s, reservoir max 90.36 s, inference median 12.67 us, 1.00 to 2037.1 us, 0.53 to 1.00 ms/image: all reproduce.
- LABELLING ISSUE: the timing pass is a 3 epoch, seed 1 run. Its models hold up to 35x (RvFTM Mtile 777,670 vs 22,238), 27x (CUB 28.6 M vs 1.07 M), 20x (HAM) the literals of the reported 100 epoch models; median 2.2x. "the trained RvFTM readout needs 12.7 us per image ... up to 2,037 us" therefore does not describe the reported models. Cross check on the 100 epoch logs (h100 machine, 8 threads, not comparable in absolute terms): CUB 42 us/img at the selected epoch. Epoch time ratio over full 100 epoch logs: 0.657 geomean, faster on 19 (direction holds).
## Check 8: Fig. 4 / Table 8 / published comparison
- sweep.json and fptm.csv S100 rows: c20 RvFTM 89.64% with 36,575 literals; FPTM c512 89.27% with 121,879; c20 memory 100.6 KB: OK. Fig. 4 is seed 1 and says so. Sec. 6.5 "With 20 clauses per class, RvFTM reaches 89.64% with a model memory of 101 KB" and Table 8 do not say seed 1 (Table 8 rows 90.11/90.77 are 3 seed means; the 20 clause value is seed 1). Add labels.
- Table 8 differences: CoTM 50 clauses 3.32 below; others 1.07 to 4.57 above: OK.
## Check 9: cover letter and highlights
- Highlights: 16 of 20, 7.1%: OK.
- Cover letter numbers are the old seed 1 values: "18 of the 20" (seed 1 best TM count 18; 3 seed mean gives 19), "7.3%" (seed 1 gain 7.25; mean 7.14 -> 7.1%), "1.41%" (seed 1 LogRegR gap 1.408; mean 1.24%). All three must be updated.
## Check 10: statistics
- Per-seed RvFTM vs LogRegR: seed1 +1.41 (16 wins, p .0073), seed2 +1.18 (14, p .0296), seed3 +1.13 (14, p .0442). Sign test 14/20 p=0.115. Paired t p=0.012.
- Holm-consistent CI (Bonferroni level for 3 remaining tests, 98.3%) 0.07 to 2.41; for 8 tests (99.4%) -0.13 to 2.61. The quoted 95% CI 0.3 to 2.2 is unadjusted while the p value is Holm adjusted; say "unadjusted" or report the adjusted interval.
- Friedman then Wilcoxon plus Holm is an accepted protocol; fine.
- Intro contribution bullet "repeated runs of the FPTM models and the linear readouts under different reservoir draws" is outdated: all nine models now run with three seeds.

