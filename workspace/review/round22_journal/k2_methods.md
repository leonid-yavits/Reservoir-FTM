# k2_methods review log
## Check 1: read paper, supp, cover (done)
- Baselines: FPTM pixels, TM/TMR, CoTM/CoTMR (TMU, fixed hparams, no tuning), RidgeS, LogRegR (val-tuned reg). Seed-1-only: conv CoTM, Sobel-edge FPTM.
- Reservoir config + (F,k,p) tuned on F-MNIST val with FPTM readout -> tuning favors RvFTM over TMR/CoTMR/linear readouts.
- TMU baselines: negative feedback to one random class vs FPTM all classes; equal epochs != equal updates.
- CoTM fixed 2000 clauses for all K; FPTM 100*K -> clause budgets unmatched.
- Edge+pixel FPTM (seed 1): RvFTM +1.1%, p=0.091 n.s.; Edge beats RvFTM on GTSRB by ~11%.
- No ablation of recurrence (non-recurrent random filters screened only on F-MNIST, S5).
## Check 2: recomputed Table 3 stats (done)
- Means, ranks, win counts, Wilcoxon p values reproduce (FPTM mean rank 5.72 vs reported 5.73, rounding only). Claim "RvFTM alone best of 5 baseline TMs on 16" reproduces.
- RvFTM vs LogRegR and CoTMR remain significant (uncorrected) after dropping F-MNIST, CUB, Oxford Pet.
- S7 has no std for TM, TMR, CoTM. Conv CoTM and edge baselines seed 1 only, untuned.

# FINAL REVIEW (k2_methods: ML methods and experiments)

## Summary
The manuscript proposes RvFTM: a fixed, column-scanned, locally connected echo state reservoir, quartile thermometer booleanization and an FPTM readout. It is evaluated on 20 datasets against five TM baselines and two linear readouts, with 3 seeds, Friedman/Wilcoxon/Holm statistics and a model memory metric. The reported statistics reproduce from Table 3, but the comparison protocol favors the proposed model in tuning, budget and training signal, and the key component (recurrence) is not ablated.

## Major issues
1. Asymmetric tuning (Sec. 5.3, Supp. S2, S5). The reservoir (F, k, p, rho, a, g) was selected with the FPTM readout on Fashion-MNIST validation. FPTM hyperparameters come from a reference configuration. The vanilla TM and CoTM use untuned values (T=25, s=10; T=2000, s=10) with no justification. The linear readouts receive validation tuning, the TM baselines receive none. Fix: give TM/TMR and CoTM/CoTMR the same per-dataset (or at least Fashion-MNIST validation) search over T, s and clause count that RvFTM effectively received, and report the grid.
2. Unmatched clause budgets (Sec. 5.3, Table 3, Table 5). FPTM uses 100K clauses (19,900 on CUB, 200 on binary sets); CoTM always uses 2000 shared clauses. Budgets differ by up to 10x in both directions, so "most accurate TM" mixes capacity with method. Fix: report accuracy versus clause count (or versus model memory) curves for RvFTM, TMR and CoTMR on a representative subset, or match total clauses per dataset.
3. Unequal training signal (Sec. 5.3). TMU gives negative feedback to one random class per sample, FPTM to all K-1 classes. Equal epochs therefore give the FPTM up to (K-1)x more feedback events. Fix: add learning curves, run TMU baselines to convergence (or with matched update counts / wall clock), and state convergence for every model. 100 epochs is also 10x fewer than the FPTM reference results (Table 8).
4. No ablation of the reservoir components (Sec. 3.1, S5). Recurrence, pooling size, quartile thresholds versus fixed thresholds, and the 3-bit code are motivated in words only. The non-recurrent random filter front end was tested only on Fashion-MNIST at 15 epochs. Fix: on all 20 datasets (3 seeds), ablate (a) recurrence off (W=0, same random filters and pooling), (b) random versus fixed edge filters with the same pooling and thresholds, (c) number of thermometer bits. Without (a), the claim that the echo state reservoir, rather than random local filters plus pooling, drives the gain is unsupported.
5. Strong deterministic baseline nearly matches RvFTM (Sec. 6.1, Table S9). The Sobel edge + pixel FPTM is within 1.1% of RvFTM (p=0.091, not significant) and is evaluated with seed 1 only and untuned. Edge bits alone exceed RvFTM by about 11% on GTSRB. Fix: run edge, edge+pixel and the convolutional CoTM with 3 seeds, include them in Table 3, the Friedman test and the Holm family, and revise the abstract and conclusion claims accordingly.
6. Missing non-TM compact baselines (Sec. 2.3, 6.3). The motivation is MCU-class memory, yet no compact CNN or binarized network at comparable memory (e.g. 64 to 128 KB) is reported, and no logistic regression on real-valued states. Fix: add a small CNN/BNN trained at matched memory and LogReg on states, so the reader can place RvFTM on the accuracy versus memory front beyond TMs.
7. Statistical reporting (Sec. 5.4, 6.1). Holm correction covers only seven RvFTM comparisons, while many other claims use uncorrected Wilcoxon p values (conv CoTM, edge models, TMR vs TM, macro-F1). Fashion-MNIST, used for reservoir selection, stays in the test family. Fix: define one test family per claim, apply Holm (or Friedman with Nemenyi and a critical difference diagram) throughout, and repeat the main tests with Fashion-MNIST excluded. Report seed standard deviations for all nine models (Table S7 omits TM, TMR, CoTM) and the run-to-run variance at a fixed seed caused by lock-free updates.

## Minor issues
1. Table 2 / Sec. 5.1: GTSRB and Fruits-360 validation images come from the same tracks/sequences as training, so epoch selection uses near-duplicate data. Use track-disjoint validation or state the effect.
2. Table 3: CUB birds (3.9%) and Oxford-IIIT Pet (12.8%) are near chance at 32x32 and add noise to win counts. Report results with and without them.
3. Table 3 mean rank: recomputation gives FPTM 5.72 versus reported 5.73; check rounding.
4. Supp. S2: the LogRegR iteration cap (300) may stop before convergence; report convergence warnings.
5. Table 5: dense TMU format inflates TM/CoTM memory; Fig. 3 should plot the sparse format for all TMs so the Pareto claim compares like with like.
6. Sec. 6.3 timing: the FPTM epoch speedup partly follows from fewer input bits (4704 vs 6144); state this.

## Questions
1. How sensitive is RvFTM to rho, a and g on datasets other than Fashion-MNIST? A per-dataset sensitivity plot would support "one configuration serves all".
2. What accuracy does RvFTM reach with 1000 epochs, as in the FPTM reference?
3. Why does the edge FPTM dominate on GTSRB and Magnetic tile, and does RvFTM-H with edge bits help?
4. Is the RvFTM gain over TMR due to the FPTM fuzzy clause evaluation, to the literal budget L, or to all-class feedback?

## Scores
Novelty 3; Soundness 3; Evaluation 2; Clarity 4; Relevance 4.

## Recommendation
Major revision. Confidence 4.
