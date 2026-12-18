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
