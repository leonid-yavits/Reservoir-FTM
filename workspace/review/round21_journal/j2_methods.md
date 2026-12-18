# j2_methods review log (ML methods & experiments)
- started; reading paper
## Check 1: paper + supplement read (done)
Preliminary method issues noted:
- Baseline tuning asymmetry: TMU TM/CoTM fixed untuned settings (CoTM 2000 clauses T=2000 s=10; TM T=25 s=10); TM gives negative feedback to one random class vs FPTM all classes; reservoir config chosen with FPTM readout on F-MNIST (biases readout comparison).
- No non-TM compact baseline (quantized small CNN/BNN at same memory budget) despite edge-memory motivation.
- Booleanization confound: pixel FPTM uses fixed 2-bit thresholds; reservoir uses per-feature 3-bit quartiles. No pixel-quartile ablation.
- Missing ablation of reservoir components (recurrence vs non-recurrent random filters, pooling, normalization) across datasets; S5 only F-MNIST, 15 epochs.
- Strongest fixed front-end baseline (Edge+pixel FPTM, Table S9) not significantly worse (p=0.091/0.097), seed 1 only.
- 8-bit memory figures (Table 6) without accuracy of 8-bit models; only bit-flip rate.
- Memory comparison at single operating points, not matched-budget curves (only F-MNIST sweep).
- Timing of readout at epochs 2-3, not final models.
- Validation leakage GTSRB/Fruits-360 (same tracks/sequences) -> epoch selection optimistic.
- Table S5 reports test acc during reservoir selection; F-MNIST both selection and evaluation set.
- Result logs only on request.
## Check 2: statistics recomputed from Table 3 (done)
- Means, mean ranks, Friedman p=7.1e-23, Wilcoxon/Holm p values (1.3e-5, 2.1e-3, 0.038, 0.038; RvFTM-H 0.017/0.019), paired-t CI 0.3-2.2%, "16 datasets", "19 of 7 TMs", "12 of 9" all reproduce.
- Holm family covers 7 comparisons per model; RvFTM and RvFTM-H are tested separately (14 tests). Over 14, the Ridge/LogReg margins (p=0.019-0.021 raw) stay <0.05 only barely; fragile.
- RvFTM vs linear readouts margin small (1.2%); RidgeS/LogRegR better on several datasets (GTSRB, Malaria, Magnetic tile, Fruits, CUB, Pet).
## Check 3: repository README (raw.githubusercontent; GitHub tree pages blocked by robots)
- 5 commits, MIT. Datasets not included; DATASETS.md has conversion commands.
- README describes a NON-recurrent "fixed random convolutional reservoir" (32 filters 5x5, tanh, 4x4 pool). No recurrent W, spectral radius, leak 0.3, input scaling 4, or column-wise reading mentioned. Conflicts with Sec. 3.1 / Eq. (1).
- README default epochs = 15 (paper: 100).
- Not covered by repo docs: conv CoTM, Sobel edge baseline, 8-bit quantization, memory metric, Friedman/Wilcoxon/Holm, timing run, table-to-script mapping. Result logs only on request.
- FPTM pinned commit given (good).
## Check 4: repository code (reservoir.py, prep_images.py, run_dataset.sh, tm_run.py)
- CRITICAL: src/reservoir.py implements ConvReservoir: single-layer random conv (zero-mean, unit-norm filters, bias std 0.1), tanh, 4x4 avg pool. NO recurrent state, no W, no spectral radius, no leak, no column loop. prep_images.py calls ConvReservoir(F,k,pool,seed) without gain (default gain 1.0, paper g=4). The ESN of Sec. 3.1/Eq.(1)/Alg.1 is not in the public code. Supp S5 says a "non recurrent random filter front end" was used only for (F,k,p) screening -> the public code matches that screening front end, not the reported model.
- run_dataset.sh: FPTM default 15 epochs; CoTM called with E=5 epochs (paper: 100 for all TMs). Vanilla TM T=25/50, s=10 match Table S1.
- tm_run.py: tmu TMClassifier/TMCoalescedClassifier(C,T,s,platform='CPU'), all other options at library defaults; seed only via np.random.seed (tmu RNG seeding unclear). Test acc at first best-val epoch (matches paper).
- prep_images.py: val split fixed seed 0 (matches). GTSRB track split not visible there (load_gtsrb.py not checked). No 2-bit pixel default in prep (RAW_T env var; script passes 0.33/0.66) ok.
- No scripts for conv CoTM, Sobel baseline, 8-bit, memory, stats, timing.
## Check 5: baselines.py, fptm_run.py, commit history
- baselines.py: RidgeClassifier grid [0.1..1000], LogisticRegression C [0.01,0.1,1], max_iter=300, default solver, fit on train only, val-selected. Also unreported ridge-on-bits and optional MLP readout on states.
- fptm_run.py: Julia threads default 2 (paper: 8); configs c20/c100/c200/c512 consistent with S1. Epoch selection lives in run_fptm.jl (not checked).
- Commits: 5 uploads, all 2026-12-05, message "Add files via upload". No ESN code on main.

# FINAL REVIEW (j2_methods)

Summary: The manuscript trains a Fuzzy-Pattern TM readout on thermometer-coded states of a fixed random echo state reservoir and compares it with five TM baselines and two linear readouts on 20 image datasets at 32x32. The reported statistics are internally consistent and reproduce from Table 3. However, the public code implements a non-recurrent random convolution, not the echo state reservoir of Sec. 3.1, and several baseline and ablation choices leave the source of the gain unresolved.

Major issues
1. Code does not match the method (Sec. 3.1, Eq. 1, Alg. 1, Data availability). src/reservoir.py (ConvReservoir) computes zero-mean unit-norm random 5x5 filters, tanh, 4x4 average pooling. It has no recurrent W, no spectral radius, no leak rate, no column-wise time loop. prep_images.py passes no gain (default 1.0; paper g=4). This matches the "non recurrent random filter front end" of Supp. S5, not the reported model. Fix: release the exact ESN code that produced Tables 3-8, or state that the reported results come from the convolutional front end and rerun.
2. Repository settings differ from the paper. scripts/run_dataset.sh runs FPTM for 15 epochs by default and CoTM for E=5 epochs; the paper states 100 epochs for all TMs (Sec. 5.3, Table S1). Fix: provide the exact configuration per table, a table-to-script map, and the per-run result logs (now only "on request").
3. Is the recurrence needed? No ablation separates the ESN from a plain random-convolution + pooling front end across the 20 datasets. Supp. S5 covers only Fashion-MNIST at 15 epochs. Given issue 1, this ablation is essential. Fix: report RvFTM with (a) non-recurrent random filters, (b) no pooling, (c) no filter normalization, on all datasets with three seeds.
4. Encoding confound in the headline 7.1% gain. Pixel bits use a fixed 2-bit thermometer (0.33/0.66); reservoir states use a 3-bit per-feature quartile thermometer. Fix: add FPTM on pixels with per-pixel 3-bit training-quartile thresholds.
5. Baseline tuning asymmetry. The reservoir configuration was selected with the FPTM readout (Sec. 5.3, S5). FPTM settings come from the reference MNIST example; TMU TM (T=25, s=10) and CoTM (2000 clauses, T=2000, s=10) were not tuned per dataset, and TMU gives negative feedback to one sampled class while FPTM updates all classes. Vanilla TM at 42.7% on Fruits-360 and 28.7% on GTSRB suggests under-configured baselines. Fix: give every TM baseline the same validation tuning budget (T, s, clauses), or report a small grid for all.
6. Strongest fixed-front-end comparators are weak points of the claim. Edge+pixel FPTM (Table S9) is not significantly worse (p=0.091/0.097) and the conv CoTM beats RvFTM on several datasets; both are single-seed only. Abstract and Conclusion claims ("most accurate on 16 datasets") exclude them. Fix: run both with three seeds, include them in the Friedman/Holm family and in the headline counts.
7. No non-TM compact baseline. The paper is motivated by MCU memory budgets and cites BNNs/MCUNet, yet no small quantized CNN or BNN at <=128 KB is reported. Fix: add at least one memory-matched trained CNN/BNN.
8. Memory claims at a single operating point. Table 5/6 compare models at fixed, untuned clause counts (CoTM always 2000 clauses). The 8-bit results (Table 6) report only a 0.7-2.7% bit-flip rate, not accuracy. Fix: report accuracy-vs-memory curves per model (clause sweeps) on several datasets, and test accuracy of the 8-bit RvFTM.

Minor issues
1. Validation leakage: GTSRB and Fruits-360 validation images share tracks/sequences with training (Sec. 5.1). Epoch and regularization selection is then optimistic. Split validation by track/sequence.
2. Fashion-MNIST serves both for reservoir selection and evaluation; Table S5 shows test accuracy during selection. Exclude it from aggregate statistics or report results without it.
3. Holm family is 7 comparisons per model, but RvFTM and RvFTM-H are tested separately (14). The linear-readout margins (raw p 0.019-0.021) are fragile. Correct over the full family.
4. CUB birds (3.9%) and Oxford-IIIT Pet (12.8%) are near chance at 32x32; they add noise to ranks. Justify or report separately.
5. Readout timing (Sec. 6.3, Table S6) is measured at epochs 2-3, not on the final models. Time the reported models.
6. Seed std is missing for TM, TMR and CoTM (Table S7). tm_run.py seeds only NumPy; confirm TMU seeding.
7. LogisticRegression max_iter=300 with default solver may not converge on 4704-10848 features; report convergence. Code refits nothing on train+val; state this.
8. Code contains unreported ridge-on-bits and MLP readouts; report or remove.
9. Thread count: code default 2, paper 8. Align.

Questions
1. Which code produced Tables 3-8: the ESN of Eq. (1) or ConvReservoir? If the ESN, where is it?
2. Were the CoTM results in Table 3 trained for 5 or 100 epochs?
3. How much of the RvFTM gain remains with a non-recurrent random-filter front end on all 20 datasets?
4. What is RvFTM test accuracy with 8-bit reservoir parameters?
5. How were T and s chosen for TMU baselines, and were any alternatives tried?

Checks performed: all Table 3 statistics recomputed (means, ranks, Friedman p=7.1e-23, Wilcoxon/Holm p, CI 0.3-2.2%, 16/19/12 counts): all reproduce. Repo read via raw files (README, reservoir.py, prep_images.py, run_dataset.sh, tm_run.py, baselines.py, fptm_run.py, commit list). Not checked: run_fptm.jl, load_gtsrb.py, DATASETS.md; GitHub tree pages blocked by robots.txt. No experiments were rerun.

Scores: Novelty 3, Soundness 2, Evaluation 3, Clarity 4, Relevance 3
Recommendation: Major revision (Reject if the ESN code cannot be released and the results reproduced)
Confidence: 4
