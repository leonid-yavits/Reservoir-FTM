# Review Round 6: FGCS reviewer perspective (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex (+ supplementary.tex), reviewed as a submission to Future Generation Computer Systems.
Severity scale: Major / Minor / Nit. Locations: section and main.tex line numbers.

## Findings (logged incrementally)

### F1 (Major). Scope fit and systems framing for FGCS
Location: Abstract (l.29), Introduction (l.41-47), Discussion (l.472-476).
Issue: FGCS reviewers expect a systems argument: where the model runs, what fits in which memory tier, how cost scales, and how the partition between a fixed front end and a trained logic back end maps to a platform. The manuscript reads as an ML benchmarking paper. The optical/physical motivation appears only in the Introduction (l.45) and the final two sentences of the Discussion (l.476) and Conclusion (l.481). The abstract has no platform statement at all beyond "memory constrained edge platforms".
Fix (no new experiments): (a) Add a short "System perspective" subsection (in Section 4 or the Discussion) that uses only existing numbers: the partition (fixed reservoir in analog/optical or fixed digital logic; thresholds plus clause lists in digital memory), the per image data volume crossing the partition (4704 reservoir bits = 588 bytes versus 3072 bytes of 8 bit pixels for 32x32x3), and the digital storage that remains when the reservoir is physical (readout + thresholds only; the 9.5 KB of filter weights disappear). (b) Map Table 6 to common microcontroller SRAM tiers (for example 64 KB, 256 KB, 512 KB) and state how many datasets fit per model. Recomputed from mem.json: within 128 KB, RvFTM fits on 13 of 20 sets and LogReg_R on 6. Within 256 KB, RvFTM fits on 16 and LogReg_R on 15. Within 64 KB, RvFTM fits on 9 and LogReg_R on 0. (Note: these counts hold only under the 32 bit precision assumption, see F2.) (c) Add one analytic scaling paragraph from Table 1: linear readout memory grows as K x d, the sparse FPTM readout grows as K x n x (mean literals per clause) and does not depend on d. This is the strongest memory argument and needs no new runs. (d) Rewrite the abstract opening around the platform: "Edge platforms with fixed analog or optical front ends and small digital memories need classifiers whose trained part is compact and logic based."

### F2 (Major). Memory comparison depends on mixed numeric precision; the 1.7x headline does not survive an int8 readout
Location: Section 4 (l.161-185, Table 1), Section 6.3 (l.383), Abstract (l.29), Conclusion (l.481).
Issue: The FPTM stores 16 bit literal indices, while the linear readouts store 32 bit floating point weights (l.163). Edge and TinyML deployments routinely store linear and convolutional weights as int8 (the MLPerf Tiny reference models the paper cites are int8). An FGCS reviewer will redo the arithmetic. Using mem.json: if only the LogReg_R readout weights are stored in 8 bits (reservoir and thresholds unchanged), LogReg_R/RvFTM falls from 1.74x to 0.66x (geometric mean). If the reservoir, thresholds and linear weights are all 8 bit, the ratio is 0.60x. With a physical (optical) reservoir and 8 bit digital storage it is also 0.60x. The headline "1.7x less memory than LogReg_R" is therefore an artifact of the precision assumption. This is the single most exposed claim in the paper.
Fix (compatible with house rules, no new training): (a) State the precision assumption explicitly in Section 4 and in the Table 6 caption, and add an 8 bit column (or a sentence) for the linear readouts, with the 8 bit accuracy obtained by post training quantization of the existing LogReg_R and Ridge_S models (a few minutes of CPU, no retraining). (b) Re-anchor the memory message on what is precision independent: the sparse FPTM readout memory scales with K x n x (literals per clause) and does not depend on the input width d, whereas any linear readout on the bits scales with K x d. Example wording: "The FPTM readout stores only the indices of the included literals. Its memory does not depend on the number of input bits. A linear readout of the same bits stores one weight per bit and class." (c) Remove "1.7x less memory" from the abstract and conclusion unless it is qualified as "with 32 bit linear weights". Replace with the TM-family memory result, which is precision consistent (all TMs in the same sparse 16 bit format, Section 6.4) and with the 7.6% gain over the FPTM.

### F3 (Major). "Statistically indistinguishable" is a null result presented as equivalence, and it rests on a Holm corrected p value
Location: Abstract (l.29), Section 6.1 (l.298), Section 6.3 (l.383), Discussion (l.474), Conclusion (l.481).
Issue: Failure to reject (Wilcoxon over 20 datasets) does not show equivalence. In addition, the cited p=0.82 is Holm corrected (raw p=0.41 in stats.json). Multiplicity correction makes a null claim easier, so using the corrected value to support "indistinguishable" is in the wrong direction. A statistically literate FGCS reviewer will flag both points.
Fix (no new experiments): report the paired mean difference with a confidence interval, which the existing data already give. From image_comparison.csv: mean RvFTM minus LogReg_R = 0.15%, SD = 3.03%, 95% CI [-1.27%, 1.57%] (t, 19 df); 90% CI [-1.02%, 1.33%]. Proposed wording: "RvFTM matches the accuracy of a logistic regression readout of the same reservoir bits. The mean difference is 0.15% (95% confidence interval -1.3% to 1.6%, Wilcoxon p=0.41)." Optionally add a two one sided test with a stated margin (for example 2%), which the CI already passes. Use "matches" or "is on par with" instead of "is statistically indistinguishable from" throughout.

### F4 (Major). Incorrect claim that the FPTM readout, unlike logistic regression, uses no multiplications
Location: Section 6.1, l.298 ("Unlike that readout, the FPTM readout uses no multiplications.").
Issue: LogReg_R reads out binary inputs. A linear readout of a binary vector needs no multiplications either: it accumulates the weights of the active bits. The sentence is therefore technically wrong and an FGCS reviewer will catch it. It also sits uneasily with the deliberate omission of operation counts.
Fix: replace with a claim about storage and arithmetic width, which is correct: "The FPTM readout stores no weights. It evaluates clauses with bit comparisons and small integer counts. The logistic regression readout accumulates one 32 bit weight per active bit and class." Alternatively delete the sentence.

### F5 (Major). Positioning against the strongest TM image front ends; Table 8 works against the paper on its only shared benchmark
Location: Section 2.1 (l.72-76), Section 6.5 (l.443-470, Table 8), Abstract and Conclusion ("most accurate Tsetlin machine on 17 of 20").
Issue: On Fashion-MNIST, the published FPTM with a convolutional booleanization reaches 93.19% with 20 clauses per class and polarity (Table 8), 3.2% above RvFTM with 10x fewer clauses. TM Composites (93.0%) and Drop Clause CTM (92.5%) are also above RvFTM. None of these front ends is run on the 20 sets. The "most accurate TM" claim therefore holds only among TMs on thermometer pixels and on reservoir bits. An FGCS reviewer will read the abstract claim as general and then find the counterexample in Table 8. The "7.6% over the FPTM" is likewise relative to a 2 bit fixed threshold pixel code, not to the published FPTM booleanization.
Fix: (a) Preferred: run the FPTM with its published convolutional booleanization on the 20 sets (same readout settings), or at least on the 10 fast sets. (b) Minimum, no new runs: scope the claim precisely in the abstract, contributions and conclusion. Proposed abstract wording: "Among Tsetlin machines trained on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 of the 20 sets and ties on 2." In Section 6.5 add one factual sentence on why a fixed reservoir front end matters for the target platform, for example: "The reservoir is a fixed, data independent filter bank. It can be realized outside the digital domain, and its output width is set by the filter count and pooling, independent of the readout." Also state the memory of the RvFTM 20 clause model from Fig. 4 (35.9 thousand literals, about 88 KB with the Fashion-MNIST reservoir and thresholds), so the reader can compare model size, not only accuracy.

### F6 (Major). No non TM edge baseline at a matched memory budget
Location: Section 1 (l.41), Section 5.2 (l.229), Section 6.3, Fig. 3.
Issue: The Introduction motivates the work with edge memory budgets and cites MLPerf Tiny and BNNs (l.41), but the evaluation contains no edge classifier outside the TM and linear readout families. An FGCS reviewer will ask how RvFTM compares with a small int8 CNN or a BNN of similar memory (roughly 50 to 300 KB). At 32x32 such networks are usually well above RvFTM on GTSRB, EuroSAT and Fashion-MNIST. The omission is the most likely reason for a "major revision" from an edge computing reviewer.
Fix: (a) Preferred: add one small int8 CNN and one BNN (for example the MLPerf Tiny image classification reference topology, scaled to the RvFTM memory) on the 20 sets, trained with the same splits. (b) Minimum, no new runs: frame the contribution as a classifier whose trained part is logic only and whose front end is fixed and untrained, which is the defining property for a physical front end. State this as the selection criterion for the baselines in Section 5.2: "We compare classifiers whose feature extractor is fixed and untrained, or absent. Trained convolutional feature extractors are outside the scope of this comparison." This is a factual Scope statement, compatible with the house rules.

### F7 (Major for FGCS fit, author decision). The hidden linear reservoir ablation is the strongest platform argument in the package
Location: supplementary.tex l.10-12 and l.200-240 (\ablationfalse), main Discussion l.476.
Issue: The Discussion argues that convolution and pooling are linear and that tanh is a fixed pointwise function, so the reservoir suits optics (l.476). The ablation, currently disabled, shows that removing tanh changes RvFTM accuracy by -0.28% on average over 18 sets (RvFTM-H: -1.01%). A fully linear reservoir followed by a thermometer code is exactly what a passive optical convolution front end plus a digital comparator provides. For an FGCS reviewer this converts the optical argument from a statement into evidence.
Fix: Enable the ablation and add one sentence to the Discussion: "Without the tanh, the reservoir is linear, and RvFTM loses 0.28% accuracy on average over 18 datasets (Supplementary Section S6). The thermometer code then provides the only nonlinearity before the readout." Keep it clearly marked as an ablation. If the authors prefer to reserve the linear reservoir for the follow-up hardware paper, keep it hidden, but then soften l.476 to a statement about fixed filter banks only. Also: the ablation table covers 18 sets (Oxford-IIIT Pet and CUB birds missing); state that, and print "0.00" instead of "-0.00" (Magnetic tile row, l.220).

### F8 (Minor). Model memory omits working memory
Location: Section 4, l.161.
Issue: On a microcontroller, peak RAM for activations often dominates. If the 32x28x28 tanh map is materialized before pooling, it holds 25,088 values (about 98 KB in fp32), larger than most RvFTM models. An FGCS reviewer will ask.
Fix (no new runs): add two sentences: "Model memory excludes working memory. The reservoir can be evaluated one pooling window at a time, so the working memory is bounded by the 1568 pooled states, or by the 4704 bits (588 bytes) after booleanization." Verify that the implementation, or a straightforward one, allows this, and state it factually.

### F9 (Minor). Novelty statement should foreground the systems property that only this work demonstrates
Location: Introduction l.47-55 (contributions).
Issue: Each component exists: random convolutional features (Saxe et al., cited), thermometer coding (cited), and the FPTM, run unmodified from its reference code (l.235). An FGCS reviewer will rate the novelty as a combination plus a broad evaluation unless the paper names the property that the combination delivers. That property is in the data: one fixed reservoir configuration, chosen once on Fashion-MNIST, serves all 20 tasks, and only the digital readout changes per task. For a fabricated physical front end that cannot be retuned, this is the key requirement.
Fix: add to the first contribution bullet: "One fixed reservoir configuration serves all 20 datasets. Only the logic readout is trained per task." Echo it in the abstract and the Discussion. Avoid "connects the two approaches" (l.47) as the novelty claim. A more specific opening is: "This paper trains a logic based readout on the booleanized states of a fixed random convolutional reservoir."

### F10 (Minor). Validation split leaks near duplicates on GTSRB (and likely Fruits-360)
Location: Section 5.1, l.192.
Issue: GTSRB test images are separated by physical track, but the validation split is a random 10% of the training split, so validation images share tracks with training images. The data show the effect: RvFTM GTSRB best validation 99.1% versus test 88.5% (fptm_newimg.csv). Fruits-360 behaves similarly: RvFTM-H reaches 100.00% validation accuracy at epoch 5 with 93.6% test accuracy (results/fruits360.csv), and vanilla TM_R reaches 84.8% validation with 40.1% test. Validation drives epoch selection and the RvFTM_V choice, so selection on these sets is close to uninformative.
Fix: split the GTSRB validation set by track as well (cheap to rerun, the dataset trains in minutes per epoch), or state the split factually: "On GTSRB and Fruits-360 the validation images come from the same tracks or sequences as the training images." The latter is a factual statement, not a limitation.

### F11 (Minor). Linear readout regularization grids hit their edges
Location: Section 5.3 l.233, Supplementary Table S2.
Issue: LogReg_R selects C=0.01, the strongest regularization in the grid, on 11 of 20 sets. Ridge_S selects alpha=0.1, the weakest, on 9 of 20. A reviewer will ask whether the linear baselines are tuned to convergence. 300 iterations for multinomial logistic regression on 4704 features may also not converge on the larger sets.
Fix: extend each grid by one decade at the hit edge (C=0.001, alpha=0.01) and report convergence. This is a CPU minutes rerun. If the selected values move, update Tables 3, 4 and 6.

### F12 (Minor). Macro-F1 missing for the FPTM family on Fashion-MNIST, without a stated reason in the main text
Location: Section 6.1 l.300, Table 4 caption, Supplementary Table S3.
Issue: The main text says "19 datasets with complete macro-F1 data" but does not say why. The supplementary caption says only "n/a". A reviewer will ask.
Fix: recompute macro-F1 from the saved Fashion-MNIST predictions, or rerun the three Fashion-MNIST FPTM models (2 to 4 minutes each on the stated machine, per the fmnist_stage2.csv wall times of 137 s and 234 s). Otherwise state the reason in one factual clause.

### F13 (Minor). Fig. 4 mixes training lengths
Location: Section 6.3 l.394-401, Fig. 4.
Issue: In fmnist_stage2.csv the 20 and 512 clause points use 30 epochs, while the 200 clause points use 15 epochs. Neither the caption nor the text says so.
Fix: add to the caption: "The 20 and 512 clause models train for 30 epochs, the 200 clause models for 15 epochs."

### F14 (Minor). Fig. 3 plots the vanilla TM and the CoTM in the dense format only
Location: Fig. 3 (l.385-390).
Issue: Section 6.4 shows that in the sparse format the TM memories shrink by one to two orders of magnitude (TM_R matched: 1.3x RvFTM; CoTM_R: 1.5x). Fig. 3 still places them at 1 to 3 MB. A systems reviewer will see this as an unfair visual.
Fix: add hollow markers for TM_R and CoTM_R in the sparse format (geometric mean over the sets where Table 7 has values, stated in the caption), or move the sparse comparison into Fig. 3 and keep dense values only in Table 6. If F2 is adopted, add the 8 bit linear readouts as well.

### F15 (Minor). Absolute training and inference timing is measured but not reported
Location: Section 6.3 l.383.
Issue: FGCS readers expect absolute numbers. The paper reports only the 0.77x epoch time ratio. The per run wall times already exist (fptm_newimg.csv, tm_compare.csv, budget_check.csv), and the reservoir pass time is presumably logged.
Fix: add a supplementary table with the training time per model and dataset, and the one time reservoir pass time per dataset, on the stated 2 core Xeon. Report per image CPU inference time for RvFTM and LogReg_R if it is logged. This does not conflict with the decision to omit operation counts.

### F16 (Minor). Fig. 1 label overlap
Location: Fig. 1 (l.114-117).
Issue: The "trained" label under the FPTM block is crossed by the arrow from the pixel thermometer block (visible in main.pdf p.6). The "s" label between pooling and the thermometer block is cramped.
Fix: move the "trained" node to the right of the arrow (for example `below right=0.15cm and -0.2cm of tm`) or route the RvFTM-H arrow into the bottom left corner of the FPTM block. Increase node distance slightly between pooling and thermometer.

### F17 (Minor). Abstract: ambiguity, number of results, and missing platform statement
Location: Abstract, l.29.
Issues: (a) "RvFTM is the most accurate Tsetlin machine on 17 of the 20 sets" counts RvFTM against the baseline TMs only, and the abstract never mentions RvFTM-H, while the body states the result for "RvFTM or RvFTM-H" (l.441). Recomputation confirms that RvFTM alone achieves 17 wins, 2 ties and 1 loss (Malaria cells) against the non RvFTM TMs, so the claim is correct but its comparison set is implicit. (b) The abstract carries four quantitative results. The house style asks for a couple of stand out results. (c) No platform statement (see F1). (d) "statistically indistinguishable" and "1.7x less memory" (see F2, F3).
Proposed abstract (house style, short sentences, no references):
"Edge platforms with fixed front ends and small digital memories need classifiers whose trained part is compact and simple. Tsetlin machines classify data with propositional logic. Their inference consists of logic operations and counting, and their models are sparse and interpretable. This paper presents the Reservoir Fuzzy-Pattern Tsetlin Machine (RvFTM) for image classification. A fixed, untrained random convolutional reservoir maps each image to a feature vector. A thermometer code converts the features to bits. A Fuzzy-Pattern Tsetlin Machine learns the class rules from these bits. One reservoir configuration serves all tasks, and only the logic readout is trained. We evaluate RvFTM on 20 public image classification sets from domains such as crop disease, remote sensing, medical imaging, industrial inspection and traffic signs. Among Tsetlin machines trained on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 sets and ties on 2. It raises the accuracy of the Fuzzy-Pattern Tsetlin Machine on thermometer coded pixels by 7.6% on average. Its accuracy matches that of a logistic regression readout of the same reservoir, and its readout stores no weights."

### F18 (Minor). Background balance for an FGCS readership
Location: Section 2.1 (l.66-68), Section 2.2 (l.80-86).
Issue: Section 2.1 spends a full paragraph on convergence proofs and another on NLP applications (text categorization, sentiment, word embedding, keyword spotting). For FGCS these are less relevant than edge deployment and hardware. Section 2.2 lacks the closest methodological relatives: random convolutional kernels with a linear readout, and single layer random or unsupervised filter banks. There is no paragraph on memory constrained edge inference, although the paper's metric is memory. No FGCS paper is cited.
Fix: condense the convergence and application paragraphs to two sentences each. Add a short "Memory constrained edge inference" paragraph (MLPerf Tiny is already cited, add MCUNet and a TinyML deployment reference). Add the random feature references in F21. Consider citing two or three recent FGCS papers on edge AI or hardware aware learning, after verification, to anchor the venue fit.

### F19 (Minor). Reproducibility of datasets and code
Location: Section 5.1 (l.192, Table 2), Supplementary S1 (l.32), Data availability (l.492).
Issue: Face mask, Pavement types, Animals (6) and Carbon defects have no citation or URL, yet the Data availability statement points to Supplementary S1 for sources. HAM10000 is a 5,008 image subset without a stated selection rule. CUB birds has 199 classes and 9,417 images, which differs from CUB-200-2011 (200 classes, 11,788 images); the distribution is not identified. FGCS reviewers will ask for exact sources. Code is "available on reasonable request".
Fix: give a persistent URL or repository identifier and access date for each uncited set, the HAM10000 subset rule, and the identity of the CUB distribution. Consider stating that the code will be released upon acceptance (author decision).

### F20 (Minor). Seed study excludes the baselines of the key comparison
Location: Section 6.2, l.239 and l.343.
Issue: The three seed study covers only the FPTM family. The paper's central comparison (RvFTM versus LogReg_R on the same reservoir) uses one reservoir draw. LogReg_R is cheap to rerun.
Fix: rerun LogReg_R (and Ridge_S) on the same three reservoir draws for the 10 datasets and add two columns to Table 5. This is minutes of CPU time and strengthens F3.

### F21 (Minor). Missing seminal and closely related references
Location: Section 2.2 (l.84), Section 2.1/Introduction (edge framing), Discussion (l.476, optics).
Suggested additions (existence confirmed by a generic title search; full bibliographic details must still be verified by the authors per their citation policy):
- Dempster, Petitjean, Webb, ROCKET: exceptionally fast and accurate time series classification using random convolutional kernels (arXiv:1910.13051; journal version in Data Mining and Knowledge Discovery, 2020). Closest methodological relative: fixed random convolution kernels plus a trained readout.
- Jarrett, Kavukcuoglu, Ranzato, LeCun, What is the best multi stage architecture for object recognition?, ICCV 2009. Early evidence that random filters with pooling give competitive features.
- Coates, Ng, Lee, An analysis of single layer networks in unsupervised feature learning, AISTATS 2011 (PMLR v15). Single layer filter banks with pooling and a linear readout.
- Lin et al., MCUNet: Tiny deep learning on IoT devices, NeurIPS 2020. Standard reference for memory constrained image classification on microcontrollers.
- Chang, Sitzmann, Dun, Heidrich, Wetzstein, Hybrid optical electronic convolutional neural networks with optimized diffractive optics for image classification, Scientific Reports 2018. Optical convolution front end with an electronic back end, which directly supports l.476.
Also: CTM, CoTM, TM Composites and FPTM are cited as arXiv preprints (references.bib l.9-37). Check for peer reviewed versions and cite those where they exist. The key tunheim2025asic carries year 2026 (l.568-572), a harmless inconsistency.

### F22 (Minor). FGCS submission items
Location: front matter.
Issue: \journal{Results in Engineering} (main.tex l.13, supplementary.tex l.14). FGCS requires Highlights (3 to 5 bullets, at most 85 characters each, including spaces). A graphical abstract is optional.
Fix: change \journal to Future Generation Computer Systems and add Highlights. Suggested highlights (no references, house style):
- A fixed random convolutional reservoir feeds a Fuzzy-Pattern Tsetlin Machine
- One fixed reservoir serves 20 image tasks with a trained logic readout
- Most accurate Tsetlin machine on 17 of 20 sets on the same encodings
- 7.6% higher accuracy than the same machine on thermometer coded pixels
- Readout memory set by included literals, independent of input width
(All five lines are at most 85 characters. Recheck after final edits.)
Note: the heading of the AI declaration in the Elsevier template is "Declaration of generative AI and AI-assisted technologies in the writing process". The statement itself stays exactly as the authors require.

### Nits
- N1. Eq. 2 (l.146) uses c for the clause output, while Eq. 1 (l.129) uses bold c for the reservoir biases. Use another symbol, for example $o$ or $v_j$.
- N2. l.150, "The specificity of the TM equals s=d/S" is hard to parse. Suggest: "The FPTM parameter S corresponds to the TM specificity s = d/S."
- N3. l.72, the definition of accuracy sits in the TM background. Move it to Section 5.4 next to the macro-F1 definition.
- N4. "image sets", "sets" and "datasets" alternate (abstract, l.52, l.192). Use "datasets" throughout.
- N5. l.441 holds about twelve numbers in one paragraph. Split it into an accuracy paragraph and a sparse memory paragraph.
- N6. Optional: a critical difference diagram for the nine models (mean ranks are already computed) is a compact, familiar figure for FGCS readers.
- N7. Rounding: image_comparison.csv and Table 3 differ in the last digit in nine cells (for example Fruits-360 RvFTM-H 93.56 versus 93.57, raw 0.93565). Table 3 rounds half up from raw values and is correct. The disabled ablation table (supplementary l.219) uses 93.56. Harmonize if the ablation is enabled.
- N8. Supplementary Table S4 (literals) is never referenced from the main text. Reference it at l.392.
- N9. All house style checks pass: no mid sentence dashes, no semicolons in text, no "pp", no positioning phrases, no "??" or TBD in either PDF, AI statement exact.

## Spot checks against the data (all passed unless noted)
- Abstract and Section 6.1: 7.6% (stats 7.643), Friedman p 2.5e-23, 13 overall wins, 19 TM wins, RvFTM_V 14 H selections and 71.77%, 7.1% and 15.5% over best CoTM and best TM, 17 of 20 Ridge wins and 4.9%, 14/6 LogReg split and 0.15%, Holm 0.82 (raw 0.41), mean ranks 1.95 / 2.05 / 2.80. All match stats.json.
- Table 1 formulas reproduce mem.json: reservoir 27.875 KB (32x32x3), 16.75 KB (Fashion-MNIST), Ridge_S 48 KB and LogReg_R 152 KB on Fashion-MNIST.
- 1.7x and 0.29x to 2.9x (stats 1.735, 0.294 to 2.930). Table 7 sparse values for Magnetic tile recomputed (64 KB, 127 KB). Matched budget 13.9%, 1.3x, 1.5x match stats.json bc.
- Table 5 seed results and 29 of 30 paired wins, p 2.0e-3 match stats.json and multiseed_fptm.csv.
- Fig. 4 text values (89.70% with 35.9 thousand literals, 89.69% with 120.6 thousand) match fmnist_stage2.csv. Epoch mismatch noted in F13.
- Not verified offline: the published accuracies in Table 8 and l.72-74 (prior rounds flagged them for online verification by the authors).

## Recommendation (as an FGCS reviewer): MAJOR REVISION

The evaluation is broad (20 datasets, nine models, nonparametric statistics, seed study, matched budget check), the text is clean and the numbers match the data. For FGCS the paper falls short on three points. First, the headline memory advantage over logistic regression depends on 32 bit linear weights versus 16 bit literal indices, and it reverses with an int8 readout. Second, the "most accurate TM" claim is scoped implicitly, and Table 8 shows stronger published TM front ends on the one shared benchmark. Third, the systems framing (platform, memory tiers, scaling, physical front end) is thin for this venue. All three can be fixed largely by reframing and by cheap reruns. Without the fixes, an FGCS edge computing reviewer will likely ask for major revision or reject on fit.

### Prioritized required fixes
1. F2: State the numeric precision of every model. Add the 8 bit linear readout memory (post training quantization of the existing models). Re-anchor the memory claim on the precision independent property (sparse readout memory independent of input width d). Drop or qualify "1.7x less memory" in the abstract and conclusion.
2. F3 + F4: Replace "statistically indistinguishable" with "matches", backed by the paired mean difference and 95% CI (0.15%, -1.3% to 1.6%, raw Wilcoxon p=0.41). Delete or correct "the FPTM readout uses no multiplications" (a linear readout of binary inputs also needs none).
3. F5: Scope "most accurate TM" to TMs on the same encodings in the abstract, contributions and conclusion, or run the FPTM with its published booleanization. Report the size of the 20 clause RvFTM model next to Table 8.
4. F1 + F9: Add a short system perspective (partition, data crossing the partition, memory tiers, analytic scaling from Table 1) and make "one fixed reservoir serves all 20 tasks" an explicit contribution.
5. F6: Either add one small int8 CNN or BNN baseline at matched memory, or add a factual Scope sentence defining the baseline set as classifiers with a fixed, untrained feature extractor.
6. F7: Enable the linear reservoir ablation (author decision) to turn the optical realization argument into evidence, or soften l.476.
7. F22 + F17: Switch \journal to FGCS, add Highlights, and adopt the revised abstract.
8. Minor items F8, F10 to F16, F18 to F21, then the nits.
# Review Round 7: FGCS second-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex, supplementary.tex, highlights.tex (revision of round 6).
Data: stats.json, mem.json, /home/claude/rvftm/results/*.csv.
Author decisions honored (not re-requested): LogReg memory claim removed (tables keep 32 bit), linear reservoir ablation stays out, no CNN/BNN baseline (scope sentence), 4 uncited datasets, code on request.
Verdict scale: Resolved / Partially / Not resolved. New issues: Major / Minor / Nit.

## Part 1. Round-6 findings (logged incrementally)

- F1 (systems framing): Resolved. System perspective paragraph (l.488), SRAM tiers 64/128/256 KB (9/13/16, matches stats.json), analytic scaling paragraph (l.191), platform-first abstract opening. One wording issue in the new paragraph, see New-3.
- F2 (precision, 1.7x): Resolved per author decision. Precision stated in Section 4 and Table 6 caption, 8 bit factor-of-four sentence added, 1.7x removed from abstract, conclusion and body (grep: no "1.7").
- F3 ("statistically indistinguishable"): Resolved. Phrase gone everywhere. Paired mean 0.24%, 95% CI -1.2% to 1.7%, raw Wilcoxon p=0.35, all match a recomputation from Table 3. Label inconsistency with the Holm methodology sentence, see New-2.
- F4 ("no multiplications"): Resolved. Replaced by "stores no weights ... bit comparisons and small integer counts" (l.306). The Intro sentence on TMs (l.43) is correct for TMs in general.
- F5 (TM scope, Table 8): Resolved. Abstract, contributions, conclusion scoped to "same pixel and reservoir encodings"; filter bank sentence and 88 KB for the 20 clause model (stats 87.68 KB) added in 6.5. Residual ambiguity about RvFTM vs RvFTM-H, see New-1.
- F6 (edge baseline): Resolved per author decision. Scope sentence in 5.2 and "These classifiers train their feature extractor" in 2.3.
- F7 (linear ablation): Resolved per author decision. Ablation stays hidden (\ablationfalse). Discussion softened to "fixed filter bank with a fixed pointwise function and pooling"; no linearity claim remains.
- F8 (working memory): Partially. Paragraph added (l.193), but "holds the input image and the reservoir bits, 588 bytes" reads as if both together take 588 bytes. See New-4.
- F9 (novelty statement): Resolved. Intro opening sentence, contribution bullet 1, abstract and System perspective state that one fixed reservoir serves all 20 datasets.
- F10 (GTSRB/Fruits validation split): Resolved. Factual sentences added in 5.1.
- F11 (grid edges): Partially. Grids extended one decade (C=0.001, alpha=0.01) and Tables 3, 4, 5, 6, S2, S3, S6 updated consistently. But the new edges still bind: Ridge_S selects alpha=0.01 on 4 datasets (Fashion-MNIST, Fruits-360, CUB birds, EuroSAT) and LogReg_R selects C=0.001 on 2 (Carbon defects, Intel scenes). On these two, validation accuracy still rises steeply toward the edge (+4.2% and +1.5% from C=0.01 to 0.001). The selected Intel LogReg_R fit is flagged non converged (gridext.csv converged=0). Convergence is not reported. The sentence "from grids that extend one decade beyond the most frequently selected values" is vague. See New-5.
- F12 (Fashion-MNIST macro-F1): Resolved. Rerun macro-F1 recomputed from the .pred files: 88.53, 89.70, 90.28 (exact). Caption discloses the rerun accuracies 88.59/89.71/90.34 (fmnist_f1rerun.csv, exact). Macro-F1 now over 20 datasets.
- F13 (Fig. 4 epochs): Resolved. Caption states 30 vs 15 epochs.
- F14 (Fig. 3 dense TMs): Partially, acceptable. Caption now points to Table 7 for the sparse format. No hollow markers. Not required further.
- F15 (timing): Resolved. Table S6 plus median 113 s, range 16 to 898 s, reservoir pass at most 25 s; all match stats.json and fptm_newimg.csv.
- F16 (Fig. 1 overlap): Resolved. Rendered page 6: "trained" sits above the FPTM block, no arrow crossing, "s" label has room.
- F17 (abstract): Partially. Abstract rewritten, platform statement in, 1.7x and "indistinguishable" out, three quantitative results only. Comparison set of "RvFTM is the most accurate on 17" remains ambiguous, see New-1.
- F18 (background balance): Partially, acceptable. Edge inference subsection 2.3 and random feature references added, convergence paragraph condensed. Application paragraph still 6 sentences. No FGCS paper cited (optional).
- F19 (dataset reproducibility): Partially, per author decision. CUB distribution described (9,417 images, 199 classes) but not identified; HAM10000 subset selection rule still missing. Main text and Data availability still say Supplementary S1 "gives the sources", which it does not for 4 datasets. See New-6.
- F20 (seed study baselines): Resolved. Ridge_S and LogReg_R columns added to Table 5. Recomputed from multiseed_lin.csv + multiseed_lin_gridext.csv + Table 3: all 20 cells match; 7 of 10, mean 0.4% for LogReg_R, Wilcoxon p=0.92 match stats.json.
- F21 (references): Resolved. ROCKET, Jarrett, Coates, MCUNet, Chang added. A generic title search found no peer reviewed versions of CoTM and TM Composites, so arXiv citations are acceptable. tunheim2025asic key/year mismatch is harmless.
- F22 (FGCS items): Resolved. \journal{Future Generation Computer Systems} in main and supplementary; highlights file present (5 items, 65 to 76 characters); AI heading is the Elsevier heading.
- N1 Resolved (o). N2 Resolved. N3 Resolved (accuracy defined in 5.4). N4 Partially ("sets" remains at main l.200 and throughout Supplementary S1; highlight 2 says "image tasks"). N5 Resolved (two paragraphs). N6 not done (optional). N7 moot (ablation hidden). N8 Resolved (S4 cited at l.402). N9 rechecked, see Part 3.

## Part 2. Data checks of changed and new sentences

All checks recomputed from main.tex/supplementary.tex tables, stats.json, mem.json and the CSVs. All match unless flagged.
- Table 3 changed cells trace to gridext.csv with validation selection over the combined grid: Fashion-MNIST Ridge_S 87.11 (alpha 0.01), Fruits-360 Ridge_S 87.95 (0.01), EuroSAT Ridge_S 54.93 (0.01), CUB Ridge_S 4.48 (0.01), Carbon LogReg_R 52.67 (C 0.001), Intel LogReg_R 64.70 (C 0.001). Table S2 selections agree. GTSRB Ridge_S is a validation tie (0.91194 at alpha 1 and 0.01); the original value is kept. Tie rule unstated (nit).
- Table 3 means, mean ranks (5.225 to 5.23 etc.), Friedman p=3.3e-23, 13 overall wins, 19 TM wins, Malaria gap 0.18%, RvFTM_V 14 selections and 71.77%: match.
- Holm p: 1.5e-5 (FPTM, TM_R, CoTM_R), 9.7e-4 (Ridge_S): match. Gains 7.6%, max 33.0% GTSRB, top five order, 5.2% and 6.8% reservoir lift, 15.0%, 6.3%, 7.1%, 15.5%, 17 wins and 4.9% over Ridge_S: match.
- RvFTM vs LogReg_R: 14/6, mean 0.24%, 95% CI [-1.21, 1.68], raw Wilcoxon p=0.349: match. LogReg_R leads on Fruits-360, Magnetic tile, Sign digits, Pet, CUB, Weather; "three of the four smallest training sets" (Weather, Magnetic tile, Sign digits of the four smallest) is correct.
- Macro-F1 over 20 datasets: means, 10.5% over CoTM_R, 10.2% over FPTM, 0.6% for LogReg_R, 12 of 20, p=0.76, Magnetic tile 71.16% and 13.9% to 17.0%, RvFTM 77.1%: match. Fashion-MNIST FPTM family F1 recomputed from logs/*.pred: exact.
- Rounding nit: Table 4 CoTM_R mean macro-F1 rank 5.22, Table S3 5.23 (raw 5.225). See New-7.
- Table 5: all 30 linear readout cells (mean and SD over seed 1 + rs2 + rs3, combined grids) match; FPTM family cells, 29 of 30 paired wins, p=2.0e-3, SD range 0.06% to 2.27%, 6.5% mean gain: match.
- Table 6: all 180 cells and the geometric mean row match mem.json. SRAM tiers 9/13/16, range 38 to 10,002 KB, 7.6% and 4.9%: match.
- System perspective and Section 4: 27.9 KB, 9.5 KB filters (9728 B), 18.4 KB thresholds (18,816 B), 4704 bits = 588 B, 3072 B of 8 bit pixels: correct arithmetic.
- Timing: 0.77x, faster on 20 of 20, median 113 s (113.35), 16 to 898 s, reservoir at most 25 s; Table S6 LogReg_R fit times updated for the new Carbon and Intel selections (0.6 s, 24.1 s from gridext.csv): match.
- Literals: 10.6 to 17.0 on 17 datasets, 37 images per class on CUB, 71% and 67% majority shares (verified from data npz), 5.1 million literals on CUB: match. 88 KB for the 20 clause Fashion-MNIST model (87.68 KB): match.
- Table 7 and 6.4 text: 13.9%, 19 of 19, 8 of 10 plus 2 ties, 1.8%, 1.3x (0.10x to 9.2x), 1.5x (0.27x to 2.5x): match. 17 wins and 2 ties hold for RvFTM alone and for "RvFTM or RvFTM-H" against the five baseline TMs (15 epoch CoTM_R on its 10 datasets).
- Multi-seed subset: the 10 datasets are exactly the 10 shortest RvFTM training times in Table S6: consistent with 5.4.
- No numeric mismatches found in changed or new sentences.

## Part 3. Consistency and house rules

- Abstract, highlights, contributions, conclusion: consistent (17 + 2 ties, 7.6%, matches LogReg_R, one reservoir for all datasets). No "statistically indistinguishable", no 1.7x memory claim anywhere (grep).
- Highlights: 76, 76, 72, 70, 65 characters (limit 85). Highlight 2 is a comma splice, highlight 3 shares the New-1 ambiguity.
- FGCS journal line: correct in main and supplementary.
- No mid sentence em/en dashes ("--" only in TikZ code), no semicolons in prose (only TikZ), no "pp", no "building on", "following [X]", "closest to", no limitations section, no apologetic wording, no references in abstract or contributions.
- AI statement exactly "AI was used in preparation of this work." under the Elsevier heading.
- PDFs: no "??", no TBD/TODO (pdftotext). All text glyphs in both PDFs are black (pdfplumber colour scan). Figures 1, 3, 4 render in black and grey. main.log has no undefined references.

## Part 4. New problems introduced by the revision

- New-1 (Minor, claim precision). Abstract, conclusion and highlight 3: "Among Tsetlin machines trained on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 datasets and ties on 2." RvFTM-H is itself a Tsetlin machine trained on the same pixel and reservoir encodings, and it beats RvFTM on 11 datasets. Read literally, the sentence is false. The count is correct against the five baseline TMs (FPTM, TM, TM_R, CoTM, CoTM_R), and holds for RvFTM alone, but the body states it only for "RvFTM or RvFTM-H" (l.453).
- New-2 (Minor, statistics labelling). 5.4 says Holm corrected p values are reported when RvFTM is compared with the eight other models. l.306 reports Wilcoxon p=0.35 for RvFTM vs LogReg_R, which is the uncorrected value (Holm 0.70). A reader will take it as Holm corrected.
- New-3 (Minor, systems logic). System perspective: "The thresholds and the clause lists then remain in digital logic" and "4704 reservoir bits ... cross from the front end to the readout". If the thresholds are digital, the front end delivers 1568 analog states, not bits. The 588 byte figure holds only if the comparison against the thresholds happens at the boundary.
- New-4 (Minor, wording). l.193: "RvFTM inference thus holds the input image and the reservoir bits, 588 bytes for a 32x32x3 image." The image alone is 3072 bytes. 588 bytes is the bits only.
- New-5 (Minor, baseline tuning; continuation of F11). LogReg_R still selects the grid edge C=0.001 on Carbon defects and Intel scenes, where validation accuracy rises by 4.2% and 1.5% from C=0.01 to 0.001. The selected Intel fit did not converge in 300 iterations. Ridge_S selects the new edge alpha=0.01 on 4 datasets, but there validation accuracy changes by at most 0.14%, so that edge is harmless. l.241 "from grids that extend one decade beyond the most frequently selected values" is imprecise (the C grid extends two decades above its most frequent value).
- New-6 (Minor, factual). l.200 "Supplementary Section S1 gives the sources and further details" and the Data availability statement point to S1 for sources, but S1 gives no source for Face mask, Pavement types, Animals (6), Carbon defects or the CUB distribution. With the author decision not to cite these, the pointer should not promise sources.
- New-7 (Nit). Table 4 CoTM_R mean macro-F1 rank 5.22, Table S3 5.23. Raw 5.225, and the paper rounds half up elsewhere (Table 3: 5.225 to 5.23).
- New-8 (Nit). Highlight 2 "One fixed reservoir serves 20 image tasks, only the logic readout is trained" is a comma splice and uses "tasks" instead of "datasets".
- New-9 (Nit). "sets" remains for datasets at main l.200 ("The other sets use") and in Supplementary S1 ("All other sets", "In every set", "The sets without a dedicated publication").
- Observation, no change required: with the LogReg_R memory claim removed, the "Memory Efficient" title rests on the sparse TM comparison (1.3x, 1.5x), the SRAM tiers and the fixed front end partition. This is adequate support.

## Recommendation: MINOR REVISION (accept after the fixes below)

The revision resolves all three round-6 blocking issues (memory precision, the equivalence claim, TM scope) and the systems framing. Every changed number traces to the data. The remaining items are wording fixes plus one cheap rerun (LogReg_R on 2 datasets, under a minute of CPU).

### Required fixes, with exact wording

1. New-1, abstract (l.29) and conclusion (l.493). Replace "Among Tsetlin machines trained on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 datasets and ties on 2." with:
   "Compared with five baseline Tsetlin machines on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 datasets and ties on 2."
   Section 6.4, append after "...the most accurate TM on 17 and ties on 2." (l.453):
   "RvFTM alone, without RvFTM-H, is also the most accurate of these TMs on 17 datasets and ties on 2."
   Highlight 3 (73 characters): "Exceeds five baseline Tsetlin machines on 17 of 20 datasets and ties on 2"
2. New-2, l.306. Replace "(paired $t$ interval, Wilcoxon $p=0.35$)" with "(paired $t$ interval, Wilcoxon $p=0.35$ without correction, Holm corrected $p=0.70$)".
3. New-3, System perspective (l.488). Replace "The thresholds and the clause lists then remain in digital logic, which suits Tsetlin machine hardware~[...]. For a $32\times32\times3$ image, 4704 reservoir bits, or 588 bytes, cross from the front end to the readout, against 3072 bytes of 8 bit pixels." with:
   "The thresholds and the clause lists then remain in digital memory, which suits Tsetlin machine hardware~[...]. Each state is compared with its three thresholds at the boundary. For a $32\times32\times3$ image, 4704 reservoir bits, or 588 bytes, thus enter the readout, against 3072 bytes of 8 bit pixels."
4. New-4, l.193. Replace "RvFTM inference thus holds the input image and the reservoir bits, 588 bytes for a $32\times32\times3$ image." with:
   "RvFTM inference thus holds the input image and the reservoir bits. The reservoir bits occupy 588 bytes for a $32\times32\times3$ image."
5. New-5 (F11). Rerun LogReg_R with C=0.0001 on Carbon defects and Intel scenes, with max_iter raised until L-BFGS converges (for example 2000) for every selected LogReg_R fit. Carbon defects is in the seed subset, so apply the same grid to its two extra reservoir draws. Update Tables 3, 4, 5, S2, S3, S6 and the dependent statistics if a selection moves. Then replace in l.241 "The linear readouts select their regularization strength on the validation split, from grids that extend one decade beyond the most frequently selected values." with:
   "The linear readouts select their regularization strength on the validation split, from $\alpha\in\{0.01,\dots,1000\}$ for Ridge$_\mathrm{S}$ and $C\in\{10^{-4},\dots,1\}$ for LogReg$_\mathrm{R}$, in steps of one decade. LogReg$_\mathrm{R}$ trains until convergence."
   Adjust the grid and iteration entries in Table S1 accordingly. If the rerun shows that C=0.0001 again wins on either dataset, extend one more decade.
6. New-6 (F19). l.200: replace "Supplementary Section~S1 gives the sources and further details." with "Supplementary Section~S1 gives further details." Data availability: replace "All datasets are public (Table~\ref{tab:datasets} and Supplementary Section~S1)." with "All datasets are public. Table~\ref{tab:datasets} cites the dataset publications where they exist." If the HAM10000 subset rule is known, add one sentence to S1 that states the actual selection rule. The review did not find the rule in the code or data.

### Recommended nits

7. Table 4: CoTM$_\mathrm{R}$ mean rank 5.22 to 5.23 (matches Table S3 and the half up rounding used elsewhere).
8. Highlight 2 (77 characters): "One fixed reservoir serves 20 datasets, and only the logic readout is trained"
9. "sets" to "datasets": main l.200 "The other datasets use a stratified 80/20 split", Supplementary S1 "All other datasets use", "In every dataset", "The datasets without a dedicated publication are the following."
10. Optional: state the validation tie rule in Table S1 ("ties keep the stronger regularization"). It decides GTSRB Ridge_S.
# Review Round 8: FGCS third-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex, supplementary.tex, highlights.tex (revision of round 7).
Data: stats.json, mem.json, /home/claude/rvftm/results/*.csv, /home/claude/rvftm/data/ham10000.npz.
Author decisions honored (not re-requested): no memory claim against LogReg_R, linear reservoir ablation stays out, no CNN/BNN baseline (scope sentence), code on request.
Verdict scale: Resolved / Partially / Not resolved. New issues: Major / Minor / Nit.

## Part 1. Round-7 items 1 to 10 (logged incrementally)

- Item 1 (New-1, TM comparison scope): Resolved. Abstract (l.29), conclusion (l.493) and highlight 3 now say "Compared with five baseline Tsetlin machines". Recount from Table 3 + Table 7 (15 epoch CoTM_R where available): RvFTM alone 17 W, 2 T (Face mask, Weather), 1 L (Malaria); matches stats.json. Against the 5 epoch CoTM_R only, RvFTM wins 19 and loses 1, so the abstract uses the stronger baseline (conservative). The appended l.453 sentence is correct but awkwardly worded ("most accurate of the five baseline TMs and RvFTM"), see New nit. One residual "most accurate TM" remains in the Discussion (l.486), see New-A.
- Item 2 (New-2, Holm label): Resolved. l.306 now gives "Wilcoxon p=0.35 without correction, Holm corrected p=0.70". stats.json: raw 0.349, Holm 0.698. Match.
- Item 3 (New-3, front end boundary): Resolved. Proposed wording adopted verbatim (digital memory, comparison at the boundary, 588 bytes enter the readout).
- Item 4 (New-4, 588 bytes): Resolved. Two sentences, 588 bytes now refers only to the reservoir bits (4704/8 = 588).
- Item 5 (New-5/F11, LogReg_R grid edge and convergence): Partially resolved, acceptable. gridext2.csv: C=1e-4 lowers validation accuracy on Carbon defects (46.67% to 44.17%) and Intel scenes (64.51% to 60.01%), so C=1e-3 is now an interior optimum on both. The Intel C=1e-3 fit was redone with 5000 iterations and converged (val 64.505%, test 64.70% unchanged, macro-F1 64.33%, fit 26.9 s). Tables 3, S2, S3 (Intel 64.33) and S6 (26.9 s) are updated consistently. The two extra Carbon reservoir draws also ran C=1e-4 and select C=0.1 and C=0.01, so Table 5 Carbon LogReg_R stays 52.56 +- 0.19 (recomputed). Main text l.241 and Table S1 describe the grid and the conditional extension honestly. Not done: the requested "trains until convergence" for every selected fit. The other 18 selected fits use 300 iterations, and their convergence is neither logged (baseline CSVs have no converged column) nor reported. Also, the upper edge C=1 is selected on Sign digits and Brain MRI, see New-B.
- Item 6 (New-6/F19, source pointers): Resolved. l.200 now ends "Supplementary Section S1 gives further details." Data availability: "All datasets are public. Table 1 cites the dataset publications where they exist." Three of the four previously uncited datasets now carry citations (Face mask, Pavement types, Carbon defects, verified in Part 2). Only Animals (6) remains uncited, which the new Data availability wording covers. The HAM10000 subset is now described (5,008 images, about half of each class), verified in Part 2. The selection procedure itself (random stratified half?) is still not stated, see New nit C.
- Item 7 (Table 4 rank): Resolved. Table 4 CoTM_R mean macro-F1 rank 5.23, equal to Table S3 (raw 5.225).
- Item 8 (highlight 2): Resolved. "One fixed reservoir serves 20 datasets, and only the logic readout is trained" (77 characters).
- Item 9 ("sets"): Resolved except one instance. l.200 and Supplementary S1 now say "datasets". "on this set" remains at l.308 (Magnetic tile sentence). "training sets" at l.306 is standard usage and fine.
- Item 10 (tie rule, optional): Not resolved. Table S1 still does not state the validation tie rule that decides GTSRB Ridge_S (alpha 1 and 0.01 tie at 91.194%). Optional.

## Part 2. New dataset citations and HAM10000 statement

- silenzi2023carbon: Confirmed. PMC10490784 / MDPI: Silenzi, Castorani, Tomassini, Falcionelli, Contardo, Bonci, Dragoni, Sernani; Sensors 23(17):7607, 2023, DOI 10.3390/s23177607. Title and author order match the bib entry. The paper's multi-class dataset holds 1,500 images, 500 per class: no defect, recoverable defects, non recoverable defects. S1 matches. Table 1 split 1,080 + 120 + 300 = 1,500 matches. (The paper also has a separate 400 image binary dataset, the S1 description correctly identifies the 3 class one.)
- vestena2024pavements: Confirmed. MDPI page: de Moraes Vestena, Camboim, Brovelli, dos Santos; ISPRS IJGI 13(12):422, 2024, DOI 10.3390/ijgi13120422. Bib fields match. The paper evaluates pavement classification on the Deep Pavements dataset with 500 samples per OSM category but does not list the classes. The dataset repository (kauevestena/deep_pavements_dataset) lists 10 classes (Asphalt, Cobblestone, Compacted, Concrete, Concrete Plates, Grass, Gravel, Ground, Paving Stones, Sett), 500 images per class, 5,000 total. S1 class list and count match. Table 1 split 3,600 + 400 + 1,000 = 5,000 matches. Nit: the repository's own suggested citation is the repository (Vestena, 2024). S1 says "Pavement types is the Deep Pavements dataset [vestena2024pavements]", which is accurate since the paper uses and describes the dataset. Optional: add the repository URL to the bib note.
- deb2020facemask: Confirmed as a repository citation. GitHub chandrikadeb7/Face-Mask-Detection, owner Chandrika Deb, dataset 4,095 images, with_mask 2,165, without_mask 1,930. S1 states only "faces with and without a mask (two classes)", which matches. Table 1 split totals 2,947 + 327 + 818 = 4,092, three fewer than 4,095 (presumably unreadable files dropped). The paper does not state 4,095, so there is no contradiction. Optional: one clause in S1 ("4,092 of the 4,095 images load").  The year 2020 is in the key only; the bib entry has no year field, which elsarticle-num renders without a year (acceptable for a repository, nit).
- HAM10000 statement: Confirmed. Published per-class counts (Tschandl et al., Table 1, arXiv 1803.10417): akiec 327, bcc 514, bkl 1,099, df 115, mel 1,113, nv 6,705, vasc 142, total 10,015. Subset from data/ham10000.npz (ytr 4,009 + yte 999 = 5,008, equal to Table 1 3,609 + 400 + 999): akiec 163, bcc 257, bkl 551, df 57, mel 557, nv 3,352, vasc 71. Per-class fractions 49.6% to 50.1%. "Each class holds about half of its images in the full dataset of 10,015 images" holds. The fractions indicate a stratified 50% subsample. The majority share in training, nv 2,682 / 4,009 = 66.9%, matches the 67% at l.402.

## Part 3. Numbers in changed sentences, and consistency

All checks recomputed from the tables, stats.json, the CSVs and data/ham10000.npz. All match unless flagged.
- Abstract, conclusion and highlight 3 count (17 W, 2 T against FPTM, TM, TM_R, CoTM and the 15 epoch CoTM_R where available): match (stats.json "RvFTM alone vs five baseline TMs" 17/2).
- l.453 "RvFTM or RvFTM-H remains the most accurate TM on 8 of these 10 datasets and ties on 2" (ties Face mask 95.60, Weather 87.05) and "17 and ties on 2" over 20: match.
- l.306 Holm p=0.70 (0.6976) and raw p=0.35 (0.3488), CI -1.2 to 1.7: match.
- l.193/l.488: 4704 bits = 588 B, 3072 B pixels, filters 32*(75+1)*4 = 9,728 B = 9.5 KB, thresholds 1568*3*4 = 18,816 B = 18.4 KB, total 27.9 KB: match.
- LogReg_R selections (Table S2) re-derived over all grid files: all 20 selected values and the Table 3 test accuracies match. Intel macro-F1 64.33 (Table S3) from the converged 5000 iteration fit, fit time 26.9 s (Table S6): match. Carbon C=1e-3 fit converged at 300 iterations (0.6 s): match.
- Table 3 and Table S3 means and mean ranks recomputed: match (rank differences of 0.025 in TM_R and Ridge_S macro-F1 ranks come from a EuroSAT tie in the rounded cells that is not a tie in the raw values, consistent with stats.json). Table 4 equals Table S3: match.
- Table 5 Carbon LogReg_R 52.56 +- 0.19 from seed 1 (C 1e-3, 52.67), rs2 (C 0.1, 52.33), rs3 (C 0.01, 52.67): match.
- Table 1 sizes vs sources: Carbon 1,500, Pavement 5,000, HAM10000 5,008: match. Face mask 4,092 vs 4,095 in the repository (not stated in the paper, no conflict).
- Consistency of abstract, highlights, contributions, conclusion: consistent. All four state one reservoir for all 20 datasets, the 17 + 2 count against five baseline TMs, the 7.6% gain and the LogReg_R match. The conclusion's 13.9% and 1.3x match Table 7 and stats.json. Residual "most accurate TM" in the Discussion, see New-A.
- Highlights: 76, 77, 73, 70, 65 characters, all at most 85.
- No numeric mismatches found in changed or new sentences.

## Part 4. House rules and PDFs

- No mid sentence em or en dashes and no "--" in prose (only TikZ). No semicolons in prose (only TikZ styles). No "pp" or "percentage points".
- No "building on", "following [X]", "closest to". No limitations section, no apologetic or self limiting wording ("cannot be retrained" at l.41 describes the platform, not the work).
- No citations in the abstract (l.29) or the contribution bullets (l.51 to l.54).
- AI statement exactly "AI was used in preparation of this work." under the Elsevier heading.
- PDFs (current, byte identical to /home/claude/rvftm/paper): no "??", no TBD/TODO/XXX (pdftotext). All glyphs black in both PDFs, all vector objects grayscale (pdfplumber). main.log and supplementary.log have no undefined references. BibTeX warns only about missing years in tmu and deb2020facemask (normal for software and repository entries) and missing pages.

## Part 5. New problems

- New-A (Minor, claim precision, residual of round-7 New-1). Discussion l.486: "At a comparable memory in that format, RvFTM is the most accurate TM on the same encodings." RvFTM-H is a TM on the same encodings and has the higher mean accuracy (71.18% vs 70.96%) and the better mean rank. This is the same literal inaccuracy that round 7 removed from the abstract and conclusion.
- New-B (Minor, baseline tuning). LogReg_R selects the upper grid edge C=1 on Sign digits and Brain MRI. The lower edge now has a conditional extension, the upper edge does not. On Brain MRI, RvFTM leads LogReg_R by only 0.61% (93.59 vs 92.98), so a better tuned LogReg_R could change the 14/6 count and the 0.24% mean difference. The "matches" claim itself does not depend on it (CI spans zero). Each fit takes 1 s to 3 s. Recommended, not blocking.
- New-C (Nit). The convergence of the 18 selected LogReg_R fits at 300 iterations is not logged or reported. Table S1 states the 300 iteration limit honestly, so this is a disclosure nit, not an error.
- New-D (Nit, wording). l.453 "is the most accurate of the five baseline TMs and RvFTM on 17 datasets" reads awkwardly.
- New-E (Nit). l.308 "on this set" (dataset).
- New-F (Nit). S1 states the HAM10000 subset composition but not how it was drawn. The per-class fractions (49.6% to 50.1%) indicate a stratified half. State the actual rule if known.
- New-G (Nit). S1 calls Face mask binary twice ("(two classes)" and "Concrete crack, Malaria cells and Face mask are binary").
- Observation, no change required: the abstract count 17 + 2 uses the 15 epoch CoTM_R. Against the Table 3 baselines alone RvFTM wins 19 of 20, so the stated count is the conservative one.

## Recommendation: MINOR REVISION (accept after one sentence fix)

Of the round-7 items, 8 are resolved, item 5 is partially resolved (acceptable), and the optional item 10 is not done. The three new dataset citations check out against the publishers' pages and the dataset repository. The bibliographic fields and the S1 descriptions match the sources. The HAM10000 statement holds class by class. Every changed number traces to the data. House rules and PDF checks pass. One sentence in the Discussion still carries the round-7 "most accurate TM" inaccuracy.

### Required fix, with exact wording

1. New-A, Discussion l.486. Replace "At a comparable memory in that format, RvFTM is the most accurate TM on the same encodings." with:
   "At a comparable memory in that format, RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2."

### Recommended (not blocking)

2. New-B. Add C=10 for LogReg_R on Sign digits and Brain MRI (and their two extra reservoir draws, both are in the seed subset). l.241: replace "Where $C=10^{-3}$ is selected, the LogReg$_\mathrm{R}$ grid extends to $10^{-4}$." with "Where an edge value of $C$ is selected, the LogReg$_\mathrm{R}$ grid extends by one decade beyond it." Update Table S1 to match. If C=10 wins on either dataset, update Tables 3, 4, 5, S2, S3, S6 and the statistics at l.306, l.308 and l.353.
3. New-D, l.453. Replace "RvFTM alone, without RvFTM-H, is the most accurate of the five baseline TMs and RvFTM on 17 datasets and ties on 2." with "RvFTM alone, without RvFTM-H, also exceeds the five baseline TMs on 17 datasets and ties on 2."
4. New-E, l.308. "on this set" to "on this dataset".
5. New-G, S1. Replace "Concrete crack~\cite{ozgenel2019crack}, Malaria cells~\cite{rajaraman2018malaria} and Face mask are binary." with "Concrete crack~\cite{ozgenel2019crack} and Malaria cells~\cite{rajaraman2018malaria} are binary."
6. New-F, S1 (only if this is the actual procedure): "HAM10000~\cite{tschandl2018ham} is used as a 5,008 image subset, a stratified random half of the full dataset of 10,015 images, with all seven diagnostic classes." Otherwise state the actual rule.
7. New-C, Table S1 (only if verified by rerun with convergence logging): append "all selected fits converge" to the LogReg_R row.
8. Item 10 (optional): Table S1, "Epoch selection" row or a new row: "validation ties keep the stronger regularization".
# Review Round 9: FGCS fourth-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex (544 lines), supplementary.tex, highlights.tex.
Reference code: FuzzyPatternTM_reference.jl. Data: CSVs, mem.json, stats.json in the same folder.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Round-8 items (status)
- R8 New-A (Discussion "most accurate TM"): Resolved. l.519 now reads "more accurate than the five baseline TMs on 17 datasets and ties on 2".
- R8 New-B (LogReg_R upper grid edge): Resolved. l.274 states the symmetric one-decade extension. gridext2.csv and multiseed_lin_gridext2.csv hold C=10 runs for Sign digits and Brain MRI (all three draws); C=1 stays selected (Table S2 unchanged), so no numbers change.
- R8 New-C (LogReg_R convergence disclosure): Not done. Optional, unchanged.
- R8 New-D (l.486 wording): Resolved.
- R8 New-E ("on this set"): Resolved (l.341 "on this dataset").
- R8 New-F (HAM10000 subset rule in S1): Not done. Nit, carried over as N-14.
- R8 New-G (Face mask binary twice): Resolved (S1 l.32).
- R8 Item 10 (validation tie rule): Not done. Optional.

## Part 1. Section 3 (design) checked against FuzzyPatternTM_reference.jl and src/reservoir.py

Reference file is byte identical to fptm_ref/src/FuzzyPatternTM.jl used by src/run_fptm.jl (diff: identical). run_fptm.jl calls TMClassifier{Int16}(clauses, T, S, L=L, LF=LF, states_num=256, include_limit=200). The configs in src/fptm_run.py are c100=(100,20,200,16,8), c200=(200,20,200,16,8), c20=(20,20,200,150,75), c512=(512,32,200,16,8).

Statement by statement (main.tex):
- l.131 to l.136 reservoir (standard normal weights, zero mean, unit Euclidean norm, bias N(0,0.1^2), pixel shift to [-0.5,0.5], tanh, non overlapping p x p average pooling, valid convolution, seed 1): Correct against ConvReservoir._filters/transform.
- l.136 arithmetic: 28x28 conv outputs, 7x7 pooled, 32*49 = 1568 states; 28*28*32*75 = 1,881,600 MAC (about 1.9 million); 32*75 = 2400 weights, 32 biases: Correct.
- l.138 "reduces the number of states by a factor of 16": Correct (784 to 49 per filter).
- l.147 quartile thresholds, 3*1568 = 4704 bits: Correct (Thermometer: np.quantile at 0.25, 0.5, 0.75; bit = s > theta).
- l.151 RvFTM-H 2 bit pixel code at 1/3, 2/3: 32*32*3*2 = 6144, 6144 + 4704 = 10,848: Correct. Fashion-MNIST 784*4 = 3136, 3456 + 3136 = 6592: Correct (mem.json bits).
- l.155 n total per class, half positive, half negative: Correct. TATeam allocates floor(clauses_num/2) positive and floor(clauses_num/2) negative clauses.
- l.156 to l.160 Eq. (3) and score: Correct for nonempty clauses (check_clause: c = len if 0 < len < LF else LF; returns max(0, c - m), early exit at c <= 0). Score = pos - neg (vote, predict). Empty clause outputs L_F (len = 0 gives c = LF): Correct, but Eq. (3) itself returns 0 for |L| = 0, see N-5.
- l.162 256 states, include limit 200, start at 199 (all clauses empty): Correct (states_num=256, include_limit=200 passed by run_fptm.jl; TATeam fills include_limit - 1). Note that the reference default include limit is 128, so stating 200 is necessary and right.
- l.162 feedback probability (T - v)/2T for the target class, (T + v)/2T otherwise, v clipped: Correct (feedback!, l.249 to l.250 of the .jl).
- l.162 assignment of feedback types: Correct. train! calls feedback!(positive=true) with clauses1 = positive clauses of y, and feedback!(positive=false) with clauses1 = negative clauses for every other class.
- l.164 first feedback type: inclusion of satisfied literals only while len <= L: Correct. Exclusion of excluded violated literals (deterministic, no 1/s draw): Correct. Zero output: 2s random draws, s on literals, s on negations: Correct (draws with replacement, may hit included automata, which is how literals leave a clause). s = round(d/S): Correct (initialize!).
- l.164 second feedback type: excluded violated literals move toward inclusion when output > 0: Correct. No L check, so a clause can exceed L: Correct.
- l.164 "so the literal budget L limits the clause length": Misleading in light of the measured clause lengths, see N-3.
- l.166 and l.200 sparse storage: the implementation stores two UInt16 index lists per clause (included literals and included negated literals). "each clause with a 16 bit length" is a modeling choice, not what the implementation stores, see N-8.
- Algorithm 1: consistent with train!/feedback! in substance. Two deviations of description: (a) the reference trains samples with Threads.@threads (2 threads here), lock free, so updates are asynchronous; (b) line 10 "Keep the clauses" is not what run_fptm.jl does (it records the test accuracy and literal count at the best validation epoch, which is equivalent for reporting). See N-12 (Nit).
- l.280 and Table 5 caption: "Each seed draws ... a new FPTM initialization". Incorrect. initialize! is deterministic (every automaton at include_limit - 1). The seed (Random.seed! in run_fptm.jl) sets the sample order and the random feedback draws. See N-2.

Findings logged in Part 4.

## Part 2. Clause count convention (n = total per class, half positive, half negative)

Recomputed from mem.json literal counts (lit), class counts (ncls) and reservoir bytes with the corrected formula 2*lit + 2*n*K (+ M_R + M_theta), n = 100 (200 for Fashion-MNIST).
- Table 5 (tab:mem), FPTM, RvFTM and RvFTM-H columns: all 60 cells match the corrected formula (e.g. Fashion-MNIST 96.7/115.7/118.7 KB -> 97/116/119; Malaria FPTM 9.4). Geometric means 83.4/125.3/158.3 -> 83/125/158: match. RvFTM range 37.4 to 9,963.5 KB, fits within 64/128/256 KB on 9/13/16: match.
- Note: mem.json and stats.json in the review folder (11:32) still hold the old convention (e.g. RvFTM Fashion-MNIST 122,490 B, geo mean 127.6 KB, c20 87.68 KB). The paper uses the corrected values. src/paper_analysis.py l.206 to l.207 implement the corrected formula. Reviewer note only, regenerate the JSON files for the archive.
- Table 7 (tab:budget): recomputed from budget_check.csv. All sparse and dense cells match (e.g. Magnetic tile TM_R 64/1,406, CoTM_R 127/2,372). Ratios: TM_R/RvFTM geo mean 1.35 (paper 1.3), range 0.099 to 9.52 (paper 0.10 to 9.5); CoTM_R/RvFTM 1.49 (1.5), range 0.27 to 2.52 (0.27 to 2.5): match. 19 W for TM_R by 13.9% on average, CoTM_R 8 W 2 T, mean 1.8%: match.
- Table 7 caption and l.484 "twice the clauses of RvFTM per class (2n = 200)": consistent with budget_check.csv (clauses = 200, TMU convention is also clauses per class with half per polarity). Table S1 "Doubled budget TM_R, 200 clauses per class": consistent.
- Table 2 caption (n: FPTM clauses per class), l.155, l.274, Table S1 l.52, Table 6 (200 clauses per class), Fig. 4 caption, S5: consistent.
- l.435 "an RvFTM clause includes 10.6 to 17.0 literals on average": NOT updated. src/paper_analysis.py l.234 still divides by 2*n*K. With n*K clauses, the 17 datasets give 21.2 (FER-2013) to 34.1 (Weather) literals per clause. Magnetic tile 375.6, CUB birds 254.6, HAM10000 84.8. See N-1.
- l.444 "RvFTM with 20 clauses per class and polarity" and "512 clauses per class and polarity", l.515 "With 20 clauses per class and polarity": NOT updated. fptm_run.py c20 = clauses_num 20, i.e. 10 per polarity. The stated 87 KB (2*35,916 + 2*20*10 + 17,152 B = 87.3 KB) is computed with 20 clauses per class in total, so text and number disagree. See N-4.
- Fig. 4 settings: c20 uses L = 150 and L_F = 75; c512 uses T = 32 (fptm_run.py). Neither the caption nor Table S1 states this. See N-6.

## Part 3. Spot check of new Section 2.1 TM references (generic title/author web queries only)

- R1 zhang2026convergence: EXISTS, venue/year correct. ICLR 2026 (iclr.cc poster page, mlanthology zhang2026iclr-convergence). Title and authors (Zhang, Jiao, Granmo) match the bib. Content: proves almost sure convergence for the 2 bit AND and OR operators without noise, treats mislabeled samples and irrelevant variables, and generalizes to k bit operators. CITING SENTENCE (l.66) MISMATCH: "a TM learns the IDENTITY, NOT and XOR operators [...], also with noisy training data and inputs of k bits [zhang2026convergence]" attributes the noise and k bit extension to IDENTITY/NOT/XOR. The 2026 paper covers AND/OR and k bit operators. The noisy XOR case is explicitly not covered (XOR analysis is noise free). See N-7.
- R2 elmisadr2025asymmetric: EXISTS. Frontiers in Artificial Intelligence, DOI 10.3389/frai.2025.1377944 (frontiersin.org, NILU record). Title matches.
- R3 helin2025uncertainty: EXISTS. arXiv 2507.04175, "Uncertainty Quantification in the Tsetlin Machine".
- R2 (cont.) elmisadr2025asymmetric: authors Elmisadr, Belaid, Yazidi; vol. 8, 2025. Content: Stochastic Point Location with asymmetric steps changes the automaton states/decisions (AT and APT machines). Citing sentence l.66 matches.
- R3 (cont.) helin2025uncertainty: abstract states a probability score "derived through an analysis of the TM learning dynamics". Citing sentence l.66 matches.
- R4 kundu2026review: EXISTS, all fields correct. Univ. Groningen research portal: Kundu, Patkar, Mishra, Trivedi, Merchant, IEEE IoT J 13(10):20105 to 20127, 2026, DOI 10.1109/JIOT.2026.3665145. Citing sentence (review of concepts, applications, hardware) matches.
- R5 abeyrathna2023csc: EXISTS, all fields correct. ijcai.org proceedings 2023/378, pp. 3395 to 3403, 11 authors as in bib. Abstract: "soft constraint on the clause size", "maintains accuracy with up to 80 times fewer literals". Citing sentence l.68 matches. Observation: the FPTM literal budget L (l.164) plays the same role as the CSC-TM clause size constraint. One clause in Section 3.3 relating L to [abeyrathna2023csc] would credit the idea (N-13, Nit).
- R6 bhattarai2023contracting: EXISTS. arXiv 2310.11481, authors match. Absorbing Exclude (and Include) states remove literals from further consideration. Citing sentence l.68 ("Absorbing automata states remove excluded literals during learning") matches.
- R7 ostby2024sparse: EXISTS. arXiv 2405.02375, "The Sparse Tsetlin Machine: Sparse Representation with Active Literals", submitter S. Østby. Active Literals target sparse inputs (bag of words). Citing sentence l.68 matches.
- R8 gorji2020indexing: EXISTS. arXiv 2004.03188 (Gorji, Granmo, Glimsdal, Edwards, Goodwin), dblp key conf/ieaaie/GorjiGGEG20 confirms IEA/AIE 2020. Pages 695 to 708 not confirmed (dblp page blocked to the fetcher). Content: feature to clause lookup tables, up to 15x faster inference, 3x faster learning. Citing sentence l.68 matches.
- R9 seraj2022bandit: EXISTS, venue correct. NeurIPS 2022 proceedings (proceedings.neurips.cc), authors match. Citing sentence matches.
- R10 abouzeid2022labelcritic: EXISTS, fields correct. ISTM 2022 table of contents (proceedings.com 066033): Abouzeid, Granmo, Goodwin, Webersik, start page 41. Citing sentence ("cluster data without labels") matches.
- R11 rudin2026ensemble: EXISTS. arXiv 2607.20124: Rudin, Keren, Yemini, Fish. Agents with private TMs exchange clause outputs, consensus inference on vote sums. Citing sentence l.68 ("ensembles of TMs learn collaboratively with consensus based inference") matches.
- R12 tarasyuk2024multilayer: EXISTS. Leeds Beckett eprint 11082, ISTM 2024 (29 to 30 Aug 2024). Stacked layers build hierarchical logic. Citing sentence matches. DOI not shown on that page (the author table cites 10.1109/ISTM62799.2024.10931518, not independently confirmed here).
- R13 rudin2026tripod: NOT FOUND by generic web search (title, authors, venue). The author table lists Bar-Ilan CRIS, "accepted, in press", DOI 10.1080/00207721.2026.2674268. I could not confirm the DOI or the record. Flag as unverifiable from public sources at this time, see N-11.
- R14 cheng2024supertsetlin: EXISTS, all fields correct. UCSF listing: Cheng, Vasudevan, Kirst, IEEE Trans. Appl. Supercond. 34(3):1 to 12, 2024. Citing sentence matches.
- R15 mao2025dtm: EXISTS. Newcastle ePrints 305542: IEEE TCAS-I 72(11):6962 to 6975, 2025, DOI 10.1109/TCSI.2025.3564875, authors as in bib. Bib lacks pages and DOI (Nit, N-15). Citing sentence ("reconfigurable on chip training") matches the title/scope.
- R16 duan2026wisard: EXISTS. arXiv 2603.24186, Duan, Sartori, Shafik, Yakovlev. Tsetlin automata train WiSARD weightless networks, FPGA. Citing sentence matches. The author table note "accepted at DAC 2026" is not stated in the arXiv PDF; the bib correctly cites the preprint only.
- R17 qi2025fedtmos: EXISTS, venue correct. ICLR 2025 proceedings and poster page, Southampton ePrints. Citing sentence matches.
- R18 lan2025timedomain: EXISTS. arXiv 2511.09527, title and authors match. Citing sentence matches.

Summary Part 3: 18 references checked. 17 exist with correct venue and year. 1 (rudin2026tripod) could not be found in public sources. 1 citing sentence misattributes content (zhang2026convergence, N-7). 1 bib entry incomplete (mao2025dtm, N-15).

## Part 4. Repository mention (l.127) and Data availability (l.535)

Public repository checked read only (git ls-remote: refs/heads/main e7d76d3; raw files via raw.githubusercontent.com; the github.com HTML page was not readable through the fetch service, rate limit/403 on the proxy side).
- Exists and is public: README.md, LICENSE (MIT), DATASETS.md, requirements.txt, scripts/run_dataset.sh, src/ (reservoir.py, prep_images.py, fptm_run.py, run_fptm.jl, tm_run.py, tm_run2.py, baselines.py, gridext.py, gridext2.py, loaders). It pins the FPTM reference commit e25a51e. Good.
- README "Readout" row: "FPTM, 100 clauses per class and polarity (200 for Fashion-MNIST)". src/fptm_run.py comment: "(clauses per class and polarity, T, S, L, LF)". Both contradict the corrected convention of the paper (n total per class). See N-9.
- README pixel row says "1/3 and 2/3", the README command and all run scripts use RAW_T=0.33,0.66. The paper (l.151, Table S1) says 1/3 and 2/3. Pixel values 85/255 (= 1/3 exactly), 169/255 and 170/255 fall on different sides. See N-10.
- The public fptm_run.py has configs c20, c100, c200 only. The 512 clause runs of Fig. 4 (c512: T = 32) cannot be rerun from the repository. The memory, statistics and table scripts (src/paper_analysis.py, aggregate.py) are not in the repository (raw URL 404). l.127 calls the code "complete". See N-9.
- Data availability (l.535): consistent with the repository and with Table 1 citations. "The result logs are available from the corresponding author on reasonable request" is acceptable for FGCS. Elsevier also accepts this form.

## Part 5. Full FGCS pass (house rules, structure, balance, PDFs)

- House rules: no mid sentence dashes in prose. Hyphens only in proper names (Fashion-MNIST, RvFTM-H, Fuzzy-Pattern, Oxford-IIIT, XNOR-Net, Y-Flash, macro-F1). No "pp" or "percentage points" in main, supplementary or highlights. No "building on", "following", "closest to". No limitations section or apologetic wording. "outside the scope of this comparison" (l.270) is the agreed scope sentence. No citations in the abstract or contribution bullets. AI statement exact. Semicolons: only in the Algorithm 1 \Require line (l.173), see N-18.
- PDFs: main.pdf 36 pages, supplementary.pdf 7 pages. No "??", no TBD/TODO/XXX. All glyphs black (pdfplumber: single non stroking color in both PDFs). main.log has no undefined references. main.pdf is current (contains Algorithm 1, the repository URL and the stale l.435/l.444/l.515 wording).
- Balance: Section 3 now spans about 4 preprint pages (Fig. 1, Eqs. 1 to 3, Algorithm 1) against about 17 pages of evaluation. This is adequate for FGCS. The design rationale paragraph (l.138) and the FPTM feedback description (l.162 to l.164) answer the round 6 request for method detail. Section 3.4 now repeats l.127 and Algorithm 1, see N-20.
- Novelty and positioning: unchanged since round 8. The contribution is a system combination (fixed random convolutional front end, quartile thermometer, unmodified FPTM readout) with a broad 20 dataset evaluation and a model memory metric. Positioning sentences (l.76, l.86, l.90) state the difference without judging prior work. Confidentiality note: I did not web search for prior combinations of reservoir computing and TMs, since the query would expose the idea. The author should run that check himself before submission.
- Section 2.1 now reads partly as a catalog (l.66 to l.70, about 45 citations in "X does Y" sentences). Accurate where checked, see Part 3. Optional trimming, N-22.
- Statistics: unchanged and sound (Friedman, Wilcoxon, Holm, paired t interval, three seeds on 10 datasets). The seed description is wrong, N-2.
- Inference cost: FGCS readers will look for per image inference time or energy on the stated platform. run_fptm.jl already logs test_infer_s per epoch. Recommended, N-16.

## Part 6. Findings (numbered, with severity, location and exact fix)

N-1 (Major, correctness, residual of the clause convention change). Section 6.3, l.435: "On 17 of the 20 datasets, an RvFTM clause includes 10.6 to 17.0 literals on average". These values divide the literal count by 2nK (src/paper_analysis.py l.234), i.e. the old convention. With nK clauses (n = 100, 200 for Fashion-MNIST) the values are 21.2 (FER-2013) to 34.1 (Weather). The three outliers become Magnetic tile 375.6, CUB birds 254.6, HAM10000 84.8.
Fix: replace with "On 17 of the 20 datasets, an RvFTM clause includes 21.2 to 34.1 literals on average (Supplementary Table~S4)." Change paper_analysis.py l.234 to divide by NCLS[d] * (200 if d == 'fmnist' else 100). Optionally add a "Literals per RvFTM clause" column to Table S4.

N-2 (Minor, protocol description). l.280 "Each seed draws a new reservoir and a new FPTM initialization." and Table 5 caption (l.363) "Each seed draws a new reservoir and a new FPTM initialization." The FPTM initialization is deterministic (initialize!/TATeam set every automaton to include limit minus one, as l.162 itself states). The seed sets the sample order and the random feedback draws (Random.seed! in run_fptm.jl).
Fix (both places): "Each seed draws a new reservoir and a new random sequence for FPTM training, that is, a new sample order and new feedback draws."

N-3 (Minor, accuracy of a design statement). l.164 "This step applies only while the clause holds at most $L$ literals, so the literal budget $L$ limits the clause length." After N-1, the mean clause holds 21 to 34 literals with L = 16, so L does not limit the clause length.
Fix: "This step applies only while the clause holds at most $L$ literals. The literal budget $L$ thus limits the growth of a clause under the first feedback type."

N-4 (Major, correctness, residual of the clause convention change). l.444 "RvFTM with 20 clauses per class and polarity reaches 89.70\% ..." and "The FPTM on pixels needs 512 clauses per class and polarity ..."; l.515 "With 20 clauses per class and polarity, RvFTM reaches 89.70\% with a model memory of 87~KB". The runs use clauses_num = 20 and 512 (fptm_run.py c20, c512), i.e. 20 and 512 clauses per class in total. The Fig. 4 caption already says "20, 200 and 512 clauses per class", and the 87 KB figure is computed with 20 clauses per class in total (2*35,916 + 2*20*10 + 17,152 B = 87.3 KB).
Fix: l.444 "RvFTM with 20 clauses per class reaches 89.70\% with 35.9 thousand literals. The FPTM on pixels needs 512 clauses per class and 120.6 thousand literals to reach 89.69\%." l.515 "With 20 clauses per class, RvFTM reaches 89.70\% with a model memory of 87~KB, including the reservoir and the thresholds."

N-5 (Minor, equation). Eq. (3), l.157: $o=\max(0,\min(|\mathcal{L}|,L_F)-m)$ returns 0 for an empty clause, while the next sentence and check_clause give $L_F$.
Fix: after the equation, replace "An empty clause outputs $L_F$." with "Eq.~\eqref{eq:fuzzy} applies to nonempty clauses. An empty clause outputs $L_F$."

N-6 (Minor, reproducibility). Fig. 4 caption (l.440) and Table S1. The 20 clause models use $L=150$ and $L_F=75$, and the 512 clause models use $T=32$ (fptm_run.py c20 and c512). Neither the caption nor Table S1 states this.
Fix: append to the Fig. 4 caption "The 20 clause models use $L=150$ and $L_F=75$, and the 512 clause models use $T=32$. All other settings are those of Section~\ref{sec:method}." Add the same as a Table S1 row "Fashion-MNIST sweep (Fig. 4)".

N-7 (Minor, citation accuracy). l.66 "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}, also with noisy training data and inputs of $k$ bits~\cite{zhang2026convergence}." The 2026 ICLR paper treats the 2 bit AND and OR operators, noisy training and k bit operators. It does not extend the XOR result to noise.
Fix: "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}. A further analysis covers the AND and OR operators, noisy training data and operators over $k$ bits~\cite{zhang2026convergence}."

N-8 (Minor, accuracy of a storage statement). l.200 "The FPTM implementation stores each included literal as a 16 bit index and each clause with a 16 bit length." The implementation keeps two UInt16 index lists per clause (literals and negated literals), each a Julia Vector with its own length field.
Fix: "The FPTM implementation stores the included literals of each clause as lists of 16 bit indices. We count each included literal as a 16 bit index into the $2d$ literals and each clause with one 16 bit length. We call this the sparse format."

N-9 (Minor, repository consistency). Public repository (main, e7d76d3): README "Readout" row says "100 clauses per class and polarity", and src/fptm_run.py says "(clauses per class and polarity, ...)". Both contradict the paper. The c512 configuration of Fig. 4 and the memory/statistics scripts (paper_analysis.py, aggregate.py) are absent, while l.127 says "The complete training and evaluation code".
Fix: in the repository, README row to "FPTM, 100 clauses per class, half positive and half negative (200 for Fashion-MNIST), ..."; fptm_run.py comment to "(clauses per class, half per polarity, T, S, L, LF)"; add 'c512': (512, 32, 200, 16, 8); add the memory and statistics script. In l.127 either keep "complete" after adding them, or write "The training and evaluation code is available at ...".

N-10 (Minor, factual precision). l.151 and Table S1 l.50: pixel thresholds "$1/3$ and $2/3$". All run scripts use RAW_T=0.33,0.66 (pixel values 85/255, 169/255 and 170/255 fall differently).
Fix: l.151 "Each pixel channel value receives a 2 bit thermometer code with fixed thresholds 0.33 and 0.66." Table S1: "2 bit thermometer at 0.33 and 0.66". Repository README likewise.

N-11 (Minor, citation integrity). rudin2026tripod (l.66) could not be found by web search (title, authors, journal, DOI). The author table cites a Bar-Ilan CRIS record "accepted, in press". Four of the new references come from the same group (shrot2026aptm, rudin2026tripod, rudin2024fsm, rudin2026ensemble).
Fix: keep only if the DOI resolves at submission time. Otherwise cite as "in press" with the accepted manuscript record, or remove the sentence "A three action learning automaton serves as the learning element of the TM~\cite{rudin2026tripod}."

N-12 (Nit, Algorithm 1). (a) The reference implementation processes samples in parallel threads without locks (Threads.@threads in train!, two threads here). (b) Line 7 does not show that the feedback probability depends on whether k = y. (c) Line 10 "Keep the clauses" differs from run_fptm.jl, which records the test accuracy and literal count at the best validation epoch (equivalent for reporting).
Fix: line 8 "Apply feedback to the clauses of class $k$ with probability $(T-v)/2T$ if $k=y$ and $(T+v)/2T$ otherwise"; line 10 "Record the test accuracy and the included literals of epoch $e$ if its validation accuracy is the highest so far"; in l.276 add "The FPTM trains with two threads, as in the reference implementation."

N-13 (Nit, credit). The FPTM literal budget L (l.164) is the clause size constraint of CSC-TM. Add at the end of the L sentence "\cite{abeyrathna2023csc}" or "as in clause size constrained TMs~\cite{abeyrathna2023csc}".

N-14 (Nit, carried from round 8 New-F). S1 does not state how the HAM10000 subset was drawn. If a stratified random half: "HAM10000~\cite{tschandl2018ham} is used as a 5,008 image subset, a stratified random half of the full dataset of 10,015 images, with all seven diagnostic classes."

N-15 (Nit, bib). mao2025dtm lacks pages and DOI. Add pages = {6962--6975}, doi = {10.1109/TCSI.2025.3564875} (Newcastle ePrints 305542).

N-16 (Minor, recommended, not blocking). No per image inference time is reported for any model. run_fptm.jl logs test_infer_s per epoch. Add one column to Table S6, "RvFTM inference (ms per image)", from the selected epoch, and one sentence in Section 6.3. This does not conflict with the earlier decision to omit operation counts.

N-17 (Nit, notation). k denotes the kernel size (l.131), the class index (Algorithm 1 l.180) and the thermometer length (l.94, "by $k$ bits"). s denotes the reservoir state (Eq. 1, l.149) and round(d/S) (l.164).
Fix: Algorithm 1 "for each class $c$" is taken by the bias, so use "for each class $\kappa$" and "score of class $\kappa$"; l.94 "by $B$ bits"; l.164 "If the clause output is zero, $2\,\mathrm{round}(d/S)$ randomly chosen automata move one state toward exclusion, half for the input bits and half for their negations. The parameter $S$ thus sets the specificity of the clauses."

N-18 (Nit, house style). Algorithm 1 \Require (l.173) uses semicolons. Replace with "training, validation and test images, reservoir seed, $n$, $T$, $S$, $L$, $L_F$ and the number of epochs $E$".

N-19 (Nit, wording). Contribution bullet 2 (l.52): "We compare it with the FPTM, the vanilla TM and the coalesced TM. Each is trained on pixel bits and on the same reservoir bits." The FPTM on reservoir bits is RvFTM itself.
Fix: "We compare it with the FPTM on pixel bits, and with the vanilla TM and the coalesced TM, each on pixel bits and on the same reservoir bits."

N-20 (Nit, structure). Section 3.4 (l.193) repeats l.127 and Algorithm 1. Keep only the two non redundant sentences and move them before Algorithm 1: "No gradient flows through the reservoir. The reservoir cost is paid once per image, and the FPTM epochs operate on the stored bits." Delete the Section 3.4 heading.

N-21 (Nit, Fig. 1). The thermometer block is dashed ("fixed"), but its thresholds are fitted per dataset (l.147, l.521). Caption fix: "Dashed blocks are not trained. The reservoir is the same for all datasets, and the thermometer thresholds are fitted once per dataset. Only the FPTM readout is trained. RvFTM-H adds the thermometer coded pixels to the reservoir bits."

N-22 (Nit, optional). Section 2.1 l.68 (variants for text, audio, bandits, clustering, federated learning) has little bearing on image classification or memory. Optionally merge into one sentence: "TMs also handle regression, relational and graph data, text, audio, bandit problems, clustering and federated learning~\cite{...}."

N-23 (Reviewer note, archive). mem.json and stats.json in the review folder predate the convention fix (e.g. RvFTM Fashion-MNIST 122,490 B, geo mean 127.6 KB). Regenerate them with the corrected paper_analysis.py so the archived result files match the paper.

## Recommendation: MINOR REVISION

Counts: Major 2 (N-1, N-4), Minor 10 (N-2, N-3, N-5 to N-11, N-16), Nit 11 (N-12 to N-15, N-17 to N-23).

The expanded Section 3 is accurate against the reference FPTM code in every rule it states (clause evaluation, vote, feedback probability, assignment and content of both feedback types, specificity, automaton states, include limit, initialization), and its arithmetic is correct (states, bits, 1.9 million MAC, 2400 weights, 27.9 KB, 588 B). The corrected memory formula is applied correctly in Tables 2, 5 and 7 and in all memory ratios. The convention change was not carried through to two places: the literals per clause (l.435) and the "per class and polarity" wording of the Fashion-MNIST sweep (l.444, l.515). Both are text fixes. The seed sentence misdescribes the FPTM initialization. Of 18 new references checked, 17 exist with correct venue and year, one citing sentence overstates its source (zhang2026convergence) and one reference (rudin2026tripod) cannot be confirmed publicly. The repository is public and matches the paper except for the old clause wording, the pixel thresholds and the missing c512/analysis scripts. No new experiments are required.

### Required fixes
1. N-1: l.435 literals per clause to "21.2 to 34.1"; fix paper_analysis.py l.234.
2. N-4: l.444 and l.515 drop "and polarity" (20 and 512 clauses per class).
3. N-2: l.280 and Table 5 caption, seed sets reservoir and FPTM training randomness, not the initialization.
4. N-3: l.164, L limits clause growth under the first feedback type, not clause length.
5. N-5: state that Eq. (3) applies to nonempty clauses.
6. N-6: state L = 150, L_F = 75 (20 clauses) and T = 32 (512 clauses) in the Fig. 4 caption and Table S1.
7. N-7: l.66, attribute AND/OR, noise and k bit operators to zhang2026convergence.
8. N-8: l.200, describe the 16 bit length as the counted format, not as what the implementation stores.
9. N-9: repository README and fptm_run.py clause wording, add c512 and the analysis script, or drop "complete" at l.127.
10. N-10: pixel thresholds 0.33 and 0.66 (l.151, Table S1).
11. N-11: confirm the rudin2026tripod DOI, otherwise mark in press or remove.

### Recommended
N-16 (inference time per image), N-12, N-13, N-14, N-15, N-17 to N-22, N-23 (regenerate JSON archive).
# Review Round 10: FGCS fifth-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex (541 lines), supplementary.tex, highlights.tex, references.bib.
Data: image_comparison.csv, tm_compare.csv, budget_check.csv, multiseed_fptm.csv, mem.json, stats.json, FuzzyPatternTM_reference.jl.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Log
- Step 1 started: reading review_round9_fgcs.md and the revised main.tex.
- Step 1 data checks done: Table 2 (all means, ranks, win counts, Wilcoxon, Holm, Friedman, CI) recomputed from the table and stats.json: match. Table 4 (all 180 cells, bold minima, geometric means, 64/128/256 KB counts) recomputed from mem.json: match. Literals per clause recomputed from mem.json with nK clauses: 21.2 (FER-2013) to 34.1 (Weather), outliers Magnetic tile 375.6, CUB 254.6, HAM10000 84.8: match l.433. Table 5 recomputed from multiseed_fptm.csv plus seed 1: match within rounding of the CSV. Table S6 medians (113 s, 4.0 us) and ranges match stats.json. mem.json and stats.json are now regenerated (17:22, RvFTM Fashion-MNIST 118,490 B, geo mean 125.3 KB, c20 87.29 KB).
- Repository (read only, main fc1bd04): README readout row now "100 clauses per class, half positive and half negative (200 for Fashion-MNIST)"; pixel row "0.33 and 0.66"; fptm_run.py comment fixed and c512 = (512, 32, 200, 16, 8) added; README documents the sweep (c20/c200/c512, 30/15/30 epochs). paper_analysis.py and aggregate.py still absent (404), but l.127 and Data availability no longer say "complete".
- rudin2026tripod: generic web search (title, venue) still returns no public record; doi.org and Crossref are blocked by the proxy in this session, so the DOI could not be resolved here.

## Part 1. Status of round 9 findings N-1 to N-23

| ID | Status | Reason |
|---|---|---|
| N-1 | Resolved | l.433 now "21.2 to 34.1 literals"; recomputed from mem.json with nK clauses: exact match. Table S4 has no per clause column, see R10-9 (Nit). |
| N-2 | Resolved | l.278 and Table 5 caption: "Each seed draws a new reservoir and sets the sample order and the random feedback draws of the FPTM." Matches run_fptm.jl (Random.seed!) and the deterministic initialize!. |
| N-3 | Resolved | l.164 "The literal budget L thus limits the growth of a clause under the first feedback type." The last sentence of the paragraph explains why clauses can exceed L. |
| N-4 | Resolved | l.442 and l.513 now "20 clauses per class" and "512 clauses per class"; 87 KB matches stats.json (87.29 KB). |
| N-5 | Resolved | l.160 "for a nonempty clause, where L_F is the fuzziness tolerance. An empty clause outputs L_F." |
| N-6 | Resolved | Fig. 4 caption states L=150, L_F=75 (20 clauses) and T=32 (512 clauses); Table S1 has a "Fashion-MNIST clause sweep" row with all settings; repository has c512. |
| N-7 | Partially | Citations are now separated, but the trailing "also with noisy training data" can still be read as applying to IDENTITY/NOT/XOR. See R10-3. |
| N-8 | Resolved | l.198 separates the counted format (16 bit index, 16 bit length) from what the implementation keeps (lists of 16 bit indices). |
| N-9 | Resolved | Repository README and fptm_run.py fixed, c512 added; l.127 and Data availability say "The training and evaluation code", not "complete". The analysis scripts are absent; acceptable with the softened wording. |
| N-10 | Resolved | l.151, Table S1 and README all say 0.33 and 0.66. |
| N-11 | Resolved (as agreed), re-check at submission | Bib entry has note "In press" and the DOI from the Bar-Ilan CRIS record. Not publicly findable in this session (search negative; doi.org blocked here). Confirm the DOI resolves before submission. |
| N-12 | Resolved | Algorithm 1 l.179 "in random order, in parallel threads", l.182 shows P for c=y and otherwise, l.186 to l.188 record validation accuracy and keep the best epoch. The thread count is in Table S6 caption ("two threads") only for inference; acceptable. |
| N-13 | Resolved | l.164 "Clause size constrained TMs use a similar limit [abeyrathna2023csc]." |
| N-14 | Resolved (waived) | Author cannot state the drawing rule; S1 l.32 states only the subset size, the classes and the per class proportion (about half), which is a property, not a drawing rule. Main text does not mention the subset, see R10-10 (Nit). |
| N-15 | Resolved | mao2025dtm now has pages 6962--6975 and DOI 10.1109/TCSI.2025.3564875. |
| N-16 | Resolved | l.424 reports the readout inference time (median 4.0 us, 1 to 595 us); Table S6 has a per dataset column with the measurement protocol (batches of 64, two threads). Lower end is 0.9 us in Table S6, see R10-8 (Nit). |
| N-17 | Partially | s kept (accepted). k for the class index replaced by c, which now clashes with the bias vector c (Eq. 1, Algorithm 1 l.174). The thermometer length now uses q at l.94, but q is also the bit index in Eq. (2) (q=1,2,3) and in l.149. See R10-2. |
| N-18 | Resolved | Algorithm 1 \Require has no semicolons. |
| N-19 | Resolved | Contribution bullet 2 (l.52) now reads correctly. |
| N-20 | Resolved | Section 3.4 heading removed; the non redundant sentences now precede Algorithm 1 (l.166). |
| N-21 | Resolved | Fig. 1 caption states that the thresholds are fitted once per dataset. |
| N-22 | Not done (accepted) | Author requires broad TM coverage. No objection; Section 2.1 is accurate where checked. |
| N-23 | Resolved | mem.json and stats.json regenerated with the corrected convention and match Tables 4 and 7. Stale dense ratio keys remain in stats.json but are unused in the paper. |

Summary Part 1: 19 Resolved (incl. N-11 as agreed and N-14 waived), 2 Partially (N-7, N-17), 1 Not done by agreement (N-22). No round 9 Major item remains open.

## Part 2. Full FGCS pass

- Step 2 started. Checked: novelty and positioning, Section 3 against FuzzyPatternTM_reference.jl (check_clause, vote, feedback! l.248 to l.309), all numbers in text vs Tables 2 to 7, S3, S4, S6, mem.json, stats.json, budget_check.csv, multiseed_fptm.csv; statistics; figures (rendered pages 7, 9, 15, 19, 20); house rules.

Summary of the pass:
- Novelty and positioning: unchanged and acceptable. System combination (fixed random convolutional reservoir, per state quartile thermometer, unmodified FPTM readout), 20 dataset evaluation, model memory metric with a common sparse format. Positioning sentences (l.76, l.86, l.90) state differences without judging prior work. I did not web search for prior reservoir plus TM combinations (confidentiality); the author should check this himself.
- Soundness: Section 3.3 matches the reference code statement by statement, including the new sentence on clauses exceeding L (type I raises all satisfied literals at once after the L check; type II has no L check). Statistics are sound (Friedman, Wilcoxon with Holm over 8 comparisons, paired t interval, 3 seeds on 10 datasets).
- Numbers: every checked number in the text and tables matches the data (see Part 0). No inconsistency found between text, tables, CSV and JSON.
- House rules: no mid sentence dashes, no "pp", no "percentage points", no "building on / following / closest to", no limitations section, no apologetic wording, no citations in abstract or contribution bullets. Semicolons only in TikZ code. Hyphens only in proper names (Fashion-MNIST, RvFTM-H, Fuzzy-Pattern, Oxford-IIIT, FER-2013, Fruits-360, CIFAR-10, Caltech-101, XNOR-Net, Y-Flash, macro-F1, Bar-Ilan, scikit-learn). AI statement exact. Highlights 65 to 77 characters (limit 85). Abstract 178 words.
- Structure and balance: adequate. Section 3 about 3.5 pages with Fig. 1, Eqs. 1 to 3 and Algorithm 1; evaluation about 12 pages; related work broad by the author's choice.
- Figures: all grayscale, legends outside the data region (Figs. 2 to 4), no overlaps.

### Findings

R10-1 (Minor, claim precision). Section 6.6, l.517: "At a comparable memory in that format, RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2." The memory is not comparable per dataset (TM_R/RvFTM 0.10x to 9.5x, Table 7), and the sparse memory of the pixel TMs is not reported.
Replace l.517 third observation with: "Third, in the sparse format the memory of a TM follows the number of included literals rather than the input width. In that format, TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ need 1.3$\times$ and 1.5$\times$ the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2."

R10-2 (Minor, notation, residual of N-17). Four symbol clashes remain.
(a) q is the thermometer length at l.94 and the bit index in Eq. (2) (l.144, "q=1,2,3") and l.149 ("b_{j,q}"). Fix: Eq. (2) "b_{j,i}=\big[s_j>\theta_{j,i}\big],\quad i=1,2,3," and l.149 "A literal of the form $b_{j,i}$ or its negation". This also matches l.94 ("Bit $i$").
(b) The class index c in Algorithm 1 (l.180 to l.183) clashes with the bias vector $\mathbf{c}$ (Eq. 1, l.136, Algorithm l.174). Fix: "\For{each class $\kappa$}", "$v\gets$ score of class $\kappa$, clipped to $[-T,T]$", "$P\gets(T-v)/2T$ if $\kappa=y$, else $(T+v)/2T$", "Give each clause of class $\kappa$ feedback ...".
(c) l.164 defines $s=\mathrm{round}(d/S)$, the FPTM draw count (24 for d=4704). Elsewhere s is the standard TM specificity (l.64; vanilla TM and CoTM s=10 at l.272, Table 7 caption, Table S1), and bold s is the reservoir state. Keeping s as the standard notation requires not redefining it at l.164. Replace "If the clause output is zero, $2s$ randomly chosen automata move one state toward exclusion, $s$ for the input bits and $s$ for their negations. Here $s=\mathrm{round}(d/S)$, so the parameter $S$ sets the specificity of the clauses." with "If the clause output is zero, $2\,\mathrm{round}(d/S)$ randomly chosen automata move one state toward exclusion, half for the input bits and half for their negations. The parameter $S$ thus sets the specificity of the clauses."
(d) v is a real value at l.94 and the class score at l.162. Fix l.94: "A thermometer code represents a real value $u$ by $q$ bits. Bit $i$ equals one when $u$ exceeds the threshold $\theta_i$~\cite{buckman2018thermometer}." and "A single literal therefore expresses ``$u$ is above $\theta_i$'' or ``$u$ is below $\theta_i$''."

R10-3 (Minor, citation accuracy, residual of N-7). l.66: the trailing "also with noisy training data" can still be read as covering IDENTITY, NOT and XOR. Replace the sentence with: "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}. A further analysis proves convergence for the AND and OR operators and for operators of $k$ bits, also with noisy training data~\cite{zhang2026convergence}."

R10-4 (Minor, completeness of the inference cost). l.424 reports only the readout time (median 4.0 us). Table S6 and Table 1 give the reservoir pass per image directly: 0.19 ms (Fashion-MNIST) to 0.39 ms (GTSRB), median 0.34 ms, which an FGCS reviewer will compute. State it, in the system framing the paper already uses. Also, Table S6 gives 0.9 us as the minimum, not 1 us.
Replace "The trained RvFTM readout classifies a test image in 4.0~$\mu$s as a median over the datasets, from 1~$\mu$s to 595~$\mu$s, on the same processor. The longest time occurs on CUB birds, with 199 classes." with "The trained RvFTM readout classifies a test image in 4.0~$\mu$s as a median over the datasets, from 0.9~$\mu$s to 595~$\mu$s, on the same processor. The longest time occurs on CUB birds, with 199 classes. The software reservoir pass takes 0.19 to 0.39~ms per image on this processor (Supplementary Table~S6). A physical reservoir performs this step in the front end."

R10-5 (Minor, abstract). The title claims memory efficiency, but the abstract reports no memory result. Add after "Its accuracy matches that of a logistic regression readout of the same reservoir bits.": "Its model memory, including the reservoir, fits within 128 KB on 13 of the 20 datasets." (l.424, stats.json: 13). Optionally add the same as a highlight: "Model memory, including the reservoir, within 128 KB on 13 of 20 datasets" (72 characters).

R10-6 (Nit, units). l.433 "On CUB birds, RvFTM stores 5.1 million literals, which exceeds the dense CoTM$_\mathrm{R}$." compares a literal count with a model memory. Replace with "On CUB birds, RvFTM stores 5.1 million literals, or 9,963~KB." (Table 4 already shows the CoTM$_\mathrm{R}$ value.)

R10-7 (Nit, grammar). l.482 "With twice the clauses of RvFTM, RvFTM exceeds TM$_\mathrm{R}$ on 19 of 19 datasets, by 13.9\% on average." (dangling modifier). Replace with "RvFTM exceeds TM$_\mathrm{R}$ with twice its clauses on all 19 datasets, by 13.9\% on average."

R10-8 (Nit, scope). l.484 "RvFTM thus combines the highest TM accuracy with the smallest geometric mean memory among the TMs on the reservoir bits." The sparse memory is reported only for the TMs of Table 7. Replace "among the TMs on the reservoir bits" with "among the TMs of Table~\ref{tab:budget}".

R10-9 (Nit, traceability). l.433 cites Table S4 for "21.2 to 34.1 literals" per clause, but Table S4 lists only totals. Add a column "Literals per RvFTM clause" to Table S4 (literals / nK): Fashion-MNIST 24.3, PlantVillage 27.6, Fruits-360 30.8, Magnetic tile 375.6, Sign digits 33.4, Face mask 29.1, Pavement types 27.2, Oxford-IIIT Pet 29.0, Animals (6) 23.0, CUB birds 254.6, Carbon defects 27.1, Brain MRI 28.7, Intel scenes 24.0, EuroSAT 24.4, Malaria cells 23.4, Concrete crack 30.2, GTSRB 28.6, Weather 34.1, HAM10000 84.8, FER-2013 21.2. Caption: "... and input width in bits. The last column divides the RvFTM literals by the $nK$ clauses."

R10-10 (Nit, datasets). The main text never says that HAM10000 is a subset (Table 1 shows 5,008 images). Add to l.231 before "Supplementary Section~S1 gives further details.": "HAM10000 is used as a subset of 5,008 images with all seven classes."

R10-11 (Nit, wording). l.335 "(Holm corrected $p=1.5\times10^{-5}$ and $p=1.5\times10^{-5}$)" to "(Holm corrected $p=1.5\times10^{-5}$ for both)".

R10-12 (Nit, wording). l.384 "on 10 of the 10 datasets" to "on all 10 datasets".

R10-13 (Nit, precision). l.166 "Most clauses include few literals, so the model is sparse." The mean clause holds 21 to 34 literals (l.433). Replace with "Each clause includes a small fraction of the $2d$ literals, so the model is sparse."

R10-14 (Nit, precision). l.339 "RvFTM leads all TMs." RvFTM-H has the better mean macro-F1 rank (2.00 vs 2.15). Replace with "RvFTM has the highest mean macro-F1 of the seven TMs."

R10-15 (Nit, highlights). Highlight 4 "7.6\% higher accuracy than the same machine on thermometer coded pixels": "the same machine" is unclear. Replace with "7.6\% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (71 characters).

R10-16 (Nit, Elsevier form). No funding statement. Elsevier asks for one. Add a "Funding" section with the grant, or, if there is none, "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."

R10-17 (Reviewer note, citation). rudin2026tripod: confirm before submission that DOI 10.1080/00207721.2026.2674268 resolves; it could not be checked in this session (search negative, doi.org blocked by the proxy).

## Part 3. PDF check (main.pdf 36 pages, supplementary.pdf 6 pages, both built 17:22 from the current sources)
- main.pdf contains the revised text (l.433 "21.2 to 34.1", Algorithm 1 "in parallel threads", "0.33 and 0.66", "nonempty clause", inference time). supplementary.pdf contains the sweep row in Table S1 and the inference column in Table S6.
- No "??", no "[?]", no TBD/TODO/XXX/FIXME, no placeholders in either PDF.
- Text color: all 62,786 glyphs of main.pdf and 9,989 glyphs of supplementary.pdf have gray level 0 (black). Rendered figure pages (7, 9, 15, 19, 20) contain no colored pixels; figures are grayscale.

## Recommendation: MINOR REVISION (text only, no new experiments; close to acceptance)

Counts (round 10): Major 0, Minor 5 (R10-1 to R10-5), Nit 11 (R10-6 to R10-16), reviewer note 1 (R10-17).
Round 9 status: 19 Resolved, 2 Partially (N-7, N-17, carried as R10-3 and R10-2), 1 not done by agreement (N-22).

All Major items of round 9 are resolved. Every number checked in the text, Tables 2 to 7 and the supplementary tables matches the regenerated mem.json and stats.json and the CSV files. Section 3 agrees with the reference FPTM code. The PDFs are clean. The remaining items are wording and notation fixes.

### Required fixes
1. R10-1: l.517, replace "At a comparable memory" with the stated 1.3x and 1.5x geometric mean ratios.
2. R10-2: notation: Eq. (2) index q to i; Algorithm 1 class c to kappa; l.164 drop the redefinition of s; l.94 v to u.
3. R10-3: l.66, split the convergence sentence so noise attaches only to zhang2026convergence.
4. R10-4: l.424, add the reservoir pass time per image (0.19 to 0.39 ms) and correct "1 us" to "0.9 us".
5. R10-5: abstract, add one memory result (within 128 KB on 13 of 20 datasets).
6. R10-17: confirm the rudin2026tripod DOI resolves before submission.

### Recommended
R10-6 to R10-16 (one line text edits, Table S4 column, HAM10000 subset sentence, highlight 4, funding statement).
# Review Round 11: FGCS final verification round (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex, supplementary.tex, highlights.tex, references.bib.
Data: image_comparison.csv, tm_compare.csv, budget_check.csv, multiseed_fptm.csv, mem.json, stats.json, FuzzyPatternTM_reference.jl.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Log
- Step 1 started: checking R10-1 to R10-17 against the revised sources.

## Part 1. Status of round 10 findings R10-1 to R10-17

| ID | Status | Reason |
|---|---|---|
| R10-1 | Resolved | l.517 third observation now uses the 1.3x and 1.5x geometric mean ratios in the sparse format; "comparable memory" removed. |
| R10-2 | Resolved | (a) Eq. (2) and l.149 use index i; l.94 "Bit i". (b) Algorithm 1 l.180 to l.183 use kappa. (c) l.164 "2 round(d/S) ... half for the input bits and half for their negations"; s now only the standard TM specificity (l.64, l.272) and bold s the reservoir state. (d) l.94 uses u. |
| R10-3 | Resolved | l.66 split into two sentences; noise attaches only to zhang2026convergence. |
| R10-4 | Resolved | l.424 "from 0.9 us to 595 us" and "The software reservoir pass takes 0.19 to 0.39 ms per image on this processor." The S6 pointer sits in the preceding sentence; acceptable. |
| R10-5 | Resolved | Abstract ends with "Its model memory, including the reservoir, fits within 128 KB on 13 of the 20 datasets." Optional highlight not added (optional). |
| R10-6 | Resolved | l.433 "RvFTM stores 5.1 million literals, or 9,963 KB." |
| R10-7 | Resolved | l.482 "RvFTM exceeds TM_R with twice its clauses on all 19 datasets, by 13.9% on average." |
| R10-8 | Resolved | l.484 "among the TMs of Table 7". |
| R10-9 | Resolved | Table S4 has the "Literals per RvFTM clause" column and the caption sentence (values checked in Part 2). |
| R10-10 | Resolved | l.231 "HAM10000 is used as a subset of 5,008 images with all seven classes." |
| R10-11 | Resolved | l.335 "(Holm corrected p=1.5e-5 for both)". |
| R10-12 | Resolved | l.384 "on all 10 datasets". |
| R10-13 | Resolved | l.166 "Each clause includes a small fraction of the 2d literals, so the model is sparse." |
| R10-14 | Resolved | l.339 "RvFTM has the highest mean macro-F1 of the seven TMs." (66.90 vs RvFTM-H 66.63: correct.) |
| R10-15 | Resolved | Highlight 4 "7.6% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (71 characters). |
| R10-16 | Pending author input (not a defect this round) | No Funding section yet. Must be added before submission. |
| R10-17 | Resolved (as agreed) | Bib entry: International Journal of Systems Science, 2026, note "In press", DOI 10.1080/00207721.2026.2674268, consistent with the Bar-Ilan CRIS record supplied by the author. |

Summary Part 1: 15 Resolved, R10-16 pending author input, R10-17 resolved as agreed.
- Step 1 done.
- Step 2 started: numeric checks against mem.json, stats.json, Table S6 and Table S4.

## Part 2. Numeric verification (step 2)

| Claim (location) | Recomputed | Verdict |
|---|---|---|
| TM_R sparse / RvFTM geo mean 1.3x, range 0.10x to 9.5x (l.484, l.517, l.524) | From Table 7 cells: 1.349, 0.099 to 9.52 (19 datasets). stats.json bc: 1.346, 0.0992 to 9.52 | Match |
| CoTM_R sparse / RvFTM geo mean 1.5x, range 0.27x to 2.5x (l.484, l.517) | From Table 7: 1.494, 0.271 to 2.52 (10 datasets). stats.json bc: 1.493 | Match |
| Table 7 sparse and dense cells | Recomputed from budget_check.csv literals with Table 1 formulas (reservoir 28,544 B): all 29 rows match to rounding | Match |
| Reservoir pass 0.19 to 0.39 ms per image (l.424) | Table S6 reservoir s / (train+val+test of Table 2, datasets): min Fashion-MNIST 13.4/70,000 = 0.191 ms, max GTSRB 15.3/39,209 = 0.390 ms, median 0.34 ms. stats.json 0.192 to 0.390 | Match |
| Readout inference 4.0 us median, 0.9 to 595 us (l.424) | Table S6: median 4.0, min 0.9 (Malaria), max 594.9 (CUB). stats.json 0.907 to 594.95 | Match |
| Within 64/128/256 KB on 9/13/16 datasets (abstract, l.424) | Table 6 RvFTM column and mem.json: 9/13/16 | Match |
| CUB birds 9,963 KB, 5.1 million literals (l.407, l.433, Table 7) | 2*5,067,131 + 2*100*199 + 28,544 = 10,202,606 B = 9,963.5 KB | Match |
| RvFTM range 37 to 9,963 KB (l.424) | mem.json 37.4 to 9,963.5 KB | Match |
| Table S4 literals per RvFTM clause | RvFTM literals / nK (n=200 for Fashion-MNIST, else 100): all 20 rows match to one decimal; 17 non outlier rows span 21.2 to 34.1 (l.433) | Match |
| Training 113 s median, 16 to 898 s; reservoir at most 25 s (l.424) | stats.json 113.35, 16.4 to 897.5, 24.97 | Match |

No numeric inconsistency found.
- Step 2 done.
- Step 3 started: full read of main.tex and house rule checks, then PDF checks.
- Note on numbering: in the PDF, Table 1 = memory formulas, Table 2 = datasets, Table 3 = accuracy, Table 4 = macro-F1, Table 5 = seeds, Table 6 = memory, Table 7 = doubled budget, Table 8 = published results. Part 2 uses these numbers.

## Part 3. Full read, house rules and PDF check (step 3)

Checked: abstract, introduction, contributions, Sections 2 to 7, declarations, highlights, supplementary, rendered reference list. Spot recomputed: 13 overall wins (Table 3 bold), 6 LogReg_R wins incl. 3 of the 4 smallest training sets, 12 of 20 macro-F1 wins vs LogReg_R, macro-F1 differences 10.5/10.2/0.6%, Magnetic tile macro-F1 13.9 to 17.0%, 37 images per class on CUB, 1.9 million MACs, 27.9 KB and 588 bytes, 17 wins and 2 ties over the five baselines with the 15 epoch CoTM_R (Malaria is the one loss). All consistent.

House rules:
- Mid sentence dashes: none (only TikZ "--"). "pp" / "percentage points": none. Semicolons: none outside TikZ.
- Hyphens: only proper names and established terms (RvFTM-H, Fashion-MNIST, Fuzzy-Pattern, macro-F1, Fruits-360, Oxford-IIIT, FER-2013, XNOR-Net, Y-Flash, CIFAR-10, Caltech-101, scikit-learn) and the Elsevier heading "AI-assisted".
- No "building on / following / closest to". No limitations section, no apologetic wording. "outside the scope of this comparison" (l.268) and the GTSRB/Fruits-360 validation sentence (l.231) are the agreed factual scope/protocol statements (round 6, round 9).
- No citations in the abstract or the contribution bullets. AI statement exact (l.536).
- Highlights: 5 bullets, 65 to 77 characters (limit 85). Abstract 193 words.

PDF check (main.pdf 36 pages, supplementary.pdf 6 pages, built 17:31 from the current sources; revised text present in both):
- No "??", "[?]", TBD, TODO, FIXME, XXX or placeholders in either PDF.
- Color: main.pdf content streams set only gray 0; all 42 pages rendered show zero colored pixels. Text and figures are black/grayscale.
- Reference list: one typesetting defect, see R11-1.

### Findings

R11-1 (Minor, reference typesetting). Reference [31] (rudin2026tripod) renders as "International Journal of Systems ScienceIn press (2026)". elsarticle-num prints the note field directly after the journal without a separator when volume and pages are absent.
Fix in references.bib: delete the line `note    = {In press},` and set `journal = {International Journal of Systems Science, in press},`. Expected output: "TRIPOD: three-action learning automaton for Tsetlin machine learning, International Journal of Systems Science, in press (2026). doi:10.1080/00207721.2026.2674268." Recompile and check the rendered entry (no TeX in this session, so the fix could not be test compiled here).

R11-2 (Nit, precision). l.519 "With a physical reservoir, the 9.5~KB of filter weights leave the digital memory." The 9.5 KB is 2400 weights plus 32 biases (9,600 + 128 bytes = 9,728 bytes). Replace with "With a physical reservoir, the 9.5~KB of filter weights and biases leave the digital memory."

R11-3 (Nit, reference style). Reference [19] (granmo2025graphtm) renders "arXiv:2507.14874 (2025)", while the other arXiv entries render "arXiv preprint arXiv:... (year)". In references.bib change the entry to @article and replace `howpublished = {arXiv:2507.14874},` with `journal = {arXiv preprint arXiv:2507.14874},` (optionally add `doi = {10.48550/arXiv.2507.14874}` as for granmo2018tm).

R11-4 (Nit, notation, optional). C denotes the number of image channels (l.131, Table 1 caption, Fig. 1) and the LogReg_R regularization value (l.272, Tables S1 and S2). Disambiguate at l.272: replace "and $C\in\{10^{-3},\dots,1\}$ for LogReg$_\mathrm{R}$" with "and the inverse regularization strength $C\in\{10^{-3},\dots,1\}$ for LogReg$_\mathrm{R}$".

- Step 3 done.

## Recommendation: ACCEPT after minor technical corrections (no new experiments, no scientific changes)

Counts (round 11): Major 0, Minor 1 (R11-1), Nit 3 (R11-2 to R11-4).
Round 10 status: 15 Resolved, R10-16 pending author input (funding statement), R10-17 resolved as agreed.

Every round 10 item is resolved. All new numbers (1.3x and 1.5x, 0.19 to 0.39 ms, 0.9 to 595 us, 13 of 20 within 128 KB, 9,963 KB, Table S4 literals per clause) match the data exactly. The PDFs are clean and black only.

### Required before submission
1. R11-1: fix the TRIPOD bib entry so "in press" is separated from the journal name.
2. R10-16: add the Funding statement (author input).
### Recommended
R11-2 (l.519 "weights and biases"), R11-3 (GraphTM arXiv format), R11-4 (C disambiguation).
