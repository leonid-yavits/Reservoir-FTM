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
