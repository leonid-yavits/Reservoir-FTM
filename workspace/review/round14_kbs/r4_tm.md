# R4 (TM specialist) review log, round 14 KBS
## Summary
Reviewer R4 (TM specialist), round 14, KBS. Recommendation: MAJOR REVISION.
- Prior TM statements (Sec 2.1, Table 9): all numbers verified against the original papers (CTM 91.5% peak; CoTM 86.79%/91.18% Table 3 means; Drop Clause 92.5%; TM Composites 93.0%; FPTM 92.18/93.19/94.68%, 1000 epochs; CSC-TM 80x; 65 nm chip 8.6 nJ; ESN 88.70/89.13%). No fabricated or wrong numbers. Fixes: [28] overstated on noisy data (no exact convergence with mislabels); [12] chip also reports FMNIST 84.54%; Table 9 mixes peak and mean values and omits CoTM 64K clauses (91.83% mean, 92.0% peak); cite Table 3 of [14] (its abstract misattributes 89.66%).
- FPTM readout: correct in every checked detail against the reference code (Eq. 3, empty clause = LF, all-class feedback, L gating, deterministic Type I, Type II, 256 states). Fix symbol clash L (set) vs L (budget); state differences from vanilla TM.
- Baseline fairness: main gaps are no convolutional TM (available in TMU), TMU baselines run without the literal budget (max_included_literals) while FPTM has L = 16, no tuning for TM/CoTM while reservoir and FPTM were tuned on FMNIST validation, 15 epochs with many models still improving, dense memory format in Table 6/Fig. 3 (sparse only in Table 8, where TMR is smaller on 6 datasets).
- Novelty: new combination, empirical systems contribution; missing recurrence ablation and edge kernel booleanization control; interpretability not discussed (important for KBS); missing related work Halenka et al. 2024 (random hypervector booleanization for TMs).
- Minor: mean rank 2.27 vs 2.28; timing ratio compares implementations; TM seeds; a priori TOST margin; near floor datasets (CUB, Pets).

## Log
- Started. Reading paper.txt and supplementary.txt.
- Read paper.txt (40 pp) and supplementary.txt (7 pp) in full. Claims to verify listed below.
  - Sec 2.1 prior TM statements: CTM 91.5% FMNIST peak [13]; CoTM conv 86.79% (50 cl/class) and 91.18% (8000) [14]; Drop Clause 92.5% FMNIST with CTM [73]; TM Composites 93.0% [15]; FPTM 92.18% (2 cl), 93.19% (20 cl), 1000 epochs, 94.68% (8000 cl + augmentation) [16]; clause size constrained TM "up to 80 times fewer literals" [47]; 65 nm chip MNIST CoTM 8.6 nJ [12]; convergence IDENTITY/NOT [26], XOR [27], AND/OR k bits noisy [28]; REDRESS [11]; ESN 88.70% / multi reservoir 89.13% FMNIST [104].
  - FPTM readout description (Eq. 3, feedback, L, LF, 256 states, include limit 200, all-class feedback) to check against reference code [137].
- Internal first-pass observations (to confirm later):
  - Mean rank of RvFTM-H: Table 3 says 2.28, text (l.669) says 2.27. Inconsistency.
  - Symbol clash: "L" denotes both the set of included literals (Eq. 3, |L|) and the literal budget hyperparameter (L = 16). PDF may use different fonts; plain text extraction cannot tell. Flag as minor.
  - Vanilla TM settings: T = 25 for 100 clauses/class (Table S1) but main text Sec 5.3 does not state T or s; Table 8 doubled budget uses T = 50, s = 10. s = 10 for 6144/4704-bit inputs is low specificity (typical image TMs use s = 5..15 with larger T); acceptable but not tuned.
  - CoTM: 2000 shared clauses, T = 2000, s = 10, 15 epochs. CoTM training 6.1x RvFTM time. No hyperparameter search for any TM baseline; FPTM also untuned (fixed). Fairness depends on whether FPTM settings were chosen on FMNIST validation while baselines were not.

## Source 1: FPTM reference implementation (local copy /home/claude/rvftm/fptm_ref, src/FuzzyPatternTM.jl) and README abstract
Note: local copy assumed identical to the public repo; GitHub API access was blocked in this session, so byte identity with upstream not confirmed.
- check_clause: c = |L| if 0<|L|<LF else LF; c decreases by 1 per violated included literal; returns 0 once c hits 0. => Eq. (3) o = max(0, min(|L|,LF) - m), empty clause outputs LF. VERDICT: paper CORRECT.
- Feedback probability: v = pos - neg clipped to [-T,T]; target class (T - v)/2T, every other class (T + v)/2T; loop updates ALL non-target classes (not one sampled negative class as in vanilla TM). VERDICT: paper CORRECT ("For every other class"). Suggest stating explicitly that this differs from vanilla TM/TMU (one random negative class), since it makes FPTM training cost grow with K (relevant to CUB 199 classes timing).
- Type I, output>0: if |L| <= L budget, ALL satisfied literals +1 (deterministic, no 1-1/s probability); then violated EXCLUDED literals -1 (deterministic). Included violated literals untouched. Output 0: s=round(d/S) random picks for original and s for negated literals, each -1 (with replacement, included literals can be pushed out). VERDICT: paper CORRECT, including the subtle "excluded literals that the input violates" wording. Minor: note sampling is with replacement and that Type I steps are deterministic (unlike vanilla TM's 1/s and (s-1)/s probabilities); KBS TM readers will look for this.
- Type II, output>0: violated excluded literals +1. VERDICT: CORRECT. Statement that a clause can exceed L is CORRECT (no L check in Type II; Type I raises all satisfied literals at once).
- 256 states (UInt8), all automata initialised at include_limit-1 => all clauses start empty. VERDICT: CORRECT. Include limit 200 is the paper's choice (code default 128, FMNIST examples use 230). Fine, but say that it differs from the reference examples.
- Positive/negative split: clauses_num per class, half positive half negative. "n clauses per class" CORRECT; "2 clauses per class" in FPTM paper = 1 positive + 1 negative per class. CORRECT.
- Notation clash: paper uses "L" for the set of included literals in Eq. (3) and L for the literal budget (L = 16). Recommend a different symbol (e.g., I_j for the included set).
- Published FPTM FMNIST setup (examples/FashionMNIST/fmnist_conv.jl): raw pixel 4-level thresholds plus Sobel-type 3x3/7x7, diagonal 5x5 and a 3x3 line kernel, each with 9 quantile thresholds; EPOCHS = 1000; train!() tracks accuracy on the TEST set every epoch (best_tms). Code comments: 2 clauses "best 92.53% after 713 epochs", 20 clauses "best 93.59% after 857 epochs"; 8000 clauses augmented "best 94.74% after 11 epochs, normal 94.68% after 50 epochs".
  - Paper statement "With 1000 training epochs, the FPTM reaches 92.18% ... and 93.19%" : numbers match FPTM abstract (verified on arXiv abs page). "1000 epochs" matches the example scripts' EPOCHS setting; the 94.68% (8000 clauses, augmentation) was reached after about 50 epochs per the code comment, so Sec. 6.5 "The FPTM results train for 1000 epochs" should be restricted to the 2 and 20 clause results. PARTIAL MISMATCH (minor), pending arXiv full text.
  - Fairness note in the author's favour: the published FPTM figures appear to be selected on the test set over epochs, while RvFTM selects the epoch on a validation split. The paper may state that the published numbers use the protocol of their source.

## Source 2: FPTM paper, arXiv:2508.08350 (abs page and PDF)
- Abstract: FMNIST 92.18% (2 clauses), 93.19% (20 clauses), 94.68% (8000 clauses); Composite TM 93.00% (8000 clauses). VERDICT: paper's numbers CORRECT.
- PDF: clauses are per class (tiny 2, small 20, big 8000); 1000 epochs per configuration; augmentation (flips, small rotations, zoom) only for the 8000 clause model; booleanization with fixed convolutional edge detection kernels thresholded by histogram. VERDICT: Sec 2.1 and Table 9 statements CORRECT. My earlier "partial mismatch" on 1000 epochs for the 8000 clause model is WITHDRAWN: the FPTM paper states 1000 epochs per configuration (the code comment reports the peak at about 50 epochs, a detail the paper need not mention).
- FPTM paper defines L as an upper bound enforced in Type Ia ("fewer than L"); code uses <= L. RvFTM paper follows the code ("at most L"). CORRECT relative to the implementation used; optionally note the off by one.
- FPTM paper: Type Ia deterministic, Type Ib only randomness with per automaton probability about 1/S. RvFTM description (2 round(d/S) random automata) is the implementation equivalent. CORRECT.
- FPTM paper does not state whether 92.18/93.19 are peak or mean values; the reference script tracks test accuracy per epoch. Suggest RvFTM paper add "as reported in [16]" and avoid implying a matched protocol.

## Source 3: CTM, arXiv:1905.09688 (abs page)
- Reports FMNIST 91.5% PEAK (also MNIST 99.4%, KMNIST 96.31%). VERDICT: paper's "peak accuracy of 91.5%" CORRECT.

## Source 4: CoTM, arXiv:2108.07594 (abs + PDF)
- Table 3 (FMNIST, convolutional): Coalesced 86.79% at 50 clauses/class, 91.18% at 8K clauses/class; these are MEANS over 10 runs and the last 25 epochs. VERDICT: numbers CORRECT.
- Caveat 1: the CoTM abstract states "71.99% to 89.66% on Fashion-MNIST with 50 clauses per class"; those values sit in the KMNIST table of the same paper. The RvFTM paper correctly uses the Table 3 values. Recommend citing "Table 3 of [14]" so readers who check the abstract are not confused.
- Caveat 2: CoTM Table 5 also reports a larger convolutional CoTM (64,000 clauses) at 91.83% mean and 92.0% peak on FMNIST. Table 9 omits it. Not an error, but the strongest CoTM figure is missing; add it or state that Table 9 lists a selection.
- Caveat 3: Table 9 mixes peak (CTM 91.5) and mean (CoTM) values without saying so. Add a "Reported as" column (peak, mean, best test epoch).
- Arithmetic check Sec 6.5: 89.80 - 86.79 = 3.01 (paper 3.0%) OK; range 91.18 - 89.80 = 1.38 to 94.68 - 89.80 = 4.88 (paper 1.4% to 4.9%) OK.

## Source 5: Drop Clause, arXiv:2105.14506v2 (PDF)
- Table 5/6/7: CTM with drop clause (p = 0.25, 8000 clauses, T = 6400, s = 5) reaches 92.5% on FMNIST; Sec 3.2 calls it peak accuracy (+-0.25%, 100 runs). VERDICT: "92.5% on Fashion-MNIST with a CTM" CORRECT. AAAI 2023 version could not be opened (bot protection); numbers assumed unchanged. Suggest Table 9 add "8000 clauses, peak".

## Source 6: TM Composites, arXiv:2309.04801 (abs + PDF)
- Table 2: full composite (10x10 adaptive Gaussian thresholding + 3x3 and 4x4 color thermometers + HOG) 93.0% on FMNIST after 100 epochs; members use 8K clauses per class. Transforms named in the paper match. VERDICT: CORRECT. Suggest Table 9 add "4 x 8000 clauses per class, 100 epochs" so readers see the scale.

## Source 7: CSC-TM, IJCAI 2023 (proceedings page) and arXiv:2301.08190
- Abstract: soft constraint; "as soon as a clause includes more literals than the constraint allows, it starts expelling literals"; "maintains accuracy with up to 80 times fewer literals". Pages 3395-3403, DOI 10.24963/ijcai.2023/378. VERDICT: Sec 2.1 statement and ref [47] CORRECT.
- PDF: only Type I feedback changes; once oversized, only Exclude actions are reinforced. VERDICT: Sec 3.3 statement "condition the first feedback type on the clause length ... start to exclude literals" CORRECT.

## Source 8: Tunheim et al., 65 nm chip, arXiv:2501.19347 (abs)
- Convolutional coalesced TM, 28x28 booleanized images, 10 classes, 65 nm low leakage CMOS, 8.6 nJ per classification; accuracy 97.42% MNIST, 84.54% FMNIST, 82.55% KMNIST. VERDICT: paper's "A 65 nm chip classifies MNIST images with a coalesced TM at 8.6 nJ per image" CORRECT but INCOMPLETE. The chip also reports 84.54% on Fashion-MNIST; this is the only silicon TM result on the paper's flagship dataset and is directly relevant to Table 9 and to the edge memory story (RvFTM 89.80%). Recommend adding it to Sec 2.1 and Table 9. Journal metadata (TCSI 73(2) 2026, pp. 1107-1120) not independently confirmed here.

## Source 9: Convergence papers
- [28] ICLR 2026 (mlanthology): Zhang, Jiao, Granmo, "Convergence Analysis of Tsetlin Machines Under Noise-Free and Noisy Training Conditions: From 2 Bits to k Bits". Proves almost sure convergence for 2 bit AND and OR (noise free), generalises to k bits; under noise, MISLABELLED samples PREVENT exact convergence (still efficient learning), irrelevant variables do not prevent convergence. Title and authors CORRECT. VERDICT: statement "proves convergence ... also with noisy training data" is SLIGHTLY OVERSTATED. Fix: "...and for k bit operators. With mislabelled training data, the TM learns efficiently but does not converge exactly [28]." (Note ICLR virtual site lists a variant title "...for Basic Boolean Operators..."; mlanthology uses the cited title.)
- [27] XOR: TPAMI 45(5) 6072-6085 (UiA Brage record; Brage lists 2022 early access). CORRECT.
- [26] IDENTITY/NOT: TPAMI 44(10) 6345-6359; consistent with prior knowledge; not re-fetched.
- Prior TM statement "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators [26, 27]" CORRECT (XOR result is noise free only; fine).

## Source 10: Lopez-Ortiz et al., Sensors 24(11) 3640, 2024 (PMC11175351)
- Table 4: MRESN 20 x 1000 units 89.13 +- 0.09%; single ESN 20,000 units 88.70 +- 0.10% on FMNIST. VERDICT: CORRECT (Sec 2.2 and Table 9).

## Source 11: REDRESS (OpenAlex record, DOI 10.1109/TPAMI.2023.3268415)
- TPAMI 45(9) 11152-11168, 2023; authors Maheshwari, Rahman, Shafik, Yakovlev, Rafiev, Jiao, Granmo. VERDICT: ref [11] metadata CORRECT; description (compresses include decisions, inference in compressed domain on MCUs) consistent with the paper's title and known content.

## Source 12: other Sec 2.1 references
- [30] Elmisadr, Belaid, Yazidi, Frontiers in AI 8 (2025) 1377944: Stochastic Point Location and Asymmetric Steps on TAs. VERDICT: CORRECT.
- [46] arXiv 2607.20124: Rudin, Keren, Yemini, Fish; ensemble of TMs, consensus inference. CORRECT (title, author order, description).
- [71] arXiv 2511.09527: Lan, Shafik, Yakovlev; time domain TM inference. CORRECT.
- [72] arXiv 2603.24186: Duan, Sartori, Shafik, Yakovlev; TsetlinWiSARD trains weightless NNs with TAs on FPGA. CORRECT.
- [29] TRIPOD (IJSS, DOI 10.1080/00207721.2026.2674268) and [32] Kundu et al. review (IEEE IoT J 13(10)): publisher pages failed to load in this session; the project's earlier verification table (review/reference_verification.md) lists both as confirmed. Not independently re-verified by R4.
- [36]-[40], [17] descriptions (parallel GPU training, clause indexing, absorbing states, active literals, SSL thresholds, GraphTM) agree with the titles and my knowledge of these works. No mismatch found.

## Internal consistency check (Table 3 recomputed from the printed values)
- Means, Friedman p = 7.3e-23, RvFTM > 5 baseline TMs on 17 with 1 tie (exceptions: Carbon, Malaria, Weather tie with CoTMR), RvFTM/RvFTM-H best of 7 TMs on 19 (exception Malaria), best of 9 on 11, mean gains 7.44 / 4.48 / 6.55 / 15.53 / 3.11 / 1.13 / -0.34: ALL REPRODUCE.
- Mean rank RvFTM-H = 2.275: Table 3 prints 2.28, text prints 2.27. Use one value (2.28).
- Memory arithmetic spot checks: MR = 21.5 KB, Mtheta = 18.4 KB, total 39.9 KB (32x32x3) OK; FMNIST RvFTM 2*48,563 + 2*2000 B + 28.75 KB reservoir = 127.5 KB (table 128) OK; FMNIST TM dense 1,531 KB, TMR 1,716 KB, CoTM 1,609 KB OK; 8 bit reservoir 10.0 KB OK.

## Fairness of TM baselines (code: src/tm_run.py, tm_run2.py; TMU 0.7.1 installed; logs/BC_*.csv, logs/E_*.csv)
- TMU TMClassifier/TMCoalescedClassifier are constructed with (clauses, T, s, platform='CPU') only. Defaults therefore apply: weighted_clauses=False, max_included_literals=None, patch_dim=None, boost_true_positive_feedback=1, type_iii_feedback=False, clause_drop_p=0.
  - Consequence 1: TMU already offers a literal budget (max_included_literals, the CSC-TM mechanism [47]). The vanilla TM and CoTM baselines ran WITHOUT it, while the FPTM ran with L = 16. The sparse memory comparison of Table 8 therefore compares a budgeted FPTM with unbudgeted TMs. A run of TMR/CoTMR with max_included_literals = 16 (or 32) is the matched control for the memory claim.
  - Consequence 2: TMU offers convolution (patch_dim) in the same library. No convolutional TM/CoTM appears in the 20 dataset study, although convolution is the standard TM configuration for images and is not a trained feature extractor (so it fits the paper's own scope statement). Published convolutional TMs beat RvFTM on FMNIST by 1.4% to 4.9% (Table 9). This is the main TM-side gap.
- Epoch budget: 15 epochs (8 on Fruits-360) for every TM. Per-epoch logs show that validation accuracy is still rising at epoch 13 to 15 for many runs of ALL models: CoTMR best epoch 13-15 on Pavement, Pets, Sign digits, Weather, HAM10000, Face mask; TMR(2n) best epoch 15 on Animals, Brain MRI, EuroSAT, FER-2013; RvFTM best epoch 15 on Animals, Brain MRI, Crack, GTSRB, HAM10000, Intel, PlantVillage. The cap is symmetric, so it does not favour RvFTM by itself, but all reported accuracies are budget limited. TM literature uses 100 to 1000 epochs. The paper should state that the comparison is at a fixed 15 epoch budget and show validation curves (or run the 10 fastest datasets to 50 epochs for RvFTM, TMR and CoTMR).
- Hyperparameter effort: the reservoir and FPTM settings were selected on FMNIST validation with RvFTM in the loop (Table S5). The TM and CoTM settings (T = 25/50, s = 10; CoTM 2000 clauses, T = 2000, s = 10) carry no reported search. Request an equal small grid (T, s) for TMR and CoTMR on FMNIST validation, as for RvFTM.
- Clause budget: equal clauses per class favours the FPTM, whose documented advantage is fewer clauses. The doubled budget (Table 8) helps but 2n = 200 is still small for a vanilla TM on 4704 bits; a memory matched comparison (TMR at the clause count that gives RvFTM's sparse memory) is more informative.
- Class update rule: the FPTM updates ALL non-target classes per sample; TMU updates one sampled negative class. This favours FPTM per epoch at high K and should be stated (it also explains part of the training time gap).
- Implementation and timing: FPTM runs multi-threaded Julia (Hogwild style), TMU runs on CPU in Python/C. The statement "CoTM training takes 6.1x the RvFTM training time" compares implementations, not algorithms. Qualify it.
- Memory accounting: Table 6 and Fig. 3 use the dense TMU format (2d bits per clause) for TM/CoTM and the sparse format for FPTM models. Dense format inflates TM memory 4x to 43x relative to their own sparse size in Table 8 (FMNIST TMR 2n: 750 vs 3,404 KB; CUB: 1,069 vs 45,748 KB). Table 8 gives the sparse format and shows the gap shrinks to 1.5x (TMR) and 1.4x (CoTMR) geometric mean, with the doubled budget TMR smaller than RvFTM on 6 datasets (Magnetic tile, Sign digits, Oxford Pet, CUB birds, Carbon defects, HAM10000; CUB: 1,069 KB vs 14,842 KB) and CoTMR smaller on 2 (Magnetic tile, CUB birds). Recommend making the sparse format the primary format in Table 6 and Fig. 3, and moving dense to the supplement. CoTM weights are counted as 32 bit; 8 or 16 bit integers suffice (Table 7 partly addresses this).
- Validation leakage acknowledged by the paper (GTSRB tracks, Fruits-360 sequences): RvFTM validation reaches 0.989 on GTSRB and 1.000 on Fruits-360, so epoch selection is uninformative there; affects all models equally.

## Source 13: related work search (generic terms only)
- Search "Tsetlin machine reservoir computing echo state network": no prior TM + reservoir work found.
- Found: Halenka et al., "Exploring Effects of Hyperdimensional Vectors for Tsetlin Machines", arXiv:2406.02648 (2024). It encodes image patches with RANDOM sparse binary hypervectors (binding by cyclic shift, bundling by OR) as TM input; MNIST 98.13% vs 97.2% vanilla TM. This is the closest prior work on a fixed random input transform for TMs and is NOT cited. Recommend citing in Sec 2.1/2.4 and stating the difference (recurrent reservoir dynamics and pooling vs random symbolic encoding).
- Novelty verdict: the combination (fixed ESN reservoir + quartile thermometer + FPTM) appears new. Each component is known. The contribution is an empirical systems study, not a new learning mechanism.

## Assessment item 3: FPTM readout description
VERDICT: CORRECT in all checked details (Eq. 3, empty clause = LF, feedback probabilities, all-class update, Type I with L gating and deterministic steps, Type Ib random exclusion with s = round(d/S), Type II, 256 states, initialisation at include_limit - 1, clauses can exceed L). Requested clarifications: (a) symbol clash L (set) vs L (budget); (b) state that Type I steps are deterministic and that FPTM updates all non-target classes, unlike vanilla TM; (c) relate S to the vanilla s (per automaton forgetting probability about 1/S, so S = 200 is far more specific than s = 10 for TMR); (d) include_limit 200 differs from the reference examples (230) and default (128); (e) "up to a tolerance LF" in Sec 2.1 is loose: the vote starts at min(|L|, LF) and the clause fails after that many mismatches.

## Assessment item 4: novelty and significance for KBS
- Positive: broad 20 dataset study, consistent protocol, honest memory accounting with formulas, statistics with Holm correction, code release, clear finding that a fixed random reservoir lifts all three TM types (TM +4.5%, CoTM +6.5%, FPTM +7.4%).
- Concern A (KBS fit): KBS and TM readers value interpretable clauses. Clauses over quartiles of random reservoir states are not human interpretable. The paper never discusses interpretability. It should state this trade off explicitly (efficiency and logic inference retained, human readability lost) or show what the clauses capture (e.g., back project included literals to receptive fields).
- Concern B (inference is not multiplication free): the reservoir costs about 4.3 M MAC per image and dominates digital inference (0.53 to 1.00 ms vs 12.7 us readout). The TM selling point (no multiplications) holds only with a physical front end, which is future work. Keep the claim tied to the front end scenario.
- Concern C (missing controls): no ablation of the recurrence (W = 0, i.e. random filters plus pooling only), and no comparison with the deterministic edge kernel booleanization of the FPTM paper, which reaches 92.18% with 2 clauses per class on FMNIST, above RvFTM at 200 clauses. Without these, the claim that the reservoir (rather than any fixed local filter bank) is the effective ingredient is not established.

## Major issues (with fixes)
M1. No convolutional TM baseline on the 20 datasets. Fix: run TMU convolutional CoTM (patch_dim, e.g. 10x10 on 32x32, thermometer pixels, position literals) with 15 epochs on all datasets or at least the 10 fastest; report accuracy and sparse memory. Discuss Table 9 where convolutional TMs exceed RvFTM on FMNIST.
M2. Missing ablations of the input transform. Fix: (i) reservoir without recurrence (W = 0, same filters, same pooling and thermometer); (ii) FPTM on the FPTM paper's edge kernel booleanization at 15 epochs on FMNIST (and ideally the 32x32 datasets). Report both in Table 3 or a new table.
M3. Unequal training effort and budgets. Fix: equal small (T, s) grid for TMR and CoTMR on FMNIST validation; enable TMU max_included_literals = L for a budget matched TM control; give a memory matched comparison; show validation curves (all models still improve at epoch 13-15 on many datasets) or extend to 50 epochs on the 10 fastest datasets.
M4. Memory presentation. Fix: make the sparse format the primary one for every TM in Table 6 and Fig. 3; move dense to the supplement; use integer (8 or 16 bit) CoTM weights; state that in sparse format the doubled budget TMR is smaller than RvFTM on 6 datasets and CoTMR on 2 and explain the FPTM clause growth on CUB, Magnetic tile and HAM10000 (Type II feedback is not bounded by L).
M5. Interpretability and KBS positioning. Fix: add a short paragraph on what the clauses represent and on the loss of human readability, or an example of clause back projection.

## Minor issues
m1. Table 9: add a "Reported as" column (peak / mean / best test epoch) and the clause scale for each entry (CTM drop clause 8000; Composite 4 x 8000; CoTM Table 3 values are means over 10 runs and the last 25 epochs). Add the larger convolutional CoTM of [14] (64,000 clauses, 91.83% mean, 92.0% peak) and the 65 nm chip's 84.54% FMNIST [12].
m2. Cite "Table 3 of [14]" because the CoTM abstract attributes 89.66% (50 clauses) to FMNIST while the table gives it for KMNIST.
m3. [28] wording: noisy labels prevent exact convergence; rephrase "also with noisy training data".
m4. Sec 2.1 [12]: say the chip also reports FMNIST and KMNIST, not only MNIST.
m5. Mean rank of RvFTM-H: 2.27 (text) vs 2.28 (Table 3).
m6. Cite Halenka et al. (arXiv:2406.02648) on random hyperdimensional booleanization for TMs.
m7. Training time ratio (6.1x) compares a multithreaded Julia implementation with TMU on CPU; qualify.
m8. Seed repeats cover FPTM models and linear readouts only; add TMR and CoTMR seeds on the same 10 datasets.
m9. Equivalence test margin (2%) should be justified a priori.
m10. CUB birds (3.75%) and Oxford Pet (12%) at 32x32 are near floor for all models; consider moving them to the supplement or reporting results with and without them.
m11. The FPTM paper uses "fewer than L" while the code uses "at most L"; note that the paper follows the implementation.

## Recommendation
Major revision. The TM background is accurate (no fabricated or misquoted numbers found; one overstatement on [28], one incomplete description of [12]), and the FPTM readout is described correctly. The weak points are on the TM baseline side: no convolutional TM, no literal budget for the TMU baselines, no tuning or convergence evidence for baselines, and no recurrence or edge kernel ablation. These are addressable with runs on the existing pipeline.
