# R1 Editor screening and review log (KBS, round 14)

## SUMMARY (top; updated at end)
- Scope: fits KBS (ML methodology and algorithms, computational intelligence, knowledge-based computer vision). Scope is not a desk rejection reason.
- Desk rejection risk: moderate (about 30-40%, my judgment). Drivers: 15-epoch training with no convergence evidence, no convolutional TM baseline, low absolute accuracy on some datasets (CUB, Oxford Pet), and a novelty that can read as a combination.
- Novelty/significance: moderate and solid. The reservoir lifts all three TM types. The FPTM readout is statistically equivalent to LR (TOST p = 0.003). It uses 1.4-1.5x less memory than other TMs in the same sparse format. Prior-art search on the core combination was not run, for confidentiality.
- Verification: about 60 numerical claims recomputed from Tables 3-8 and S3-S6. All hold except the items below.
- Inconsistencies: (F1) abstract says each task changes only the readout, but thresholds are fitted per dataset; (F2) RvFTM-H mean rank 2.27 in text vs 2.28 in table; (F3) FMNIST RvFTM 89.80% (Tables 3, 9) vs 89.66% (Table S5, same configuration); (F4) cover letter 19/20 (RvFTM or RvFTM-H) vs abstract 17+1 tie (RvFTM alone), both correct but misaligned; (F5) the 89.61% FMNIST figure uses 30 epochs, while the same paragraph says 15. Highlights were not provided.
- Major: M1 convergence/epochs; M2 convolutional CoTM baseline; M3 recurrence ablation (W = 0); M4 pixel booleanization fairness (2 bit fixed vs 3 bit quartile).
- Recommendation: MAJOR REVISION.

---

## Incremental log

### [1] Cover letter read
- Claims: 20 datasets; vs five baseline TMs "on the same pixel and reservoir encodings, all trained for the same number of epochs, RvFTM or its hybrid variant is the most accurate on 19 of the 20 datasets"; +7.4% over FPTM on pixel bits; matches LR on same reservoir bits "while its readout stores literal indices and no real valued weights".
- Scope sentence: "machine learning methods and logic based, knowledge oriented classifiers".
- Code URL given. No funding. Sole author. Transfer from Elsevier service.
- To check: 19/20 (cover letter, RvFTM or RvFTM-H) vs abstract (RvFTM alone: best on 17, ties on 1). Not necessarily inconsistent (different subjects), but must be verified against tables.

### [2] Abstract, Introduction (paper lines 1-112)
- Abstract: "most accurate on 17 datasets and ties on 1" (RvFTM only); +7.4% avg; matches LR readout; model memory incl. reservoir fits within 128 KB on 13/20.
- Abstract opens with "Edge platforms with fixed front ends and small digital memories" motivation, but no hardware is evaluated; the fixed front end motivation is only argued.
- Intro: clear, short. Contributions list 4 items (method + hybrid, 20 dataset evaluation, memory metric, statistics).
- "588 bytes of reservoir bits ... against 3072 bytes of 8 bit pixels": 4704 bits = 588 B. OK arithmetic.
- Contribution 3 "We define a model memory metric": a metric definition is weak as a contribution; fine as an evaluation item.
- Contribution wording of "compare it with two real valued reservoir readouts" (LR + ?), to check.

### [3] Section 2 Background (lines 114-298)
- Very long related-work (lines 116-298): ~112+ refs. Extensive listing of TM hardware and reservoir works, many only listed, not positioned. A KBS reader would find the TM hardware paragraph (lines 156-175) only weakly relevant to the method. Possible editor remark: trim.
- Positioning statements are factual, no judgment of prior work. OK.
- Fashion-MNIST SOTA numbers from TM literature are cited (CTM 91.5, CoTM 86.79/91.18, Drop Clause 92.5, Composites 93.0, FPTM 92.18/93.19/94.68). Will check what RvFTM reaches on FMNIST.

### [4] Section 3.1-3.3 (lines 299-400)
- Reservoir: leaky ESN reading columns; F=32, k=5, p=4, rho=0.9, a=0.3, g=4, seed 1. 32x32x3 -> 28x28 positions -> 7x7 pooled -> 1568 states. Arithmetic check: 28/4 = 7, OK. 32*49 = 1568 OK.
- Stored weights: filters 32*5*5*3 = 2400 OK. Recurrent: three FxF matrices = 3*1024 = 3072 OK. Biases 32 OK.
- MACs: input 28*28*2400 = 1.88M OK ("about 1.9 million"). Recurrence: 28*28 positions * 3*32*32 = 2.41M OK.
- Note: "W is scaled to a spectral radius rho<1": W is a banded block matrix built from three FxF blocks; it should be stated whether the spectral radius is of the full (H-k+1)F x (H-k+1)F matrix or of a block. Minor clarity issue.
- Thermometer: 3 bits per state at training quartiles -> 4704 bits. Hybrid: 2 bits per pixel channel -> 6144 + 4704 = 10,848 OK.
- FPTM: n=100 clauses per class (200 for FMNIST). TA 256 states, include limit 200 (unusual; to check consistency with supplementary).

### [5] Sections 3.3 end, 4, 5 (lines 400-620)
- FPTM feedback description is clear. Literal budget L=16, LF=8, T=20, S=200.
- Model memory metric (Sec. 4, Table 1): formulas consistent. Check MR for 32x32x3: 4*(32*75+3*1024+32)=4*5504=22,016 B; Mtheta=12*1568=18,816 B; sum 40,832 B = 39.875 KB -> "39.9 KB" OK.
- Datasets (Table 2): 20 datasets, all resized to 32x32x3 (FMNIST 28x28x1). Fine grained sets (CUB 199 classes, Oxford Pet 37) at 32x32 give near chance accuracy (3.75%, 11.98%). A reviewer will ask why these are included; they add little evidence. Note: CUB has 200 classes officially; Table 2 says 199. Needs a one line explanation (supplementary may hold it; check).
- Settings: all TMs 15 epochs (8 on Fruits-360), fixed hyperparameters across datasets. FPTM reference used 1000 epochs on FMNIST. 15 epochs with untuned baselines is a likely reviewer objection (undertrained baselines, esp. vanilla TM at 45% on Fruits-360, 28% on GTSRB). Equal epochs is fair, but whether 15 epochs is converged must be shown (learning curves or a longer run subset).
- Statistics: Friedman + Wilcoxon + Holm. 3 seeds on 10 datasets only for FPTM family and linear readouts. OK but TM baselines single seed.
- Hardware: 2 core Xeon, 7 GB. Explains short training. Not to be put as excuse; but reviewers will see it.

### [6] Table 3 verification (recomputed from the table values)
- Means: all 9 match the table (63.32, 70.76, 71.56, 50.75, 55.23, 61.10, 67.65, 69.63, 71.10). OK.
- Mean ranks recomputed: 6.175, 2.575, 2.275, 8.65, 7.975, 6.55, 4.325, 3.525, 2.95. Table prints 2.28 for RvFTM-H (rounding 2.275 up), text line 669 says "RvFTM-H has the best mean rank, 2.27". INCONSISTENCY (minor): use 2.28 in both, or print 3 decimals. Similarly 6.18, 2.58, 7.98, 4.33, 3.53 are round-half-up; text should follow the table.
- Friedman p = 7.30e-23 recomputed. OK.
- "RvFTM or RvFTM-H most accurate of seven TMs on 19 datasets" OK (exception Malaria, CoTMR 80.81 vs 80.57, diff 0.24 OK).
- "most accurate of all nine models on 11" OK.
- "RvFTM alone exceeds the five baseline TMs on 17 datasets and ties on 1" OK (tie Weather with CoTMR 83.93; losses Carbon defects, Malaria).
- RvFTM > FPTM on all 20, mean gain 7.44%, max 25.53% GTSRB, top 5 list OK. Holm p 1.9e-6*8 = 1.5e-5 OK.
- TMR > TM on 14, +4.48% OK. CoTMR > CoTM on 19, +6.55% OK. RvFTM > TMR on 20, +15.5% OK. RvFTM > CoTMR on 17 (1 tie), +3.1%.
- RvFTMV mean 71.96%: bounds from table are [70.07, 72.25], so plausible; cannot verify without validation data.
- RvFTM vs LogRegR: RvFTM wins 12/20, mean diff -0.34%, Wilcoxon p = 0.81. RvFTM vs RidgeS p = 0.39. RvFTM-H vs LogRegR p = 0.33. So "matches LR" is statistically supported as "no significant difference" (not equivalence). Abstract wording "matches" acceptable if the text frames it as no significant difference.
- Abstract "most accurate on 17 datasets and ties on 1" is vs. the five baseline TMs only; reads correctly in context ("Compared with five baseline Tsetlin machines"). Cover letter "RvFTM or its hybrid variant ... 19 of the 20" also correct. Both true, but the abstract and cover letter quote different headline numbers for the same comparison. Recommend aligning (pick one).
- Note: LogRegR has the highest single accuracy on several datasets; RidgeS best on 5 (Magnetic tile, Sign digits, Oxford Pet, CUB, GTSRB, FER, Malaria). RvFTM is not best of all nine on 9 datasets; text is honest about this (11 of 20).

### [7] Sections 6.1 (rest) to 7, back matter (verified by recomputation)
- RvFTM vs TMR/CoTMR Holm p (1.5e-5, 8.9e-3) reproduced from Table 3 (raw x8, x4). OK.
- RvFTM vs LogRegR: 95% paired t CI [-1.47, 0.79] reproduced; TOST (2% margin) p = 0.0031 reproduced. OK. Equivalence claim is properly supported. Good.
- Holm p for RidgeS (0.82) and LogRegR (0.82): reproducible only by mixing exact (RidgeS 0.409 x2) and asymptotic (LogRegR 0.81) Wilcoxon p values. Minor: state the Wilcoxon variant (exact/normal approximation) and apply it consistently.
- Table 4 macro-F1 means and ranks reproduced from Table S3 (TM mean 45.03 vs printed 45.02, rounding). Macro-F1 diffs 5.3%, 9.8%, 0.8% OK; RvFTM > LogRegR F1 on 11/20, p = 0.96 OK. Magnetic tile 15.3-17.0% OK.
- Table 5 (3 seeds): mean gain 6.6%, Wilcoxon p = 2.0e-3 OK; RvFTM above LogRegR on 3/10 (2 ties: Brain MRI, HAM10000), mean diff 0.94% for LogRegR, p = 0.64 OK. "gain exceeds larger SD except Carbon defects and Weather" OK.
- Table 6 memory: geometric means reproduced (83.5, 146.9, 180.4, 1468, 1214, 3089, 2486, 91.5, 239.7). 64/128/256 KB counts (5/13/15) OK. RvFTM FMNIST 127.5 KB (fits 128 KB by 0.5 KB). CUB RvFTM 14,842 KB reproduced from Table S4 literal count. Reservoir+thresholds 39.9 KB (32 bit), 10.0 KB (8 bit) OK.
- Table 7 8 bit: RvFTM geo 96.5 -> 97 OK; 14 datasets <=128 KB OK; LogRegR 60 KB, smaller than RvFTM on 18 OK; RidgeS 23 OK.
- Table 8: RvFTM > TMR(2n) on 19/20, +13.6% OK; sparse ratios 1.46x (0.07-9.4) and 1.40x (0.11-2.5) OK. Table 8 CoTMR dense = Table 6 CoTMR, accuracies match Table 3. OK.
- Table 9: 3.0% and 1.4-4.9% gaps OK. RvFTM 20 clauses 89.61% at 99 KB reproduced (35.8k literals, 28x28x1 reservoir). But that model uses 30 epochs and L=150, LF=75 (Fig. 4 caption, Table S1); Sec. 6.5 text says "RvFTM ... trains for 15 epochs" in the same paragraph. Minor: name the 30 epochs next to the 89.61% figure.
- Training time: epoch ratio 0.76x, faster on 19 (exception FMNIST), median 60 s (6-552 s), reservoir pass <= 90.4 s, readout inference median 12.7 us, reservoir 0.53-1.00 ms per image: all reproduced from Table S6. CoTM 6.1x training-time claim (Sec. 5.3) has no supporting table. Minor: add CoTM/CoTMR times to Table S6.
- Literal budget: L = 16, but the average RvFTM clause holds 21.7-36.8 literals on 17 datasets and 79.8-379.8 on the other three. The text explains overshoot in one sentence (line 423-424), yet the mean is above L on every dataset. A TM reviewer will ask what L does in practice. Fix: one or two sentences, or a short measurement of clause length vs L.
- Outlook paragraph: 21.5 KB weights, 18.4 KB thresholds OK.
- Conclusion consistent with abstract (17 + 1 tie, 7.4%, matches LR, 1.5x memory, 13.6%).
- Discussion repeats the same numbers. Consistent.
- References: [12] TCAS-I 2026 with DOI OK; [62] and [63] lack volume/pages/DOI ([63] is a self-citation, ESWA 2026). Minor: complete. No "??", TBD or TODO in paper or supplementary text.
- Highlights: NOT among the files provided, so they could not be checked.

### [8] Supplementary verification
- S1 dataset split sizes consistent with Table 2 (e.g., GTSRB 39,209 = official training set; CUB 9,417 images, 199 classes, explained as a distribution variant).
- Table S1 settings consistent with the main text (T, S, L, LF, epochs, TM/CoTM settings, doubled budget).
- Table S4 input widths reproduced (FMNIST 3,136/3,456/6,592; RGB 6,144/4,704/10,848). Literals per clause reproduced.
- **INCONSISTENCY (moderate): Table S5 lists the selected configuration (Local, F=32, rho 0.9, a 0.3, g 4, 200 clauses, 15 epochs) with Fashion-MNIST TEST accuracy 89.66%, but Table 3 and Table 9 report RvFTM on Fashion-MNIST at 89.80%.** Same configuration, same settings, different number. Likely a rerun with thread nondeterminism. Table S3 note also discloses a second FPTM Fashion-MNIST run (88.59% vs 88.74%). Fix: state in S5 that the screening run is a separate run and that the multithreaded FPTM implementation is not bit reproducible, or report the same run in both places.
- Table S5: g = 6 gives higher test accuracy (90.02%) than the chosen g = 4 (89.66%); selection by validation is correct and should stay as is. No issue, only note that a reviewer may ask.
- S3, S4, S6 sections hold only tables, no text. Acceptable.

### [9] KBS aims and scope check (web, generic query only)
- Source: Elsevier journal page for KBS (shop.elsevier.com/journals/knowledge-based-systems/0950-7051). Topics "not limited to": machine learning theory, methodology and algorithms; data science; knowledge presentation and engineering; recommender systems; intelligent decision support and prediction; computational intelligence systems; data-driven optimization; cognitive interaction/BCI; knowledge-based computer vision techniques. Stated aim also includes "new knowledge-based intelligence models, methods, systems and tools" and practical applications.
- VERDICT scope: FITS. A new ML classifier (logic based TM readout on fixed reservoir features) with image classification evaluation falls under "machine learning methodology and algorithms", "computational intelligence systems" and "knowledge-based computer vision". Scope itself is not a desk rejection reason.

### [10] VERDICT: desk rejection risk
- Estimate: moderate, about 30 to 40% (my editorial judgment, not a journal statistic).
- Real reasons (venue independent):
  1. Training budget: all TMs at 15 epochs (8 on Fruits-360) with one hyperparameter set. No evidence of convergence. Baselines look undertrained (vanilla TM 28% on GTSRB, 45% on Fruits-360). An editor sees "weak baselines".
  2. Missing standard TM image baseline: the convolutional TM / convolutional CoTM is the established TM method for images and has no trained feature extractor, yet it is evaluated only through published Fashion-MNIST numbers (Table 9).
  3. Low absolute accuracy on several datasets (CUB 3.75%, Oxford Pet 12%, FER 43%) with no reference point. An editor may read this as weak results. These two datasets add little evidence.
  4. Incremental appearance: fixed random feature extractor + existing FPTM readout. The contribution must read as more than a combination.
- What reduces it: items M1 to M3 below; align headline numbers (cover letter vs abstract); fix the abstract statement about per task changes; cover letter sentence that states the novelty in one line (first logic based readout of reservoir states, gains across all three TM types, accuracy equivalence with LR readout established by TOST).

### [11] VERDICT: novelty and significance (KBS reader view)
- Novelty: moderate. The idea (booleanized reservoir states read out by a TM) is new to me relative to the cited literature; the paper cites no prior TM on random or reservoir features. I did NOT run a prior-art web search on this combination to protect confidentiality, so this is unverified.
- Strongest results: reservoir lifts all three TM types (FPTM +7.4% on 20/20, CoTM +6.5% on 19/20, TM +4.5% on 14/20); FPTM readout statistically equivalent to LR on the same bits (TOST p = 0.003); 1.4-1.5x less memory than other TMs in the same sparse format; 20 datasets with proper nonparametric statistics. These are solid and well verified.
- Weaker for a KBS reader: no learned rule is shown, although KBS readers value logic/knowledge representation; memory advantage holds only among TMs (LogRegR in 8 bit is smaller on 18/20 at equal accuracy, Table 7), which the paper reports openly.

### [12] VERDICT: clarity of abstract, introduction, contributions
- Abstract: clear, short sentences, correct numbers. One factual inaccuracy (see F1 below). Opening sentence on "fixed front ends" motivates hardware that is not evaluated; acceptable as motivation.
- Introduction: concise and readable. Problem and gap are stated in two sentences (lines 65-68). Good.
- Contributions: items 3 ("we define a model memory metric") and 4 ("we analyze the results with nonparametric tests") are evaluation practice, not contributions. Suggest folding them into item 2 and adding the finding that the reservoir lifts all three TM types and that the FPTM readout is equivalent to LR on the same bits.

### [13] VERDICT: factual consistency (abstract, text, tables, conclusion, cover letter; highlights not provided)
- F1 (fix): Abstract line 21-22 "One fixed reservoir configuration serves all tasks, so each task changes only the logic readout." The thermometer thresholds (18.4 KB, per state quartiles) are fitted per dataset (Fig. 1 caption, Sec. 3.2). Fix: "... so each task changes only the thresholds and the logic readout." Same wording in the Outlook ("each task would change only the digital readout") is acceptable because the digital side holds the thresholds, but say so.
- F2 (fix): RvFTM-H mean rank: Table 3 = 2.28, text line 669 = 2.27 (true value 2.275). Use one value.
- F3 (fix): Fashion-MNIST RvFTM test accuracy 89.80% (Tables 3, 9) vs 89.66% for the same selected configuration in Table S5. Explain the separate run or report one number.
- F4 (align): Cover letter headline "RvFTM or its hybrid variant is the most accurate on 19 of the 20 datasets" vs abstract and conclusion "RvFTM is the most accurate on 17 datasets and ties on 1". Both correct (verified), but different subjects. Use the same statement in both.
- F5 (minor): Sec. 6.5 gives 89.61% at 99 KB in a paragraph that says RvFTM trains for 15 epochs; that model trains for 30 epochs with L = 150, LF = 75.
- F6 (minor): Holm p values for RidgeS/LogRegR (both 0.82) mix exact and asymptotic Wilcoxon p values.
- F7 (minor): Table 4 TM mean macro-F1 45.02 vs 45.03 from Table S3 (rounding).
- Everything else checked (about 60 numerical claims) is consistent and reproducible from the tables.

### [14] VERDICT: major issues (reviewer), each with a fix
- M1 Training budget and convergence. Show validation accuracy vs epoch for all seven TMs on 3-4 datasets, or rerun a subset at 50-100 epochs for all TMs. If ranking holds, state it in one sentence in Sec. 5.3.
- M2 Convolutional TM baseline. Add the convolutional CoTM (TMU) on pixel bits at the same epochs on all or a representative subset of datasets, with its model memory. It has no trained feature extractor and is the standard TM image method.
- M3 Recurrence ablation. Add rho = 0 (W = 0, same filters, same pooling) to Table S5 or to the main text, on Fashion-MNIST and 2-3 more datasets. It isolates the effect of the recurrent dynamics from that of the random filters and pooling, and it supports the use of the term reservoir.
- M4 Booleanization fairness. Pixels get a fixed 2 bit code (0.33/0.66); reservoir states get 3 bit per feature quartiles. Add the FPTM on 3 bit per pixel quartile thermometer for a few datasets, or justify the choice in one sentence. This separates the reservoir gain from the gain of adaptive thresholds.

### [15] Minor issues
- m1 Spectral radius: state whether rho refers to the full banded recurrent matrix or to one F x F block.
- m2 Notation: specificity is "s" (Sec. 2.1, Table 8, TMU) and "S" (FPTM). Define both once.
- m3 Literal budget L = 16, but mean clause length is 21.7-36.8 (and up to 380). Add one or two sentences on why, or report the effect of L.
- m4 Add CoTM/CoTMR training times to Table S6 to support the 6.1x claim.
- m5 Reproducibility: state that multithreaded FPTM runs are not bit reproducible (two FMNIST discrepancies).
- m6 Complete references [62] and [63] (volume, pages, DOI). [63] is a self-citation.
- m7 Optionally show 2-3 learned clauses (as threshold conditions on state regions) for one dataset; this is what KBS readers expect from a logic based classifier. (Not a reframing; one small figure.)
- m8 Related work is long (about 140 references); the TM hardware paragraph could be shortened. Optional, given reviewer coverage goals.
- m9 Highlights were not supplied for this screening; check them against F1-F4.

### [16] RECOMMENDATION: MAJOR REVISION
- Not reject: scope fits, the method is clear, the evaluation is broad and statistically sound, and all numbers verify.
- Not minor: M1-M4 need new experiments that a TM-literate reviewer will very likely request.
