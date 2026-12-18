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
