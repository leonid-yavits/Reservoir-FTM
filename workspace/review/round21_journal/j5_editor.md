# j5_editor review log (KBS AE)
- Read COMMON.md and paper lines 1-400 (abstract, intro, related work, method 3.1-3.2).
- Read paper fully (sections 3-7, Tables 3-8). Notes: 20 datasets, all at 32x32; CUB 3.9%, Pet 12.8% (near chance-level utility); no non-TM compact baseline (BNN/MCU CNN) despite edge motivation; "one fixed configuration" selected on F-MNIST only (good). LogReg gap 1.2% (CI 0.3-2.2). Memory claims: LogReg_R smaller than RvFTM with 8-bit params on 19 datasets. Knowledge/interpretability angle (KBS fit) not developed: no rule interpretation shown.
- Read cover letter and supplement S1-S9 headings. Repo checked via WebFetch: public, MIT, src/scripts/DATASETS.md; datasets not included; FPTM is a third-party dependency. Result logs only "on request".

## FINAL REVIEW (Associate Editor, KBS)
Summary: The manuscript trains a Fuzzy-Pattern TM on thermometer-coded states of a fixed, column-scanned echo state reservoir and evaluates it on 20 small (32x32) image datasets. Within the TM family the gains are consistent and statistically supported (+7.1% over FPTM on pixels; +2.7% over CoTM_R). The overall message, a compact logic-based classifier for memory-constrained edge platforms, is not yet established against non-TM compact classifiers, and the knowledge-based angle that motivates submission to KBS is not developed.

Major issues
1. Significance outside the TM family (Sec. 6, Tables 3, 5, 6). The edge motivation (Sec. 1, 2.3) invokes BNNs, MCUNet and MLPerf Tiny, yet no compact non-TM classifier under the same memory budget is evaluated. Fix: add at least one small CNN/BNN baseline trained to <=128 KB (int8) on all 20 datasets, and report accuracy vs. memory on Fig. 3.
2. Advantage over simple readouts is narrow (Sec. 6.1, 6.3). RvFTM exceeds LogReg_R by 1.2% (CI 0.3-2.2%); with 8-bit parameters LogReg_R is smaller than RvFTM on 19/20 datasets and RidgeS is smaller still. FPTM on edge+pixel bits is within 1.1-2.1% (n.s.). The claim "memory efficient" therefore holds mainly versus other TMs. Fix: state the memory claim in that scope in the title/abstract, or show a regime (e.g., memory-matched sweep) where RvFTM dominates the linear readouts.
3. Fit to Knowledge-Based Systems (cover letter, Sec. 6.6). The KBS case rests on "logic based, knowledge oriented" classification, but clauses over random reservoir states carry no human-readable meaning and no rule analysis is given. Fix: either demonstrate knowledge value (e.g., clause-level analysis, mapping literals back to receptive fields, explanation examples) or reposition the contribution explicitly; otherwise a pattern recognition / edge-AI venue is a better fit.
4. Novelty articulation (Sec. 1, 2.2). Fixed random feature extractors with trained readouts (ESN, ELM, random convolutional kernels, [101-113]) and booleanized inputs for TMs are each established. Fix: state precisely what is new beyond the composition (e.g., the column-scanned locally connected reservoir, per-state quartile booleanization) and support it with an ablation isolating each element (recurrence on/off is partly in S5 at 15 epochs only; bring a 100-epoch ablation into the main paper).
5. Baseline fairness (Sec. 5.3, Table S1). FPTM hyperparameters come from an MNIST example and are fixed; vanilla TM/CoTM use TMU defaults with a different negative-feedback scheme; conv. CoTM and edge-filter FPTM use one seed only. Fix: give all TM baselines an equal validation-based tuning budget and run the added baselines with three seeds.
6. Dataset choice at 32x32 (Table 2). CUB (3.9%), Oxford Pet (12.8%) and FER-2013 (45.5%) yield accuracies of little practical meaning at this resolution and add noise to rank statistics. Fix: justify their inclusion or report results with and without them; report chance level per dataset.

Minor issues
- Table 8 mixes peak and validation-selected accuracies across rows; separate them or report both for every entry where available.
- Sec. 6.6 "Outlook: fixed front end": the optical realization is speculative and has no noise/quantization model beyond the 8-bit test; keep it short or support it with a sensitivity analysis to state noise.
- Data availability: result logs "on request"; deposit them with the code for reproducibility. Repo omits datasets; DATASETS.md should give exact preprocessing/split scripts (GTSRB track split, HAM10000 subset IDs).
- GTSRB/Fruits-360 validation splits share tracks/sequences with training (Sec. 5.1); confirm epoch selection is not inflated, or split validation by track.
- Refs [16], [119] (FPTM) are arXiv/software only; the readout's core method is not peer reviewed. Summarize its training rule sufficiently (Sec. 3.3 mostly does) and note its validation status.
- Abstract: numbers are dense; keep two stand-out results.
- Table 5 vs. Sec. 6.3: Fruits-360 1,181 KB (seed 1) vs. 1,017 KB mean; clarify that the MCU fit uses the worst seed.

Questions
1. How does RvFTM compare with an int8 CNN of equal memory on EuroSAT and GTSRB?
2. Does RvFTM's margin over LogReg_R persist when LogReg_R is L1-sparsified to equal memory?
3. What fraction of included literals refer to which pooled regions; is any spatial structure learned?

Scores: Novelty 3, Soundness 3, Evaluation 3, Clarity 4, Relevance 3
Recommendation: Major revision
Confidence: 4
