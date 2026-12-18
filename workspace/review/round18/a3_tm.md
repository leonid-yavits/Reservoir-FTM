# A3 TM specialist referee, round 18
## SUMMARY (written at end)
Recommendation: MAJOR REVISION.
Prior TM work: all checked numbers verified (CTM 91.5 peak; CoTM 86.79/91.18 mean; Drop Clause 92.5; TM Composites 93.0; FPTM 92.18/93.19/94.68; 65 nm chip 8.6 nJ, 84.54; CSC-TM 80x; ICLR 2026 convergence). Minor: FPTM "peak" label not in [16]; Table 8 omits CoTM 91.83/92.0 (64k clauses); [29] unverifiable; [12] year.
FPTM description (Sec 3.3, Alg. 1) matches fptm_ref code in every checked detail.
TMU statements (one random negative class) verified in TMU 0.7.1 source. Conv CoTM script matches text; bit layout correct; all recomputed statistics correct.
Main demands (new): F1 FPTM on the reference fixed kernel booleanization; F2 conv CoTM booleanization (AGT/colour thermometer) and patch selected on validation; F3 conv CoTM on the 7x7 reservoir bit map; F4 conv CoTM memory/literals/ops; F5 headline "16 of 20 vs five TMs" becomes about 13 with conv CoTM; F6 "all TMs in the same sparse format" not delivered in Table 5/Fig. 3 (data exist: TM 289, TMR 201, CoTM 417, CoTMR 205 KB geo mean).
Known item "TM baseline tuning" weighs HIGH; specifics in F8.

# A3 TM specialist referee log (round 18)
Started. Reading COMMON.md done.

## Read: abstract, Sec 1-5 (lines 1-760)
Prior TM claims to verify (Sec 2.1):
- CTM [13] peak 91.5% Fashion-MNIST; patch + coordinates.
- CoTM [14] conv: 86.79% mean with 50 clauses/class, 91.18% with 8000 clauses/class.
- Drop Clause [73] 92.5% FMNIST peak with CTM.
- TM Composites [15] 93.0% FMNIST.
- FPTM [16]: 92.18% 2 clauses/class, 93.19% 20 clauses/class, 1000 epochs, conv booleanization with fixed edge kernels; 94.68% with 8000 clauses + augmentation.
- 65nm chip [12]: 8.6 nJ per image MNIST, 84.54% FMNIST, conv CoTM.
- Clause size constrained TMs [47]: up to 80x fewer literals.
- Convergence [26,27,28], three-action LA [29], etc.
Settings: FPTM n=100 (200 FMNIST), T=20, S=200, L=16, LF=8 "values of the 200 clause MNIST example of reference impl". TMU TM/CoTM settings in Supp S2. Conv CoTM: 10x10 patch, 2000 clauses, T=2000, s=10, 100 epochs seed 1.

## Read: Sec 6 results (Tables 3,4,7,8), Supp S2 Table S1, S7/Table S8
## Code check: h100/src/tm_run.py, h100r2/src/tm_conv.py, TMU 0.7.1 installed
- tm_run.py: TMClassifier / TMCoalescedClassifier(C,T,s, platform='CPU'), all other args TMU defaults (boost_true_positive_feedback=1, 8 state bits, no weighted clauses for vanilla, no focused negative sampling, no clause/literal budget). np.random.seed(seed) only; TMU C-level RNG seeding to check.
- Verified in TMU 0.7.1 source: TMClassifier.fit and TMCoalescedClassifier update one random not_target class per sample (lines ~200, ~383). Paper statement (Sec 5.3) CORRECT.
- tm_conv.py: TMCoalescedClassifier(nc,T,s,patch_dim=(P,P)), input (n,H,W,levels*C) thermometer pixels; matches text (2000 clauses, T=2000, s=10, 10x10, 100 epochs, seed 1). Validation-selected epoch as for other TMs. CONSISTENT.
- r2_tm.csv: 20 rows, seed 1 only. Selected epochs 11..98; Pets epoch 12, FER epoch 12, Malaria epoch 11. GTSRB best_val 0.704 vs test 0.477 (track leakage in val split, disclosed in Sec 5.1). Fruits val 0.999 vs test 0.930.

## FPTM description (Sec 3.3, Alg. 1) vs fptm_ref/src/FuzzyPatternTM.jl -- VERDICT: CORRECT in all checked points
- Eq.(3) clause output: c = (0<|L|<LF ? |L| : LF), minus violations, floor 0; empty clause -> LF. Matches check_clause. OK.
- 256 states, include_limit 200, init include_limit-1 (all empty). OK (run_fptm.jl passes incl=200, states 256).
- v clipped to [-T,T]; P=(T-v)/2T target, (T+v)/2T others; ALL other classes updated per sample. OK (train! loops over all classes).
- Type I to pos clauses of target and neg clauses of others; Type II to the rest. OK.
- Type I, output>0: all satisfied literals +1 only if |L|<=L; excluded violated literals -1 (no randomness). Output 0: round(d/S) iterations each decrementing one random plain and one random negated automaton = 2 round(d/S). OK.
- Type II, output>0: excluded violated literals +1. OK. Clause can exceed L. OK.
- Lock-free threaded updates. OK. Literal count = diff_count()[1] = total included literals. OK.
- Note (minor): with 8 lock-free threads the Julia run is not bit-reproducible from the seed; Sec 5.4 "the seed also sets the sample order and the random feedback draws" is slightly overstated. Suggest: "...the seed initializes the random number generator of the sample order and the feedback draws; the lock free threads make runs not bit exact reproducible."
- S "in the role of s": expected decrements per literal about 1/S, fair analogy. OK.
- FPTM ref MNIST example: 200 clause config T=20,S=200,L=16,LF=8 present (commented). Paper claim "values of the 200 clause MNIST example" CORRECT. Note ref examples use include_limit 200 for MNIST and 230 for FMNIST conv.
- FPTM ref FMNIST conv booleanization: raw pixels>0 plus Sobel-like 3x3, 7x7, a diagonal 5x5 and a 3x3 line kernel, thresholded at per-image quantiles. Paper: "fixed edge detection kernels" acceptable (strictly edge and line kernels). Ref example comments: 2 clauses 92.53% after 713 epochs, 20 clauses 93.59% after 857 epochs (repo comments) vs FPTM paper/README abstract 92.18% and 93.19%. Paper cites the abstract values. OK.

## Prior-work verification (web, generic title searches)
- [16] FPTM arXiv 2508.08350 (Table 4): 92.18% (2 cl/class), 93.19% (20), 94.68% (8000, augmented); 1000 epochs; fixed 3x3/5x5/7x7 edge kernels, histogram thresholds. VERIFIED. BUT the FPTM paper does not label these as "peak accuracy"; paper Table 8 says "peak accuracy" (inferred from the reference code which reports best test accuracy over epochs). MINOR: either cite the code as basis or write "best test accuracy over 1000 epochs, as reported by the reference implementation".
- [13] CTM arXiv 1905.09688: peak 91.5% FMNIST, patches augmented with coordinates. VERIFIED.
- [14] CoTM arXiv 2108.07594 Table 3 (#Clauses per class): 50 -> 86.79%, 8K -> 91.18%; mean over last 25 epochs of 10 runs; 1 bit adaptive Gaussian thresholding; s=15. VERIFIED. OMISSION: same paper Table 5 reports CoTM 91.83% mean, 92.0% peak on FMNIST (64,000 clauses). Table 8 omits the strongest CoTM result. Fix: add row "Convolutional CoTM [14] | 64,000 clauses, mean accuracy | 91.83".
- [73] Drop Clause (arXiv 2105.14506; AAAI 2023): CTM+DC peak 92.5% FMNIST (p=0.25, 8000 clauses, T=6400, s=5). VERIFIED (arXiv version).
- [12] 65 nm chip (arXiv 2501.19347; TCAS-I, DOI 10.1109/TCSI.2025.3586698, online July 2025): ConvCoTM, 128 clauses, 10x10 window, 8.6 nJ/frame MNIST (97.42%), FMNIST 84.54% measured on chip. VERIFIED. Ref year "2026": published online 2025 (Newcastle eprint: epub ahead of print); check issue/year.
- [15] TM Composites arXiv 2309.04801: 93.0% FMNIST after 100 epochs, 8K clauses per class per specialist, AGT/color thermometers/HOG. VERIFIED.
- [47] CSC-TM IJCAI 2023 pp. 3395-3403: soft clause size limit, "up to 80 times fewer literals", expels literals once limit exceeded. VERIFIED.
- [28] Zhang, Jiao, Granmo ICLR 2026: AND/OR convergence, k bit generalization. VERIFIED. [26],[27] TPAMI IDENTITY/NOT and XOR: consistent with [28] abstract.
- [46] arXiv 2607.20124 exists (title matches). VERIFIED existence.
- [29] TRIPOD (Int. J. Systems Science, in press 2026): NOT VERIFIABLE by web search (doi.org blocked from sandbox). Flag for author to confirm.

## Number checks (recomputed)
- Sec 6.1: RvFTM beats 5 baselines on 16 (losses Fruits, Sign digits, CUB, Carbon to CoTMR) OK; TMR>TM 18 (+4.93) OK; CoTMR>CoTM 19 (+6.79) OK; RvFTM-TMR 16.10 OK; RvFTM-CoTMR 2.70 OK.
- Conv CoTM (Table S8 vs r2_tm.csv): values match. Means 65.18/67.51/72.44/73.51(S8 prints 73.50, rounding). RvFTM>conv 16/20, Wilcoxon p=0.012 OK; RvFTM-H 17/20 p=4.2e-3 OK; conv beats both only on Carbon, Malaria OK.
- Table 7: RvFTM-TMR2n 14.06 OK, all 20 OK; ratios 2.74x (1.05x..10.6x; paper says 1.06x, rounding of table values) and 1.72x (0.80..2.67) OK. Recomputed sparse memory from tm.csv literals reproduces Table 7 (FMNIST 165/1384 KB, CUB 1730/3565 KB). OK.
- Table 8 diffs 3.3%, 5.6%, 1.1%..4.6% OK.
- tm_conv.py bit layout: prep raw = concat over thresholds of (n,H,W,C) -> reshape (n,nl,H,W,C) correct. No scrambling.
- TMU literal counting (number_of_include_actions) correct for both classes of model. Dense formula check FMNIST CoTMR 1794 KB, TMR2n 3404 KB OK.

## Fairness assessment of TM baselines (verdicts)
F1 (MAJOR, new) Missing the FPTM author's own fixed image booleanization as a baseline. fptm_ref ships fixed Sobel-type kernel booleanization with training-quantile thresholds for FMNIST (fmnist_conv.jl) and for 32x32x3 (CIFAR10/prepare_dataset.jl). This is a fixed, untrained, deterministic feature extractor, the exact counterpart of the fixed random reservoir. Without it, the 7.1% gain is measured against the weakest FPTM input (2 bit fixed thermometer pixels). Demand: FPTM on the reference conv booleanization, same n,T,S,L,LF, 100 epochs, 3 seeds, all 20 datasets, with memory.
F2 (MAJOR, new) Conv CoTM booleanization and patch not matched to the conv TM literature. All conv TM/CoTM results in Table 8 use adaptive Gaussian thresholding (1 bit) or 8 level colour thermometers; here a fixed 2 level thermometer (0.33, 0.66). Patch 10x10 is the 28x28 FMNIST default; never selected on validation for 32x32x3 data, whereas the reservoir config was selected on FMNIST validation. Demand: patch in {3,5,8,10} and AGT vs thermometer selected on FMNIST validation (as done for the reservoir), then frozen.
F3 (MAJOR, new) No conv CoTM on the reservoir bit maps. Reservoir bits keep a 7x7 spatial grid (96 bits per cell). A conv CoTM with 2x2 or 3x3 patches over that grid is the natural CoTM_R counterpart and separates readout effect (FPTM vs CoTM) from convolution.
F4 (MAJOR, new) Conv CoTM memory and inference cost not reported; tm_conv.py does not log included literals, so the sparse memory cannot be computed. Dense estimate: 2000 clauses x 1288 literal bits = 314 KB + 4*2000*K B weights (392 KB at K=10), 529 patch positions per image. Demand: log literals (number_of_include_actions), add conv CoTM to Tables 5/7 and Fig. 3.
F5 (MAJOR, new) Headline counts exclude the conv CoTM. With conv CoTM (seed 1) added, RvFTM (3 seed means) is best TM on about 13 of 20 datasets, not 16 (additional losses Malaria 81.5 vs 91.3, Pets 12.8 vs 13.3, Intel 66.5 vs 67.3). Abstract, highlights, conclusion and cover letter say "five baseline TMs ... 16 datasets". Once 3 seeds exist (known item), conv CoTM must enter Table 3, the Friedman test and the headline count.
F6 (MAJOR, new, presentation) Contribution bullet claims "we compare all TMs in the same sparse storage format", but Table 5, Table 6 and Fig. 3 show TM, TMR, CoTM, CoTMR in dense format; only TMR2n and CoTMR appear sparse (Table 7). Data exist: recomputed geometric mean sparse memory from tm.csv: TM 289 KB, TMR 201 KB, CoTM 417 KB, CoTMR 205 KB (vs RvFTM 120). Conclusions survive; report them. Make sparse the primary format in Table 5/Fig. 3, dense secondary.
F7 (MINOR) Highlight/conclusion memory claim uses the weakest baseline (TMR2n, 2.7x). Strongest same-input TM is CoTMR: 1.7x (32 bit) and 1.31x (8 bit), smaller than RvFTM on 6 datasets. Replace highlight with CoTMR figure.
F8 (weight of known item "TM baseline tuning") Specifics a TM referee expects: (a) FPTM gets feedback to all K-1 classes per sample, TMU one random class; for K=131/199 this is ~100x more negative updates per epoch. Use TMU focused_negative_sampling=True for CoTM, or match by wall clock / number of clause updates. (b) Vanilla TM validation curves peak at epochs 11-41 and decline (e.g. Fruits res s1 0.851 at ep 11 -> 0.809 at ep 100; GTSRB res 0.674 ep 41 -> 0.647), a symptom of untuned T/s. (c) S of FPTM is "in the role of s" (Sec 3.3) and S=200 gives per literal forgetting ~1/200, while the TMs use s=10; CoTM paper used s=15 on FMNIST. (d) CoTM clause pool fixed at 2000 for K=2..199 while FPTM uses 100K (200..19,900): unmatched budgets in both directions. (e) FPTM L=16/LF=8 come from MNIST; the reference image examples use L=LF=200..4000. Sensitivity for both FPTM and RvFTM needed. Weight: HIGH; vanilla TM results (e.g. Fruits 42.7% vs CoTM 90.1%) look like a straw man.
F9 (MINOR) Table 8 omits the CoTM paper's best FMNIST figure (64,000 clauses: 91.83% mean, 92.0% peak, Table 5 of [14]). Add row. Also add a model memory column to Table 8 ([14] reports 22 kB for 50 clauses/class; 65 nm chip 128 clauses x 272 include bits = 4.3 KB plus weights) since RvFTM is 130 KB on FMNIST.
F10 (MINOR) Table 8 labels FPTM [16] 92.18/93.19 as "peak accuracy"; [16] does not state this (Table 4 "Test accuracy"). Replace by "best test accuracy over 1000 epochs, reported by [16]" or drop "peak".
F11 (MINOR) Sec 4: "The vanilla TM and CoTM implementations [120] store one include bit per Tsetlin automaton". TMU 0.7.1 stores 8 state bits per automaton (number_of_state_bits_ta=8, bit sliced); only the most significant bit is needed for inference. Replace with: "TMU [120] stores an 8 bit state per Tsetlin automaton. Inference needs only its include bit, so we count one bit per automaton, 2d bits per clause."
F12 (MINOR) Sec 5.4 seed: for FPTM, lock free threads make runs not bit exact; for TMU, np.random seeds sampling and weight init, C level RNG not seeded from it. State this.
F13 (MINOR) Ref [12] year: online July 2025 (TCAS-I, epub ahead of print). Confirm issue/year 2026. [29] TRIPOD unverifiable online.
