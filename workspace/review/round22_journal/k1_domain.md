# k1_domain review log (domain: TM, reservoir computing, efficient image classification)

## Check 1: read paper, supp, cover (done)
- Pipeline: fixed local leaky ESN (column scan) + 4x4 pooling + 3-bit quartile thermometer + FPTM readout; 20 datasets at 32x32.
- Initial concerns: (a) no non-recurrent random-filter ablation (W=0) although S5 used such a front end; (b) no tiny CNN/BNN baselines despite memory-efficiency claim; (c) baselines (vanilla TM 100 clauses/class, TMU one-negative-class feedback) weak/untuned; reservoir config selected with FPTM readout; (d) interpretability (KBS fit) not addressed; random-state literals are not human readable; (e) 8-bit reservoir: bit flip rate reported, accuracy impact not reported; (f) very low absolute accuracy on CUB (3.9%), Oxford Pet (12.8%): these datasets are not solved at 32x32; (g) edge+pixel FPTM vs RvFTM not significant (p=0.091/0.097), single seed.

## Check 2: prior-work search (generic terms only)
- "Tsetlin machine reservoir computing", "TM pretrained CNN features", "TM random projection thermometer", "binarized reservoir states logic readout": no prior TM + reservoir combination found. Novelty of the combination appears genuine but incremental (known ESN-style random conv front end + published FPTM readout, unmodified).
- Uncited relevant prior art: Boolean/cellular-automata reservoirs (Yilmaz, arXiv:1410.0162, 2014; Morán et al. / ReCA hardware, arXiv:1806.04932; non-uniform binary CA reservoirs, arXiv:1702.03812). These produce binary reservoir states, directly relevant to "booleanized reservoir + non-linear readout".
- Recurrent Tsetlin Machine line exists (e.g., arXiv:2609.06133 builds on RTM); not essential but could be noted if the paper argues about recurrence with TMs.

## Check 3: reference spot checks
- [28] Zhang, Jiao, Granmo, ICLR 2026: VERIFIED (iclr.cc / mlanthology).
- [104] López-Ortiz et al., Sensors 24(11) 3640, 2024: VERIFIED; 88.70 (1x20,000) and 89.13 (20x1000) match Table 4 of that paper (note: that table reproduces the authors' earlier study).
- [12] Tunheim et al., arXiv 2501.19347, DOI 10.1109/TCSI.2025.3586698: 84.54% Fashion-MNIST, 8.6 nJ, convolutional CoTM, 128 clauses: VERIFIED (abstract). Volume/pages 73(2) 1107-1120 not checked.
- [16] Hnilov FPTM arXiv 2508.08350: 92.18/93.19/94.68 VERIFIED (abstract); per-class and epoch details not visible in abstract, not verified.
- [29] TRIPOD, Int. J. Systems Science, in press 2026: COULD NOT VERIFY by search.
- [32] Kundu et al., IEEE IoT J 13(10) 2026: COULD NOT VERIFY by search.

## Check 4: internal consistency
- Abstract "16 of 20 vs five baseline TMs": consistent with Table 3 (CoTMR beats RvFTM on Fruits-360, Sign digits, CUB, Carbon defects).
- RvFTM vs CoTMR 16 datasets / 2.7%: consistent.
- Seed claim (Oxford-IIIT Pet exception): consistent with Table S7.
- Abstract/conclusion omit that real-valued readouts (RidgeS/LogRegR) beat RvFTM on 6-7 datasets (Fruits-360, Magnetic tile, Sign digits, Malaria, GTSRB, CUB, Oxford Pet, Weather, HAM10000).

## FINAL REVIEW (k1_domain)

**Summary.** The manuscript puts a fixed, locally connected leaky echo state network in front of a Fuzzy-Pattern Tsetlin Machine. The ESN scans each image column by column, its states are pooled 4x4 and coded with a 3-bit quartile thermometer, and only the FPTM is trained. On 20 datasets at 32x32, the reservoir improves all three TM types. RvFTM beats the five TM baselines on 16 datasets and beats logistic regression on the same bits by 1.2%. The study is careful and statistically well reported. However, the novelty is incremental: an unmodified published readout is placed behind a standard random feature extractor. The memory efficiency claim is also not tested against trained compact image classifiers.

**Major issues**
1. Recurrence ablation is missing (Sec. 3.1, Sec. 6). The paper frames the front end as a reservoir. Yet the states decay to about 10% after 14 columns, and Supp. S5 already used a non-recurrent random filter front end. Required: report RvFTM with W = 0 (random zero-mean filters, tanh, the same pooling and thermometer) on all 20 datasets with three seeds. Also report one column-scan direction change. Without this, the "reservoir" contribution cannot be separated from random convolution plus pooling (Jarrett et al. [106], Saxe et al. [112]).
2. RvFTM is not significantly better than a fixed deterministic front end (Sec. 6.1, Table S9). FPTM on edge plus pixel bits gives 71.38%, against RvFTM at 72.44% and RvFTM-H at 73.50%. Neither difference is significant (p = 0.091 and 0.097, uncorrected), and only seed 1 was run. Required: three seeds for the edge, edge+pixel and convolutional CoTM baselines, and their inclusion in the Holm family. The Discussion's first observation must then be qualified to match.
3. There are no trained compact classifiers as baselines (Sec. 2.3, Sec. 6.3). The title and abstract claim memory efficient image classification and cite MCUNet and BNNs, but every baseline uses a fixed or absent feature extractor. Required: a small CNN and a BNN (or an MCUNet-class model) under the same 128 KB model memory budget on all 20 datasets, so that readers can judge the accuracy cost. Absolute accuracies are low on several tasks: CUB 3.9%, Oxford-IIIT Pet 12.8%, FER-2013 45.5%, Pavement 54.9%. Either justify these datasets or report them separately, because they inflate the "20 datasets" count without solving the task.
4. The baseline TMs are under-provisioned and treated asymmetrically (Sec. 5.3, Table S1). The vanilla TM runs with 100 clauses per class and reaches 73.6% on Fashion-MNIST. The TMU TM and CoTM give negative feedback to one class per sample, while the FPTM gives it to all classes. The FPTM hyperparameters come from an MNIST example. S = 200 is used for both d = 6144 (pixels) and d = 4704 (reservoir), so the effective specificity 2·round(d/S) differs between the encodings. The reservoir configuration was also selected with the FPTM readout (S5), which favours that readout over TMR, CoTMR, RidgeS and LogRegR. Required: a validation-tuned small grid (T, s/S, clauses) per encoding for at least the FPTM-pixel, TMR and CoTMR baselines, on the same budget. Alternatively, state these biases explicitly next to Table 3.
5. Fit to a knowledge-based venue and interpretability are not addressed (Sec. 1, Sec. 6.6, cover letter). The cover letter positions the work as logic based and knowledge oriented. Literals over randomly projected recurrent states are not human readable, so the main advantage of TMs is lost. Required: either show what the clauses encode (for example, by mapping included literals back to receptive fields or pooled regions, with example clauses for one dataset), or drop the knowledge/interpretability framing.
6. The deployment claims are not supported by measurements (Sec. 6.3, Outlook). The reservoir needs 4.2 M MACs and 25,088 tanh evaluations per image and dominates inference time. Only a two-core Xeon was timed, and the optical front end is hypothetical. The 8-bit reservoir study reports a 0.9% bit-flip rate but no accuracy. Required: (a) test accuracy with 8-bit reservoir parameters and fixed-point arithmetic on all datasets; (b) latency or energy on the cited STM32-class MCU, or an operation-count energy estimate against a compact CNN; (c) robustness of accuracy to reservoir noise, if a physical front end is the motivation.

**Minor issues**
1. Sec. 2.2: cite binary and cellular automata reservoirs (Yilmaz, arXiv:1410.0162; Morán et al., arXiv:1806.04932; Nichele and Molund, arXiv:1702.03812). These are the closest prior work on Boolean reservoir states.
2. Abstract and Sec. 7: state that the real-valued readouts are more accurate than RvFTM on several datasets (e.g., GTSRB, Malaria, Magnetic tile, Fruits-360, CUB). The "16 of 20" figure counts TM baselines only.
3. Sec. 1, contributions: "We define a model memory metric" overclaims, because the metric is a byte count of stored parameters. Rephrase it. Remove the statistical-testing bullet as a contribution.
4. Sec. 3.2: the thresholds are fitted to the data per dataset and seed, so "untrained front end" should read "untrained except per-dataset quantile thresholds". The 18.4 KB of thresholds also tie the front end to each task.
5. Sec. 5.1: on GTSRB and Fruits-360, validation images share tracks or sequences with the training images. Epoch selection is therefore optimistic. Use track-disjoint validation, or report the test accuracy at the last epoch as well.
6. Fig. 4: the 20-clause runs use L = 150 and LF = 75, unlike the main configuration. State that the accuracy-versus-literals curves mix hyperparameter settings.
7. Sec. 6.1: the comparisons marked "without correction" (TMR vs TM, convolutional CoTM, edge) should either join a corrected family or carry that label in the Discussion.
8. Table 5 and Fig. 3: the TMU dense format inflates the TM baselines. Make the sparse format the primary comparison, as in Table 7.
9. References [29] (TRIPOD, IJSS, in press) and [32] (Kundu et al., IEEE IoT J 2026) could not be verified by search. Check the DOIs and bibliographic details.
10. Sec. 2.2 / Table 8: the López-Ortiz et al. [104] values are reproduced in that paper from the authors' earlier study. Consider citing the original source.

**Questions**
1. What is the accuracy with W = 0 (no recurrence), and with a row scan instead of a column scan?
2. Why does RvFTM-H stay competitive on CUB (34 MB) and Fruits-360? Does clause growth beyond L (Sec. 3.3) explain the 17 M literals on CUB?
3. How sensitive is the result to the 3-bit quartile code? Was 2-bit or 4-bit tested?
4. Can the per-dataset thresholds be shared across tasks, as the "single front end" outlook claims?

**Scores:** Novelty 2, Soundness 3, Evaluation 3, Clarity 4, Relevance 3.
**Recommendation:** Major revision.
**Confidence:** 4.
