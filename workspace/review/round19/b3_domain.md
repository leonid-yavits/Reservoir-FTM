# b3 domain referee log (round 19)
## SUMMARY (written last)
Recommendation: MAJOR REVISION.
- Method text, Eqs. (1)-(3), Algorithm 1, FPTM feedback description and memory formulas match the code (LocalESN, unmodified fptm_ref, paper_analysis.py). Sec 2 literature numbers verified, except Table 8 labels the FPTM [16] 2/20 clause results "peak" (source: after 1000 epochs).
- M1: existing seed 1 ablation (results/h100/r2_fptm.csv) shows the echo state recurrence adds nothing: no recurrence 72.83%, no memory 72.80%, RvFTM 72.44% (p = 0.43, 0.52). Not reported. The "reservoir" framing needs the ablation and a reframing (text) or a non-recurrent main model (new runs).
- M2: Fruits-360 validation saturates at 100% by epoch 3-8 for all FPTM runs; first-max selection reports under-trained models (93.4% vs 96.3% reachable, inflated literals). Re-analysis of existing logs.
- M3 (known item): vanilla TM collapses on Fruits-360 (45% -> 25% over epochs); the claims vs TM/TMR rest on a mis-set baseline.
- Minor: ESP sentence (0.106 not below 10%), MAC counts (2.35M, 4.2M), "does not depend on d", sampling with replacement, config chosen with FPTM readout, conv CoTM memory/compute missing, ref [29] unverifiable.

## Step 1: read paper.txt in full (done)
Initial items to check against code: Eq.(1) (bias inside tanh, g scaling which terms?), neighbor recurrence i-1,i,i+1, filter normalization, spectral radius of full W, pooling, quartile thresholds, pixel 2-bit thresholds 0.33/0.66, FPTM Eq.(3) and feedback description, empty clause outputs LF, L limit, TMU single other class negative feedback, memory formulas Table 1, MAC counts (1.9M input, 2.4M recurrence), 2400/3072/32 params, 39.9 KB, working memory 5.4 KB, conv CoTM settings.
## Step 2: code check, reservoir (src/reservoir.py LocalESN, prep_esn.py, h100/config.sh)
- Eq.(1) matches code: tanh(g*Win x + W h + c), bias outside g; filters zero mean unit norm; bias std 0.1; R ~ N(0,1) blocks; spectral radius of full (H'F x H'F) block tridiagonal matrix scaled to rho. Paper config a=0.3, g=4, rho=0.9, F=32, k=5, p=4 = config.sh RES_*. VERIFIED.
- Neighbor index mapping in code consistent with M used for spectral radius (R[d+1].T blocks vs h@R). VERIFIED.
- Counts: 2400 filter weights, 3072 recurrent, 32 biases; MR+Mtheta = 22016+18816 B = 39.9 KB. VERIFIED. 1.9M input MACs VERIFIED (784*2400). Recurrence: 28*(28*3-2)*1024 = 2.35M (boundary positions have 2 neighbours), paper says 2.4M: acceptable "about", but exact is 2.35M; total 4.23M ("about 4.3 million" in 6.3 slightly high; exact 1.88M+2.35M = 4.23M -> "about 4.2 million").
- Working memory 5.4 KB: 480 + 3584 + 896 + 588 = 5548 B = 5.42 KB. VERIFIED.
- Code drops rows beyond nh*p from pooling (none for 28) and runs nt*p steps. Fashion-MNIST: Hp=24 -> 6x6 windows, 1152 states (paper gives only 32x32x3 numbers; fine).
- Thermometer quantiles via np.quantile on train split, 3 levels (0.25,0.5,0.75). VERIFIED. Pixel thresholds 0.33,0.66 (RAW_T default). VERIFIED.
## Step 3: code check, FPTM (fptm_ref/src/FuzzyPatternTM.jl; copies in h100/ and h100r2/ identical -> "without modification" VERIFIED)
- Eq.(3) = check_clause: c=min(|L|,LF) for nonempty, LF for empty; decrement per violated literal, floor 0. VERIFIED.
- clauses_num = total per class, half pos/half neg. VERIFIED. 256 states, include_limit 200, init 199 (all excluded). VERIFIED.
- Feedback prob (T-v)/2T target, (T+v)/2T others, v clipped; all other classes get feedback. VERIFIED.
- Type 1: if output>0 and |L|<=L: ALL satisfied literals +1 (deterministic, no 1/s probability; worth one clause in text since it differs from vanilla TM); excluded violated literals -1 (deterministic). Output 0: s=round(d/S) draws for bits and s for negations, with replacement. VERIFIED (paper's "2 round(d/S) randomly chosen automata" ok; draws with replacement so up to, not exactly).
- Type 2: output>0: excluded violated literals +1. VERIFIED. Exceeding L possible: VERIFIED.
- Note: type 1 never penalizes INCLUDED literals that the input violates (only excluded ones, via c<include_limit). Paper text says "The excluded literals that the input violates" - consistent.
## Step 4: ESP convergence claim (Sec 3.1) reproduced independently
- No script/results file in repo for this claim (not traceable). I reran LocalESN(seed 1) on 20 images each of EuroSAT, GTSRB, Sign digits, zero vs U(-1,1) initial state: mean ratio 0.106 after 14 columns, 0.023 after 28. Claim VERIFIED numerically. Minor: 0.106 is not "below 10%"; say "to about 10%". Suggest adding the script to the repo.
## Step 5: baselines code (h100/run_all.py, tm_run_gpu.py, tm.csv)
- Vanilla TM: 100 clauses/class, T=25 (FMNIST 200, T=50), s=10; doubled: 2C, 2T. CoTM: 2000 shared clauses, T=2000, s=10. Platform CPU in tm.csv (matches text). TMU 0.7.1.
- Clause budgets differ by design: CoTM 2000 shared clauses regardless of K, FPTM 100K (200 total for K=2, 19,900 for CUB). Paper should state clause budgets of baselines in main text (only in Supp S2?).
## Step 6: convolutional CoTM (h100r2/src/tm_conv.py, r2_tm.csv)
- Bit layout reshape [level][H][W][C] -> (H,W,level*C) consistent with prep_esn raw bit order. VERIFIED.
- Numbers: conv mean 67.51, RvFTM wins 16 (+4.93, p=0.012), RvFTM-H wins 17 (+6.00, p=0.0042), FPTM pixels -2.32 vs conv. All VERIFIED. "Only on Carbon and Malaria" VERIFIED.
- Conv CoTM collapses to majority class on Magnetic tile (macro-F1 20.6%) and HAM10000 (26.4%), GTSRB val 70.4 vs test 47.7. Single seed (known item).
## Step 7: best-epoch and learning-curve checks (results/h100/*.csv, logs/h100)
- MAJOR-ish (re-analysis of existing logs, no new runs): Fruits-360 validation accuracy saturates at 1.000 for all 9 FPTM runs at epochs 3-8; the "first epoch with highest validation accuracy" rule then picks under-trained models. E.g. F100_fruits360_res_s1: picked epoch 4, test 93.38%, 571k literals; later epochs reach 96.3% test with ~392k literals. RvFTM-H s1 picked epoch 3 with 2.43M literals. This depresses FPTM-family accuracy and inflates its Fruits-360 memory (Table 5: 1,017/2,396 KB). CoTMR Fruits-360 selected epoch 100 (val 0.99926), so the rule hits the FPTM models harder. Also CUB/others not affected (no saturation).
- Vanilla TM degenerates on Fruits-360: V100_fruits360_res_s1 test falls 45% (ep 5) -> 25% (ep 91) while val stays ~0.8; literals grow to 1.9M by epoch 5. Indicates TMU vanilla TM with s=10, T=25, one negative class per sample is mis-set for K=131 (known item "TM baseline tuning"; weighs heavily on the TM/TMR columns and on "most accurate of seven TMs" claims; it does not affect RvFTM vs CoTMR).
- Median best epochs: CoTM 36-44, TM 46-65, FPTM 62-71; few runs select >=90, so 100 epochs is adequate except as noted.
## Step 8: memory model code (src/paper_analysis.py lines 296-315, 540-560)
- Table 1 formulas match code: FPTM 2l+2nK (+res), TM dense 2dnK/8, CoTM dense 2dNc/8+4NcK, ridge 4(Ns+1)K + filters (no thresholds), LogReg 4(d+1)K + res. VERIFIED. 2d<=65,536 holds (max 2*10,848). VERIFIED.
## Step 9: literature checks (generic title searches only)
- [14] CoTM: 86.79% (50 clauses/class, conv, T=625, s=15), 91.18% (8K clauses/class), 91.83% mean with 64,000 clauses (Table 5 of source). VERIFIED. Note: source averages last 25 epochs of 10 runs ("mean accuracy" OK).
- [16] FPTM: 92.18 / 93.19 / 94.68 per class; 1000 epochs; source Table 4 caption "test accuracies after 1,000 training epochs" -> NOT stated as peak. Table 8 labels "peak accuracy" for the 2 and 20 clause rows: UNSUPPORTED, fix text. 8000-clause augmented row OK.
- [15] TM Composites 93.0% FMNIST after 100 epochs. VERIFIED. Transforms (HoG, adaptive Gaussian thresholding, color thermometers) VERIFIED.
- [13] CTM 91.5% peak, patch coordinates. VERIFIED.
- [73] Drop clause CTM 92.5% (+-0.25, averaged over 100 runs). "peak" label acceptable as used by the source.
- [12] chip: conv CoTM, 128 clauses, 8.6 nJ/frame, MNIST 97.42%, FMNIST 84.54%. VERIFIED.
- [104] ESN 20,000 units 88.70, MRESN 20x1000 89.13. VERIFIED.
- [47] "up to 80 times fewer literals", "starts expelling literals" once over limit. VERIFIED.
- [75] up to 50,000 optical nodes. VERIFIED.
- [28] ICLR 2026 exists. VERIFIED. [46] arXiv 2607.20124 exists. VERIFIED. [71] arXiv 2511.09527 VERIFIED. [72] arXiv 2603.24186 VERIFIED. [96] exists (IFISC/UniPi listing) VERIFIED title.
- [29] TRIPOD (IJSS in press): NOT FOUND by search; T&F DOI page unreachable -> UNVERIFIABLE here. [32] Kundu IoT-J review and [111] Pinna et al.: DOIs resolve (registered) but title/authors not confirmed (publisher pages blocked) -> PARTIAL.
## Step 10: recurrence ablation already in results (results/h100/r2_fptm.csv, seed 1, 100 epochs) -- NOT reported in paper
- F100r2_*_norec (rho=0, a=0.3) and *_nomem (rho=0, a=1: random zero-mean filters + tanh + 4x4 pooling + quartile code; same filters/biases as RvFTM since R is drawn after Wf,b).
- Mean test acc over 20 datasets: RvFTM 72.44, norec 72.83 (+0.39, variant better on 11/20, Wilcoxon p=0.43), nomem 72.80 (+0.36, better on 10/20, p=0.52). Literal counts essentially equal (except CUB/Fruits).
- VERDICT: MAJOR. The recurrence (3072 of 5504 reservoir weights, 12 KB of 21.5 KB, 2.35M of 4.23M MACs) adds no measurable accuracy. The gain over pixels comes from fixed random filters + tanh + pooling + per-state quartile code, i.e. a random-feature front end of the type in refs [105-112]. Sections 2.2, 3.1 (ESP discussion, "recurrence combines each patch with the state left by previous columns"), 6.6 and the title framing rest on the echo state recurrence. Fix: report the ablation (text, data exist), and either (a) reframe the front end as a fixed random feature extractor with an optional recurrent stage, justified by physical (delay-loop) realizability, or (b) make the non-recurrent variant the main model (new 3-seed runs; it is smaller and cheaper).
## Step 11: other fairness checks
- Reservoir configuration was selected on FMNIST val with the FPTM readout (Table S5); TMR/CoTMR/RidgeS/LogRegR use a configuration tuned for the FPTM readout. Text disclosure needed.
- TMU baselines: one random negative class per sample vs all K-1 for FPTM (disclosed). For K=131/199 the TMU models get ~1/130 of the negative updates per epoch; combined with fixed s=10/T, vanilla TM degenerates on Fruits-360 (Step 7). Weighs on known item "TM baseline tuning".
- Conv CoTM: memory and per-image compute not reported (paper is about memory). Can be computed from formula (dense) without new runs; literal counts not logged by tm_conv.py.
## Step 12: FINAL ISSUE LIST
### MAJOR
M1 (existing results, text + optional new runs). Recurrence ablation not reported; it shows no benefit (Step 10). Where: Sec 3.1 para "The design choices...", Sec 6.1, Sec 6.6, Sec 2.2 last para. Text fix (insert at end of "Reservoir versus pixels" in 6.1):
 "Reservoir ablation. With seed 1, removing the recurrent weights (rho = 0) gives a mean accuracy of 72.83%, and removing all state memory (rho = 0, a = 1) gives 72.80%, against 72.44% for RvFTM (Wilcoxon p = 0.43 and p = 0.52 without correction). The fixed random filters, the tanh, the pooling and the per state quartile code thus provide the accuracy gain over pixel bits. The recurrence keeps the front end in the form of a fixed recurrent system, which delayed feedback photonic reservoirs realize [22, 76-78]."
 and replace in 3.1 "The recurrence combines each patch with the state left by the previous columns and by the neighboring positions, so a state value depends on an image region larger than the filter." with
 "The recurrence combines each patch with the state left by the previous columns and by the neighboring positions. Section 6.1 shows that the accuracy does not depend on it."
 Stronger option (new runs): promote the non-recurrent front end (no W: 12 KB and 2.35M MAC less per image) to the main model, or show a task where the recurrence helps.
M2 (re-analysis of existing logs, no new runs). Epoch selection degenerates on Fruits-360: validation accuracy of all FPTM-family runs is 100% at epochs 3-8 (same image sequences in train and val), so RvFTM/RvFTM-H are taken from under-trained epochs (e.g. 93.38% at epoch 4 vs 96.3% later; 571k vs ~392k literals). CoTMR is taken at epoch 100. Fix: tie-break on the LAST epoch with the highest validation accuracy (or lowest validation loss proxy) for all models from the existing per-epoch logs, or add to Sec 5.3: "On Fruits-360, the FPTM models reach 100% validation accuracy within 3 to 8 epochs, and the first such epoch is reported."
M3 (known item, weight assessment only). Vanilla TM baseline is not credible on large-K sets: on Fruits-360 its test accuracy falls from 45% (epoch 5) to 25% (epoch 91) while literals grow to 1.9M; one random negative class per sample vs K-1 for FPTM. Claims "most accurate of the seven TMs on 19 datasets" and "17.1% above better of TM and TMR" depend on this. Add to Sec 5.3 after the TMU sentence: "With K classes, the FPTM thus gives K - 1 times more negative feedback updates per training sample than the TMU models."
### MINOR (text)
m1 Table 8 rows FPTM [16] 2 and 20 clauses: source reports "test accuracies after 1,000 training epochs", not peak. Replace "1000 epochs, peak accuracy" with "accuracy after 1000 epochs" (both rows).
m2 Sec 3.1: "The effect of the initial state thus falls below 10% after about 14 columns." -> "The effect of the initial state thus falls to about 10% after 14 columns." (reproduced: 0.106 at 14, 0.023 at 28). Add the script that produces it to the repository (not present).
m3 Sec 3.1: "2.4 million for the recurrence" -> "2.35 million for the recurrence" (28 steps x 82 block products x 1024; edge positions have two neighbours). Sec 6.3: "about 4.3 million multiply accumulate operations" -> "about 4.2 million multiply accumulate operations".
m4 Sec 4: "Its memory follows the number of included literals and does not depend on d." -> "Its memory follows the number of included literals. The input width d sets only the index width."
m5 Sec 3.3: "2 round(d/S) randomly chosen automata move one state toward exclusion" -> "2 round(d/S) automata, drawn at random with replacement, move one state toward exclusion". Optionally add: "Unlike the vanilla TM, the first feedback type updates all satisfied literals deterministically."
m6 Sec 5.3 after "...then fixed for all datasets.": add "The selection used the FPTM readout, and the other reservoir models use the same configuration."
m7 Conv CoTM (Sec 6.1 / Supp S7): no memory or compute figure, though the paper is about memory. Add its dense model memory from the TMU feature count (patch bits + position bits) and note that it evaluates every clause at each of the (32-10+1)^2 = 529 patch positions per image.
m8 Ref [29] TRIPOD (IJSS in press): could not be found by title search; publisher DOI page unreachable -> author must confirm. [32] and [111]: DOIs resolve, titles not confirmed from publisher pages.
### VERIFIED (no action)
Eq.(1), Eq.(2), Eq.(3), Algorithm 1, FPTM feedback text, reservoir parameter counts, 39.9 KB, 5.4 KB working memory, Table 1 formulas, unmodified reference code, all Sec 2 numbers for [12],[13],[14],[15],[47],[73],[75],[104], conv CoTM comparison numbers (67.51, +4.9/16, +6.0/17, p values, Carbon/Malaria).
