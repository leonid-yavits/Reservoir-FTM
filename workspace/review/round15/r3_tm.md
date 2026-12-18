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
