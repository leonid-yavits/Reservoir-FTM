Context: you review an unpublished manuscript intended for a high-impact Elsevier journal (JIF percentile above 85; the venue is not fixed). Judge the paper on its scientific merits (novelty, soundness, rigor, significance, clarity), not on fit to any journal scope.

Files (read only):
- /home/claude/rvftm/review/round15/paper.txt (main paper, text extracted from PDF; ligatures "fi"/"ff" may be dropped, e.g. "classication", which is not an error)
- /home/claude/rvftm/review/round15/supplementary.txt, highlights.txt, cover_letter.txt
- LaTeX source: /home/claude/rvftm/paper/main.tex, supplementary.tex
- Code: /home/claude/rvftm/src (reservoir.py class LocalESN, prep_esn.py, paper_analysis.py, fill_paper.py), /home/claude/rvftm/h100/src (TM and FPTM run scripts), FPTM reference code /home/claude/rvftm/fptm_ref
- Results: the paper's main results are 100-epoch runs with 3 seeds in /home/claude/rvftm/results/h100/{fptm.csv,tm.csv,linear.csv}; per-epoch logs and .pred files in /home/claude/rvftm/logs/h100; generated numbers in /home/claude/rvftm/paper/gen/*.json; timing in /home/claude/rvftm/results/esn_timing.csv and res_timing.json; screening in results/esn_select.csv, esn_confirm.csv.

CONFIDENTIALITY (mandatory): the manuscript, code and results are confidential and unpublished. Make NO outbound transfers of any kind (no email, upload, post, repository, form, connector). Web searches only with generic public terms or titles of already published papers; never put this paper's title, method name, results, numbers or distinctive phrases into a query or URL. Do not modify any file except your own log file.

LOGGING (mandatory): write findings incrementally to your log file after each section you read, each check and each verdict, never only at the end. Put a short summary and recommendation (accept / minor / major / reject) at the top when done.

Author's house style (do not flag compliance as a problem): no limitations section and no apologetic language by design; "%" for differences; no mid-sentence dashes; the paper deliberately makes no interpretability claim.

Output: concrete, actionable issues, each with location, evidence and a specific fix (exact replacement text where possible). Separate MAJOR from MINOR. Return a summary of at most 15 lines as your final answer.
# Round 15, Reviewer 1 (senior ML reviewer) log

## SUMMARY AND RECOMMENDATION: MAJOR REVISION
The paper is clear, honest in its selection protocol (val-based epoch and config selection, 3 seeds, Friedman/Wilcoxon/Holm), and all headline numbers in the paper reproduce from paper/gen/acc.json and stats.json. Novelty is a composition of known parts (random ESN features + thermometer + FPTM), so acceptance rests on evidence. Four gaps would likely drive rejection at a JIF top-15% venue: (1) the comparison set omits the standard TM image models and any cheap standard edge classifier; (2) the 7.1% headline mixes "reservoir" with "better booleanization" and lacks a no-recurrence ablation; (3) the readout-vs-logistic-regression claim is not significant after Holm (p = 0.0515, printed as 0.05) and the linear grids hit edges without the extension Table S1 describes; (4) "memory efficient" is not dominant (FPTM-pixels, RidgeS and 8 bit LogRegR are smaller) and the 8 bit memory has no 8 bit accuracy. The cover letter carries stale numbers.

## ISSUES RANKED BY REJECTION RISK

### MAJOR
M1. Missing standard comparators (Sec 5.2, Tables 3, 5, 8). Evidence: baselines are non-convolutional TM/CoTM (TM mean 51.4%); Table 8 shows CTM 91.5%, conv CoTM 91.18%, FPTM with conv booleanization 92.18-94.68% vs RvFTM 90.11% on Fashion-MNIST; no CNN/BNN/MLP reference. Fix: run CTM and convolutional CoTM (TMU) and FPTM with the [16] booleanization on all 20 datasets at matched clauses and epochs; add a memory-matched (about 100 KB) int8 CNN or BNN, an MLP on states, and LogReg on pixel bits. Report them in Tables 3 and 5 and in Fig. 3.
M2. Confounded reservoir-vs-pixels gain and missing ablations (Sec 3.2, 5.2, 6.1; abstract "7.1%"). Evidence: pixels get a 2 bit code at fixed 0.33/0.66; reservoir states get 3 bits at per-state training quartiles. No W = 0 (random filters plus pooling, no recurrence), p, F or q ablation; the Sec 3.1 "Each design choice serves the readout" paragraph is unsupported. A tanh ablation exists in results/ABLATION_NOTANH_table.csv but is unreported. Fix: add FPTM on per-channel-pixel quartile 3 bit codes; add a table with W = 0, p in {2,4,7}, q in {2,3,4}, quartile vs fixed thresholds, tanh on/off. Restate the headline against the best pixel code.
M3. Readout claim vs logistic regression (abstract, Sec 6.1 l.1042-1050, Sec 6.6, conclusion, cover letter). Evidence: stats.json Holm p = 0.0515 for RvFTM vs LogRegR and vs RidgeS (paper prints 0.05); TOST at 2% margin p = 0.052. LogRegR selects grid edge C = 0.001 in 8/60 seed runs, RidgeS an edge in 7/60; no 1e-4 or 1e4 value was run in results/h100/linear.csv, contrary to Table S1 ("one more decade ... where an edge value is selected"). RvFTM-H and RvFTMV are significant vs LogRegR, but they see pixel bits that LogRegR does not. Fix: extend grids until interior for every seed and rerun; add LogReg on hybrid bits; print "Holm corrected p = 0.052". If still not significant, abstract text: "It reaches a 1.24% higher mean accuracy than a logistic regression readout of the same reservoir bits, and it stores no real valued weights."
M4. "Memory Efficient" framing (title, abstract, highlight 5, Sec 6.3, Table 6). Evidence: geo mean FPTM 69 KB, RidgeS 91 KB vs RvFTM 120 KB; at 8 bit LogRegR 60 KB vs RvFTM 77 KB, smaller on 19 datasets; Table 6 has no 8 bit accuracy (gen/tab_int8_rows.tex memory only). Fix: quantize reservoir weights, biases and thresholds to int8, re-booleanize, report accuracy and bit flip rate; state the supported claim: "RvFTM and RvFTM-H lie on the accuracy-memory Pareto front of the nine models" (verify per format), and "RvFTM needs the least memory of the TMs that exceed 65% mean accuracy".
M5. Tuning parity (Table S1, S5, Sec 5.3). Evidence: the reservoir was screened with the RvFTM readout (Table S5); vanilla TM (T=25, s=10) and CoTM (2000 clauses, T=2000, s=10) use untuned defaults; CoTM best epochs often 4-15; FPTM T, S, L, LF origin not stated. Fix: give each TM the same validation search budget on Fashion-MNIST (T, s, clauses), or show the selected reservoir is also best under RidgeS; state where FPTM settings come from.
M6. Cover letter stale numbers. Evidence: "18 of the 20" (paper 19, verified), "7.3%" (paper 7.1%), "1.41%" (paper 1.24%). Fix: copy the abstract numbers into the cover letter.
M7. Fixed-front-end motivation unsupported (abstract first sentence, Sec 6.6 Outlook). No robustness evidence for an analog reservoir. Fix: add Gaussian noise on states before the thermometer at several SNRs and threshold drift, report accuracy; or move the front-end motivation out of the abstract's first sentence.

### MINOR
m1. Sec 3.1 "the seed is 1" vs Sec 5.4 "Each seed draws a new reservoir". Replace with "The main results use reservoir seeds 1, 2 and 3 (Section 5.4)."
m2. Highlight 2 "One fixed reservoir serves 20 datasets": filters are 5x5x1 for Fashion-MNIST and 5x5x3 otherwise, and draws differ by seed. Replace: "One reservoir configuration serves 20 datasets, and only the readout is trained".
m3. Highlight 5 and Discussion third observation: memory scaling with included literals is a property of sparse storage (cf. REDRESS [11]); present it as a measured comparison, cite [11].
m4. Abstract "RvFTM is the most accurate on 16 datasets" -> "RvFTM is more accurate than all five baseline Tsetlin machines on 16 datasets."
m5. Table S7 lacks TM, TMR, CoTM; add them. Report seed-level paired tests for the LogRegR comparison as well.
m6. Fruits-360 validation is from the same sequences (val about 99.9%, best epochs 3-7): epoch selection is noise there. Use sequence/track-disjoint validation for Fruits-360 and GTSRB.
m7. CUB birds (3.9%) and Oxford Pet (12.8%) are near chance at 32x32; add a chance-level column to Table 2 and report win counts with and without them.
m8. Pixel FPTM peaks at epoch >= 90 in 12/60 runs vs 7/60 for RvFTM: add a 200 epoch check on a few datasets to show the 7.1% gain is not an epoch artifact.
m9. Fig. 4 is seed 1 only; state it in Sec 6.3 text or add seeds.
m10. Unreported RidgeB results (results_E100.txt) and the tanh ablation: add to supplementary.
m11. "Wilcoxon p = 0.02 without correction": print 0.017.
m12. Data availability: deposit the result logs with the code instead of "on request".

## WHAT MAKES IT CLEARLY ACCEPTABLE
M1 (conv TM + small CNN/BNN references), M2 (matched pixel code + W = 0 ablation), M3 (tuned linear baselines, correct p values, hybrid LogReg) and M4 (int8 accuracy + Pareto statement). With these, the paper can claim a fixed, untrained feature stage that lifts every TM type and sits on the accuracy-memory Pareto front.


## Progress log
- Started. Read COMMON.md.
- Read highlights + cover letter. FINDING (major, consistency): cover letter numbers disagree with paper/highlights: cover says "most accurate on 18 of 20" (paper: 19 of 20 among seven TMs; 16 for RvFTM alone vs five baselines), "7.3% on average" (paper/highlights: 7.1%), "1.41% more accurate than logistic regression" (paper: 1.24%). Cover letter is stale; fix to match paper.
- Read abstract, Sec 1-5 (paper.txt l.1-620). Notes:
  * Novelty: combination ESN + thermometer + FPTM readout. Incremental composition of known parts; significance must rest on evidence (accuracy gain over FPTM-pixels, memory). Literature on TM booleanization of learned/fixed features (e.g. CNN-feature + TM, TM composites) needs positioning.
  * Selection: reservoir config selected on Fashion-MNIST validation only, then fixed (good). FPTM hyperparameters fixed across datasets (n, T, S, L, LF) - origin of these values? check supplementary.
  * Baseline TM/CoTM: TMU, dense format; hyperparameters? check supp. Tuning parity is a key reviewer concern.
  * Epoch selection by best val accuracy per model (fair if applied to all TMs; check code).
  * Validation leakage notes on GTSRB/Fruits (val from same tracks) - only affects model selection, acknowledged.
- Sec 6.1 Table 3 read. Abstract claim "most accurate on 16" = RvFTM alone vs 5 baselines (consistent with text l.664). LogRegR comparison: +1.24%, Holm p=0.05 (borderline; at alpha 0.05 'p = 0.05' is not clearly significant). Abstract states "more accurate than a logistic regression readout" flatly.
- Read Sec 6.1-7 (l.620-1410). Notes:
  * MEMORY CLAIM vs title "Memory Efficient": RvFTM is not the smallest model. FPTM on pixels 69 KB vs RvFTM 120 KB (geo mean); RidgeS 91 KB (32 bit), 23 KB (8 bit); LogRegR 60 KB at 8 bit vs RvFTM 77 KB, smaller on 19 datasets, and only 1.24% less accurate. A referee will say the memory advantage holds only against dense-format TMs and TMR in sparse format. The title and the "memory efficient" framing are the main narrative risk. Need an accuracy-memory Pareto statement that holds (e.g. Pareto front over TMs; or at equal memory budget).
  * Abstract memory claim ("fits within 128 KB on 14 of 20") is absolute, not comparative; it does not show efficiency relative to anything.
  * Missing non-TM reference baselines (tiny CNN / BNN / MLP at matched memory, logistic regression on pixel bits, random conv features without recurrence). An ML lead referee will flag this as the first or second reason to reject: "is the TM readout competitive with the cheapest standard edge classifiers?". Paper restricts to fixed/absent extractors by design (l.576), which a referee will read as choosing the comparison set.
  * Table 7: TMR with 2n uses T=50, s=10; need to check Table 3 TM/CoTM hyperparameters and whether TM baselines were tuned at all (tuning parity).
  * Fig 4: 20-clause models use L=150, LF=75; 512 clause uses T=32: per-point settings differ, need to state if pixel FPTM got the same treatment.
  * CUB birds 3.9%, Oxford Pet 12.8%: near-useless accuracies at 32x32; claims of "most accurate" on those are not meaningful; CUB has 200 classes in the official release, table says 199 (check).
  * Sec 3.1 says "the seed is 1" and "drawn once... never changes", Sec 5.4 says each seed draws a new reservoir. Clarify.
  * Conclusion/Discussion consistent with abstract (16, 7.1%, 1.24%, 14.1%, 2.7x).
- Read supplementary (S1-S7). Notes:
  * TUNING PARITY (major): Reservoir config was screened with the RvFTM readout itself (Table S5, FPTM at 200 clauses), so the shared front end is tuned for the proposed readout and not for TMR/CoTMR/LogRegR. FPTM T,S,L,LF: origin not stated. Vanilla TM (T=25, s=10) and CoTM (2000 clauses, T=2000, s=10) are untuned fixed defaults; no per-model search on validation. Linear readouts get a validation grid. RidgeS alpha=1000 selected at grid edge for Oxford Pet and Carbon defects with no extension (LogRegR got an edge extension rule).
  * BOOLEANIZATION CONFOUND (major, most likely rejection reason for the 7.1% headline): FPTM on pixels gets a 2 bit thermometer with fixed global thresholds 0.33/0.66, while the reservoir states get 3 bits at per-feature training quartiles. The 7.1% gain therefore mixes "reservoir features" with "3 adaptive bits vs 2 fixed bits". Fix: add FPTM on per-pixel-channel quartile 3 bit thermometer (and/or 3 or 4 fixed thresholds); also LogReg on pixel bits.
  * MISSING ABLATIONS: no W=0 (no recurrence, i.e. random conv filters + pooling) ablation, no pooling size p / F / thermometer bits q / quantile vs fixed thresholds ablation. Without W=0 the paper cannot attribute the gain to reservoir computing rather than random conv features (cf. Saxe et al., Jarrett et al. cited in Sec 2.2).
  * Table S5: selected config has best val (90.92) but lowest test (89.66) - correctly selected on val; good practice; fine.
  * CUB birds "199 classes" is explained (a distribution with 9,417 images); still flag that it is a non-standard subset, OK.
  * Seeds: 3 seeds, std reported for only 6 models (S7); TM, TMR, CoTM omitted. Minor.
- CHECK stats.json: RvFTM vs LogRegR Holm-corrected p = 0.0515 (paper prints "p = 0.05"); RvFTM vs RidgeS Holm p = 0.0515 also. At alpha 0.05 these are NOT significant after correction; rounding to 0.05 is misleading. TOST equivalence at 2% margin p=0.052. By contrast RvFTM-H vs LogRegR Holm p = 0.019 and RvFTMV vs LogRegR uncorrected p = 0.004 (15/5). FIX: print p = 0.052; base the abstract's logistic regression claim on RvFTM-H or RvFTMV (significant), or soften to "higher mean accuracy (1.24%) on 14 of 20 datasets".
- CHECK results_E100.txt (seed 1): RidgeB (ridge on bits) column exists in results but is not reported in the paper. Fruits-360 best val epochs at e3-e7 for FPTM models (val from same image sequences, val near 99.9%): epoch selection there is effectively tie-breaking on a saturated val; CoTM/CoTMR best epochs often e4-e15 (suggests untuned T=2000 settings).
- CHECK linear baseline tuning (results/h100/linear.csv, h100/src/baselines.py, gridext.py): main runs use LogReg C in {0.01,0.1,1} plus one extension to 0.001 (max_iter 300), Ridge alpha {0.1..1000} plus 0.01. No 1e-4 or 1e4 values were run. LogRegR selects the edge C=0.001 in 8 of 60 seed runs (Intel, Animals, Pet, Carbon, FER-2013); RidgeS selects an edge in 7 of 60 (alpha=1000 on Pet x3, Carbon x2; 0.01 on Brain MRI, GTSRB). Supplementary Table S1 says "one more decade, with up to 5000 iterations, where an edge value is selected": this does not match the reported 100-epoch runs (that rule exists only in the older gridext2 runs). FIX: extend the grids until the selected value is interior for every seed, rerun, and update Table S1 and Section 6.1; or correct the Table S1 text.
- Unreported evidence in repo: MLP on states (Fashion-MNIST, older config) 89.23%; ridge on bits (RidgeB) for all datasets; tanh ablation table. An MLP readout and RidgeB are natural baselines a referee will request.
- VERIFIED win counts from paper/gen/acc.json: RvFTM > five baselines on 16 (losses to CoTMR on Fruits-360 by 0.09, Sign digits 0.16, CUB 0.22, Carbon 2.67); RvFTM or RvFTM-H best of seven TMs on 19; best of all nine on 12; RvFTM-H > five baselines on 18. Paper numbers correct. Cover letter "18 of 20" for "RvFTM or its hybrid" is wrong (19).
- CHECK convergence: best val epoch >= 90 in 12/60 pixel FPTM runs vs 7/60 RvFTM runs; pixel FPTM slightly less converged at 100 epochs (minor; the 7.1% gain may shrink with more epochs; [16] used 1000 epochs). Mean gap between best-any-epoch test and val-selected test is 1.28% (selection on val is honest).
- CHECK 8 bit memory (Table 6): memory recomputed at 8 bit, but no accuracy measured with 8 bit reservoir weights, biases and thresholds (gen/tab_int8_rows.tex only has memory). The 77 KB figure is unsupported until accuracy at 8 bit is shown. FIX: quantize reservoir and thresholds to int8, re-booleanize, report accuracy and bit flip rate (readout can be reused); quantize linear readouts likewise.
- FAIRNESS of RvFTM-H/RvFTMV vs LogRegR: RvFTM-H uses pixel bits in addition; LogRegR sees reservoir bits only. LogReg on hybrid bits is missing, so RvFTM-H vs LogRegR significance cannot carry the readout claim either.
- MISSING strongest TM image baselines: CTM and convolutional CoTM (both in TMU) and FPTM with the convolutional booleanization of [16] are the standard TM image models; Table 8 shows they beat RvFTM on Fashion-MNIST (91.5-94.68 vs 90.11). Baselines used (non-convolutional TM, CoTM) are known to be weak on images (TM mean 51.4%). Referee will call them straw men.

- DONE. Novelty web check (generic query on TM image features) found no direct prior combination; limited check only.
# R2 reservoir computing review (round 15)

## Summary and recommendation: MAJOR REVISION
The LocalESN description (Eq. 1, Fig. 1, Algorithm 1, parameter, memory and MAC counts) matches src/reservoir.py exactly. No test leakage in configuration selection. Three substantive problems remain. (1) The paper never shows that the recurrence matters. The authors' own earlier non-recurrent random convolution reservoir (same F, k, p, seed, FPTM, 15 epochs) is as accurate as LocalESN with the FPTM readout (mean -0.21%, 11/9 wins, Wilcoxon p=0.99). My ablations with rho=0 give changes below 1% on most sets, while the recurrence costs 56% of reservoir MACs and weights. (2) The convergence numbers report a float32 round-off floor (5e-8) over 300 columns, while images have 28 columns. (3) Seed statement contradiction: "the seed is 1" and "one seed serves all 20 datasets" versus three reservoir draws per dataset. Related work is dominated by 20 references from one group and omits core ESN references.

## Issues

### MAJOR
M1. No evidence that the recurrent dynamics matter (Sec. 3.1, Sec. 6, Table S5).
 Evidence: results/image_comparison.csv (ConvReservoir, no recurrence, F=32, k=5, p=4, seed 1, 15 epochs) vs results/esn_fptm.csv (LocalESN): RvFTM mean diff -0.21% (11 W / 9 L, Wilcoxon p=0.99), RvFTM-H +0.38% (10/10, p=0.52); GTSRB -7.4% for LocalESN. Own ablation (LocalESN code, g=4, only rho and a changed, ridge readouts): states test differences paper vs memoryless (rho=0, a=1): Sign digits +2.7%, Magnetic tile +1.5%, GTSRB +0.5%, EuroSAT +0.3%, FMNIST +0.3%; on bits: -2.2% (Magnetic tile), -5.8% (GTSRB), +2.9% (Sign digits), +2.1% (EuroSAT), +0.3% (FMNIST). esn_select.csv: rho 0.5 vs 0.9 changes ridge validation accuracy by 0.2%. The recurrence costs 2.4M of 4.3M MAC per image and 12.0 KB of 21.5 KB of reservoir weights.
 Fix: add an ablation table (all 20 datasets, FPTM readout, 3 seeds, 100 epochs) with (a) the paper reservoir, (b) rho=0 with leak a=0.3 (temporal integration only), (c) rho=0, a=1 (memoryless random convolution, tanh, pooling), each with its own validation-selected g. Report accuracy, MACs and memory. If (c) matches (a), either reframe the front end as a fixed random feature extractor, or show a task class (e.g., shifted or occluded images) where the recurrence helps. Also report rho in {0, 0.5, 0.9, 0.99} for RvFTM on Fashion-MNIST validation in Table S5.
M2. Convergence numbers (Sec. 3.1, "Their normalized distance falls to 0.16 after 14 columns and to 5x10^-8 after 300 columns").
 Evidence: re-run with the seed-1 reservoir on real image columns: 0.08-0.11 after 14 columns, 0.015-0.025 after 28, 3-4e-8 after 300 in float32 but 1e-11 to 3e-11 in float64. The 5e-8 value is float32 round-off. 300 columns is 10x the image width, and each image restarts from h0=0, so the ESP is not what makes the feature map well defined.
 Fix (replacement text): "Driven by the same image columns from two different initial states, the states of the reservoir converge. Their distance, normalized by the initial distance, falls to about 0.1 after 14 columns and to about 0.02 after the 28 columns of an image (mean over 20 sequences of real image columns). The state at step t thus depends mainly on the current patches and on about the last 10 columns." Define "normalized distance" and state the input sequences used. Delete the 300 column value.
M3. Seed contradiction (Sec. 3.1, Sec. 5.4, Table S1, Algorithm 1).
 Evidence: Sec. 3.1 "the seed is 1", "One reservoir configuration and one seed serve all 20 datasets"; Table S1 "reservoir seed 1"; but Sec. 5.4 and Table S7 "Each seed draws a new reservoir", results/h100 seeds 1-3, esn_extra.sh "reservoir seed = FPTM seed = s".
 Fix: Sec. 3.1 replace "and the seed is 1" with "Each run draws the reservoir from its own seed (1, 2 or 3)". Replace "One reservoir configuration and one seed serve all 20 datasets." with "One reservoir configuration serves all 20 datasets." Table S1: "reservoir seed equal to the run seed (1, 2, 3)". Fig. 1 caption: "The reservoir configuration is the same for all datasets, and the thermometer thresholds are fitted once per dataset and reservoir draw." State that the convergence analysis and Fig. 4 use seed 1.
M4. Reservoir computing related work (Sec. 2.2).
 Evidence: 20 references from one group (gallicchio2017deep plus 19 gal_* keys), several of marginal relevance (trees, graphs, HAR, AAL, industrial modelling, federated learning). gal_rescnn2026 could not be confirmed by title or DOI search in this round. Missing: Lukosevicius 2012 practical guide (design of rho, a, g), Manjunath and Jaeger 2013 (ESP linked to an input), Jaeger 2001 GMD Report 152 (short term memory), Rodan and Tino 2011 (minimum complexity ESN, the ring reservoir screened in S5), Yilmaz 2014 (cellular automata reservoirs with binary states).
 Fix: keep 4-5 Gallicchio-group references that the text needs (deep RC 2017, ESP of deep RC 2017, EchoBay 2020, hardware friendly deep RC 2026, ESGNN 2023); drop the rest; add the five references above (cite Manjunath and Jaeger next to yildiz2012esp, Lukosevicius 2012 next to the spectral radius rule, Rodan and Tino in Supplementary S5, Yilmaz 2014 before "These reservoirs and random feature models feed real valued readouts"). Re-verify gal_rescnn2026 on the publisher page or remove it.

### MINOR
m1. Validation split for GTSRB and Fruits-360 (Supp. S1). Validation is a random 10% of the training split, so it shares physical tracks (GTSRB) or video frames (Fruits-360) with training: LocalESN validation 98.9% vs test 81.0% on GTSRB, 100% vs 93.7% on Fruits-360 (esn_fptm.csv). Epoch and regularization selection is nearly uninformative there. Fix: split GTSRB validation by track; state the effect for Fruits-360.
m2. Fashion-MNIST is both the configuration selection dataset and an evaluated dataset (Table 3, Table 8). Selection used only its validation split, so no test leakage, but add to Sec. 5.3: "Fashion-MNIST thus served for configuration selection, and the other 19 datasets are held out from it." Also state in S5 that the input scaling grid was extended in three stages (0.25-2, 3-4, 6-12).
m3. Eq. (1) and text: biases are shared across vertical positions (32 biases, code self.b of size F). Add "c holds one bias per filter, shared by all positions."
m4. Working memory paragraph (Sec. 4): inference also holds the pooling accumulators (7 x 32 values for 32 x 32 x 3) and the last k=5 image columns. Add "and the p x p pooling sums of the current window column".
m5. "the common design rule for echo state networks [18, 20]" : cite the practical guide (Lukosevicius 2012) here, and note that the matrix that is scaled is the block tridiagonal H'F x H'F matrix (896 x 896 for 32 x 32 images).
m6. Sec. 2.2: Coates et al. [107] learn features with k-means, so it is not a random feature model. Move it or rephrase: "Single layer networks with dense feature extraction and pooling reach high accuracy on CIFAR-10 and NORB [107]" after the random filter sentences, without "follow the same principle".
m7. Table S5: add the memoryless (rho=0, a=1) and leak-only (rho=0) rows with RvFTM, so the reader sees the selection space included the no-recurrence option.

## Evidence that a reservoir computing referee would require
1. Ablation of W (M1) with the FPTM readout, 3 seeds, all datasets.
2. Sensitivity of RvFTM to rho, a and g (at least on 3-4 datasets other than Fashion-MNIST), since one configuration is claimed to serve all tasks.
3. Scan direction control: columns left to right vs right to left or rows, since the left-to-right scan breaks symmetry.
4. Quantify the fading memory over the 28 columns of an image (M2), e.g., the influence of column t-j on the state at t, rather than ESP over 300 columns.
5. Larger reservoir or unpooled-state real valued readout as a stronger RC baseline (RidgeS uses only the pooled 1568 states).

## Detailed log

## Log
- Read COMMON.md, src/reservoir.py (LocalESN), paper.txt Sec. 1-7, supplementary.txt, main.tex Sec. 2.2 and 3.1.
- Initial notes on Sec. 3.1 vs code: Eq. (1) form, bias outside g, pixel shift -0.5, filters N(0,1) zero-mean unit-norm, bias N(0,0.1^2) shared per filter (F=32 biases), three FxF recurrent blocks (i-1,i,i+1), full matrix M scaled to rho: all MATCH the code. Pooling p x p over positions and time steps MATCHES (acc/=p after per-step spatial mean).
- Parameter counts: Fk^2C=2400, 3F^2=3072, F=32 MATCH (assuming rec_density=1; to verify in prep_esn.py). MR=22,016 B, Mtheta=18,816 B, total 39.9 KB MATCH. 8-bit 10.0 KB MATCH.
- MAC counts: input 28*28*32*75=1,881,600 (1.9M) MATCH; recurrence 28 steps*(28+2*27)*1024=2,351,104 (2.4M) MATCH.
- Code check: prep_esn.py passes rec_density default 1.0, so W is dense in its 3 blocks (3072 nonzeros): MATCH with "3072 recurrent weights". h100/src copies of reservoir.py and prep_esn.py are identical to src/.
- SEED INCONSISTENCY (verified): results/h100/fptm.csv has seeds 1,2,3; esn_extra.sh comment "reservoir seed = FPTM seed = s"; supplementary Table S7 says "Each seed draws a new reservoir". But Sec. 3.1 says "the seed is 1" and "One reservoir configuration and one seed serve all 20 datasets"; Table S1 says "reservoir seed 1"; Algorithm 1 says "Draw ... from the seed". Contradiction. Fix: "The reservoir configuration is fixed. Each of the three runs draws the reservoir from its own seed (1, 2, 3). Fig. 4 and the convergence analysis use seed 1."
- Config selection (lesn_select.py, esn_select.py, esn_confirm*.sh, results/esn_select.csv, esn_confirm.csv): ridge screening on FMNIST validation only; FPTM confirmation (15 epochs) picks max val (g=4, val 90.917) although g=6 has higher test (90.02 vs 89.66) -> no evidence of test-based selection. Thresholds fit on training split only (prep_esn.py). NO test leakage found. Residual issues: (i) FMNIST is both the tuning set and one of the 20 reported datasets and a Table 8 entry, so its result is not held out from configuration search; (ii) the grid for in_scale was extended adaptively upward (0.5-2, then 3-4, then 6-12) on validation, acceptable but should be stated; (iii) validation split is a random 10% of training. For GTSRB (track-disjoint test) and Fruits-360 (video frames) the validation images are near duplicates of training images: LocalESN val 98.9% vs test 81.0% on GTSRB, val 100% vs test 93.7% on Fruits-360 (results/esn_fptm.csv). Epoch and regularization selection is therefore nearly uninformative there. Fix: split GTSRB validation by track as well.
- SCREENING EVIDENCE ON RECURRENCE (esn_select.csv): ridge val accuracy barely moves with rho: local a=0.3 g=2: rho 0.5 -> 87.92, 0.9 -> 88.13; a=0.7 g=2: 87.90 vs 88.13. No rho=0 or a=1 (memoryless) point was ever screened.
- Own ablation harness (/tmp/abl.py, ridge on states and on thermometer bits, LocalESN seed 1, g=4): paper-config ridge test on Sign digits 90.46% reproduces results/esn_baselines.csv (90.465%), so the harness matches the paper pipeline.
- ESP/convergence check (/tmp/esp2.py, esp3.py): seed-1 reservoir, real image columns (EuroSAT, GTSRB, Sign digits), 11 images concatenated (308 columns), 20 sequences, zero vs uniform(-1,1) and uniform vs uniform initial states. Normalized distance ||h-h'||/||h0-h0'|| = 0.15-0.18 after 10 columns, 0.08-0.11 after 14, 0.015-0.025 after 28, 4e-6 to 7e-5 after 100, 3-4e-8 after 300 (float32). In float64 the 300-column value is 1e-11 to 3e-11. VERDICT: the paper's "5 x 10^-8 after 300 columns" is the float32 round-off floor, not a property of the reservoir. The "0.16 after 14 columns" is the right order of magnitude but depends on the undefined normalization (||h-h'||/||h|| gives 0.13-0.30). Also 300 columns is 10x longer than any image (28 columns); each image restarts from h0=0, so the relevant quantity is the residual initial-state influence at column 28 (about 2%).
- Contraction bound: linearized per-step gain <= (1-a)+a*rho = 0.97; measured asymptotic rate about 0.95 per column.
- KEY: Does recurrence matter? (a) Internal data, same pipeline, 15 epochs, seed 1, FPTM readout: results/image_comparison.csv (ConvReservoir F=32,k=5,p=4, tanh, gain 1, no recurrence) vs results/esn_fptm.csv (LocalESN). RvFTM: mean -0.21% for LocalESN, 11 wins/9 losses, Wilcoxon p=0.99; RvFTM-H: +0.38%, 10/10, p=0.52. GTSRB -7.4%, Weather -3.1%, Carbon -2.7%; Sign digits +4.2%, Pavement +3.3%. Ridge on states: LocalESN +3.5% on 20/20 datasets, but confounded with input scaling g=4 vs 1.
  (b) Own ablation, same LocalESN code, g=4, seed 1, only rho/a changed (ridge readouts; validation-selected lambda):
      Sign digits states test 90.46 / 89.49 / 87.78 (paper / rho=0,a=0.3 / rho=0,a=1); bits 89.24 / 85.57 / 86.31
      Magnetic tile states 96.63 / 95.51 / 95.13; bits 95.51 / 97.38 / 97.75
      GTSRB (15k/5k subset) states 85.54 / 85.42 / 85.00; bits 78.72 / 80.54 / 84.54
      EuroSAT (12k/4k) states 57.23 / 57.95 / 56.90; bits 66.22 / 62.85 / 64.15
      FMNIST (20k/5k) states 87.08 / 87.00 / 86.74; bits 87.00 / 86.86 / 86.74
  VERDICT: the recurrent coupling W changes accuracy by less than 1% on most sets, helps Sign digits by up to 3%, hurts the bit readout on GTSRB by about 6%. It costs 2.4M of 4.3M MAC per image (56%) and 12.0 KB of the 21.5 KB reservoir weights (56%). The paper does not show that the recurrence matters. A reservoir computing referee will require the ablation rho=0 (leak only) and rho=0, a=1 (memoryless, equivalent to a random convolution + tanh + pooling, i.e. the ConvReservoir the authors already ran) with the FPTM readout on all 20 datasets, 3 seeds.
- Leakage re-check: baselines.py fits StandardScaler on the training split only; Thermometer fit on R['train'] only; no test data enters any fit or selection. VERDICT: no test leakage.
- Reference checks (generic title searches, 13 Dec 2026):
  - rafayelyan2020optical: CONFIRMED, abstract states reservoirs of up to 50 000 optical nodes (arxiv 2001.09131). Claim correct.
  - tong2018cnnrc: listed in secondary sources (IEICE NOLTA, survey arXiv 2307.15092 reference list); IEEE Xplore page not reached. Status unchanged: confirmed via secondary listing only.
  - gal_hwdeep2026 (Gallicchio, Soriano, Hardware friendly deep reservoir computing, Neural Networks): CONFIRMED (IFISC publication page).
  - gal_industrial2026 (Embedded deep reservoir computing for modelling complex industrial systems, ICAE): CONFIRMED (SAGE DOI 10.1177/10692509251376129 page).
  - gal_rescnn2026 (Pinna, Ceni, Gallicchio, Randomized residual convolutional neural networks, Comput. Electr. Eng. 139:111363): NOT CONFIRMED in this round. Title and DOI searches return only related works of the same authors (Residual Reservoir Memory Networks, IJCNN 2025; Deep Residual ESNs, arXiv 2508.21172). The verification table relies on a dblp record. Flag: re-verify on the publisher page or drop.
  - Duport 2012 (SOA all-optical), Paquot 2012 and Larger 2012 (spoken digits, time series, channel equalization): consistent with the known content of these papers.
- Citation balance: 20 of the about 30 reservoir computing references in Sec. 2.2 (gallicchio2017deep + 19 gal_* keys) come from one group, several of marginal relevance to image classification (trees, graphs, HAR, ambient assisted living, industrial modelling, federated learning, Euler state networks). A reservoir computing referee will read this as citation stacking. Missing core references the paper actually relies on: Lukosevicius 2012 practical guide (design rules for rho, a, g), Manjunath and Jaeger 2013 (ESP linked to an input, which is what the convergence experiment measures), Jaeger 2001 short term memory (GMD 152) for the "memory fades" statement, Rodan and Tino 2011 minimum complexity ESN (the ring reservoir screened in S5), and Boolean or cellular automata reservoirs (Yilmaz 2014, arXiv 1410.0162) as prior work on binary reservoir states. All five found by generic title search.
# R3 TM specialist log (round 15)

Status: COMPLETE. Recommendation (TM perspective): MAJOR REVISION.

## Summary
Prior-work numbers in Sec 2.1 and Table 8 match the original papers (CTM 91.5% peak; CoTM 86.79%/91.18% are means from [14] Table 3; Drop Clause 92.5%; TM Composites 93.0%; FPTM 92.18/93.19/94.68%, 1000 epochs, edge-kernel booleanization; CSC-TM "80 times"; 65 nm chip 8.6 nJ; ESN 88.70/89.13%). The Sec 3.3 FPTM description matches fptm_ref line by line. Table 3/5/7 TM numbers reproduce from tm.csv/fptm.csv. Main problems concern the fairness of the TM baselines and one overstated reference claim.

## MAJOR
M1. No convolutional TM baseline on the 20 datasets. CTM/ConvCoTM is the standard TM for images and is available in the same TMU library (patch_dim). It is also very compact (see [12]: 84.54% FMNIST on chip). Fix: add ConvCoTM on pixel bits (e.g. 10x10 patches, a clause budget comparable to RvFTM, 100 epochs) for all 20 datasets, or at least the 10 smaller ones, with model memory.
M2. The TM baselines are untuned and structurally disadvantaged. (a) There is a single T, s for all datasets, and CoTM has 2000 shared clauses and T=2000 for K=2 and K=199 alike. (b) TMU 0.7.1 TMClassifier gives negative feedback to ONE random non-target class per sample, while the FPTM reference updates ALL K-1 classes. The relative deficit of TMR grows with K (Spearman rho=0.76, p=1e-4), with collapses on Fruits-360 (42.7%), GTSRB (28.7%) and PlantVillage (45.4%). (c) The vanilla TM on Magnetic tile pixels selects epoch 1 in all 3 seeds (majority-class collapse). (d) Weighted clauses are not used. Meanwhile the FPTM uses its author's tuned example settings. Fix: a small validation grid for T and s (and CoTM clauses scaled with K), weighted clauses, focused negative sampling for CoTM. Also add the cleanest ablation: the same FPTM code with LF=1 (crisp clauses, per [16]) on the reservoir bits. This isolates fuzzy evaluation from the feedback schedule. State in Sec 3.3 that every class receives feedback, unlike the vanilla TM.
M3. The sparse-memory claim (Sec 6.4, Table 7) compares a budgeted FPTM (L=16) with TMs that have no literal budget (TMU max_included_literals=None, the CSC-TM mechanism of [47]). TMR clauses hold up to ~196 literals. CoTMR clauses are already sparser than RvFTM's (8-34 vs 22-54 literals), and its memory is dominated by 32-bit weights. With the paper's own 8-bit convention, CoTMR/RvFTM = 1.31x geo mean, and CoTMR is smaller on 6 datasets (FMNIST, PlantVillage, Fruits, Pets, CUB, GTSRB). Fix: add TMR/CoTMR with max_included_literals; report Table 7 at 8 bits; correct "memory of all three TMs follows the number of included literals".
M4. Table 8 mixes protocols: peak (CTM, Drop Clause, FPTM max-test-over-epochs), mean (CoTM, ESN) and validation-selected mean (RvFTM). Fix: label each entry as peak or mean, and add RvFTM/RvFTM-H peak rows from fptm.csv (90.46%, 91.12%).

## MINOR
m1. Sec 2.1, [28]: "also with noisy training data" overstates. [28] proves AND/OR convergence for noise-free training only; mislabelled noise prevents exact convergence. Replace with: "A further analysis proves convergence for the AND and OR operators under noise free training, extends it to operators of k bits and analyzes learning with noisy training data [28]."
m2. Sec 6.3 / Fig. 4: "The FPTM on pixels needs 512 clauses per class and 121.9 thousand literals to reach 89.27%" is misleading, because the 200-clause FPTM reaches 89.48% with 49.3 thousand literals. Replace with: "RvFTM with 20 clauses per class reaches 89.64% with 36.6 thousand literals. The FPTM on pixels reaches 89.48% with 200 clauses per class and 49.3 thousand literals, and 89.27% with 512 clauses per class and 121.9 thousand literals."
m3. Sec 2.1: "With convolution, it reaches" -> "With convolution, it reaches a mean accuracy of". [12]: "with a coalesced TM" -> "with a convolutional coalesced TM".
m4. Sec 3.3: move the two CSC-TM sentences ([47]) to the end of the paragraph. As placed, they split the Type I description. Add "drawn with replacement" for the 2 round(d/S) automata.
m5. Sec 5.4/S7: TMU's C RNG has a fixed state, so np.random.seed sets only the sample order and class draws. Also, FPTM training is asynchronous multi-threaded, so runs are not bit-reproducible. Supplementary S1 says "FPTM seed 1" and "reservoir seed 1", which contradicts 3 seeds. Fix the wording.
m6. [104] values come from the authors' earlier study (Table 4 of [104]). Cite the original as well.
m7. Validation split is a random 10% of training. On Fruits-360/GTSRB, validation accuracy far exceeds test accuracy (CoTM 99.9% vs 90%, vanilla 84% vs 43%), so epoch selection there is unreliable (general methodology).
m8. Unverified here: [29] TRIPOD (in press 2026) was not found by a generic search. Flag it for the citation check.

## Detailed log

## Step 1: read paper (Sec 1, 2.1, 3.3, 4, 5.2-5.3, 6.1-6.5, Tables 3,5,7,8)
Done. Claims to verify (Sec 2.1 + Table 8):
- CTM [13] peak 91.5% FMNIST, patch coords
- CoTM [14] conv 86.79% (50 cl/class) and 91.18% (8000 cl/class)
- Drop Clause [73] 92.5% FMNIST CTM
- TM Composites [15] 93.0% FMNIST; HOG, adaptive Gaussian thresholding, color thermometers
- FPTM [16] 92.18% (2 cl/class), 93.19% (20 cl/class), 1000 epochs, conv booleanization, 94.68% (8000 cl/class + augmentation)
- Clause size constrained TM [47] "up to 80 times fewer literals"
- 65 nm chip MNIST CoTM 8.6 nJ [12]
- convergence analyses [26,27,28]; three-action automaton [29]; etc.
- ESN [104] 89.13% (20x1000), 88.70% (20,000 units)

## Check: FPTM [16] (arXiv 2508.08350, abstract + HTML)
- 92.18% (2 cl/class), 93.19% (20 cl/class), 94.68% (8000 cl/class, augmentation): MATCH. Table 4 of [16] says "clauses per class".
- 1000 epochs for all three configs: MATCH.
- Booleanization: fixed 3x3/5x5/7x7 edge-detection kernels, maps thresholded on pixel histogram: MATCH ("convolutional booleanization with fixed edge detection kernels").
- Clause output: count starts at min(|L|,LF), or LF if zero literals; minus failed literals, clipped at 0: MATCH with Eq. (3) and empty clause = LF.
- 256-state automata: MATCH.
- Type Ia budget: [16] says increment only if literal count "is less than L"; manuscript says "while the clause holds at most L literals". Possible off-by-one wording; check against fptm_ref code.
- Type Ib: [16] says decrement probability 1/S; manuscript says "2 round(d/S) randomly chosen automata". Check fptm_ref code (implementation may differ from paper).
- [16] notes Composite TM baseline 93.00% with 8000 clauses (consistent with [15] 93.0%).

## Check: Sec 3.3 FPTM readout vs fptm_ref/src/FuzzyPatternTM.jl
- Eq.(3) and empty clause = LF: MATCH check_clause (c = |L| if 0<|L|<LF else LF; minus violations; floor 0).
- Score = sum pos - sum neg; feedback prob (T-v)/2T target, (T+v)/2T others; v clipped to [-T,T]: MATCH feedback!().
- Every non-target class updated per sample (not one sampled negative class as in vanilla TM): MATCH train!() loop. (Worth stating explicitly as a difference from vanilla TM; manuscript says "every class updates its clauses", acceptable.)
- Type I with output>0: increment all satisfied literals iff |L| <= L ("at most L"): MATCH code (<= tm.L). Note [16] text says "less than L"; manuscript follows code. OK.
- Excluded violated literals decremented deterministically: MATCH (only automata below include limit).
- Output 0: tm.s = round(d/S) iterations, each one random automaton for x and one for not-x, sampled with replacement: MATCH "2 round(d/S) randomly chosen automata, half/half". Minor: "with replacement" not stated.
- Type II output>0: excluded violated literals incremented, no budget check: MATCH; "clause can exceed L" correct.
- Automata start include_limit-1: MATCH. 256 states default: MATCH. include_limit default in code is 128; paper says 200 -> verify run scripts set include_limit=200.
- Literal indices stored as UInt16 -> requires 2d <= ... actually d <= 65535 per index vector (positive and inverted lists separate). Verify input sizes.
- Training loop is Hogwild (@threads over samples, unsynchronized writes): seeds cannot make runs bit-reproducible; manuscript says each seed sets sample order and feedback draws. Verify run script.
- Minor wording: the sentence on clause size constrained TMs [47] is inserted between the two halves of the Type I description, so the following sentence ("The excluded literals that the input violates move ...") reads as part of [47]. Move the [47] sentences to the end of the paragraph.

## Check: run scripts (h100/src) and supplementary S2
- run_fptm.jl: include_limit=200 passed, states_num=256, epoch selected on validation, test at that epoch: MATCH Sec 3.3/5.3. Reference code used unmodified (include of fptm_ref/src). OK.
- fptm_run.py 'c100' = (100,20,200,16,8): MATCH. Comment says settings "from the reference FPTM MNIST example settings" -> FPTM gets settings tuned by its author; TM/CoTM get generic settings (see fairness).
- tm_run*.py: TMU TMClassifier(C,T,s) / TMCoalescedClassifier(C,T,s), all other TMU args at defaults (no weighted clauses for vanilla, no max_included_literals, no clause drop, no focused negative sampling, 8 state bits). np.random.seed(seed) only; TMU's internal C RNG seeding not set explicitly -> "each seed sets the random feedback draws of the TMs" (Sec 5.4) may be untrue for TMU. Verify TMU version behaviour.
- S2: vanilla TM 100 cl/class (200 FMNIST), T=25 (50 FMNIST), s=10; CoTM 2000 shared clauses, T=2000, s=10 for ALL datasets (K=2..199). No tuning reported for any TM baseline.

## Check: TM baseline fairness (results/h100/tm.csv, TMU 0.7.1 source)
- tm.csv: 300 rows; vanilla 100 cl/class T=25 s=10 (114 rows), 200 cl/class T=50 (63: FMNIST main + doubled), 400/T=100 (3, FMNIST doubled); CoTM 2000/T=2000/s=10 (120). All 100 epochs, CPU, 3 seeds each. Consistent with S2.
- Best-val epochs: median ~50 (vanilla), ~38 (CoTM); only 6-14% at >=90. 100 epochs is not obviously too short. OK.
- TMU 0.7.1 TMClassifier.fit gives negative feedback to ONE randomly drawn non-target class per sample (line ~200 tsetlin_machine.py). The FPTM reference gives feedback to ALL K-1 non-target classes per sample. For K=38..199, per-epoch negative feedback per class in vanilla TM is ~1/(K-1) of the FPTM's. Relative deficit (RvFTM-TMR)/RvFTM vs K: Spearman rho=0.76, p=1e-4. Largest TM collapses: Fruits-360 (K=131, 42.7%), GTSRB (K=43, 28.7%), PlantVillage (K=38, 45.4%). Not disclosed in paper; a TM referee will flag the vanilla TM as an under-trained baseline for many-class tasks.
- Vanilla TM on Magnetic tile pixels: best epoch = 1 for all 3 seeds (training collapse to the 71% majority class; macro-F1 14.7%). Symptom of unsuitable T/s, not an intrinsic TM limit.
- Fruits-360/GTSRB: vanilla val 0.84/0.49-0.68 vs test 0.43/0.29-0.43; CoTM val 0.999 vs test 0.90. Validation split (random 10% of training, near-duplicate frames/tracks) is not representative -> epoch selection unreliable for all models (general methodology; note for other reviewers).
- Literal budget: FPTM uses L=16; TMU max_included_literals (= clause size constraint of [47], cited in the paper) left at None for TM/CoTM. Vanilla TM clauses hold ~200-480 literals each (e.g. Fruits raw 4.2M literals/13,100 clauses), CoTM raw up to ~2,000 literals per clause (GTSRB raw 4.1M/2000, Pavement raw 3.6M/2000). The sparse-format memory comparison (Sec 6.4, 2.7x and 1.7x) therefore compares a budgeted FPTM to unbudgeted TMs. A referee will demand TMR/CoTMR with max_included_literals (e.g. 16-32) before accepting the memory claim.
- Hyperparameters: FPTM uses the FPTM author's MNIST example settings; TM/CoTM settings untuned (single T, s for all datasets; CoTM 2000 clauses for K=2 and K=199 alike; no weighted clauses for vanilla TM). No validation sweep for any TM baseline.

## Check: CTM [13] (arXiv 1905.09688 abstract)
- 91.5% peak FMNIST, patches augmented with coordinates: MATCH.

## Check: CoTM [14] (arXiv 2108.07594v1, Table 3 and Table 5)
- 86.79% (50 cl/class) and 91.18% (8000 cl/class), convolutional CoTM: MATCH Table 3, but these are MEAN accuracies (last 25 epochs, 10 runs), s=15, voting margin T=12.5 x clauses/class (625 for 50 cl/class).
- [14] Table 5 reports CoTM FMNIST 91.83% mean / 92.0% peak with 64,000 clauses; manuscript omits it. Not wrong, but Table 8 mixes peak (CTM) and mean (CoTM) without saying so.
- Note: [14] abstract says "71.99% to 89.66% on Fashion-MNIST with 50 clauses per class", which is actually K-MNIST in its Table 4. Manuscript correctly uses Table 3 values. OK.
- Relevance to fairness: [14] tunes T proportionally to clause count; manuscript fixes CoTM T=2000 and 2000 shared clauses for all K (2..199).

## Check: Drop Clause [73] (arXiv 2105.14506; AAAI page blocked)
- 92.5% FMNIST with CTM + drop clause p=0.25 (CTM baseline 91.5%): MATCH. 8000 clauses, T=6400, s=5 (MNIST settings reused). Paper calls it peak.

## Check: TM Composites [15] (arXiv 2309.04801)
- 93.0% FMNIST (10x10T + 3x3C + 4x4C + HoG), 100 epochs, 8K weighted clauses per class per specialist: MATCH. Specializations HOG, adaptive Gaussian thresholding, color thermometers: MATCH (abstract). Note: the FMNIST composite also uses convolutional specialists, and 100 epochs (same as RvFTM); Table 8 "team of specialized TMs" is fine.

## Check: ESN [104] (Sensors 24(11) 3640, PMC11175351)
- 88.70% (1x20,000) and 89.13% (20x1000), mean of 100 runs: MATCH. Minor: [104] Table 4 reports these values from the same authors' earlier study (likely Neural Comput. Appl. 2024, doi 10.1007/s00521-024-09656-4); consider citing the original source too.

## Check: CSC-TM [47] (IJCAI 2023 abstract)
- soft constraint on clause size; expels literals once exceeded; "maintains accuracy with up to 80 times fewer literals": MATCH.

## Check: 65 nm chip [12] (arXiv 2501.19347)
- convolutional coalesced TM, 65 nm, 8.6 nJ per classification, MNIST 97.42%: MATCH. Suggest "convolutional coalesced TM". Same chip reports Fashion-MNIST 84.54%; a TM referee may ask to add it to Table 8 as the hardware reference point (small model, all digital).

## Check: convergence refs [26]-[28]
- [26] IDENTITY/NOT, [27] XOR: titles match claims.
- [28] (ICLR 2026, Zhang, Jiao, Granmo; abstract via mlanthology): proves almost sure convergence to 2-bit AND/OR under NOISE-FREE training; with mislabelled samples exact convergence is NOT obtained (only "efficient learning"); irrelevant variables do not prevent convergence; generalizes to k bits. Manuscript "proves convergence ... also with noisy training data" OVERSTATES. Fix: "A further analysis proves convergence for the AND and OR operators under noise free training, extends it to operators of k bits and analyzes learning with noisy training data [28]."

## Check: misc Sec 2.1 descriptive claims
- [30] Elmisadr et al. 2025 Frontiers AI: SPL + Asymmetric Steps modify automaton transitions: MATCH.
- [29] TRIPOD (Int. J. Systems Science, in press 2026): not found by generic search; cannot verify here (flag for citation reviewer).
- [33] regression TM, [34] integer weighted clauses, [35] relational TM, [37] clause indexing, [38] absorbing automata, [39] sparse TM active literals, [40] SSL thresholds, [41] contextual bandits, [47] CSC-TM: descriptions consistent with titles/abstracts known to me; no mismatch found.

## Check: TMU RNG seeding (tmu-0.7.1 sdist, fast_rand.h)
- C-level PCG state is a fixed constant (seed init commented out); np.random.seed(seed) only changes sample order, negative-class draw and Python-side choices. Sec 5.4 "Each seed ... sets ... the random feedback draws of the TMs" is imprecise for TMU. Minor fix: "Each seed draws a new reservoir and sets the sample order of all TMs and the random draws of the FPTM."
- FPTM reference trains with unsynchronized multi-threaded updates (@threads over samples), so FPTM runs are not bit-reproducible for a given seed. Minor: state this in S2.

## Check: FPTM published-protocol vs this paper (fptm_ref examples, fptm.csv)
- fptm_ref train!() records best TEST accuracy over epochs; example comments ("Best accuracy: 93.59% after 857 epochs") show [16]'s FMNIST numbers are max-over-epochs test accuracy (no validation split). CTM 91.5% is also peak; CoTM 86.79/91.18% are means; ESN are means of 100 runs. Table 8 mixes protocols; RvFTM row is validation-selected mean of 3 seeds.
- fptm.csv has best_test_any_epoch: RvFTM FMNIST c200 = 90.42/90.29/90.66 (mean 90.46%), RvFTM-H = 91.22/91.06/91.09 (mean 91.12%). Authors can add a like-for-like "peak" row to Table 8.
- Fig. 4 sentence (Sec 6.3): "The FPTM on pixels needs 512 clauses per class and 121.9 thousand literals to reach 89.27%." MISLEADING: the FPTM on pixels with 200 clauses per class (seed 1, same figure) reaches 89.48% with 49.3 thousand literals, i.e. higher accuracy with 2.5x fewer literals than at 512 clauses. Fix: "RvFTM with 20 clauses per class reaches 89.64% with 36.6 thousand literals. The FPTM on pixels reaches 89.48% with 200 clauses per class and 49.3 thousand literals, and 89.27% with 512 clauses per class and 121.9 thousand literals."

## Check: sparse-format memory claim (Sec 6.4, Table 7) recomputed from tm.csv/fptm.csv
- Literals per clause: RvFTM 22-54 (despite L=16; Type II growth), CoTMR only 8-34, TMR 16-196. CoTMR clauses are SPARSER than RvFTM clauses; CoTMR's sparse memory is dominated by 32-bit clause weights (4 Nc K bytes; e.g. CUB 1.59 MB of 1.73 MB).
- Recomputed CoTMR/RvFTM ratio, 32-bit everything: geo mean 1.72x (paper 1.7x, OK; range 0.80-2.67, OK).
- With the paper's own 8-bit convention (Table 6) applied to the sparse format: CoTMR/RvFTM = 1.31x geo mean (16-bit weights: 1.62x), and CoTMR is SMALLER than RvFTM on 6 datasets (FMNIST 0.78, PlantVillage 0.58, Fruits 0.40, Pets 0.65, CUB 0.25, GTSRB 0.67). The geo-mean claim survives, but Table 7 should report the 8-bit case and the per-dataset reversal on many-class tasks.
- Supplementary Table S1 says "FPTM seed 1" and "reservoir seed 1", while Sec 5.4 says every model runs with three seeds and each seed draws a new reservoir (fptm.csv has seeds 1-3). Inconsistent wording; fix S1 to "seeds 1, 2, 3".

## Check: Table 7 / Sec 6.4 numbers recomputed
- RvFTM - TMR(2n) mean 14.06% (paper 14.1%), positive on all 20: MATCH. TMR/RvFTM sparse geo 2.74x, range 1.05-10.6 (paper 1.06x; rounding of KB values, trivial). CoTMR 1.72x, 0.80-2.67: MATCH.
- Table 3 TM/TMR/CoTM/CoTMR means reproduce from tm.csv (spot checks FMNIST, Fruits): MATCH. Table 5 dense formula spot checks (FMNIST CoTM 1,609 KB; PlantVillage TM 5,700, TMR 4,404): MATCH.
- Sec 6.4 sentence "In the sparse format, the memory of all three TMs follows the number of included literals" is wrong for CoTM (weights dominate). Fix: "In the sparse format, the memory of the vanilla TM and the FPTM follows the number of included literals. The CoTM adds one weight per clause and class."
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

# R5 edge/embedded HW review, round 15

## SUMMARY
Recommendation: MAJOR revision (from a hardware referee's viewpoint). Memory formulas, the 16 bit sparse format, reservoir sizes (39.9 KB), MAC counts (1.9M + 2.4M) and the 64/128/256 KB counts all reproduce from code and mem.json. Problems: (1) the inference time per image is measured on epoch 2-3 models with up to 30x more literals than the deployed models, at 1 ms timer resolution; (2) the "2-core Xeon" platform statement does not hold for the 100-epoch main runs; (3) the int8 table reports memory only, with no int8 accuracy; (4) at equal 8 bit precision in the sparse format CoTMR is smaller than RvFTM on 6/20 datasets, and the paper never shows this case; (5) no trained int8/binary CNN of similar memory (MLPerf Tiny IC reference: 96 KB, 32x32x3); (6) working memory and flash/SRAM split are not quantified, although they are the strongest edge argument.

## MAJOR
M1. Inference timing does not describe the reported models (Sec 6.3 "12.7 us ... 1.0 us to 2,037 us"; Table S6 last column).
 Evidence: paper_analysis.py _tlog() averages test_infer_s over epochs 2-3 of logs/TIME_*_res runs. Literals there vs final (mem.json): CUB 33.9M/28.6M vs 1.07M (~30x); GTSRB 1.13M/0.61M vs 0.119M (5-9x); Weather 0.40M/0.23M vs 0.012M (19-33x). run_fptm.jl prints test_infer_s with %.3f (1 ms): Face mask 0.001 s/818 images = 1.2 us, Concrete 1.0 us are at the timer floor; Brain MRI jumps 0.001 -> 0.004 s.
 Fix: re-time predict() of the best-epoch model of each 100-epoch run (save the model, or retrain to the best epoch), with time_ns over >=20 repetitions of the test set, and report the median. If not rerun, replace with: "The readout time was measured on models after two and three training epochs, which hold more included literals than the final models; it is an upper bound for the final readout." Preferably rerun.
M2. Platform statement (Sec 5.3: "All experiments run on an Intel Xeon processor at 2.1 GHz with two cores and 7 GB of memory").
 Evidence: h100/README.md, h100/config.sh: the 100-epoch, 3-seed runs (Tables 3-7) ran on a separate server, FPTM with 8 Julia threads x 4 jobs. Thread count changes the parallel FPTM training (Algorithm 1 line 6), so it is a reproducibility parameter.
 Fix: "The 100 epoch runs ran on a [CPU model, cores] server, with eight threads per FPTM run. The timing measurements of Section 6.3 and Supplementary Table S6 ran on an Intel Xeon processor at 2.1 GHz with two cores and 7 GB of memory." (author to fill the server CPU).
M3. int8 memory without int8 accuracy (Sec 4 last sentence of para 1; Sec 6.3 Table 6; "fits within 128 KB on 15 datasets").
 Evidence: no quantized run in src/ or results/. Reservoir recurrence over 28 columns and quartile thresholds can flip bits under 8 bit weights.
 Fix: quantize W_in, W, c and thresholds to 8 bit (symmetric per tensor), recompute the test bits, evaluate the trained readouts without retraining, report the mean accuracy change for RvFTM and LogRegR in one row of Table 6. Otherwise label Table 6 "storage with 8 bit parameters" and drop the "fits within 128 KB on 15 datasets" claim.
M4. Equal-precision sparse comparison missing (Sec 6.3 "Among the TMs, only the less accurate FPTM on pixels needs less memory than RvFTM"; Sec 6.4 "smallest geometric mean memory among the TMs of Table 7").
 Evidence (my calc, mem.json + results/h100/tm.csv literals): sparse with 8 bit parameters, CoTMR vs RvFTM (KB): F-MNIST 85 vs 109, PlantVillage 138 vs 240, Fruits-360 395 vs 987, Pet 141 vs 217, CUB 534 vs 2,137, GTSRB 168 vs 251. CoTMR smaller on 6/20; geomean CoTMR/RvFTM falls from 1.72x (32 bit) to 1.31x (8 bit). The 6 are the many-class sets: RvFTM stores nK clauses, CoTM shares 2000.
 Fix: add a "Sparse, 8 bit" row for TMR and CoTMR to Table 6; restrict the Sec 6.3 sentence: "Among the TMs in the dense format of their implementation, only ..."; in Sec 6.4 add: "With 8 bit parameters, CoTMR needs 1.3x the memory of RvFTM as a geometric mean."
M5. No trained quantized/binary network of similar memory.
 Evidence: MLPerf Tiny (cited [1]) defines its image classification reference as a 96 KB int8 ResNet on 32x32x3 CIFAR-10 (85% top-1 target), the same input size and footprint as RvFTM (77 KB int8 geomean). No CNN code or results exist in the repository. Sec 2.3 cites BNN/XNOR-Net but no experiment.
 Fix: train the MLPerf Tiny ResNet (int8, post training quantization) and one BNN of about 100 KB on at least 5 datasets (e.g. F-MNIST, GTSRB, EuroSAT, PlantVillage, Brain MRI). Report accuracy, model memory, MACs. Alternatively state the scope in Sec 5.2 in one positive sentence: "We compare classifiers whose feature extractor is fixed and untrained, which a fixed front end can realize." (already partly there; then avoid the generic MCU framing in the abstract).
M6. Working memory and memory type not quantified (Sec 4 last paragraph; Sec 6.3 "Microcontrollers offer memories of this order [113]").
 Evidence: [113] (verified): "SRAM constrains the activation size (read&write); Flash constrains the model size (read-only)", STM32F746 320 kB SRAM, 1 MB flash. Text omits the pooling accumulators and gives no total.
 Fix (Sec 4): "RvFTM inference thus holds five image columns, the reservoir state, the pooling sums of the current window and the reservoir bits. For a 32x32x3 image these take 480 bytes, 3.5 KB, 0.9 KB and 588 bytes, about 5.5 KB in total." (Sec 6.3): "The model memory is read only and can reside in flash memory. A microcontroller with 1 MB of flash and 320 KB of SRAM [113] holds RvFTM on 19 of the 20 datasets, and the working memory of about 5.5 KB occupies less than 2% of its SRAM."

## MINOR
m1. Sec 3.1: add the readout op count and the tanh count: "The readout tests the included literals, about 50 thousand on Fashion-MNIST and 119 thousand on GTSRB, against 4.3 million multiply accumulate operations and 25,088 tanh evaluations of the reservoir."
m2. Sec 6.3 "an RvFTM training epoch takes 0.76x the time of an FPTM epoch": add "in epochs 2 and 3" (S6 caption says so, main text does not). Better: use the full 100-epoch logs in logs/h100 (train_s per epoch exists).
m3. Sec 4: "The vanilla TM and CoTM implementations [117] store one include bit per Tsetlin automaton": TMU keeps several state bit planes per automaton for training; write "need one include bit per Tsetlin automaton for inference".
m4. Fig. 3 mixes sparse FPTM with dense TM/CoTM; add sparse TMR/CoTMR markers (data already in Table 7).
m5. Outlook: the physical front end must reproduce a specific weight-shared recurrent map; a hardware referee will ask for accuracy under additive state noise (e.g. sigma = 1%, 5% of state range) before booleanization. One supplementary row would support the outlook.
m6. Optional: an energy estimate for the readout using per-operation energies, or relate to the verified 8.6 nJ/frame ASIC [12] (128 clauses, F-MNIST 84.54%).

## Verified correct
MR=21.5 KB, Mtheta=18.4 KB, 39.9 KB; 1.9M/2.4M MACs; Table 5 F-MNIST 130 KB; 64/128/256 KB counts 4/14/16; F-MNIST 20-clause 101 KB; Eq.(1) matches code; FPTM ref stores UInt16 literal indices; dense CoTM/TM formulas match code; [1],[11],[12],[67],[72],[113] exist and support the statements.

# R5 edge/embedded HW review (in progress)

## Log
- Read COMMON.md, paper.txt (all), supplementary.txt. Focus: Sec 3.1 (ops), Sec 4 (memory model, Table 1), Sec 6.3-6.4 (Tables 5-7, timing), Outlook.
- Check 1 (hand calc): MR = 4(32*25*3 + 3*32^2 + 32) = 22,016 B = 21.5 KB; Mtheta = 12*1568 = 18,816 B = 18.4 KB; sum 39.9 KB. MATCHES text.
- Check 2 (hand calc): input MACs 28*28*32*75 = 1.88M; recurrence 28*28*32*96 = 2.41M. MATCHES "1.9M / 2.4M". Note: 25,088 tanh evaluations per image not stated.
- Check 3 (hand calc): Fashion-MNIST RvFTM: reservoir 15,616 + thresholds 13,824 + 2*49,976 + 2*200*10 = 133,392 B = 130.3 KB. MATCHES Table 5 (130).
- Read reservoir.py LocalESN: weight sharing across positions confirmed (2400 filter + 3072 recurrent + 32 bias). Note: g multiplies only W_in x (code line 289), b added after scaling; check Eq.(1) bracket placement in main.tex.
- Read paper_analysis.py memory model (lines 283-345, 470-545): formulas match Table 1; literals = mean over 3 seeds at best-val epoch.
- FINDING (equal-precision sparse comparison, my calc from mem.json + results/h100/tm.csv literals): with 8 bit parameters in the sparse format, CoTMR (2l+2Nc+Nc*K + res8) is SMALLER than RvFTM (2l+2nK+res8) on 6/20 datasets (Fashion-MNIST 85 vs 109 KB, PlantVillage 138 vs 240, Fruits-360 395 vs 987, Pet 141 vs 217, CUB 534 vs 2137, GTSRB 168 vs 251); geomean ratio CoTMR/RvFTM drops from 1.72x (32 bit) to 1.31x (8 bit). Paper never reports sparse + 8 bit; Sec 6.3 sentence "Among the TMs, only the less accurate FPTM on pixels needs less memory than RvFTM" is true only vs dense TM/CoTM. Cause: per class clauses (nK) vs shared clauses; RvFTM memory scales with K.
- FINDING (int8): Table 6 is memory only; no accuracy is measured with 8 bit reservoir weights/thresholds (no quantized run in results/ or src/). A hardware referee will demand accuracy at 8 bit.
- FINDING (timing, MAJOR): inference us/image (Sec 6.3, Table S6) comes from logs/TIME_*_res runs at epochs 2-3 (paper_analysis.py _tlog), i.e. from early models far larger than the deployed ones: CUB 28.6-33.9M literals vs 1.07M final (~30x); GTSRB 0.61-1.13M vs 0.119M (5-9x); Weather 0.23-0.40M vs 0.012M (19-33x); Fashion-MNIST 52-54k vs 50k (ok). So "12.7 us median, 1.0 to 2,037 us" does not describe the Table 5 models. Also test_infer_s is printed with 1 ms resolution (run_fptm.jl %.3f): Face mask 0.001 s / 818 imgs = 1.2 us, Brain MRI 0.001/0.004 s -> values at the timer floor.
- FINDING (training epoch ratio 0.76x): also from epochs 2-3 only; main text states it generally. Caption of S6 discloses epochs 2-3, main text does not.
- FINDING (platform statement): Sec 5.3 says all experiments ran on a 2-core Xeon 2.1 GHz, 7 GB. The 100-epoch 3-seed main results were run on a separate "H100 machine" (h100/README.md, config.sh: FPTM 8 threads, 4 parallel jobs; TMU logs report platform CPU). Statement inaccurate; thread count also affects FPTM parallel training (Algorithm 1 line 6).
- Eq.(1) in main.tex line 136: g scales only W_in x_t; matches code line 289. OK.
- FPTM ref (fptm_ref/src/FuzzyPatternTMBinary.jl l.32-35): included literals stored as Vector{UInt16} (separate plain/inverted lists). 16 bit index claim CONFIRMED.
- Working memory (my calc, Sec 4 last para): state 28x32 fp32 = 3,584 B; pooling accumulators 7x32 fp32 = 896 B (NOT mentioned in text); 5 image columns 5x32x3 uint8 = 480 B; bits 588 B; K class scores. Total ~5.5 KB. Text never gives a total.
- Readout ops (my calc): l literal tests per image, e.g. 50k (F-MNIST), 119k (GTSRB) vs 4.29M MAC + 25,088 tanh in reservoir (28*28*32). Readout is ~1-3% of ops in all-digital form. Paper states reservoir dominates time (good) but gives no readout op count.
- Citation checks (generic title searches): [12] Tunheim et al. 8.6 nJ/frame 65 nm TM accelerator, DOI 10.1109/TCSI.2025.3586698 CONFIRMED (arXiv 2501.19347; MNIST 97.42%, F-MNIST 84.54%, 128 clauses). [11] REDRESS TPAMI DOI 10.1109/TPAMI.2023.3268415 CONFIRMED. [67] Dynamic TM accelerators (arXiv 2504.19797) exists; [72] TsetlinWiSARD arXiv 2603.24186 exists. [113] MCUNet CONFIRMED: "2-3 orders of magnitude smaller even than mobile phones"; STM32F746 320 kB SRAM / 1 MB flash; "SRAM constrains activation size; Flash constrains model size (read-only)". [1] MLPerf Tiny: IC reference is a ResNet on CIFAR-10 32x32x3, 96 KB TFLite model, 85% top-1 target (ar5iv 2106.07597).
- Implication: model memory is read-only -> flash. At fp32 RvFTM fits a 1 MB flash on 19/20 datasets (Fruits-360 1,017 KB; only CUB 2,167 KB exceeds); working memory ~5.5 KB vs 320 KB SRAM. The paper's "fits within 128 KB" claim is weaker and less precise than a flash/SRAM statement.
- Missing comparison: MLPerf Tiny IC reference model is 96 KB int8 at the same 32x32x3 input, i.e. the same footprint as RvFTM int8 (77 KB geomean). No trained quantized/binary CNN of similar memory is reported (no CNN code in src/). A hardware referee will ask for it.

# R6 style review (round 15): careful scientific editor

## SUMMARY (written last)
Recommendation: MINOR revision (house style is largely met; several factual cross-document inconsistencies must be fixed before submission).
House rules: no semicolons, no "pp", no mid-sentence dashes, no forbidden positioning phrases, no interpretability claim, AI statement exact. Non recurrent maps are never called reservoirs.
MAJOR consistency defects:
1. Cover letter stale: 18 (paper 19) of 20 datasets, 7.3% (paper 7.1%), 1.41% (paper 1.24%).
2. Seeds: Sec 3.1 "the seed is 1" / "one seed serve all 20 datasets", Table S1 "reservoir seed 1", "FPTM seed 1" contradict Sec 5.4, Table S7 and results (seeds 1,2,3).
3. Sec 6.3 literal counts contradict Table S4 (19 datasets lie in 22.1-37.2, only CUB birds is outside; Magnetic tile and HAM10000 are not outliers).
4. "TMR" names two models (n and 2n clauses); Fig.3 caption wrongly says Table 7 reports TMR of Table 3.
5. Abstract claims RvFTM is more accurate than LogRegR without "on average" (LogRegR wins 6 of 20).
6. Sec 6.3 "reservoir pass ... dominates the inference time" false on CUB birds (2,037 us readout).
7. Sec 5.3 hardware sentence: verify the machine of the 100 epoch runs.
MINOR: symbol collisions (s/S/s, C, W, L), volunteered caveats (Sec 3.1 ESP sentence, Sec 5.1 GTSRB/Fruits validation, Sec 6.1 Pet/CUB, Sec 6.5 excuse list), repetition ("only the readout is trained" x7, "thus" x20, 588 vs 3072 bytes x2, "16 datasets" x4), empty supplementary headings S3/S4/S6.

## 15 MOST VALUABLE REWRITES (exact old -> new)
R1 Cover letter: "is the most accurate on 18 of the 20 datasets" -> "is the most accurate on 19 of the 20 datasets"
R2 Cover letter: "pixels by 7.3% on average" -> "pixels by 7.1% on average"; "It is 1.41% more accurate" -> "It is 1.24% more accurate"
R3 Sec 3.1: "The reservoir is drawn once from a seed and never changes. In this paper F = 32, k = 5, p = 4, ρ = 0.9, a = 0.3, g = 4 and the seed is 1." -> "For a given seed, the reservoir is drawn once and never changes. In this paper F = 32, k = 5, p = 4, ρ = 0.9, a = 0.3 and g = 4. The three runs of Section 5.4 use the seeds 1, 2 and 3."
R4 Sec 3.1: "One reservoir configuration and one seed serve all 20 datasets." -> "One reservoir configuration serves all 20 datasets."  Table S1: "reservoir seed 1" -> "reservoir seeds 1, 2 and 3"; "FPTM seed 1" -> "seeds 1, 2 and 3".
R5 Sec 6.3: "On 17 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average (Supplementary Table S4). The clauses grow larger on three datasets. CUB birds has about 37 training images per class. In Magnetic tile and HAM10000, the largest class holds 71% and 67% of the training images. On CUB birds, RvFTM stores 1.1 million literals, or 2,167 KB." -> "On 19 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average (Supplementary Table S4). On CUB birds, with about 37 training images per class, a clause includes 53.7 literals on average. RvFTM then stores 1.1 million literals, or 2,167 KB."
R6 Abstract: "It is also more accurate than a logistic regression readout of the same reservoir bits." -> "On average, it is also 1.24% more accurate than a logistic regression readout of the same reservoir bits."
R7 Fig.3 caption: "Table 7 reports TMR and CoTMR in the sparse format." -> "Table 7 reports CoTMR and TMR with 2n clauses in the sparse format."  Sec 6.6: "In that format, TMR and CoTMR need 2.7× and 1.7× the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 16 datasets." -> "In that format, TMR with 2n clauses and CoTMR need 2.7× and 1.7× the memory of RvFTM as a geometric mean."
R8 Sec 6.3: "The software reservoir pass takes 0.53 to 1.00 ms per image on this processor and thus dominates the inference time of an all digital implementation." -> "The software reservoir pass takes 0.53 to 1.00 ms per image on this processor. It exceeds the readout time on 19 of the 20 datasets."
R9 Sec 6.4: "RvFTM thus combines the highest TM accuracy with" -> "RvFTM thus combines the highest mean accuracy with"
R10 Sec 2.1: "and the specificity s controls how many literals a clause includes." -> "and the specificity controls how many literals a clause includes." Table 7 caption: "and s = 10" -> "and specificity s_TM = 10 (TMU parameterization)" (same in Table S1).
R11 Sec 1, bullet 4: "and with repeated runs of the FPTM models and the linear readouts under different reservoir draws." -> "and with three runs of every model under different reservoir draws."
R12 Sec 6.5: "They evaluate clauses on image patches, combine TMs that operate on image transforms, use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 100 epochs and uses no augmentation." -> "Table 8 lists their settings. RvFTM uses one reservoir configuration for all 20 datasets, 100 training epochs and no augmentation."
R13 Sec 3.1: "This rule is neither necessary nor sufficient for the echo state property [116]. Each image starts from the zero state, so the feature map is well defined." -> "Each image starts from the zero state, so the feature map is well defined."  and "with a memory that fades over about 10 columns." -> "with a memory that fades over the previous columns." (0.16 at 14 columns does not support "about 10").
R14 Sec 6.1: delete "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at 32 × 32 pixels, all nine models stay below 16% accuracy."  Macro-F1: "RvFTM-H has the highest mean macro-F1 of the seven TMs." -> "RvFTM-H has the highest mean macro-F1 of all nine models."
R15 Highlights: "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" -> "More accurate than five baseline Tsetlin machines on 16 of 20 datasets"; "7.1% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" -> "7.1% more accurate on average than the Fuzzy-Pattern Tsetlin Machine on pixels"
Further: Sec 2.3 "save up to 32 times the weight memory" -> "reduce the weight memory by up to 32 times"; Sec 3.1 "Each design choice serves the readout." -> "The design choices serve the readout as follows."; Sec 6.3 "at most 90 s" -> "at most 90.4 s"; Table S7 Weather RvFTM-H 88.09 -> 88.10 (match Table 3); define C (channels) in Sec 3.1 and rename LogRegR regularization to λ; rename Fig.1 width W or the recurrent matrix; Sec 5.1 move the GTSRB/Fruits-360 validation sentences to Supplementary S1; add one sentence under S3, S4, S6 headings; define the paired t interval and which p values are Holm corrected in Sec 5.4.


## Log (incremental)

### Read: abstract, Sec 1-5, Table 1-3 (paper.txt lines 1-700)
Candidate findings (to verify):
- [MAJOR? consistency] Sec 3.1 "The reservoir is drawn once from a seed and never changes ... the seed is 1" and "One reservoir configuration and one seed serve all 20 datasets" vs Sec 5.4 "Every model runs with three seeds. Each seed draws a new reservoir". Contradiction. Also Fig.1 caption "The reservoir is the same for all datasets".
- [symbol] specificity is "s" in Sec 2.1 but "S" in Sec 3.3/5.3; "s" is also the pooled reservoir state (Sec 3.1). Collision.
- [symbol] "L" used for clause literal set (|L|, Eq.3) and for literal budget (L=16)? check tex (may be \bar L).
- [claim] Sec 3.1 "normalized distance falls to 0.16 after 14 columns ... memory that fades over about 10 columns": 0.16 at 14 columns does not support "about 10 columns"; "300 columns" exceeds 28 image columns, needs one clause on how the input was extended.
- [volunteered caveat] Sec 3.1 "This rule is neither necessary nor sufficient for the echo state property [116]." and Sec 5.1 "On GTSRB, the validation images thus come from the same tracks ... On Fruits-360, they come from the same image sequences." Self-limiting under house rules (keep only if a reviewer asked).
- [hardware statement] Sec 5.3 "All experiments run on an Intel Xeon processor at 2.1 GHz with two cores and 7 GB" vs results dir named h100: verify.
- [repetition] "one reservoir configuration serves all (20) datasets/tasks": abstract, Sec 1 contribution 1, Fig.1 caption, Sec 3.1 end, Sec 5.3. Trim to abstract, contribution, Sec 3.1.
- [positioning in method] Sec 3.3 "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." Comparison inside method; move to Sec 2.1 or delete.
- [wording] Sec 2.3 "save up to 32 times the weight memory" -> "reduce the weight memory by up to 32 times".
- [wording] Sec 3.1 "Each design choice serves the readout." figurative.
- [ref style] "Section S5 of the supplementary material" vs "Supplementary Section S1/S2/S5" mixed.
- Arithmetic checked OK: MR+Mtheta = 22016+18816 B = 39.9 KB; 2400 filter, 3072 recurrent weights; 1.9M/2.4M MACs; 4704 and 10,848 bits; 588 B; HAM10000 split sums 5008; gains 7.14/25.24/4.93/6.79.

### Read: Sec 6-7 (paper.txt 700-1400); Table 3 recount by script
- Table 3 recount: best of 9 = 12 OK; best of 7 TMs = 19 OK; RvFTM > 5 baselines = 16 OK; RvFTM > LogRegR on 14 OK; TMR>TM 18, CoTMR>CoTM 19 OK; RvFTMV/H on 15 OK.
- [INCONSISTENCY] Sec 6.1 "RvFTM exceeds the ridge readout of the real valued states on 14 datasets": Table 3 gives 13 wins and 1 tie (FER-2013, 45.50 vs 45.50). Verify unrounded values; otherwise write "on 13 datasets and ties on FER-2013".
- [INCONSISTENCY] Abstract "It is also more accurate than a logistic regression readout of the same reservoir bits." Unqualified, but LogRegR wins 6 of 20 (Fruits-360, Sign digits, Pet, CUB, Weather, HAM10000). Conclusion correctly says "on average". Add "on average, by 1.24%".
- [NOTATION] "TMR" denotes the n-clause model (Table 3) and the 2n-clause model (Table 7, Sec 6.4, Sec 6.6 "TMR and CoTMR need 2.7x and 1.7x"). Fig.3 caption "Table 7 reports TMR and CoTMR in the sparse format" is wrong for TMR (Table 7 has only the 2n model). Use "TMR(2n)" in Table 7, Sec 6.4, 6.6, Conclusion.
- [SYMBOL] Table 7 caption "s = 10" (TMU specificity) vs FPTM "S = 200" vs reservoir state "s". Three meanings.
- [CLAIM] Sec 6.3 "The software reservoir pass takes 0.53 to 1.00 ms per image ... and thus dominates the inference time": readout reaches 2,037 us on CUB birds, so "dominates" is false there. Rewrite: "exceeds the readout time on 19 datasets" (verify) or "exceeds the median readout time by about 40 times".
- [CLAIM] Sec 6.4 "RvFTM thus combines the highest TM accuracy": CoTMR is more accurate on 4 datasets in Table 7. Write "the highest mean TM accuracy".
- [self-excusing] Sec 6.5 "They evaluate clauses on image patches, combine TMs ..., use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration ..., trains for 100 epochs and uses no augmentation." Reads as excuse for lower accuracy; house rule: only state own improvements. Table 8 'Setting' column already carries this.
- [repetition] "most accurate on 16 datasets" in abstract, 6.1, 6.6 (last sentence, out of place in the third observation), Conclusion. Drop from 6.6.
- [repetition] 588 bytes vs 3072 bytes sentence appears in Sec 1 and Sec 6.6 verbatim.
- Checked OK: 64/128/256 KB counts (5 at <=64 if Brain MRI 64 rounds down; text says 4: verify raw), 1.06x-10.6x, 0.80x-2.7x, 3.3%, 1.1%-4.6%, 101 KB for 20-clause Fashion-MNIST (consistent with 28x28x1 reservoir 29.4 KB), 37 images/class CUB.

### Read: highlights, cover letter, supplementary
- [MAJOR INCONSISTENCY] Cover letter is stale vs paper: "most accurate on 18 of the 20 datasets" (paper: 19 of 20 among the seven TMs), "by 7.3% on average" (paper/highlights: 7.1%), "1.41% more accurate than logistic regression" (paper: 1.24%). Update all three.
- [MAJOR INCONSISTENCY] Paper Sec 6.3 "On 17 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average ... The clauses grow larger on three datasets. ... Magnetic tile and HAM10000 ..." vs Table S4 last column: Magnetic tile 37.1, HAM10000 27.9 lie inside 22.1-37.2; only CUB birds (53.7) is outside. Correct to "On 19 of the 20 datasets ... 22.1 to 37.2 ... CUB birds clauses hold 53.7 literals on average".
- [MAJOR INCONSISTENCY] Seeds: Table S1 "reservoir seed 1" and "FPTM seed 1", Sec 3.1 "the seed is 1", vs Sec 5.4 and Table S7 caption "Each seed draws a new reservoir". 
- [minor] Table S7 Weather RvFTM-H 88.09 vs Table 3 88.10.
- [minor] Sec 6.3 "the reservoir pass over a dataset takes at most 90 s": Table S6 max is 90.4 s (Fruits-360). Write "at most 90.4 s".
- [minor] S3, S4, S6 headings have no text; add one sentence each pointing to Tables S3, S4, S6 (Table S2 also has no referring text in S2).
- [minor] Table S1 LogRegR row "one more decade, with up to 5000 iterations, where an edge value is selected" is unclear. Rewrite: "the grid is extended by one decade, with up to 5000 iterations, when the selected C lies at a grid edge".
- [minor] Highlight 3 "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" lacks subject and "accuracy": "RvFTM is more accurate than five baseline Tsetlin machines on 16 of 20 datasets". Highlight 4 "7.1% more accurate" should say "on average".
- Checked OK: Table S6 medians (4.0 s epoch, 12.7 us inference), 19 faster epochs, std range 0.02-1.55, median 0.54, Pet exception, CUB 9,417 images.
- AI statement verified exact: "AI was used in preparation of this work."

### Checks on LaTeX source and data (main.tex, supplementary.tex, paper/gen, results/h100)
- Seeds: results/h100/fptm.csv has seeds 1,2,3 per model. So Sec 5.4/Table S7 are correct; Sec 3.1 "the seed is 1", "one seed serve all 20 datasets" and Table S1 "reservoir seed 1", "FPTM seed 1" are wrong. Fig.4 caption "seed 1" is correct (sweep run).
- Ridge vs RvFTM on FER-2013: unrounded 45.4957 vs 45.4953, so "14 datasets" is correct but Table 3 shows a tie. Optional: say "on 14 datasets, on FER-2013 by less than 0.01%".
- 64 KB count: Brain MRI = 65,762 B = 64.2 KB, so "within 64 KB on 4 datasets" is correct.
- Platform: logs/h100/*.out report 'platform': 'CPU'; main runs sit in a directory named h100 and Julia FPTM default 8 threads. Sec 5.3 says "All experiments run on an Intel Xeon ... two cores". VERIFY which machine ran the 100 epoch runs; if not the 2 core Xeon, write "Table S6 timings run on an Intel Xeon processor at 2.1 GHz with two cores" and name the training machine separately.
- Semicolons: none. "pp": none. Mid-sentence dashes: none. Hyphenated prose compounds: none except names and the Elsevier funding boilerplate. Forbidden positioning phrases ("building on", "following", "closest to", "we extend"): none. Interpretability claim: none (Sec 2.1 cites explainability of prior hardware only). AI statement exact.
- "thus" appears about 20 times in main.tex; cut about half.
- "only the (logic) readout is trained" appears 7 times (abstract, Sec 1 x2, Fig.1 caption, Sec 2.3, Sec 3, Conclusion).
- Symbol collisions: C = image channels (Sec 3.1, Table 1, never defined in text) and C = LogRegR regularization (Table S1, S2); W = image width (Fig.1 "H x W x C") and W = recurrent matrix; s = TM specificity (Sec 2.1, Table 7, S1), S = FPTM specificity, s = pooled state vector; L (budget) next to calligraphic L (clause literal set). K, l, N_s defined only in Table 1 caption but K used in Sec 4 text first.
- Sec 1 bullet 4 "repeated runs of the FPTM models and the linear readouts" vs Sec 5.4 "Every model runs with three seeds" (and Table S7 includes CoTMR).
- Sec 6.1 "paired t interval" and the use of uncorrected vs Holm p values are not introduced in Sec 5.4; Macro-F1 p = 8.3e-3 does not say whether Holm corrected.
- Sec 6.1 Macro-F1: "RvFTM-H has the highest mean macro-F1 of the seven TMs" understates: it is highest of all nine (70.12 vs LogRegR 67.54).
- Sec 6.1 "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at 32 x 32 pixels, all nine models stay below 16% accuracy." Volunteered low-result remark, misplaced inside the LogRegR paragraph.
- Overlong: Sec 2.1 paragraphs 2-3 (TM variants and TM hardware, ~40 citations, one sentence each) and Sec 2.2 random feature list. Consider grouping into 3-4 sentences each.
Context: you review an unpublished manuscript intended for a high-impact Elsevier journal (JIF percentile above 85; the venue is not fixed). Judge the paper on its scientific merits (novelty, soundness, rigor, significance, clarity), not on fit to any journal scope.

Files (read only):
- /home/claude/rvftm/review/round16/paper.txt (main paper, text extracted from PDF; ligatures "fi"/"ff" may be dropped, e.g. "classication", which is not an error)
- /home/claude/rvftm/review/round16/supplementary.txt, highlights.txt, cover_letter.txt
- LaTeX source: /home/claude/rvftm/paper/main.tex, supplementary.tex
- Code: /home/claude/rvftm/src (reservoir.py class LocalESN, prep_esn.py, paper_analysis.py, fill_paper.py), /home/claude/rvftm/h100/src (TM and FPTM run scripts), FPTM reference code /home/claude/rvftm/fptm_ref
- Results: the paper's main results are 100-epoch runs with 3 seeds in /home/claude/rvftm/results/h100/{fptm.csv,tm.csv,linear.csv}; per-epoch logs and .pred files in /home/claude/rvftm/logs/h100; generated numbers in /home/claude/rvftm/paper/gen/*.json; timing in /home/claude/rvftm/results/esn_timing.csv and res_timing.json; screening in results/esn_select.csv, esn_confirm.csv.

CONFIDENTIALITY (mandatory): the manuscript, code and results are confidential and unpublished. Make NO outbound transfers of any kind (no email, upload, post, repository, form, connector). Web searches only with generic public terms or titles of already published papers; never put this paper's title, method name, results, numbers or distinctive phrases into a query or URL. Do not modify any file except your own log file.

LOGGING (mandatory): write findings incrementally to your log file after each section you read, each check and each verdict, never only at the end. Put a short summary and recommendation (accept / minor / major / reject) at the top when done.

Author's house style (do not flag compliance as a problem): no limitations section and no apologetic language by design; "%" for differences; no mid-sentence dashes; the paper deliberately makes no interpretability claim.

Output: concrete, actionable issues, each with location, evidence and a specific fix (exact replacement text where possible). Separate MAJOR from MINOR. Return a summary of at most 15 lines as your final answer.

Additional results files: /home/claude/rvftm/results/h100/linear_ext.csv (extended regularization grids, merged with linear.csv by validation accuracy, ties to the original grid row).
Known open items the author will address with new server runs (do not re-raise them as new findings, but you may judge how much they weigh): ablation without recurrence (rho=0) and without memory, 8 bit reservoir accuracy, 3 level pixel code for the FPTM, logistic regression on hybrid bits, convolutional CoTM baseline, TM baseline tuning, small quantized CNN baseline.
# Q1 lead referee log (round 16)

## SUMMARY AND RECOMMENDATION: MAJOR REVISION
Sound, well documented, reproducible empirical study (stats and arithmetic reproduce exactly). Novelty is moderate: known blocks (random reservoir, quartile thermometer, unmodified FPTM). Decision hinges on:
M1 attribution of the gain to the echo state recurrence: existing repo runs (ConvReservoir, no recurrence, same F/k/p, 15 ep, seed 1) match the ESN (mean -0.21%, 11/20, p=0.99). The pending rho=0 ablation is decision critical; reframe if confirmed.
M2 no compact trained non-TM baseline at matched memory (pending small CNN) while the title claims memory efficiency; RidgeS (91 KB) and 8 bit LogRegR (60 KB) are already smaller.
M3 "more accurate than logistic regression" stated as a finding (Abstract, Discussion, Conclusion, cover letter) at Holm p=0.058, against an lbfgs max_iter=300 LogReg whose convergence is unrecorded on 84/144 fits and failed on 10.
M4 pixel baseline uses fixed global 2 bit thresholds vs per-state adaptive quartiles for the reservoir (part of the pending 3 level pixel code item).
Up one level (minor): M1 to M3 resolved with 3 seed runs plus the wording fixes below.


## Progress log
- Started: read COMMON.md.
- Read paper.txt main body (Sec 1 to 7, Tables 1-8). Initial observations:
  * Core idea: fixed ESN over image columns, 3 bit quartile thermometer, FPTM readout. 20 datasets x 3 seeds, 9 models.
  * Abstract: "most accurate on 16 datasets" vs five baseline TMs; +7.1% over FPTM pixels; "on average more accurate than LogReg on same bits" (Sec 6.1: +1.23%, Holm p=0.058, i.e. not significant after correction); <=128 KB on 14/20.
  * Discussion claim "FPTM exceeds logistic regression in accuracy" stated as an observation, though Holm p=0.058. Overclaim candidate.
  * Mean rank: RvFTM-H 1.90 best, but RidgeS and LogRegR outperform on several datasets (GTSRB 86.87 RidgeS vs 83.56; Fruits LogReg 95.16; CUB).
  * Absolute accuracies low on many datasets (CUB 3.9%, Pet 12.8%, Pavement 55%, EuroSAT 71% where CNNs reach ~98%). No non-TM strong baseline (small CNN, BNN) — known open item (small quantized CNN).
  * Memory: RvFTM 120 KB geo mean vs RidgeS 91 KB (2.5% less accurate) and LogReg 8bit 60 KB smaller than RvFTM on 19 datasets. FPTM sparse format 16 bit index vs TM dense: fairness handled by Table 7.
  * Sec 6.4 last sentence "RvFTM thus combines the highest TM accuracy with the smallest geometric mean memory among the TMs of Table 7 in the 32 bit sparse format" — but at 8 bit CoTMR is only 1.31x and smaller on 6 datasets; fine as worded (scoped to 32 bit).
- Read highlights, cover letter, supplementary. Cover letter claims 19/20 for "RvFTM or hybrid" (consistent with Sec 6.1); highlight 3 "16 of 20" consistent with Table 3.
- Arithmetic checks (pass): reservoir+thresholds 39.9 KB (22,016 + 18,816 B); 8 bit 10.0 KB; RvFTM F-MNIST 130 KB; CUB 2,167 KB; 588 B bits; 1.9M/2.4M MACs. All consistent.
- Code check reservoir.py LocalESN: matches Sec 3.1 (zero-mean unit-norm filters, 3 shared FxF recurrent mats, spectral radius on full matrix, leaky tanh, pxp pooling). Bias is added outside the input scaling g in code (U = g*Win x + b); check Eq. (1) typesetting.
- Re-ran fading-memory check (synthetic smoothed images, seed 1): ratio 0.11 at 14 cols, 0.026 at 28 cols. Consistent with paper's "about 0.1 / 0.02". PASS.
- Timing upper-bound claim (epoch-3 readout has more literals than selected epoch): GTSRB log shows literals 2.45M (ep1) -> 609k (ep3) -> 119k (ep96). Literal count decreases over training, so claim is plausible. PASS.
- LogRegR baseline: sklearn LogisticRegression(lbfgs, max_iter=300), convergence not recorded for 84 of 144 LogReg rows; 10 recorded rows did NOT converge even at C=0.001 (EuroSAT, Intel, Animals, PlantVillage). An under-converged LogReg weakens the "more accurate than LogReg" claim (diff 1.23%, Holm p=0.058). MAJOR candidate (distinct from the known open item 'LogReg on hybrid bits').
- Validation leakage: Fruits-360 LogReg val_acc = 1.0 (same sequences) and GTSRB val 0.99 vs test 0.83 (same tracks). Model/epoch selection on these two datasets is near-uninformative. Paper discloses the split; minor.
- Stats reproduced from paper/gen/acc.json: Friedman p=7.1e-23; Wilcoxon RvFTM vs FPTM/TM/TMR/CoTM 1.9e-6 (Holm 1.5e-5), vs CoTMR 7.1e-4 (Holm 2.8e-3), vs RidgeS 0.0196 and LogRegR 0.0192 (both Holm 0.058); paired t CI 0.30 to 2.17. PASS. Note RvFTM-H vs LogRegR Wilcoxon p=0.0083 (but different inputs).
- Spot checks: GTSRB RvFTM seeds 83.51/83.50/83.68 -> 83.56 PASS; Magnetic tile majority class 190/267 = 71% PASS; 128 KB count 14, 64 KB count 4, 256 KB count 16 PASS (Brain MRI is 64.2 KB, correctly excluded from 64).
- KEY FINDING on known open item (rho=0 / no recurrence): repo already holds a comparable run. results/fptm_newimg.csv uses ConvReservoir (same F=32, k=5, p=4, 3 bit quartile code, seed 1, 15 epochs, c100) = random conv + tanh + pooling, NO recurrence. results/esn_fptm.csv = LocalESN, same settings. Over 20 datasets: ESN minus Conv = -0.21% mean, ESN better on 11/20, Wilcoxon p=0.99; GTSRB 81.0 (ESN) vs 88.5 (Conv), Weather 83.9 vs 87.1, Sign digits 87.5 vs 83.4. So the recurrence shows no average benefit at 15 epochs. The pending rho=0 ablation is decision critical: text attributing gains to the echo state recurrence (Sec 3.1 "The recurrence combines each patch with the state left by previous columns...", Discussion "a fixed random reservoir is an effective input representation") is at risk.
- Memory depends on the selected epoch: literal counts fall from millions early in training. CUB RvFTM-H selected epochs 7 and 13 -> 35.8M and 15.9M literals (34,149 KB in Table 5); CUB RvFTM s1 epoch 24 -> 1.99M vs ~0.6M for s2/s3. Validation on CUB is ~5% accurate, so selection is noise driven and inflates memory. Minor/moderate.
- Supplementary S5 omits that F, k and p were screened too (results/fmnist_stage1.csv: F16k3p4, F32k3p4, F32k5p4, F64k5p6, all on F-MNIST validation). Transparency fix. Origin of FPTM hyperparameters (T=20,S=200,L=16,LF=8) not stated.

## Verdict draft
Recommendation: MAJOR REVISION (see summary at top).

## Overall assessment
- Novelty: moderate. The pipeline uses three known components: an ESN feature map, a quantile thermometer code, and the FPTM reference code without modification. The contributions are the empirical integration and the memory accounting. A referee will ask what is new beyond "random features + TM" (cf. TM Composites on fixed transforms, and random filter models [105-107,112]).
- Soundness: protocol is good. It uses validation selection, 3 seeds with fresh reservoir draws, Friedman/Wilcoxon/Holm tests and a full memory accounting. All checked numbers reproduce. Weak points: the attribution to recurrence (M1), an under-converged LogReg (M3), an asymmetric pixel code (M4), and leaky validation on GTSRB/Fruits.
- Significance: limited by low absolute accuracy (EuroSAT 71%, GTSRB 84%, Pavement 55%, Pet 13%, CUB 4%) and by the lack of a non-TM trained compact baseline (M2).
- Clarity: high. The text is tight, the definitions are complete and the tables are consistent.

## MAJOR issues (ranked by impact on decision)
M1 (open item, weight: decision critical). Recurrence/memory ablation. Evidence: results/fptm_newimg.csv (ConvReservoir) vs results/esn_fptm.csv (LocalESN), same F=32, k=5, p=4, 3 bit code, seed 1, 15 epochs: mean difference -0.21% (ESN minus Conv), ESN better on 11/20, Wilcoxon p=0.99, GTSRB 81.0 vs 88.5. Fix: run rho=0 and a=1 (no leak) with 3 seeds at 100 epochs. If the recurrence adds nothing, reframe the claims on the fixed random front end and keep the ESN as the physical realization path. Remove "The recurrence combines each patch ... larger than the filter" or support it with the ablation. If the recurrence does help at 100 epochs, report that result as the evidence.
M2 (open item, weight: high). Compact trained baseline at matched memory (quantized CNN or BNN, 64 to 256 KB). The title claims "Memory Efficient Image Classification". Within this paper, RidgeS (91 KB, 2.5% lower) and 8 bit LogRegR (60 KB, 1.2% lower) are already smaller than RvFTM (120/77 KB). Without the CNN baseline, a referee will read "memory efficient" as relative to TMs only. Fix: add the baseline. Until then, scope the title claim in the text: "the most memory efficient of the Tsetlin machines evaluated".
M3 (new, weight: high). LogRegR claim and baseline quality. Code: h100/src/baselines.py uses LogisticRegression(C, max_iter=300) on 4704 binary features. Convergence is recorded for only 60 of 144 LogReg fits, and 10 recorded fits did not converge even at C=0.001 (EuroSAT, Intel, Animals, PlantVillage s3). Holm p=0.058. Fix: refit with max_iter>=5000 (gridext2.py exists) or with saga/liblinear, record convergence, and report Holm p. Wording, unless the refit makes the difference significant:
  - Abstract: "On average, it is also more accurate than a logistic regression readout of the same reservoir bits." -> "It reaches a 1.2% higher mean accuracy than a logistic regression readout of the same reservoir bits, with a readout that stores no real valued weights."
  - Discussion: "Second, among the readouts of the same reservoir bits, the FPTM exceeds logistic regression in accuracy with a logic based model that stores no real valued weights." -> "Second, on the same reservoir bits, the FPTM readout reaches a 1.23% higher mean accuracy than logistic regression, higher on 14 of the 20 datasets, with a logic based readout that stores no real valued weights."
  - Sec 6.1: "The FPTM readout thus reaches a higher mean accuracy than a trained real valued readout of the same reservoir bits." Keep this sentence. Report the Holm p first, and drop the paired t interval or also give it for RidgeS, so that one consistent test framework remains.
  - Conclusion and cover letter: "It is 1.23% more accurate than logistic regression on the same reservoir bits on average" -> "On the same reservoir bits, it reaches a 1.23% higher mean accuracy than logistic regression".
M4 (partly open item, weight: medium-high). Headline +7.1% compares a per-state, data-adaptive quartile code (reservoir) against a fixed global 2 bit code at 0.33/0.66 (pixels). Fix: within the pending pixel code run, include a 3 bit per-pixel quartile thermometer fitted on the training split, which gives the same encoding treatment to both inputs.

## MINOR issues and exact wording fixes
m1 Abstract: "One fixed reservoir configuration serves all tasks." -> "One fixed reservoir configuration serves all 20 datasets."
m2 Sec 3.1 end: "One reservoir configuration and one seed serve all 20 datasets." This conflicts with Sec 5.4 (three seeds, new reservoir per seed). -> "One reservoir configuration serves all 20 datasets. For each of the three seeds, one reservoir draw serves every dataset of the same image format."
m3 Sec 3.3: "Inference evaluates Eq. (3) with comparisons, counting and additions only." -> "The readout evaluates Eq. (3) with comparisons, counting and additions only." The reservoir costs 4.3 million MACs per image (Sec 3.1).
m4 Sec 6.5: "RvFTM and RvFTM-H exceed the published reservoir computing classifiers." -> "RvFTM and RvFTM-H exceed the echo state network classifiers of [104]." The original sentence is a universal claim that a referee can refute with one counterexample.
m5 Sec 6.4 end: "RvFTM thus combines the highest TM accuracy" -> "RvFTM thus combines the highest mean TM accuracy". CoTMR is more accurate on 4 datasets.
m6 Highlight 5, "Readout memory follows the included literals, not the input width", states a property of any sparse format, not a result. -> "A vanilla TM on the same bits needs 2.7x the memory in the same sparse format".
m7 Memory depends on the selected epoch (literals fall from millions to ~1e5 during training). On CUB, noisy validation picks epochs 7/13 for RvFTM-H (35.8M/15.9M literals, 34,149 KB). Fix: break validation ties and plateaus toward fewer literals, or state in Sec 6.3 that memory is measured at the validation selected epoch.
m8 GTSRB validation shares tracks with training (val 99.4% vs test 83.5%), and Fruits-360 validation is saturated (LogReg val 100%). Model selection is uninformative on these two datasets. Fix: use a track-disjoint validation split for GTSRB.
m9 Supplementary S5: add that F, k and p were screened on Fashion-MNIST validation (fmnist_stage1.csv). Sec 5.3: state where T=20, S=200, L=16 and LF=8 come from (reference defaults or tuning, and on which data).
m10 Fig. 4 text: "At every literal count, RvFTM and RvFTM-H are more accurate" (seed 1, 3 points per model) -> "At each of the three clause budgets, RvFTM and RvFTM-H are more accurate".
m11 Macro-F1 vs LogRegR: give the Holm corrected p, as for accuracy.
m12 HAM10000 5,008 image subset: state how the subset was drawn (stratified random draw, seed).
m13 Cover letter: "logic based, knowledge oriented classifiers" -> "logic based classifiers for memory constrained platforms". The paper makes no knowledge or interpretability claim.
m14 Data availability: make sure the GitHub repository is public at submission. Consider depositing the logs instead of "on request".

## Claim audit (abstract, highlights, cover letter, conclusion)
- 16/20 vs five baseline TMs: supported (Table 3). Losses are to CoTMR on Fruits (-0.09%), Sign (-0.16%), CUB (-0.22%) and Carbon (-2.67%).
- +7.1% over FPTM on pixels: supported numerically (20/20, Holm 1.5e-5). Pixel code fairness: M4.
- More accurate than LogReg on average: true as a mean, not significant after Holm (M3).
- <=128 KB on 14/20: supported.
- 19/20 (RvFTM or RvFTM-H) in the cover letter: supported.
- Conclusion 2.7x and -14.1% vs TM2n: supported by Table 7. TM tuning is an open item.
- "serves all tasks": overreach (m1).
# Q2 revision fix check (round 16 vs round 15 logs)

## SUMMARY AND RECOMMENDATION: MAJOR REVISION (driven by OPEN-RUNS); text side is close to minor
- 61 round 15 items checked: 18 FIXED, 15 PARTLY, 22 NOT fixed (most are minor and fixable by text), 6 OPEN-RUNS or needing new runs (validation split, 200 epochs).
- Fixed well: cover letter numbers, Holm p printed 0.058, linear grid extension (verified on all 28 edge selections), Table S2 per seed, convergence text, literal counts, FER tie (13), Table 8 peak/mean labels, Fig. 4 sentence, [28] wording, 19-dataset selection note, platform split.
- Still open by text: seed sentence in Sec 3.1 l.143 plus Fig. 1 caption plus Highlight 2; TM_R vs TM_R^2n naming (Sec 6.4, Fig. 3 caption, Sec 6.6); Sec 6.6 "exceeds logistic regression in accuracy" (p = 0.058); highlights untouched; S7 caption; empty S3/S4/S6 headings.
- New error: the added "bound from above" timing claim is false on 1 to 3 datasets (Animals, Intel, Malaria literals at epoch 3 below the final models; 1 ms timer floor).
- No wrong numbers found in any changed value.
- Exact replacement texts T1 to T24 are listed at the end.


## Progress log
- Read COMMON.md (round16). Known OPEN-RUNS: rho=0 / no-memory ablation, 8 bit reservoir accuracy, 3 level pixel code for FPTM, LogReg on hybrid bits, conv CoTM baseline, TM baseline tuning, small quantized CNN baseline.
- Read round15 logs r1-r6 (all MAJOR/MINOR items extracted).
- Diffed round15 vs round16: cover letter changed 18->19, 7.3->7.1, 1.41->1.23 (paper value to be checked); highlights UNCHANGED; paper 1241 diff lines; supplementary 160 diff lines.
- Read paper.txt l.1-680 (abstract to Sec 6.1 start). Observations:
  * Sec 3.1 convergence text rewritten (0.1 after 14, 0.02 after 28, 20 sequences): R2-M2 FIXED (normalization defined as distance / initial distance).
  * Sec 3.1 "A seed sets the random filters..." added, explicit "the seed is 1" removed, BUT "One reservoir configuration and one seed serve all 20 datasets." still at l.356: seed contradiction only PARTLY fixed. Fig. 1 caption unchanged ("The reservoir is the same for all datasets").
  * Sec 2.1 [28] sentence: "noisy training data" removed: R3-m1 FIXED. [12] now "convolutional coalesced TM", 84.54% added: R3-m3 partly (the "mean accuracy of" for CoTM 86.79% not added).
  * Contribution bullet 4 now "three seeds for every model": R4/R6 FIXED.
  * Sec 4 working memory: pooling sums added, total about 5.4 KB: R5-M6 PARTLY (no flash/SRAM statement yet, check 6.3); R2-m4 FIXED.
  * Sec 5.3: "The other 19 datasets play no part in this selection": R2-m2 FIXED. Platform: "training runs execute on a multicore server", timing on 2 core Xeon: R4-4/R5-M2 FIXED in substance (server CPU and thread count not named).
  * Abstract: "On average, it is also more accurate than a logistic regression readout": R6-5 FIXED (no number given).
  * Friedman p changed 9.4e-23 -> 7.1e-23, mean ranks RvFTM 2.58, RidgeS 3.95, LogRegR 3.15: linear_ext merge changed linear results. VERIFY against gen/acc.json.
  * NEW TEXT Sec 5.2: "For Fashion-MNIST they form a 4 bit thermometer with thresholds 0, 0.25, 0.5 and 0.75" -> VERIFY vs code and vs Sec 3.2 (2 bit, 0.33/0.66) and Table S1.
  * Unchanged: Sec 2.3 "save up to 32 times the weight memory"; Sec 3.1 "Each design choice serves the readout."; Sec 3.1 ESP caveat sentence; Sec 3.3 [47] sentences still split the Type I description (R3-m4 NOT fixed); Sec 5.1 GTSRB/Fruits validation sentences (house-style caveat, R6 minor; R2-m1/R3-m7 split not changed = OPEN or not fixed).
- Read paper.txt l.680-1450 (Sec 6 to end). Observations:
  * 6.1: RvFTM vs RidgeS "13 datasets" (R4/R6 FIXED). Holm p now printed 0.058 for both RidgeS and LogRegR (R1-M3/R4-1 print issue FIXED; numbers changed after linear_ext merge, VERIFY). LogRegR gap 1.23% (was 1.24). Pet/CUB "below 16%" sentence still inside LogRegR paragraph (R6-R14 NOT fixed). Macro-F1 "highest of the seven TMs" unchanged (R6 NOT fixed; 70.12 > LogRegR 67.55, so highest of all nine).
  * 6.3: Pareto statement added (R1-M4 PARTLY: 32 bit only; at 8 bit RidgeS 23 KB/69.89% dominates FPTM 69 KB/65.30%, and LogRegR 60 KB/71.20% joins the front). Timing labelled "after three training epochs ... bound ... from above" (R5-M1/R4-5 PARTLY: label only, not re-timed; 1 ms timer floor not addressed). "dominates ... on 19 datasets" (R6-6 FIXED). Literal counts 19 of 20 (FIXED). Fig. 4 sentence (R3-m2 FIXED), seed 1 labels (R4 FIXED). "0.76x" epoch ratio still not labelled epochs 2-3 in main text (R5-m2 NOT fixed). "at most 90 s" unchanged (trivial).
  * 6.4: TMR^2n notation used (R6-4 FIXED in 6.4), CoTMR weight sentence corrected (R3-M3 text PARTLY), 8 bit sentence "1.31x, smaller on 6" added (R5-M4 FIXED in text, no Table 6 row). "highest TM accuracy" unchanged (R6-R9 NOT fixed; CoTMR higher on 4 datasets of Table 7).
  * Fig. 3 caption still "Table 7 reports TMR and CoTMR in the sparse format" (R6-R7 NOT fixed).
  * 6.5: excuse list still present (R6-R12 NOT fixed). Table 8: peak/mean labels and RvFTM peak rows 90.46/91.12 added, 65 nm chip row added (R3-M4 FIXED, R5-m6 FIXED). Minor: Drop Clause, TM Composite and FPTM 94.68 rows have no peak/mean label.
  * 6.6: second observation "the FPTM exceeds logistic regression in accuracy" (should be mean accuracy; not significant after Holm). "TMR and CoTMR need 2.7x and 1.7x" without 2n. "RvFTM is more accurate than the five baseline TMs on 16 datasets." still appended to third observation (R6 NOT fixed).
  * Data availability "on reasonable request" (R1-m12 NOT fixed).
  * Sec 5.4: "For the FPTM, the seed also sets the sample order and the random feedback draws" (R3-m5 FIXED for TMU wording; Hogwild nondeterminism not stated).
- Verified stats.json: Friedman 7.1e-23, Holm RvFTM vs LogRegR and vs RidgeS 0.0577 (printed 0.058, correct), Wilcoxon 0.0192 (0.019 correct), CI 0.30-2.17, RidgeS 13 W/1 T/6 L, mean ranks 2.575/3.95/3.15, macro-F1 p 8.3e-3, Table 4 values: all MATCH the revised text.
- Verified linear grid extension (linear.csv + linear_ext.csv): every edge selection (28 seed runs) has a run at the next decade; selection rule = max val, ties to first row, extension while improving: MATCHES new Table S1 text. Table S2 now lists all three seeds and matches. R1-M3 grid part, R4 Table S1/S2 items FIXED. Holm p is still not below 0.05 (0.058), so the readout claim vs LogRegR remains "higher mean accuracy" only; LogReg on hybrid bits = OPEN-RUNS.
- Supplementary: S1 seeds fixed ("seeds 1, 2 and 3"); S5 cites Rodan and Tino; S3/S4/S6 headings still empty; Table S7 Weather 88.10 fixed, but Brain MRI FPTM 0.63, Intel RvFTM-H 0.56, GTSRB RvFTM-H 0.55 mis-rounding NOT fixed (not re-verified by me; R4 computed exact values); S7 caption still says seed sets "the random feedback draws of the TMs" (contradicts revised Sec 5.4, R3-m5 PARTLY); S7 still lacks TM, TMR, CoTM (R1-m5 NOT fixed). Table S6 caption: whole table "on an Intel Xeon ... two cores", but the LogRegR fit column is read from h100 linear.csv/linear_ext.csv (paper_analysis.py FIT -> TT logreg) of the multicore server: R4-4 Table S6 part NOT fixed (values now changed: 81.6, 122.1, 259.6 ...).
- References: Lukosevicius 2012 practical guide added [116], Rodan and Tino in supplement; Manjunath and Jaeger 2013, Jaeger 2001 STM, Yilmaz 2014 not added; 20 Gallicchio-group references unchanged; [111] gal_rescnn2026 unchanged (not re-verified, no web search allowed). R2-M4 PARTLY.
- Highlights unchanged: "One fixed reservoir serves 20 datasets" (R1-m2 NOT fixed), "Exceeds ..." without subject, "7.1% more accurate" without "on average" (R6-R15 NOT fixed).
- NEW-ERROR CHECK timing upper bound (Sec 6.3 "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound ... from above"): logs/TIME_*_res: epoch 3 literals < final 3-seed mean on Animals (15,211 vs 15,240), Intel (15,491 vs 15,692), Malaria (4,581 vs 4,656); mean of epochs 2-3 < final on Malaria (4,646 vs 4,656). Timer resolution 1 ms (Malaria 0.005-0.008 s, Crack 0.004-0.008 s at nearly equal literals). The value is the mean over epochs 2 and 3, not "after three epochs". So "bound from above" is NOT supported on all datasets. NEW ERROR (overclaim).
- CORRECTION to earlier note on Table S6: paper_analysis.py now takes the LogRegR fit time from results/esn_baselines.csv (E_fmnist logreg 81.6 s), not from h100 linear.csv. If esn_baselines.csv ran on the 2 core Xeon, the caption is now correct: R4-4 Table S6 part FIXED (author to confirm machine; that fit used the older selection run).
- Table S7 rounding: from 5 digit CSV values, Brain MRI FPTM std = 0.6349 (0.63), Intel RvFTM-H 0.5551 (0.56), GTSRB RvFTM-H 0.545; R4's exact-count values round the other way. Boundary cases of 0.01: cosmetic only.
- Sentence-level diff of the whole main text done (all changes listed above are the complete change set).

## VERDICT TABLE (F = fixed, P = partly, N = not fixed, OPEN = known open run item)
| # | Item | Source | Verdict | Evidence (round16) |
|---|------|--------|---------|--------------------|
| 1 | Missing conv TM / CNN / BNN / MLP / LogReg on pixel bits | R1-M1, R3-M1, R5-M5 | OPEN (conv CoTM, small CNN); MLP on states and LogReg on pixel bits not listed | Tables 3, 5 unchanged |
| 2 | Pixel 2 bit fixed vs reservoir 3 bit quartile confound; W=0, p, q ablations; tanh ablation | R1-M2, R2-M1, R2-m7 | OPEN (rho=0, no memory, 3 level pixel code); p/q/tanh ablations N | Sec 3.1 "Each design choice serves the readout" unchanged |
| 3 | Readout vs LogRegR claim, Holm p printed 0.05 | R1-M3, R4-1 | P | p now printed 0.058 (correct, stats.json 0.0577); abstract "On average"; Sec 6.6 still "exceeds logistic regression in accuracy"; LogReg on hybrid bits OPEN |
| 4 | Linear grids hit edges, Table S1 text wrong | R1-M3, R4 minor | F | every edge selection extended (linear_ext.csv), Table S1 rule and tie rule, Table S2 all seeds |
| 5 | "Memory efficient" framing, Pareto statement | R1-M4 | P | Pareto sentence in Sec 6.3 (correct at 32 bit); not in abstract; title unchanged |
| 6 | 8 bit memory without 8 bit accuracy | R1-M4, R5-M3 | OPEN | Table 6, "fits within 128 KB on 15 datasets" unchanged |
| 7 | Tuning parity, FPTM settings origin | R1-M5, R3-M2 | OPEN (TM tuning); origin of FPTM settings N; TMU one-negative-class feedback not disclosed N | Sec 5.3 |
| 8 | Cover letter stale numbers | R1-M6, R4-2, R6-1 | F | 19, 7.1%, 1.23% |
| 9 | Fixed front end motivation without robustness | R1-M7, R5-m5 | N | abstract sentence 1 and Outlook unchanged, no noise test |
| 10 | Seed contradiction | R1-m1, R2-M3, R4-3, R6-2, R3-m5 | P | "the seed is 1" removed, S1 fixed; Sec 3.1 l.143 "One reservoir configuration and one seed serve all 20 datasets" remains; Fig. 1 caption and Highlight 2 unchanged |
| 11 | Highlight 2 / abstract 16 wording | R1-m2, R1-m4, R6-R15 | N | highlights unchanged |
| 12 | Memory scaling with literals, cite REDRESS | R1-m3 | N | Sec 6.6, Highlight 5 |
| 13 | S7 lacks TM, TMR, CoTM | R1-m5 | N | |
| 14 | Fruits-360/GTSRB validation split | R1-m6, R2-m1, R3-m7 | N (needs reruns) | Sec 5.1 unchanged |
| 15 | Chance column, Pet/CUB | R1-m7 | N | |
| 16 | 200 epoch check | R1-m8 | N (run) | |
| 17 | Fig. 4 seed 1 label | R1-m9, R4 | F | Sec 6.3, 6.5 "seed 1" |
| 18 | RidgeB, tanh ablation in supp | R1-m10 | N | tanh ablation file is a 15 epoch older-config run |
| 19 | Wilcoxon p precision | R1-m11 | F | 0.019 printed (new value) |
| 20 | Data availability on request | R1-m12 | N | |
| 21 | Convergence numbers (float32 floor, 300 columns) | R2-M2, R6-R13 | F | 0.1 after 14, 0.02 after 28 columns, normalization defined |
| 22 | RC related work balance, missing core refs, [111] | R2-M4 | P | Lukosevicius 2012 [116], Rodan and Tino (supp) added; Manjunath and Jaeger, Jaeger 2001, Yilmaz 2014 missing; 20 Gallicchio refs kept; [111] unverified |
| 23 | Fashion-MNIST used for selection | R2-m2 | F | "The other 19 datasets play no part in this selection" |
| 24 | Bias shared per filter | R2-m3 | N | |
| 25 | Working memory incl. pooling sums | R2-m4, R5-M6 | P | 5.4 KB total added; no flash/SRAM statement |
| 26 | Spectral radius citation, block matrix | R2-m5 | P | [116] cited; matrix size not stated |
| 27 | Coates [107] as random features | R2-m6 | F | rephrased to "unsupervised features" |
| 28 | Every class gets feedback / LF=1 ablation | R3-M2 | P | Sec 3.3 says every class updates; contrast with TMU not stated; LF=1 not run |
| 29 | Sparse memory: unbudgeted TMs, 8 bit case | R3-M3, R5-M4 | P | weight sentence corrected, 8 bit 1.31x and "smaller on 6" added; no max_included_literals run; no Table 6 row |
| 30 | Table 8 mixes peak and mean | R3-M4 | F | labels, caption definition, RvFTM peak rows 90.46/91.12 (Drop Clause, Composite, 94.68 rows still unlabeled) |
| 31 | [28] noisy data overstatement | R3-m1 | F | |
| 32 | Fig. 4 sentence misleading | R3-m2 | F | |
| 33 | "mean accuracy of" for CoTM; "convolutional coalesced" | R3-m3 | P | [12] fixed, CoTM 86.79 sentence not |
| 34 | [47] sentences split Type I description | R3-m4 | N | main.tex l.169 |
| 35 | TMU RNG, Hogwild | R3-m5 | P | Sec 5.4 fixed; S7 caption still "random feedback draws of the TMs"; Hogwild not stated |
| 36 | Cite original of [104] values | R3-m6 | N | |
| 37 | [29] TRIPOD unverified | R3-m8 | N (not checked here) | |
| 38 | Hardware statement | R4-4, R5-M2 | P | Sec 5.3 split server/timing machine; server CPU and threads not named; Table S6 LogRegR column now from esn_baselines.csv (likely F) |
| 39 | Timing on epoch 2-3 models | R4-5, R5-M1 | P | labelled; new "bound from above" claim false on 1-3 datasets (see NEW ERRORS) ; 1 ms timer floor not addressed |
| 40 | Literals 17 -> 19 of 20 | R4, R6-3 | F | |
| 41 | FER-2013 tie, 14 -> 13 | R4, R6 | F | |
| 42 | Table S7 mis-rounding | R4 | P | Weather fixed; others are 0.01 boundary cases |
| 43 | Table S2 seed 1 only | R4 | F | |
| 44 | Tie rules (epoch, linear, RvFTMV Fruits) | R4 | P | epoch and linear tie rules stated; RvFTMV tie not |
| 45 | F1 p labelled uncorrected | R4 | F | |
| 46 | 95% CI unadjusted label | R4 | N | |
| 47 | Contribution bullet 4 | R4, R6-R11 | F | |
| 48 | Readout op count, tanh count | R5-m1 | N | |
| 49 | 0.76x epoch ratio label | R5-m2 | N | |
| 50 | "store one include bit" wording | R5-m3 | N | |
| 51 | Fig. 3 sparse markers | R5-m4 | N | |
| 52 | 65 nm chip reference point | R5-m6 | F | Table 8 row 84.54% |
| 53 | Abstract "on average" vs LogRegR | R6-5 | F | |
| 54 | "dominates the inference time" | R6-6 | F | "on 19 datasets" |
| 55 | TMR names two models | R6-4, R6-R7 | P | Sec 6.4 uses TM_R^2n, but 6.4 sentence "The table also reports TM_R", Fig. 3 caption and Sec 6.6 still TM_R |
| 56 | "highest TM accuracy" | R6-R9 | N | |
| 57 | Symbol collisions s/S/s, C, W | R6-R10 | N | |
| 58 | Sec 6.5 excuse list | R6-R12 | N | |
| 59 | ESP caveat sentence, Sec 5.1 validation caveat | R6-R13 | N | |
| 60 | Pet/CUB sentence, macro-F1 of all nine | R6-R14 | N | |
| 61 | "save up to 32 times", "Each design choice", "at most 90 s", empty S3/S4/S6 headings, repetition | R6 further | N | |

## NEW ERRORS INTRODUCED OR EXPOSED BY THE REVISION
N1 (MAJOR-ish, new overclaim). Sec 6.3: "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound the inference time of the reported models from above." Evidence: the value is the mean over epochs 2 and 3 (paper_analysis.py _tlog, Table S6 caption). Epoch 3 literals are below the final 3 seed mean on Animals (15,211 vs 15,240), Intel scenes (15,491 vs 15,692) and Malaria (4,581 vs 4,656). Mean of epochs 2 and 3 is below the final on Malaria (4,646 vs 4,656). test_infer_s has 1 ms resolution (Crack 0.004 to 0.008 s at almost equal literals). "Bound from above" is not supported.
N2. Sec 6.4: "The table also reports TM_R and the CoTM_R of Table 3 in the sparse format". Table 7 holds TM_R^2n, not TM_R. With the new 2n notation this now names the wrong model. Same in Fig. 3 caption ("Table 7 reports TM_R and CoTM_R") and Sec 6.6 ("TM_R and CoTM_R need 2.7x and 1.7x").
N3. Sec 3.1: the new sentence "A seed sets the random filters, recurrent weights and biases, and the reservoir never changes after it is drawn." sits next to the unchanged "One reservoir configuration and one seed serve all 20 datasets." which contradicts Sec 5.4 ("Each seed draws a new reservoir").
N4. Sec 6.6: "the FPTM exceeds logistic regression in accuracy" is now inconsistent with the Holm p = 0.058 printed in Sec 6.1 and with the abstract ("On average").
N5 (minor). Cover letter bullet 4 "It is 1.23% more accurate..." follows a bullet whose subject is "The reservoir", so "It" reads as the reservoir.
N6 (minor). Sec 6.3 Pareto sentence holds for 32 bit parameters (Fig. 3). With the 8 bit memories of Table 6, RidgeS (23 KB, 69.89%) and LogRegR (60 KB, 71.20%) dominate the FPTM on pixels (69 KB, 65.30%); RvFTM and RvFTM-H stay on the front. Not wrong as written, but add "with 32 bit parameters" to avoid a reader applying it to Table 6.
No wrong numbers found: all changed numbers (Friedman 7.1e-23, ranks 1.90/2.58/3.15/3.95, 13 wins, Holm 0.058, Wilcoxon 0.019, 1.23%, 2.5%, Table 4, Table S2, Table S3 LogRegR/RidgeS columns, S7 cells, 5.4 KB working memory, 1.31x and 6 datasets, 19 of 20 literals, Table 8 peak rows) agree with stats.json, acc.json, linear(_ext).csv and fptm.csv.

## ITEMS STILL FIXABLE BY TEXT OR ANALYSIS ONLY (exact replacements)
T1 Sec 3.1 (main.tex l.143): "One reservoir configuration and one seed serve all 20 datasets." -> "One reservoir configuration serves all 20 datasets."
T2 Fig. 1 caption: "The reservoir is the same for all datasets, and the thermometer thresholds are fitted once per dataset." -> "The reservoir configuration is the same for all datasets, and the thermometer thresholds are fitted once per dataset and reservoir draw."
T3 Highlights: "One fixed reservoir serves 20 datasets, and only the logic readout is trained" -> "One reservoir configuration serves 20 datasets, and only the readout is trained" (79 chars). "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" -> "RvFTM is more accurate than five baseline Tsetlin machines on 16 of 20 datasets" (79). "7.1% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" -> "7.1% more accurate on average than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (82).
T4 Sec 6.3 timing: "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound the inference time of the reported models from above." -> "These times are means over training epochs 2 and 3 of the timing run. On 19 of the 20 datasets, the clauses then hold more literals than the reported models, up to 29 times more on CUB birds." And "As a geometric mean, an RvFTM training epoch takes 0.76× the time of an FPTM epoch." -> "As a geometric mean over epochs 2 and 3 of the timing run, an RvFTM training epoch takes 0.76× the time of an FPTM epoch." "at most 90 s" -> "at most 90.4 s".
T5 Sec 6.4: "The table also reports TM$_\mathrm{R}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc}" -> "The table also reports TM$_\mathrm{R}^{2n}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc}". "RvFTM thus combines the highest TM accuracy with" -> "RvFTM thus combines the highest mean TM accuracy with".
T6 Fig. 3 caption: "Table 7 reports TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ in the sparse format." -> "Table 7 reports TM$_\mathrm{R}^{2n}$ and CoTM$_\mathrm{R}$ in the sparse format."
T7 Sec 6.6: "the FPTM exceeds logistic regression in accuracy with a logic based model" -> "the FPTM reaches a 1.23% higher mean accuracy than logistic regression with a logic based model". "In that format, TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ need 2.7× and 1.7× the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 16 datasets." -> "In that format, TM$_\mathrm{R}^{2n}$ and CoTM$_\mathrm{R}$ need 2.7× and 1.7× the memory of RvFTM as a geometric mean."
T8 Sec 6.1: "RvFTM-H has the highest mean macro-F1 of the seven TMs." -> "RvFTM-H has the highest mean macro-F1 of all nine models." Delete "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at $32\times32$ pixels, all nine models stay below 16\% accuracy." "(paired $t$ interval," -> "(unadjusted paired $t$ interval,".
T9 Sec 6.3 Pareto: "form the Pareto front of mean accuracy versus geometric mean memory (Fig. 3)." -> "form the Pareto front of mean accuracy versus geometric mean memory with 32 bit parameters (Fig. 3)."
T10 Sec 6.3 memory context (R5-M6): "Microcontrollers offer memories of this order [113]." -> "The model memory is read only and can reside in flash memory. A microcontroller with 1 MB of flash and 320 KB of SRAM [113] holds RvFTM on 19 of the 20 datasets, and the working memory of about 5.4 KB occupies less than 2% of its SRAM." (19 = all but CUB birds, 2,167 KB; Fruits-360 1,017 KB fits.)
T11 Sec 5.3 (R1-M5, R3-M2 text part), after the FPTM settings sentence: "These are the settings of the MNIST example of the reference implementation [138]." and after the TMU sentence: "Per training sample, the TMU vanilla TM updates the target class and one randomly drawn other class, while the FPTM updates every class."
T12 Sec 3.3 (R3-m4): delete "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." from the middle, and append to the end of the paragraph: "Clause size constrained TMs also condition the first feedback type on the clause length, and their automata start to exclude literals once a clause exceeds the limit [47]." Also "2 round(d/S) randomly chosen automata" -> "2 round(d/S) automata, drawn with replacement,".
T13 Sec 3.1 (R2-m3): "$\mathbf{W}$ holds the recurrent weights and $\mathbf{c}$ the biases." -> "$\mathbf{W}$ holds the recurrent weights and $\mathbf{c}$ holds one bias per filter, shared by all positions."
T14 Sec 2.1 (R3-m3): "With convolution, it reaches 86.79\% on Fashion-MNIST" -> "With convolution, it reaches a mean accuracy of 86.79\% on Fashion-MNIST".
T15 Sec 2.3: "store binary weights and save up to 32 times the weight memory" -> "store binary weights and reduce the weight memory by up to 32 times". Sec 3.1: "Each design choice serves the readout." -> "The design choices serve the readout as follows."
T16 Table S7 caption: "Each seed draws a new reservoir and sets the sample order and the random feedback draws of the TMs." -> "Each seed draws a new reservoir and sets the sample order of the TMs and the random feedback draws of the FPTM."
T17 Sec 5.2 RvFTM_V definition: append "On ties in validation accuracy, RvFTM$_\mathrm{V}$ takes RvFTM." (Fruits-360 tie, R4).
T18 Supplementary empty headings: under S3 "Table S3 lists the test macro-F1 of every model and dataset."; under S4 "Table S4 lists the included literals of the FPTM models and the input width of each encoding."; under S6 "Table S6 lists the reservoir, training and inference times of the timing run."
T19 Cover letter bullet 4: "It is 1.23% more accurate than logistic regression on the same reservoir bits on average," -> "RvFTM is 1.23% more accurate on average than logistic regression on the same reservoir bits,".
T20 Data availability (author's decision, involves publishing logs): "The result logs are available from the corresponding author on reasonable request." -> "The result logs are available in the same repository."
T21 Sec 6.5 (house style, R6-R12): "They evaluate clauses on image patches, combine TMs that operate on image transforms, use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 100 epochs and uses no augmentation." -> "Table 8 lists their settings. RvFTM uses one reservoir configuration for all 20 datasets, 100 training epochs and no augmentation."
Analysis-only (no new runs): T22 add sparse 8 bit row for TM_R^2n and CoTM_R to Table 6 (data in mem.json and tm.csv; R5 values CoTMR 1.31x). T23 add TM, TM_R, CoTM columns to Table S7 from tm.csv. T24 Sec 4 or 6.3 readout op count (R5-m1): "The readout tests the included literals, about 25 thousand on EuroSAT and 119 thousand on GTSRB, against the 4.3 million multiply accumulate operations and 25,088 tanh evaluations of the reservoir for a 32 × 32 × 3 image."
# q3 numbers audit (statistics and reproducibility)

## SUMMARY (recommendation from the numbers audit: MINOR revision)
Independent recompute (/tmp/q3) from per-epoch logs and raw CSVs reproduces essentially every number: all 480 TM epoch selections, all Table 3 / S3 / S7 cells but one, Tables 4 to 7, S2, S4 to S6 (except LogRegR fit column provenance), mem.json, all Holm p values, Friedman, CI, seed counts, memory and timing statements.
MAJOR (wording, factual): Sec 6.5 "The other published TM results exceed RvFTM by 1.1% to 4.6%" is false for the 65 nm CoTM chip in Table 8 (84.54%, 5.6% below RvFTM).
MAJOR (p value wording): Discussion "the FPTM exceeds logistic regression in accuracy" while Holm p = 0.058. Replace with the mean gap plus the macro-F1 result, which is significant after Holm (p = 0.017, paper reports only uncorrected 8.3e-3).
MINOR: Brain MRI CoTMR 95.52 (Tables 3, S7) vs 95.53 (Table 7), exact mean 95.525; RvFTM > RidgeS on 14 datasets (paper 13, due to statistics on 2 decimal rounded means; ranks RvFTM 2.55 / RidgeS 3.98 exact vs 2.58 / 3.95 printed); "at most 90 s" vs 90.4 s; timing "bound from above" false on 3 datasets (up to 1.6% fewer literals); Table S6 LogRegR fit times from an earlier run with different C on 3 datasets; tie rule wording in Table S1 contradicts implementation; 4 selected LogRegR fits did not converge at 300 iterations; working memory 5.4 KB needs 8 bit input columns stated; RvFTMV selection rule (seed mean validation) unstated.


## Log
- Started. Read COMMON.md.
- Read highlights, cover letter, paper.txt (abstract to Conclusion, Tables 1 to 8), supplementary.txt (Tables S1 to S7).
- Early observation (to verify): Table 7 Brain MRI CoTMR accuracy 95.53 vs Table 3 and Table S7 95.52.
- Early observation: highlights and abstract say "16 of 20" (RvFTM alone vs five baselines); cover letter says "RvFTM or its hybrid variant is the most accurate on 19 of the 20" (of seven TMs). Both may be correct but are different claims; verify.
- CHECK per-epoch selection: for all 480 TM runs (F100 raw/res/hyb, V100 raw/res, C100 raw/res, VD100 res; 20 datasets x 3 seeds) I re-selected the first epoch with max validation accuracy from logs/h100 per-epoch CSVs. All match fptm.csv / tm.csv (epoch, test acc, literals). All runs have 100 epochs. FPTM .pred files reproduce the test accuracy. VERDICT: OK.
- CHECK linear selection: merged linear.csv + linear_ext.csv, max val acc, ties to the first evaluated row (original grid row). Ties occur in 16 (dataset, readout, seed) cases. FINDING (minor, wording): Table S1 says "Ties ... go to the first value in grid order" and lists the grids in ascending order with 10^-3 and 0.01 included. Taken literally (ascending order), ties would pick the smaller value and change LogRegR test accuracy for Animals(6) s3 (57.886 -> 56.152), Carbon s2 (57.00 -> 56.33), Weather s3 (88.393 -> 87.946), and RidgeS for PlantVillage s1, Fruits s1-s3, GTSRB s3 by <=0.02. Implementation keeps the originally evaluated value (extension does not "improve"). Fix: "Ties in validation accuracy keep the value evaluated first, so an extended edge value is adopted only when it improves the validation accuracy."
- CHECK Table 3 cells vs my recompute (mean of 3 seeds): all 180 cells match to 2 decimals (4 cells sit exactly on x.xx5 and the paper rounds half up, fine). Means match (FPTM 65.295 -> 65.30 half up OK).
- FINDING (minor): paper/gen/acc.json stores per-dataset means ROUNDED to 2 decimals (paper_analysis.py line 151), and all ranks and tests are computed on the rounded values. Effect on Table 3 mean rank: exact values give RvFTM 2.55 (paper 2.58) and RidgeS 3.98 (paper 3.95), FPTM 5.725 (5.73 OK). Cause: FER-2013 RvFTM 45.4957 vs RidgeS 45.4953 become a tie after rounding (also Weather FPTM 85.4167 = RidgeS 85.4167 is a true tie). Either state that ranks use the values as printed, or compute on unrounded means.
- CHECK Table S3 / Table 4 macro-F1: all cells, means and mean ranks match (FPTM F1 from .pred at the selected epoch).
- CHECK Table S7 mean +/- SD: all match with sample SD (ddof=1). The caption does not say sample SD; minor.
- FINDING (minor, numeric): Brain MRI CoTMR. Seeds 95.652, 95.500, 95.423, exact mean 95.525. Table 3 and Table S7 print 95.52, Table 7 prints 95.53. Cause: paper_analysis.py rounds the mean to 4 decimals of a fraction with float round (0.95525 -> 0.9552) before the half-up formatter. Fix: print 95.53 in Table 3 and Table S7 (half up, consistent with all other cells such as Concrete crack CoTM 96.625 -> 96.63), or 95.52 everywhere. Exact rational recompute of all 180 Table 3 cells, 120 Table S7 cells, S3 cells: this is the only cell that differs.
- CHECK statistics (my scipy recompute; Wilcoxon two sided, exact, zero_method wilcox; Holm over the 8 comparisons of RvFTM):
  Friedman p: exact means 6.66e-23, 2dp rounded means 7.10e-23 (paper 7.1e-23, computed on rounded means). Minor.
  RvFTM vs FPTM 20/0/0, Holm 1.53e-5 OK. vs TMR 20/0/0 mean 16.10, Holm 1.53e-5 OK. vs CoTMR 16/4 mean 2.71, Holm 2.83e-3 OK.
  vs RidgeS: exact 14 wins / 6 losses (2dp rounded: 13/1 tie/6), mean 2.54, Holm 0.0577 (paper 0.058 OK).
  vs LogRegR: 14/6, mean 1.233, Wilcoxon 0.0192, Holm 0.0577, paired t 95% CI [0.30, 2.17] -> "0.3% to 2.2%" OK.
  FINDING (minor): paper "RvFTM exceeds the ridge readout of the real valued states on 13 datasets" -> exact values give 14 (FER-2013: RvFTM 45.4957 vs RidgeS 45.4953). Count from rounded table gives 13 plus one tie. Fix: "on 14 datasets" or "on 13 datasets and ties on FER-2013".
  TMR > TM on 18, mean 4.93 OK; CoTMR > CoTM on 19, mean 6.79 -> 6.8 OK.
  Gain RvFTM-FPTM mean 7.14, max 25.24 GTSRB, top five GTSRB, Mtile, EuroSAT, Pavement, PlantVillage OK.
  Best of 7 TMs: RvFTM 4 + RvFTM-H 15 = 19, CoTMR 1 (CUB, +0.217 -> 0.22) OK. Best of 9: Rv/H 12 OK. RvFTM alone > five baselines on 16 OK.
  Mean rank (exact) RvFTM-H 1.90, RvFTM 2.55 (paper 2.58), LogRegR 3.15. See rounding finding above.
  RvFTMV: selection on the seed mean validation accuracy picks H on 15, mean 73.543 -> 73.54, +3.81 over best CoTM, +17.09 over best TM, OK. Per seed selection would give 73.50 (H 40 of 60 runs). Paper does not say which; minor clarity.
  Macro-F1: RvFTM-H highest of 7 TMs (70.12) OK; RvFTM-CoTMR 3.53 OK; RvFTM-FPTM 10.01 OK; RvFTM-LogRegR 1.71, 15 of 20, Wilcoxon p 8.31e-3 OK.
  Pets/CUB max over nine 15.19 / 6.30 < 16 OK.
- CHECK seed variability (Sec. 6.2): RvFTM SD 0.019 to 1.546, median 0.536 -> "0.02% to 1.55%, median 0.54%" OK. 58 of 60 paired runs OK (losses Pets s2, Weather s3). Gain > max SD except Pets OK. Per seed Rv/H best TM 18, 19, 19 OK. Fashion-MNIST peak 90.457 / 91.123 -> Table 8 90.46 / 91.12 OK.
- CHECK memory (Table 1 formulas, independent code, literals = seed mean rounded): all Table 5 cells, geo means, Table 6 (32 and 8 bit), Table 7 sparse/dense, Table S4 literals and literals per clause match mem.json and the paper. Text: 49 to 2,167 KB; 64/128/256 KB on 4/14/16; 8 bit 77 KB, 15 datasets <=128 KB, LogRegR 60 KB smaller on 19, RidgeS 23 KB; reservoir 39.9 KB (8 bit 10.0); filters 21.5 KB; thresholds 18.4 KB; 588 B; Pareto front FPTM, RidgeS, RvFTM, RvFTM-H; TM2n sparse 2.74x (1.06 to 10.63); CoTMR sparse 1.72x (0.80 to 2.67); 8 bit CoTMR 1.31x, smaller on 6; c20 model 100.6 KB -> 101 OK. RvFTM - TM2n: 20 of 20, 14.06 OK. All OK.
- CHECK Sec 3.1 counts: input MACs 784*32*75 = 1.88 M OK; recurrence 784*32*96 = 2.41 M OK; 2400/3072/32 parameters OK.
- NOTE (minor clarity): working memory 5.4 KB is reproduced only if the five input columns are 8 bit pixels (480 B) and the state (896 values) and pooling sums (224 values) are 32 bit, plus 588 B of bits = 5,548 B. With 32 bit input columns it is 6.8 KB. Fix: "With 8 bit pixels and 32 bit state values, ..."
- CHECK timing (logs/TIME_*, res_timing.json): FPTM/RvFTM epoch columns, reservoir column and inference column of Table S6 all reproduce. 0.76x, faster on 19, median 4.0 s (0.42 to 69.05), inference median 12.7 us (1.0 to 2,037), 0.53 to 1.00 ms per image, dominates on 19 OK.
  FINDING (minor): text "the reservoir pass over a dataset takes at most 90 s" but Table S6 Fruits-360 = 90.4 s. Fix: "at most 90.4 s".
  FINDING (minor, provenance): Table S6 LogRegR fit times come from results/esn_baselines.csv (earlier single run), not from the 100 epoch runs. The C value of that run differs from Table S2 seed 1 on Sign digits (0.01 vs 0.1), Face mask (1 vs 0.1), FER-2013 (0.001 vs 0.01). The caption claims "one fit with the selected regularization value". Fix: re-time with the S2 seed 1 value or say "with the value selected in an earlier run".
  FINDING (minor, wording stronger than evidence): Sec 6.3 "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound the inference time of the reported models from above." The timing run (logs/TIME_*_res) at epoch 3 holds FEWER literals than the reported (seed mean) RvFTM on Animals (6) 15,211 vs 15,240, Intel scenes 15,491 vs 15,693, Malaria cells 4,581 vs 4,656. Holds on 17 of 20. Fix: "On 17 datasets the clauses of the timing run hold more literals than the reported models, and on the other three they hold at most 1.6% fewer, so these times approximate the inference time of the reported models from above."
- CHECK Magnetic tile majority class 190/267 = 71.2% -> "71%" OK; FPTM/TM/CoTM macro-F1 21.26/14.73/20.70 -> "14.7% to 21.3%" OK; RvFTM 96.13 / 92.48 OK.
- CHECK Fig. 4 text (seed 1): RvFTM c20 89.64% at 36,575 literals; FPTM c200 89.48% at 49,266; FPTM c512 89.27% at 121,879 OK. "At every literal count" holds for all nine points.
- CHECK Sec 6.5: 90.11-86.79 = 3.32 -> 3.3 OK. FINDING (MAJOR wording error, factual): "The other published TM results exceed RvFTM by 1.1% to 4.6%." Table 8 also lists the 65 nm convolutional CoTM chip [12] at 84.54%, which is 5.57% BELOW RvFTM. Fix: "The convolutional CoTM with 50 clauses per class and the 65 nm convolutional CoTM chip are 3.3% and 5.6% less accurate than RvFTM. The other published TM results exceed RvFTM by 1.1% to 4.6%."
- P VALUE WORDING:
  (a) Sec 6.6 Discussion, second observation: "among the readouts of the same reservoir bits, the FPTM exceeds logistic regression in accuracy" is stated as a supported result, but accuracy Holm p = 0.058 (14 wins, 6 losses). Stronger than the p value. Fix (decisive and supported): "among the readouts of the same reservoir bits, the FPTM reaches a 1.23% higher mean accuracy than logistic regression and a higher macro-F1 on 15 of the 20 datasets (Holm corrected p = 0.017), with a logic based model that stores no real valued weights."
  (b) Macro-F1 paragraph reports "Wilcoxon p = 8.3e-3 without correction" although Sec 5.4 says RvFTM-vs-other comparisons report Holm values. My Holm over the eight macro-F1 comparisons of RvFTM: LogRegR 0.0166, RidgeS 0.011, CoTMR 1.05e-3, RvFTM-H 0.036. Fix: "(Holm corrected p = 0.017)". This strengthens the claim.
  (c) Sec 6.1 "The FPTM readout thus reaches a higher mean accuracy than a trained real valued readout" and abstract "On average, it is also more accurate than a logistic regression readout" are literally true of the mean; acceptable, but pair them with the significant macro-F1 result rather than "thus".
  (d) "The reservoir thus serves as a general input transform for TMs": no test reported. Uncorrected Wilcoxon: TMR vs TM p = see next line; CoTMR vs CoTM p = see next line. Add them.
  All other p values (Friedman, Holm 1.5e-5, 2.8e-3, 0.058, 0.058, 0.019, CI) reproduce, and their wording is appropriate ("significant" used only for Holm < 0.01).
  (d, values) Uncorrected Wilcoxon: TMR vs TM p = 4.8e-5; CoTMR vs CoTM p = 3.8e-6; RvFTM-H vs FPTM p = 1.9e-6. Suggest adding "(Wilcoxon p = 4.8e-5 and 3.8e-6)" after the TMR and CoTMR sentence.
- CHECK settings: tm.csv clauses/T/s/epochs match Table S1 and Table 7 caption (V100 100/25, 200/50 FMNIST; VD100 200/50, 400/100; C100 2000/2000/10). fptm_run.py c100/c200/c20/c512 configs match S1. Table 2 test sizes and class counts match the .pred files. Table S5 matches results/esn_confirm.csv. Table S2 matches my per seed selection exactly.
- FINDING (minor, reproducibility of LogRegR baseline): linear.csv records ConvergenceWarning (converged=0) at max_iter=300 for 10 LogRegR fits at C=0.001. Four of them are SELECTED: Intel scenes seeds 1, 2, 3 and Animals (6) seed 1. Table S1 states 300 iterations without mention of convergence; gridext2.py uses 5000 iterations for other values, so the grid mixes iteration limits. Fix: refit these C values with max_iter=5000 (as gridext2.py) or state that iteration limit and convergence status.
- NOT VERIFIED (needs reservoir runs, outside the CSV scope): echo state contraction numbers in Sec 3.1 (0.1 after 14 columns, 0.02 after 28).
# Round 16, Q4 domain referee (Tsetlin machines and reservoir computing)

## Summary and recommendation
Recommendation: MINOR revision (from the domain side; the known open server runs, especially the rho=0 ablation and TM baseline tuning, carry the most weight and should be completed).
Sections 2 and 3 are technically accurate. Eq. (1) to (3), Algorithm 1, all reservoir dimensions, MAC counts, parameter counts, memory formulas and the fading memory figures match src/reservoir.py LocalESN, h100/config.sh and fptm_ref/src/FuzzyPatternTM.jl. All checked literature numbers ([12],[13],[14],[16],[28]-[30],[32],[46],[47],[70],[71],[72],[75],[93],[96],[104],[111],[117]) are confirmed. No fabricated reference found. No prior TM readout of a reservoir found.
No MAJOR issue. MINOR issues: M1 Fig. 1 caption "reservoir is the same for all datasets" (Fashion-MNIST gets different draws); M2 FPTM sparse format wording vs the two index lists of the implementation; M3 working memory 5.4 KB holds only with 8 bit input columns; M4 lock free parallel training not stated; M5 negative class sampling differs between TMU (one class) and FPTM (all classes), relevant to fairness on high K datasets; M6 fading memory test dataset not named; M7 588 B vs 3072 B comparison mixes bits and 8 bit pixels; M8 missing intESN reference; M9 [12] volume/pages not confirmed; M10 RC review dominated by one group.

## Log
- Started. Read COMMON.md.
- Read paper Sections 1 to 5.4 (paper.txt lines 1 to 670). Section 2 (related work), Section 3 (method, Eqs. 1 to 3, Alg. 1), Section 4 (memory).
- Read src/reservoir.py (LocalESN identical in src and h100/src).
  - Check Eq. (1) vs code: code computes tanh(g*(W_in x_t) + c + W h_{t-1}); g scales only the filter responses. Need to verify how main.tex parenthesizes Eq. (1). [pending]
  - Spectral radius: code builds full (H'F x H'F) block tridiagonal M from three F x F matrices and scales R by rho/max|eig(M)|. Matches text. OK.
  - Parameter counts: 32*5*5*3 = 2400 filter weights, 3*32^2 = 3072 recurrent, 32 biases. OK.
  - MACs: input 28*28*32*75 = 1,881,600 (~1.9 M) OK; recurrence (28*3-2)*1024*28 = 2,351,104 (~2.4 M) OK.
  - MR + Mtheta = 22,016 + 18,816 = 40,832 B = 39.9 KB. OK.
  - Bits 4704/8 = 588 B, 3072 B pixels. OK.
  - Working memory 5.4 KB: only reproduces if the five input columns are 8 bit pixels (480 B) + 28*32*4 state (3584) + 7*32*4 pool sums (896) + 588 bits = 5548 B = 5.42 KB. With 32 bit input columns it would be 6.8 KB. Text says "With 32 bit state values, the five input columns ..." which reads as if everything is 32 bit. MINOR wording fix. Also the in-place state update needs the old states of positions i-1 and i+1 (needs at least one extra row buffer of F values, 128 B), negligible.
  - Thermometer: quantiles linspace(0,1,5)[1:-1] = 0.25/0.5/0.75, strict '>' . Matches Eq. (2). OK.
- Read fptm_ref/src/FuzzyPatternTM.jl and h100/src/run_fptm.jl. Checks of Sec. 3.3 against code:
  - Eq. (3): check_clause sets c = |L| if 0<|L|<LF else LF, subtracts one per violated literal, floors at 0. Empty clause outputs LF. Matches. OK.
  - Feedback probability: v = clamp(pos-neg, -T, T); (T-v)/2T for target, (T+v)/2T for others. Matches.
  - Every non-target class is updated for every sample (not one sampled negative class as in the vanilla TM). Matches "every class updates its clauses". OK.
  - Feedback 1, output>0: all satisfied literals (included or excluded) +1 only if |L|<=L; then excluded violated literals -1 deterministically (no 1/s). Matches text.
  - Feedback 1, output=0: s=round(d/S) draws for x and s draws for negations, with replacement, each -1 (can remove included literals). Text "2 round(d/S) randomly chosen automata" OK; "with replacement" not stated (minor).
  - Feedback 2, output>0: excluded violated literals +1, not bounded by L. Matches; "clause can exceed L" correct.
  - 256 states, include_limit 200 passed by run script, start at 199. Matches. Note the asymmetric state split (200 exclude, 56 include) is not mentioned; fine.
  - Parallel training: @threads over samples with shared, unsynchronized automata (Hogwild style). Alg. 1 says "in parallel threads" but not that updates are lock free and asynchronous; affects run-to-run reproducibility. MINOR.
  - Epoch selection: first epoch with highest val accuracy (strict >). Matches Sec. 5.3.
- Eq. (1) in main.tex: tanh(g W_in x_t + W h_{t-1} + c). Code: tanh(in_scale*(cols@Wm) + b + rec). Match. Config h100/config.sh: F=32, rho=0.9, a=0.3, g=4, p=4, 3 levels; k=5 hard coded in prep_esn.py. Pixel thresholds 0.33/0.66 (FMNIST 0,0.25,0.5,0.75). All match Sec. 3.
- Fading memory claim re-run (my script /tmp/q4/fade.py, seed 1, 20 training images, zero vs U(-1,1) init and U vs U):
  FMNIST (24 steps): 0.088 @14, 0.024 @24. EuroSAT: 0.122 @14, 0.030 @28. GTSRB: 0.075 @14, 0.011 @28. Claim "about 0.1 after 14, about 0.02 after 28" is supported, but the dataset is not named. MINOR: name the dataset and the initial states (e.g., "zero state versus a state drawn uniformly from (-1,1)").
- No code in repo produces this number (paper_analysis.py/fill_paper.py have none). MINOR reproducibility.
- Baseline configs (h100/run_all.py): vanilla TM 100 clauses/class T=25 s=10 (FMNIST 200/50); CoTM 2000 shared T=2000 s=10; TMU seed not passed (np.random.seed only). FPTM c100 = (100,20,200,16,8). Matches Sec. 5.3.
- Read reference list [1]-[141]. Doubtful items to verify by web: [12] numbers, [13] 91.5%, [14] 86.79/91.18% and "per class", [16] "1000 epochs", [28] ICLR 2026, [29] TRIPOD, [30], [32], [46] arXiv 2607.20124, [47] "80 times" and "start to exclude", [70]-[72], [75] 50,000 nodes, [93], [96], [104] numbers, [111], [117] "neither necessary nor sufficient".
- VERIFIED [16] FPTM arXiv html: 92.18% (2 cl/class), 93.19% (20), 94.68% (8000, augmented), 1000 epochs, fixed edge kernels. Sec. 2.1 text OK. L rule: paper says "less than L", reference code uses <= L; manuscript follows code ("at most L"). OK.
- VERIFIED [47] CSC-TM: soft limit, clause starts expelling literals once above limit, up to 80x fewer literals. Text OK.
- VERIFIED [14] CoTM Table 3 (convolutional): 86.79% at 50 clauses per class, 91.18% at 8K clauses per class. Text OK.
- VERIFIED [13] CTM: peak 91.5% F-MNIST, coordinates augment patches. OK.
- VERIFIED [73] Drop Clause: peak 92.5% F-MNIST with CTM. Text "reports 92.5%" OK (could add "peak", minor).
- VERIFIED [12] arXiv 2501.19347: ConvCoTM, 8.6 nJ per classification, MNIST 97.42%, F-MNIST 84.54%. Text OK. Journal volume (TCAS-I 73(2) 2026) not verified yet.
- VERIFIED [104] MRESN: 20x1000 units 89.13 +- 0.09, 1x20,000 units 88.70 +- 0.10 (mean over 100 runs). OK.
- VERIFIED [117] Yildiz et al.: rho<1 "neither necessary nor sufficient" (not sufficient even for zero input; not necessary for nonzero input). Text OK.
- VERIFIED [75] Rafayelyan: up to 50,000 optical nodes. OK.
- VERIFIED [28] ICLR 2026 (AND/OR 2 bit, generalized to k bits). Text OK.
- VERIFIED [29] TRIPOD: BIU CRIS, Int. J. Systems Science, in press 2026, DOI 10.1080/00207721.2026.2674268. OK.
- VERIFIED [30] Elmisadr, Belaid, Yazidi, Front. AI 8 (2025) 1377944, SPL + asymmetric steps. OK.
- VERIFIED [32] Kundu et al. IoT J 13(10) 20105-20127 (via a citing arXiv paper). OK.
- VERIFIED [46] arXiv 2607.20124 Rudin, Keren, Yemini, Fish. OK.
- Novelty search (generic terms "Tsetlin machine readout reservoir computing", "Tsetlin machine random projection features"): no prior TM readout of a reservoir found. Closest: Blakely, Hyperdimensional Vector TMs (arXiv 2408.16620, 2024): random binary hypervector encodings as TM input for time series. Optional related work.
- MISSING REFERENCE (recommended): Kleyko, Frady, Kheffache, Osipov, Integer echo state networks: efficient reservoir computing for digital hardware, IEEE TNNLS 33(4) (2022) 1688-1701, doi:10.1109/TNNLS.2020.3043309 (verified PubMed). Low bit integer reservoir for small memory digital hardware, directly relevant to Sec. 2.2 "Hardware oriented reservoirs target memory constrained ..." and to the 8 bit reservoir item.
- VERIFIED [70] Cheng, Vasudevan, Kirst, IEEE TAS 34(3) 2024 1-12. OK.
- VERIFIED [96] Gallicchio, Soriano, Neural Networks 193 (2026) 108079. OK.
- VERIFIED [111] Pinna, Ceni, Gallicchio, Comput. Electr. Eng. 2026, doi .111363 (volume 139 not confirmed by the source found; minor).
- VERIFIED [71] arXiv 2511.09527, [72] arXiv 2603.24186, [93] SAGE doi 10.1177/10692509251376129 exist. OK.
- [12] journal: Newcastle eprint lists TCAS-I, DOI 10.1109/TCSI.2025.3586698, "epub ahead of print"; volume 73(2) pp. 1107-1120 not independently confirmed (minor; author to check on IEEE Xplore).
- Check: constant thermometer bits (my /tmp/q4/const.py, 8000 train images, seed 1): FMNIST 0 constant of 3456 (9 with p<0.05 or >0.95), EuroSAT 0/4704, Crack 0/4704; level means 0.75/0.50/0.25. Claim "every bit carries information" supported.
- FINDING (MINOR-MODERATE): Fig. 1 caption "The reservoir is the same for all datasets" is not literally true. LocalESN._init draws filters of shape (F,k,k,C) first, so for Fashion-MNIST (C=1, 28x28) the filters, biases and recurrent matrices are different random draws than for the 19 RGB 32x32 datasets (verified: biases and R differ). Also the spectral radius scaling depends on H. Fix caption: "The reservoir configuration and seed are the same for all datasets. Fashion-MNIST uses single channel filters." And Sec. 3.1 "One reservoir configuration and one seed serve all 20 datasets" is correct as worded.
- TMU 0.7.1 (installed): vanilla TM and CoTM give negative feedback to the target class and ONE random other class per sample (tsetlin_machine.py lines 200, 380-385), while the FPTM updates all K-1 other classes. At equal epochs the FPTM thus makes up to K-1 times more negative updates (K=131 Fruits-360, K=199 CUB). Fairness context for the TM vs TMR gaps on high K datasets. MINOR, state it in Sec. 5.2.
- Reservoir selection (Supp. S5) used RvFTM validation accuracy on Fashion-MNIST; the same reservoir then feeds TMR, CoTMR, RidgeS, LogRegR. Slight selection advantage to the FPTM readout on Fashion-MNIST only; 19 other datasets unaffected. Paper already states this. No action needed.
- Linear readouts tune regularization on validation; all TMs use fixed hyperparameters. This favors the linear baselines, so the RvFTM vs LogRegR comparison is conservative. OK.
- Verdict on open items: rho=0 ablation is the most important for the domain claim, because the repo also contains ConvReservoir (random conv + tanh + pooling, no recurrence); the paper's "echo state" framing depends on recurrence adding accuracy. TM baseline tuning second.

## Issues with fixes (final)
MINOR
M1 Fig. 1 caption, "The reservoir is the same for all datasets". Code draws filters (F,k,k,C) first, so Fashion-MNIST (C=1, 28x28) gets different filters, biases and recurrent matrices from the same seed. Replace with: "The reservoir configuration and seed are the same for all datasets, and the thermometer thresholds are fitted once per dataset."
M2 Sec. 4: "The FPTM implementation keeps the included literals of each clause as lists of 16 bit indices." The implementation holds two lists per clause (input bits and negations). Replace with: "The FPTM implementation keeps two lists of 16 bit indices per clause, one for the input bits and one for their negations. We store them as one list of indices into the 2d literals, with one 16 bit length per clause. This requires 2d <= 65,536, which holds for all models." Also in "does not depend on d" add "as long as 2d <= 65,536".
M3 Sec. 4 working memory: 5.4 KB reproduces only with 8 bit input columns (480 B + 3584 + 896 + 588 = 5548 B). Replace "With 32 bit state values, the five input columns, ..." by "With 8 bit pixels and 32 bit state values, the five input columns, ...".
M4 Alg. 1 line 6 / Sec. 3.3: add "Training uses parallel threads that update the shared automata without locks, as in the reference implementation [138]." (run_fptm.jl, FuzzyPatternTM.jl train! uses @threads over samples.)
M5 Sec. 5.2: add "The TMU vanilla TM and CoTM give negative feedback to one randomly chosen other class per sample. The FPTM gives feedback to all other classes."
M6 Sec. 3.1 fading memory: name the dataset and initial states, e.g. "... as a mean over 20 EuroSAT training images, from the zero state and from a state drawn uniformly from (-1, 1)". My rerun: 0.12 @14 and 0.03 @28 on EuroSAT, 0.075 and 0.011 on GTSRB, 0.088 @14 and 0.024 @24 on Fashion-MNIST.
M7 Introduction: "588 bytes of reservoir bits enter the readout, against 3072 bytes of 8 bit pixels" compares bits with bytes of pixels. Replace with "588 bytes of reservoir bits enter the readout, against 768 bytes of pixel bits for the FPTM on pixels."
M8 Missing reference (Sec. 2.2, after [95]-[97]): D. Kleyko, E. P. Frady, M. Kheffache, E. Osipov, Integer echo state networks: efficient reservoir computing for digital hardware, IEEE TNNLS 33(4) (2022) 1688-1701, doi:10.1109/TNNLS.2020.3043309 (verified). Suggested text: "Integer echo state networks replace the recurrent matrix by a cyclic shift and hold low bit integer states [new]." Optional: Blakely, Hyperdimensional vector Tsetlin machines, arXiv 2408.16620 (2024), random binary encodings as TM input.
M9 [12]: DOI confirmed (TCAS-I, 10.1109/TCSI.2025.3586698); volume 73(2) pp. 1107-1120 not confirmed by any source found. Check on IEEE Xplore. [111] volume 139 also unconfirmed (DOI confirmed).
M10 Sec. 2.2 cites 16 works of one group in [79]-[97]. Trim to the most relevant (e.g., [79],[84],[85],[88],[95],[96]) to keep the review balanced.
M11 Sec. 2.1, [73]: write "reports a peak accuracy of 92.5%" for consistency with [13] (source states peak).
Context: you review an unpublished manuscript intended for a high-impact Elsevier journal (JIF percentile above 85; the venue is not fixed). Judge the paper on its scientific merits (novelty, soundness, rigor, significance, clarity), not on fit to any journal scope.

Files (read only):
- /home/claude/rvftm/review/round17/paper.txt (main paper, text extracted from PDF; ligatures "fi"/"ff" may be dropped, e.g. "classication", which is not an error)
- /home/claude/rvftm/review/round17/supplementary.txt, highlights.txt, cover_letter.txt
- LaTeX source: /home/claude/rvftm/paper/main.tex, supplementary.tex
- Code: /home/claude/rvftm/src (reservoir.py class LocalESN, prep_esn.py, paper_analysis.py, fill_paper.py), /home/claude/rvftm/h100/src (TM and FPTM run scripts), FPTM reference code /home/claude/rvftm/fptm_ref
- Results: the paper's main results are 100-epoch runs with 3 seeds in /home/claude/rvftm/results/h100/{fptm.csv,tm.csv,linear.csv}; per-epoch logs and .pred files in /home/claude/rvftm/logs/h100; generated numbers in /home/claude/rvftm/paper/gen/*.json; timing in /home/claude/rvftm/results/esn_timing.csv and res_timing.json; screening in results/esn_select.csv, esn_confirm.csv.

CONFIDENTIALITY (mandatory): the manuscript, code and results are confidential and unpublished. Make NO outbound transfers of any kind (no email, upload, post, repository, form, connector). Web searches only with generic public terms or titles of already published papers; never put this paper's title, method name, results, numbers or distinctive phrases into a query or URL. Do not modify any file except your own log file.

LOGGING (mandatory): write findings incrementally to your log file after each section you read, each check and each verdict, never only at the end. Put a short summary and recommendation (accept / minor / major / reject) at the top when done.

Author's house style (do not flag compliance as a problem): no limitations section and no apologetic language by design; "%" for differences; no mid-sentence dashes; the paper deliberately makes no interpretability claim.

Output: concrete, actionable issues, each with location, evidence and a specific fix (exact replacement text where possible). Separate MAJOR from MINOR. Return a summary of at most 15 lines as your final answer.

Additional results files: /home/claude/rvftm/results/h100/linear_ext.csv (extended regularization grids, merged with linear.csv by validation accuracy, ties to the original grid row).
Known open items the author will address with new server runs (do not re-raise them as new findings, but you may judge how much they weigh): ablation without recurrence (rho=0) and without memory, 8 bit reservoir accuracy, 3 level pixel code for the FPTM, logistic regression on hybrid bits, convolutional CoTM baseline, TM baseline tuning, small quantized CNN baseline.
# f1_final: final pre-submission check (round 17)

## Summary and recommendation: MINOR (ready to submit after the text fixes below; no numerical errors found)
All numbers in the abstract, highlights, cover letter and conclusion match the results text, Tables 3-8, Supplementary Tables S1-S7 and gen/stats.json. No internal contradictions on seeds (1,2,3), epochs (100; 15 for screening; epochs 2-3 for timing), machines (server for training, 2-core Xeon for timing) or model names. Claims match p values (LogReg and ridge comparisons stated as mean differences, Holm p = 0.058 reported, no significance claimed). Highlights are 66-82 characters. AI statement is exact. No dashes, semicolons or "pp" in prose. MAJOR issues: none.

MINOR issues (location / exact fix):
1. Abstract: "One fixed reservoir configuration serves all 20 datasets." precedes the sentence that introduces the 20 datasets. Replace with "One fixed reservoir configuration serves all datasets."
2. Sec 3.1: C is never defined. Replace "filters of size $k\times k\times C$ to the image patch" with "filters of size $k\times k\times C$, where $C$ is the number of image channels, to the image patch".
3. Sec 3.1, last sentence of first paragraph: "on the last 10 or so columns" is informal and does not match the measured 14 columns. Replace with "The state at step $t$ thus depends mainly on the current image patches and on about the last 14 columns."
4. Fig. 1 caption: "The reservoir configuration and seed are the same for all datasets, and the thermometer thresholds are fitted once per dataset and reservoir draw." reads as a single seed (the paper uses three). Replace with "The reservoir configuration and the three seeds are the same for all datasets. The thermometer thresholds are fitted once per dataset and reservoir draw."
5. Sec 6.4, first two sentences: TM_R^2n is defined only in the Table 7 caption, and the text says "gives TM_R twice the clauses". Replace with "Table~\ref{tab:budget} gives the vanilla TM on the reservoir bits twice the clauses per class of RvFTM on all 20 datasets. We denote this model by TM$_\mathrm{R}^{2n}$. The table also reports TM$_\mathrm{R}^{2n}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc} in the sparse format, from their included literals."
6. Specificity symbol: "s" in Sec 2.1, Table 7 caption and Table S1, but "S" in Sec 3.3 and Alg. 1 (and s/s_j is also the reservoir state). Sec 3.3: replace "The parameter $S$ thus sets the specificity of the clauses." with "The parameter $S$ thus sets the specificity of the clauses, in the role of $s$ in the vanilla TM."
7. Table 8: "ESN" is never defined. Sec 2.2 first sentence: "Echo state networks~[18]" -> "Echo state networks (ESNs)~[18]".
8. Sec 6.3, timing paragraph: "These times are means over training epochs 2 and 3 of the timing run. On 19 of the 20 datasets, the clauses then hold more literals than in the reported models." repeats the epoch statement and "then" is ambiguous. Replace with "The readout time is a mean over the evaluations after training epochs 2 and 3. At these epochs, the clauses hold more literals than in the reported models on 19 of the 20 datasets."
9. Alg. 1, line 6: y is undefined. Replace "for each training sample $(\mathbf{b},y)$ in random order" with "for each training sample $(\mathbf{b},y)$ with class label $y$, in random order".
10. Optional, highlight 5: the 2.7x figure holds in the sparse format (dense is larger still). Exact alternative (83 chars): "Needs 2.7× less memory than a sparse vanilla Tsetlin machine with twice the clauses".
11. Optional, Fig. 1: "H×W×C" uses W for image width, while bold W is the recurrent matrix and the width is never used. Change the image label to "Image\\$H$ rows, $C$ channels" or drop W.
12. Optional, Sec 6.3: the training-time claim also holds with the reservoir pass included (Table S6, 100 epochs: faster on 19 of 20 datasets). Can add "Including the reservoir pass, 100 RvFTM epochs take less time than 100 FPTM epochs on 19 datasets."

## Log
- Read COMMON.md, highlights, cover letter, stats.json (part).
- Highlights: all 5 bullets <= 75 chars incl. bullet; numbers 16/20 (stats "RvFTM alone vs five baseline TMs" wins 16), 7.1% (mean_diff 7.1385), 2.7x (bc ratio_v 2.740) verified.
- Cover letter: 19 of 20 (bc recount best 19), 7.1%, 1.23% (RvFTM vs LogReg-res mean_diff 1.2325) verified.
- Abstract (lines 11-30): 16 datasets, 7.1%, 128 KB on 14/20 (fits within 128: 14) verified. "higher mean accuracy than logistic regression" consistent (72.43 vs 71.20).
- Intro: 588 B reservoir bits (4704/8) and 768 B pixel bits (6144/8) verified.
- Possible symbol clash: "s" = specificity (Sec 2.1, l.125) and "s" = reservoir state (Sec 3.1, l.349); Sec 3.3 uses "S" for specificity parameter. To check in tex.
- Fig. 1 caption "reservoir configuration and seed are the same for all datasets" vs contributions "three seeds ... each with its own reservoir draw": to check wording.
- Sec 6.1 numbers verified vs stats.json: Friedman 7.1e-23; 19 of seven TMs; 12 of nine (2+10); CUB 0.22%; ranks 1.90/2.58/3.15; RvFTM_V 15 datasets, 73.54%; gain 7.1%, max 25.2% GTSRB; top-5 gains list; TM_R>TM 18, 4.9%, CoTM_R>CoTM 19, 6.8%, p 4.8e-5/3.8e-6; vs TM_R 20, 16.1%; vs CoTM_R 16, 2.7%, Holm 1.5e-5/2.8e-3; RvFTM_V +3.8% / +17.1%; ridge 13 wins, 2.5%, Holm 0.058; LogReg 14/6, 1.23%, CI 0.3-2.2, p 0.019, Holm 0.058. All OK.
- Table 3 mean row and mean ranks match stats.json mean acc / mean rank.
- Sec 6.1 macro-F1, 6.2 seeds, 6.3 memory/timing/literals, 6.4 doubled clauses, 6.5 Table 8 differences: all numbers re-derived from stats.json/sweep.json/Table values; all match (e.g., 3.5/10.0/1.7%, 15/20, p 8.3e-3; std 0.02-1.55, median 0.54; 58/60; 18,19,19; 49-2,167 KB; 4/14/16; 19 of 20 in 1 MB; 5.4 KB = 1.7% of 320 KB; 8 bit 10.0 KB, 77 KB, 15, 60 KB, 19, 23 KB; 0.76x, 19, 4.0 s, 0.4-69.0 s, 90.4 s, 12.7 us, 1.0-2,037 us, 0.53-1.00 ms, 19; 22.1-37.2 literals, 53.7, 1.07 M literals; Fig 4 36.6k/49.3k/121.9k; 14.1%, 2.7x (1.06-10.6), 1.7x (0.80-2.7), 1.31x on 6; 3.3/5.6/1.1-4.6%; 101 KB).
- Sec 3.1 arithmetic verified: 1.88 M input MACs, 2.41 M recurrent MACs, M_R = 21.5 KB, M_theta = 18.4 KB, total 39.9 KB; working memory 5,548 B = 5.4 KB.
- Conclusion numbers (16, 7.1%, 1.23%, 14.1%, 2.7x) all consistent.
- Style grep main.tex: no "--"/"---" dashes in prose, no semicolons in prose, no "pp", no \color/TBD/??; AI statement exact (main.tex l.547).
- Symbols: specificity is "s" in Sec 2.1 and Table 7/Table S2 (TMU) but "S" in Sec 3.3/Alg. 1 (FPTM); "s"/s_j also used for reservoir state (bold s / s_j). Minor clash, fix proposed.
- Fig. 1 caption "reservoir configuration and seed are the same for all datasets" reads as one seed; code passes seed 1,2,3 per run (prep_esn.py argv[10]). Fix proposed.
- Supplementary read fully. Cross-refs S2-S7 match main text references. Table S6 numbers reproduce 6.3 timing claims (median inference (8.3+17.0)/2 = 12.65 us; Fashion-MNIST only dataset with slower RvFTM epoch). Table S1 T/s settings consistent with Table 7 caption. HAM10000 5,008 and CUB 9,417 sums match Table 2. Table S5 selected config (g = 4, best val 90.92) matches Sec 3.1.
- Extra checks: Table 8 peak accuracies 90.46/91.12 reproduced from results/h100/fptm.csv (best_test_any_epoch, c200 F100 runs). 8 bit bit flips median 0.88%, range 0.65-2.67% (results/q8_bitflip.json) -> 0.9%, 0.7-2.7% OK. Magnetic tile 71% majority consistent with FPTM 71.41% acc / 21.3% macro-F1.
- "The reservoir also shortens training": recomputed from Table S6 including the reservoir pass over 100 epochs, RvFTM is faster on 19/20 datasets (all except Fashion-MNIST). Claim holds.
- Style greps on supplementary, cover letter, highlights: no semicolons, no dashes, no pp.
- Undefined symbols/acronyms found: C (channels, Sec 3.1), y (Alg. 1), ESN (Table 8), W (image width in Fig. 1, clashes with bold W).
- Awkward text found: abstract "all 20 datasets" before datasets are introduced; Sec 3.1 "last 10 or so columns" (informal, and 14 is the measured figure); Sec 6.3 "These times are means over training epochs 2 and 3 ... clauses then hold"; Sec 6.4 first sentence names TM_R instead of TM_R^2n.
