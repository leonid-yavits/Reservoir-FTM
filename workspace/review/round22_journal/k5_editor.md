# k5_editor log
- Read cover letter: claims 20 datasets, 16/20 best among 5 TM baselines, +7.1% over FPTM pixels, 128 KB on 14/20. Code link present (not opened per rules).
- Read paper main text, tables 3-8, discussion, outlook. Read supp S1-S8 incl. Tables S1-S9.
- Check: edge+pixel FPTM baseline vs RvFTM: +1.1%, p=0.091 (not significant). Flag: reservoir value over trivial fixed filters not established.
- Check: memory, LogRegR 8-bit smaller than RvFTM on 19/20, 1.2% less accurate; FPTM pixels/RidgeS smaller. Title claim "memory efficient" holds only vs other TMs.
- Check: no non-TM edge baseline (tiny CNN/BNN at matched memory). Significance gap.
- Check: Fashion-MNIST RvFTM 90.11 < published FPTM 93.19 (20 clauses). TM baselines (TM 73.6% F-MNIST) look undertuned; TMU negative feedback to one class vs all.
- Check: no ablation of recurrence (W=0) in main results; Supp S5 mentions non-recurrent screening only.
- Check: KBS fit, no interpretability/knowledge analysis of clauses despite cover letter claim.
- Novelty search vs prior reservoir + TM work not run (confidentiality: query would expose the idea).

## FINAL REVIEW (k5_editor, associate editor)

Summary. The manuscript puts a fixed, untrained, locally connected echo state reservoir in front of a Fuzzy-Pattern Tsetlin Machine. The reservoir states are booleanized with a quartile thermometer code. Across 20 downsampled (32x32) image datasets, it reports consistent gains over TMs on pixel bits and over other TMs on the same bits, and a small gain over linear readouts. The experiments are broad and statistically careful. The significance case is weaker than the cover letter suggests: the memory advantage holds only against other TMs, the reservoir is not clearly better than trivial fixed filters, and there is no comparison with standard compact edge classifiers.

Major issues
1. Significance of the reservoir (Sec. 6.1, "FPTM on edge filtered pixels"; Table S9). FPTM on Sobel edge plus pixel bits trails RvFTM by only 1.1% (p = 0.091) and RvFTM-H by 2.1% (p = 0.097). Neither is significant. The central claim, that a random recurrent reservoir is the right front end, is therefore not separated from "any fixed local filter bank plus pooling". Fix: run the edge plus pixel baseline on all three seeds, and add a recurrence ablation (W = 0, same random filters, same pooling and code) on all 20 datasets. Report both in Table 3.
2. Memory efficiency in the title (Sec. 6.3, Tables 5-6, Fig. 3). With 8 bit parameters, LogRegR is smaller than RvFTM on 19 of 20 datasets and only 1.2% less accurate. RidgeS (23 KB) and the FPTM on pixels are also smaller. The memory advantage holds only against other TM types. Fix: either restate the title and abstract claim as memory efficiency relative to TMs, or show a memory and accuracy advantage against non-TM compact classifiers.
3. Missing standard edge baselines (Sec. 2.3, 5.2). The motivation is microcontrollers and MLPerf Tiny, yet no compact CNN or BNN appears, even though small CNNs are the default at 64-256 KB. The restriction to "fixed or absent feature extractors" (Sec. 5.2) is a self-chosen scope. Fix: add at least one small CNN and one BNN at matched model memory (e.g., 128 KB) on all datasets. Alternatively, argue explicitly, in the introduction, why the fixed front end constraint is required (e.g., the optical front end case) and make this the scope from the abstract on.
4. Baseline tuning (Sec. 5.3, Table S1). The FPTM settings come from the reference MNIST configuration, and the reservoir was selected with the FPTM readout. The vanilla TM and CoTM use fixed, untuned T and s. TMU gives negative feedback to one random class, while the FPTM updates all classes. The vanilla TM reaches only 73.6% on Fashion-MNIST, which looks low for a 200 clause per class TM. Fix: tune T and s of TM and CoTM on validation per dataset (or on Fashion-MNIST validation, as was done for the reservoir), or justify with published settings. Report the feedback scheme difference as a controlled factor.
5. Position against the state of the TM art (Sec. 6.5, Table 8). On the only dataset with published TM results, RvFTM (90.11%) is below the published FPTM with 20 clauses per class (93.19%), the TM Composite (93.0%) and the CTM (91.5%). The different epoch budget is noted, but the reader cannot tell whether the reservoir helps at full budget. Fix: run RvFTM with the published FPTM protocol (1000 epochs, 20 clauses) on Fashion-MNIST, and compare at equal budget.
6. Fit to Knowledge-Based Systems (whole paper; cover letter). The cover letter positions the work as a logic based, knowledge oriented classifier. The paper contains no analysis of the learned rules. Clauses over random reservoir states carry no human readable meaning, so the interpretability argument for TMs does not transfer by default. The motivation (edge memory, optical front end) reads as a hardware paper. Fix: add an analysis that makes the knowledge content of the model visible (e.g., clause receptive fields mapped back to image regions, literal statistics per class). Otherwise, state clearly why the contribution is of interest to KBS readers.

Minor issues
7. Abstract and Sec. 7: "most accurate on 16 datasets" refers to the five TM baselines only. RidgeS and LogRegR beat RvFTM on several datasets (e.g., GTSRB, Malaria, Fruits-360, CUB). State the comparison set explicitly in the abstract.
8. Table 3: several datasets have very small test sets (Weather 224, Magnetic tile 267, Carbon defects 300). Report confidence intervals or flag per-dataset differences below the seed standard deviation.
9. Low absolute accuracy on CUB birds (3.9%) and Oxford-IIIT Pet (12.8%) at 32x32. These datasets add little evidence. Either justify their inclusion or move them to the supplement.
10. Sec. 5.1: on GTSRB and Fruits-360 the validation images share tracks and sequences with training images. Epoch selection is therefore optimistic on these two datasets. Use a track-disjoint validation split.
11. Sec. 6.3: the inference time is dominated by the software reservoir on 19 datasets. The edge claim needs an energy or latency estimate for the whole pipeline on an MCU, not only the readout time.
12. Outlook (Sec. 6.6): the optical realization of a column-recurrent, locally connected reservoir with 32 filters is not discussed in terms of feasibility. Keep the outlook short or cite a concrete physical scheme that matches Eq. (1).
13. RvFTM-V (selection between RvFTM and RvFTM-H on validation) is reported as the best mean accuracy. Report it in Table 3 or drop it from the text.
14. Fig. 2: x-axis labels overlap in the extracted text. Check legibility in the final PDF.

Questions
- How does RvFTM compare with random convolutional features (no recurrence) and the same FPTM readout, at equal bit count?
- Why are the thermometer thresholds stored at 32 bits when an 8 bit variant changes only about 1% of bits?
- Was any of the 19 non-Fashion-MNIST datasets inspected during development of the booleanization or readout settings?

Checks not completed: a web search for prior work combining reservoir computing with TM readouts was not run, because the query would expose the unpublished idea under the confidentiality rules. The code repository was not opened, per instructions.

Scores: Novelty 3, Soundness 3, Evaluation 3, Clarity 3, Relevance 3.
Recommendation to the Editor in Chief: Major revision. The study is broad and well executed, but in its current form the main message, a memory efficient classifier for the edge, is not supported against the obvious non-TM alternatives. The reservoir's advantage over simple fixed filters is not significant. Fit to KBS depends on adding a knowledge or rule level analysis.
Confidence: 4
