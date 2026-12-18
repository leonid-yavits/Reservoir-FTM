# Q2 revision fix check (round 16 vs round 15 logs)

## SUMMARY AND RECOMMENDATION: MAJOR REVISION (driven by OPEN-RUNS); text side is close to minor
- 61 round 15 items checked: 18 FIXED, 15 PARTLY, 22 NOT fixed (most are minor and fixable by text), 6 OPEN-RUNS or needing new runs (validation split, 200 epochs).
- Fixed well: cover letter numbers, Holm p printed 0.058, linear grid extension (verified on all 28 edge selections), Table S2 per seed, convergence text, literal counts, FER tie (13), Table 8 peak/mean labels, Fig. 4 sentence, [28] wording, 19-dataset selection note, platform split.
- Still open by text: seed sentence in Sec 3.1 l.143 plus Fig. 1 caption plus Highlight 2; TM_R vs TM_R^2n naming (Sec 6.4, Fig. 3 caption, Sec 6.6); Sec 6.6 "exceeds logistic regression in accuracy" (p = 0.058); highlights untouched; S7 caption; empty S3/S4/S6 headings.
- New error: the added "bound from above" timing claim is false on 1 to 3 datasets (Animals, Intel, Malaria literals at epoch 3 below the final models; 1 ms timer floor).
- No wrong numbers found in any changed value.
- Exact replacement texts T1 to T24 are listed at the end.


## Progress log
- Read COMMON.md (round16). Known OPEN-RUNS: rho=0 / no-memory ablation, 8 bit reservoir accuracy, 3 level pixel code for FPTM, LogReg on hybrid bits, conv CoTM baseline, TM baseline tuning, small quantized CNN baseline.
- Read round15 logs r1-r6 (all MAJOR/MINOR items extracted).
- Diffed round15 vs round16: cover letter changed 18->19, 7.3->7.1, 1.41->1.23 (paper value to be checked); highlights UNCHANGED; paper 1241 diff lines; supplementary 160 diff lines.
- Read paper.txt l.1-680 (abstract to Sec 6.1 start). Observations:
  * Sec 3.1 convergence text rewritten (0.1 after 14, 0.02 after 28, 20 sequences): R2-M2 FIXED (normalization defined as distance / initial distance).
  * Sec 3.1 "A seed sets the random filters..." added, explicit "the seed is 1" removed, BUT "One reservoir configuration and one seed serve all 20 datasets." still at l.356: seed contradiction only PARTLY fixed. Fig. 1 caption unchanged ("The reservoir is the same for all datasets").
  * Sec 2.1 [28] sentence: "noisy training data" removed: R3-m1 FIXED. [12] now "convolutional coalesced TM", 84.54% added: R3-m3 partly (the "mean accuracy of" for CoTM 86.79% not added).
  * Contribution bullet 4 now "three seeds for every model": R4/R6 FIXED.
  * Sec 4 working memory: pooling sums added, total about 5.4 KB: R5-M6 PARTLY (no flash/SRAM statement yet, check 6.3); R2-m4 FIXED.
  * Sec 5.3: "The other 19 datasets play no part in this selection": R2-m2 FIXED. Platform: "training runs execute on a multicore server", timing on 2 core Xeon: R4-4/R5-M2 FIXED in substance (server CPU and thread count not named).
  * Abstract: "On average, it is also more accurate than a logistic regression readout": R6-5 FIXED (no number given).
  * Friedman p changed 9.4e-23 -> 7.1e-23, mean ranks RvFTM 2.58, RidgeS 3.95, LogRegR 3.15: linear_ext merge changed linear results. VERIFY against gen/acc.json.
  * NEW TEXT Sec 5.2: "For Fashion-MNIST they form a 4 bit thermometer with thresholds 0, 0.25, 0.5 and 0.75" -> VERIFY vs code and vs Sec 3.2 (2 bit, 0.33/0.66) and Table S1.
  * Unchanged: Sec 2.3 "save up to 32 times the weight memory"; Sec 3.1 "Each design choice serves the readout."; Sec 3.1 ESP caveat sentence; Sec 3.3 [47] sentences still split the Type I description (R3-m4 NOT fixed); Sec 5.1 GTSRB/Fruits validation sentences (house-style caveat, R6 minor; R2-m1/R3-m7 split not changed = OPEN or not fixed).
- Read paper.txt l.680-1450 (Sec 6 to end). Observations:
  * 6.1: RvFTM vs RidgeS "13 datasets" (R4/R6 FIXED). Holm p now printed 0.058 for both RidgeS and LogRegR (R1-M3/R4-1 print issue FIXED; numbers changed after linear_ext merge, VERIFY). LogRegR gap 1.23% (was 1.24). Pet/CUB "below 16%" sentence still inside LogRegR paragraph (R6-R14 NOT fixed). Macro-F1 "highest of the seven TMs" unchanged (R6 NOT fixed; 70.12 > LogRegR 67.55, so highest of all nine).
  * 6.3: Pareto statement added (R1-M4 PARTLY: 32 bit only; at 8 bit RidgeS 23 KB/69.89% dominates FPTM 69 KB/65.30%, and LogRegR 60 KB/71.20% joins the front). Timing labelled "after three training epochs ... bound ... from above" (R5-M1/R4-5 PARTLY: label only, not re-timed; 1 ms timer floor not addressed). "dominates ... on 19 datasets" (R6-6 FIXED). Literal counts 19 of 20 (FIXED). Fig. 4 sentence (R3-m2 FIXED), seed 1 labels (R4 FIXED). "0.76x" epoch ratio still not labelled epochs 2-3 in main text (R5-m2 NOT fixed). "at most 90 s" unchanged (trivial).
  * 6.4: TMR^2n notation used (R6-4 FIXED in 6.4), CoTMR weight sentence corrected (R3-M3 text PARTLY), 8 bit sentence "1.31x, smaller on 6" added (R5-M4 FIXED in text, no Table 6 row). "highest TM accuracy" unchanged (R6-R9 NOT fixed; CoTMR higher on 4 datasets of Table 7).
  * Fig. 3 caption still "Table 7 reports TMR and CoTMR in the sparse format" (R6-R7 NOT fixed).
  * 6.5: excuse list still present (R6-R12 NOT fixed). Table 8: peak/mean labels and RvFTM peak rows 90.46/91.12 added, 65 nm chip row added (R3-M4 FIXED, R5-m6 FIXED). Minor: Drop Clause, TM Composite and FPTM 94.68 rows have no peak/mean label.
  * 6.6: second observation "the FPTM exceeds logistic regression in accuracy" (should be mean accuracy; not significant after Holm). "TMR and CoTMR need 2.7x and 1.7x" without 2n. "RvFTM is more accurate than the five baseline TMs on 16 datasets." still appended to third observation (R6 NOT fixed).
  * Data availability "on reasonable request" (R1-m12 NOT fixed).
  * Sec 5.4: "For the FPTM, the seed also sets the sample order and the random feedback draws" (R3-m5 FIXED for TMU wording; Hogwild nondeterminism not stated).
- Verified stats.json: Friedman 7.1e-23, Holm RvFTM vs LogRegR and vs RidgeS 0.0577 (printed 0.058, correct), Wilcoxon 0.0192 (0.019 correct), CI 0.30-2.17, RidgeS 13 W/1 T/6 L, mean ranks 2.575/3.95/3.15, macro-F1 p 8.3e-3, Table 4 values: all MATCH the revised text.
- Verified linear grid extension (linear.csv + linear_ext.csv): every edge selection (28 seed runs) has a run at the next decade; selection rule = max val, ties to first row, extension while improving: MATCHES new Table S1 text. Table S2 now lists all three seeds and matches. R1-M3 grid part, R4 Table S1/S2 items FIXED. Holm p is still not below 0.05 (0.058), so the readout claim vs LogRegR remains "higher mean accuracy" only; LogReg on hybrid bits = OPEN-RUNS.
- Supplementary: S1 seeds fixed ("seeds 1, 2 and 3"); S5 cites Rodan and Tino; S3/S4/S6 headings still empty; Table S7 Weather 88.10 fixed, but Brain MRI FPTM 0.63, Intel RvFTM-H 0.56, GTSRB RvFTM-H 0.55 mis-rounding NOT fixed (not re-verified by me; R4 computed exact values); S7 caption still says seed sets "the random feedback draws of the TMs" (contradicts revised Sec 5.4, R3-m5 PARTLY); S7 still lacks TM, TMR, CoTM (R1-m5 NOT fixed). Table S6 caption: whole table "on an Intel Xeon ... two cores", but the LogRegR fit column is read from h100 linear.csv/linear_ext.csv (paper_analysis.py FIT -> TT logreg) of the multicore server: R4-4 Table S6 part NOT fixed (values now changed: 81.6, 122.1, 259.6 ...).
- References: Lukosevicius 2012 practical guide added [116], Rodan and Tino in supplement; Manjunath and Jaeger 2013, Jaeger 2001 STM, Yilmaz 2014 not added; 20 Gallicchio-group references unchanged; [111] gal_rescnn2026 unchanged (not re-verified, no web search allowed). R2-M4 PARTLY.
- Highlights unchanged: "One fixed reservoir serves 20 datasets" (R1-m2 NOT fixed), "Exceeds ..." without subject, "7.1% more accurate" without "on average" (R6-R15 NOT fixed).
- NEW-ERROR CHECK timing upper bound (Sec 6.3 "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound ... from above"): logs/TIME_*_res: epoch 3 literals < final 3-seed mean on Animals (15,211 vs 15,240), Intel (15,491 vs 15,692), Malaria (4,581 vs 4,656); mean of epochs 2-3 < final on Malaria (4,646 vs 4,656). Timer resolution 1 ms (Malaria 0.005-0.008 s, Crack 0.004-0.008 s at nearly equal literals). The value is the mean over epochs 2 and 3, not "after three epochs". So "bound from above" is NOT supported on all datasets. NEW ERROR (overclaim).
- CORRECTION to earlier note on Table S6: paper_analysis.py now takes the LogRegR fit time from results/esn_baselines.csv (E_fmnist logreg 81.6 s), not from h100 linear.csv. If esn_baselines.csv ran on the 2 core Xeon, the caption is now correct: R4-4 Table S6 part FIXED (author to confirm machine; that fit used the older selection run).
- Table S7 rounding: from 5 digit CSV values, Brain MRI FPTM std = 0.6349 (0.63), Intel RvFTM-H 0.5551 (0.56), GTSRB RvFTM-H 0.545; R4's exact-count values round the other way. Boundary cases of 0.01: cosmetic only.
- Sentence-level diff of the whole main text done (all changes listed above are the complete change set).

## VERDICT TABLE (F = fixed, P = partly, N = not fixed, OPEN = known open run item)
| # | Item | Source | Verdict | Evidence (round16) |
|---|------|--------|---------|--------------------|
| 1 | Missing conv TM / CNN / BNN / MLP / LogReg on pixel bits | R1-M1, R3-M1, R5-M5 | OPEN (conv CoTM, small CNN); MLP on states and LogReg on pixel bits not listed | Tables 3, 5 unchanged |
| 2 | Pixel 2 bit fixed vs reservoir 3 bit quartile confound; W=0, p, q ablations; tanh ablation | R1-M2, R2-M1, R2-m7 | OPEN (rho=0, no memory, 3 level pixel code); p/q/tanh ablations N | Sec 3.1 "Each design choice serves the readout" unchanged |
| 3 | Readout vs LogRegR claim, Holm p printed 0.05 | R1-M3, R4-1 | P | p now printed 0.058 (correct, stats.json 0.0577); abstract "On average"; Sec 6.6 still "exceeds logistic regression in accuracy"; LogReg on hybrid bits OPEN |
| 4 | Linear grids hit edges, Table S1 text wrong | R1-M3, R4 minor | F | every edge selection extended (linear_ext.csv), Table S1 rule and tie rule, Table S2 all seeds |
| 5 | "Memory efficient" framing, Pareto statement | R1-M4 | P | Pareto sentence in Sec 6.3 (correct at 32 bit); not in abstract; title unchanged |
| 6 | 8 bit memory without 8 bit accuracy | R1-M4, R5-M3 | OPEN | Table 6, "fits within 128 KB on 15 datasets" unchanged |
| 7 | Tuning parity, FPTM settings origin | R1-M5, R3-M2 | OPEN (TM tuning); origin of FPTM settings N; TMU one-negative-class feedback not disclosed N | Sec 5.3 |
| 8 | Cover letter stale numbers | R1-M6, R4-2, R6-1 | F | 19, 7.1%, 1.23% |
| 9 | Fixed front end motivation without robustness | R1-M7, R5-m5 | N | abstract sentence 1 and Outlook unchanged, no noise test |
| 10 | Seed contradiction | R1-m1, R2-M3, R4-3, R6-2, R3-m5 | P | "the seed is 1" removed, S1 fixed; Sec 3.1 l.143 "One reservoir configuration and one seed serve all 20 datasets" remains; Fig. 1 caption and Highlight 2 unchanged |
| 11 | Highlight 2 / abstract 16 wording | R1-m2, R1-m4, R6-R15 | N | highlights unchanged |
| 12 | Memory scaling with literals, cite REDRESS | R1-m3 | N | Sec 6.6, Highlight 5 |
| 13 | S7 lacks TM, TMR, CoTM | R1-m5 | N | |
| 14 | Fruits-360/GTSRB validation split | R1-m6, R2-m1, R3-m7 | N (needs reruns) | Sec 5.1 unchanged |
| 15 | Chance column, Pet/CUB | R1-m7 | N | |
| 16 | 200 epoch check | R1-m8 | N (run) | |
| 17 | Fig. 4 seed 1 label | R1-m9, R4 | F | Sec 6.3, 6.5 "seed 1" |
| 18 | RidgeB, tanh ablation in supp | R1-m10 | N | tanh ablation file is a 15 epoch older-config run |
| 19 | Wilcoxon p precision | R1-m11 | F | 0.019 printed (new value) |
| 20 | Data availability on request | R1-m12 | N | |
| 21 | Convergence numbers (float32 floor, 300 columns) | R2-M2, R6-R13 | F | 0.1 after 14, 0.02 after 28 columns, normalization defined |
| 22 | RC related work balance, missing core refs, [111] | R2-M4 | P | Lukosevicius 2012 [116], Rodan and Tino (supp) added; Manjunath and Jaeger, Jaeger 2001, Yilmaz 2014 missing; 20 Gallicchio refs kept; [111] unverified |
| 23 | Fashion-MNIST used for selection | R2-m2 | F | "The other 19 datasets play no part in this selection" |
| 24 | Bias shared per filter | R2-m3 | N | |
| 25 | Working memory incl. pooling sums | R2-m4, R5-M6 | P | 5.4 KB total added; no flash/SRAM statement |
| 26 | Spectral radius citation, block matrix | R2-m5 | P | [116] cited; matrix size not stated |
| 27 | Coates [107] as random features | R2-m6 | F | rephrased to "unsupervised features" |
| 28 | Every class gets feedback / LF=1 ablation | R3-M2 | P | Sec 3.3 says every class updates; contrast with TMU not stated; LF=1 not run |
| 29 | Sparse memory: unbudgeted TMs, 8 bit case | R3-M3, R5-M4 | P | weight sentence corrected, 8 bit 1.31x and "smaller on 6" added; no max_included_literals run; no Table 6 row |
| 30 | Table 8 mixes peak and mean | R3-M4 | F | labels, caption definition, RvFTM peak rows 90.46/91.12 (Drop Clause, Composite, 94.68 rows still unlabeled) |
| 31 | [28] noisy data overstatement | R3-m1 | F | |
| 32 | Fig. 4 sentence misleading | R3-m2 | F | |
| 33 | "mean accuracy of" for CoTM; "convolutional coalesced" | R3-m3 | P | [12] fixed, CoTM 86.79 sentence not |
| 34 | [47] sentences split Type I description | R3-m4 | N | main.tex l.169 |
| 35 | TMU RNG, Hogwild | R3-m5 | P | Sec 5.4 fixed; S7 caption still "random feedback draws of the TMs"; Hogwild not stated |
| 36 | Cite original of [104] values | R3-m6 | N | |
| 37 | [29] TRIPOD unverified | R3-m8 | N (not checked here) | |
| 38 | Hardware statement | R4-4, R5-M2 | P | Sec 5.3 split server/timing machine; server CPU and threads not named; Table S6 LogRegR column now from esn_baselines.csv (likely F) |
| 39 | Timing on epoch 2-3 models | R4-5, R5-M1 | P | labelled; new "bound from above" claim false on 1-3 datasets (see NEW ERRORS) ; 1 ms timer floor not addressed |
| 40 | Literals 17 -> 19 of 20 | R4, R6-3 | F | |
| 41 | FER-2013 tie, 14 -> 13 | R4, R6 | F | |
| 42 | Table S7 mis-rounding | R4 | P | Weather fixed; others are 0.01 boundary cases |
| 43 | Table S2 seed 1 only | R4 | F | |
| 44 | Tie rules (epoch, linear, RvFTMV Fruits) | R4 | P | epoch and linear tie rules stated; RvFTMV tie not |
| 45 | F1 p labelled uncorrected | R4 | F | |
| 46 | 95% CI unadjusted label | R4 | N | |
| 47 | Contribution bullet 4 | R4, R6-R11 | F | |
| 48 | Readout op count, tanh count | R5-m1 | N | |
| 49 | 0.76x epoch ratio label | R5-m2 | N | |
| 50 | "store one include bit" wording | R5-m3 | N | |
| 51 | Fig. 3 sparse markers | R5-m4 | N | |
| 52 | 65 nm chip reference point | R5-m6 | F | Table 8 row 84.54% |
| 53 | Abstract "on average" vs LogRegR | R6-5 | F | |
| 54 | "dominates the inference time" | R6-6 | F | "on 19 datasets" |
| 55 | TMR names two models | R6-4, R6-R7 | P | Sec 6.4 uses TM_R^2n, but 6.4 sentence "The table also reports TM_R", Fig. 3 caption and Sec 6.6 still TM_R |
| 56 | "highest TM accuracy" | R6-R9 | N | |
| 57 | Symbol collisions s/S/s, C, W | R6-R10 | N | |
| 58 | Sec 6.5 excuse list | R6-R12 | N | |
| 59 | ESP caveat sentence, Sec 5.1 validation caveat | R6-R13 | N | |
| 60 | Pet/CUB sentence, macro-F1 of all nine | R6-R14 | N | |
| 61 | "save up to 32 times", "Each design choice", "at most 90 s", empty S3/S4/S6 headings, repetition | R6 further | N | |

## NEW ERRORS INTRODUCED OR EXPOSED BY THE REVISION
N1 (MAJOR-ish, new overclaim). Sec 6.3: "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound the inference time of the reported models from above." Evidence: the value is the mean over epochs 2 and 3 (paper_analysis.py _tlog, Table S6 caption). Epoch 3 literals are below the final 3 seed mean on Animals (15,211 vs 15,240), Intel scenes (15,491 vs 15,692) and Malaria (4,581 vs 4,656). Mean of epochs 2 and 3 is below the final on Malaria (4,646 vs 4,656). test_infer_s has 1 ms resolution (Crack 0.004 to 0.008 s at almost equal literals). "Bound from above" is not supported.
N2. Sec 6.4: "The table also reports TM_R and the CoTM_R of Table 3 in the sparse format". Table 7 holds TM_R^2n, not TM_R. With the new 2n notation this now names the wrong model. Same in Fig. 3 caption ("Table 7 reports TM_R and CoTM_R") and Sec 6.6 ("TM_R and CoTM_R need 2.7x and 1.7x").
N3. Sec 3.1: the new sentence "A seed sets the random filters, recurrent weights and biases, and the reservoir never changes after it is drawn." sits next to the unchanged "One reservoir configuration and one seed serve all 20 datasets." which contradicts Sec 5.4 ("Each seed draws a new reservoir").
N4. Sec 6.6: "the FPTM exceeds logistic regression in accuracy" is now inconsistent with the Holm p = 0.058 printed in Sec 6.1 and with the abstract ("On average").
N5 (minor). Cover letter bullet 4 "It is 1.23% more accurate..." follows a bullet whose subject is "The reservoir", so "It" reads as the reservoir.
N6 (minor). Sec 6.3 Pareto sentence holds for 32 bit parameters (Fig. 3). With the 8 bit memories of Table 6, RidgeS (23 KB, 69.89%) and LogRegR (60 KB, 71.20%) dominate the FPTM on pixels (69 KB, 65.30%); RvFTM and RvFTM-H stay on the front. Not wrong as written, but add "with 32 bit parameters" to avoid a reader applying it to Table 6.
No wrong numbers found: all changed numbers (Friedman 7.1e-23, ranks 1.90/2.58/3.15/3.95, 13 wins, Holm 0.058, Wilcoxon 0.019, 1.23%, 2.5%, Table 4, Table S2, Table S3 LogRegR/RidgeS columns, S7 cells, 5.4 KB working memory, 1.31x and 6 datasets, 19 of 20 literals, Table 8 peak rows) agree with stats.json, acc.json, linear(_ext).csv and fptm.csv.

## ITEMS STILL FIXABLE BY TEXT OR ANALYSIS ONLY (exact replacements)
T1 Sec 3.1 (main.tex l.143): "One reservoir configuration and one seed serve all 20 datasets." -> "One reservoir configuration serves all 20 datasets."
T2 Fig. 1 caption: "The reservoir is the same for all datasets, and the thermometer thresholds are fitted once per dataset." -> "The reservoir configuration is the same for all datasets, and the thermometer thresholds are fitted once per dataset and reservoir draw."
T3 Highlights: "One fixed reservoir serves 20 datasets, and only the logic readout is trained" -> "One reservoir configuration serves 20 datasets, and only the readout is trained" (79 chars). "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" -> "RvFTM is more accurate than five baseline Tsetlin machines on 16 of 20 datasets" (79). "7.1% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" -> "7.1% more accurate on average than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (82).
T4 Sec 6.3 timing: "This readout is taken after three training epochs, when the clauses hold more literals than at the selected epoch, so these times bound the inference time of the reported models from above." -> "These times are means over training epochs 2 and 3 of the timing run. On 19 of the 20 datasets, the clauses then hold more literals than the reported models, up to 29 times more on CUB birds." And "As a geometric mean, an RvFTM training epoch takes 0.76× the time of an FPTM epoch." -> "As a geometric mean over epochs 2 and 3 of the timing run, an RvFTM training epoch takes 0.76× the time of an FPTM epoch." "at most 90 s" -> "at most 90.4 s".
T5 Sec 6.4: "The table also reports TM$_\mathrm{R}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc}" -> "The table also reports TM$_\mathrm{R}^{2n}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc}". "RvFTM thus combines the highest TM accuracy with" -> "RvFTM thus combines the highest mean TM accuracy with".
T6 Fig. 3 caption: "Table 7 reports TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ in the sparse format." -> "Table 7 reports TM$_\mathrm{R}^{2n}$ and CoTM$_\mathrm{R}$ in the sparse format."
T7 Sec 6.6: "the FPTM exceeds logistic regression in accuracy with a logic based model" -> "the FPTM reaches a 1.23% higher mean accuracy than logistic regression with a logic based model". "In that format, TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ need 2.7× and 1.7× the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 16 datasets." -> "In that format, TM$_\mathrm{R}^{2n}$ and CoTM$_\mathrm{R}$ need 2.7× and 1.7× the memory of RvFTM as a geometric mean."
T8 Sec 6.1: "RvFTM-H has the highest mean macro-F1 of the seven TMs." -> "RvFTM-H has the highest mean macro-F1 of all nine models." Delete "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at $32\times32$ pixels, all nine models stay below 16\% accuracy." "(paired $t$ interval," -> "(unadjusted paired $t$ interval,".
T9 Sec 6.3 Pareto: "form the Pareto front of mean accuracy versus geometric mean memory (Fig. 3)." -> "form the Pareto front of mean accuracy versus geometric mean memory with 32 bit parameters (Fig. 3)."
T10 Sec 6.3 memory context (R5-M6): "Microcontrollers offer memories of this order [113]." -> "The model memory is read only and can reside in flash memory. A microcontroller with 1 MB of flash and 320 KB of SRAM [113] holds RvFTM on 19 of the 20 datasets, and the working memory of about 5.4 KB occupies less than 2% of its SRAM." (19 = all but CUB birds, 2,167 KB; Fruits-360 1,017 KB fits.)
T11 Sec 5.3 (R1-M5, R3-M2 text part), after the FPTM settings sentence: "These are the settings of the MNIST example of the reference implementation [138]." and after the TMU sentence: "Per training sample, the TMU vanilla TM updates the target class and one randomly drawn other class, while the FPTM updates every class."
T12 Sec 3.3 (R3-m4): delete "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." from the middle, and append to the end of the paragraph: "Clause size constrained TMs also condition the first feedback type on the clause length, and their automata start to exclude literals once a clause exceeds the limit [47]." Also "2 round(d/S) randomly chosen automata" -> "2 round(d/S) automata, drawn with replacement,".
T13 Sec 3.1 (R2-m3): "$\mathbf{W}$ holds the recurrent weights and $\mathbf{c}$ the biases." -> "$\mathbf{W}$ holds the recurrent weights and $\mathbf{c}$ holds one bias per filter, shared by all positions."
T14 Sec 2.1 (R3-m3): "With convolution, it reaches 86.79\% on Fashion-MNIST" -> "With convolution, it reaches a mean accuracy of 86.79\% on Fashion-MNIST".
T15 Sec 2.3: "store binary weights and save up to 32 times the weight memory" -> "store binary weights and reduce the weight memory by up to 32 times". Sec 3.1: "Each design choice serves the readout." -> "The design choices serve the readout as follows."
T16 Table S7 caption: "Each seed draws a new reservoir and sets the sample order and the random feedback draws of the TMs." -> "Each seed draws a new reservoir and sets the sample order of the TMs and the random feedback draws of the FPTM."
T17 Sec 5.2 RvFTM_V definition: append "On ties in validation accuracy, RvFTM$_\mathrm{V}$ takes RvFTM." (Fruits-360 tie, R4).
T18 Supplementary empty headings: under S3 "Table S3 lists the test macro-F1 of every model and dataset."; under S4 "Table S4 lists the included literals of the FPTM models and the input width of each encoding."; under S6 "Table S6 lists the reservoir, training and inference times of the timing run."
T19 Cover letter bullet 4: "It is 1.23% more accurate than logistic regression on the same reservoir bits on average," -> "RvFTM is 1.23% more accurate on average than logistic regression on the same reservoir bits,".
T20 Data availability (author's decision, involves publishing logs): "The result logs are available from the corresponding author on reasonable request." -> "The result logs are available in the same repository."
T21 Sec 6.5 (house style, R6-R12): "They evaluate clauses on image patches, combine TMs that operate on image transforms, use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 100 epochs and uses no augmentation." -> "Table 8 lists their settings. RvFTM uses one reservoir configuration for all 20 datasets, 100 training epochs and no augmentation."
Analysis-only (no new runs): T22 add sparse 8 bit row for TM_R^2n and CoTM_R to Table 6 (data in mem.json and tm.csv; R5 values CoTMR 1.31x). T23 add TM, TM_R, CoTM columns to Table S7 from tm.csv. T24 Sec 4 or 6.3 readout op count (R5-m1): "The readout tests the included literals, about 25 thousand on EuroSAT and 119 thousand on GTSRB, against the 4.3 million multiply accumulate operations and 25,088 tanh evaluations of the reservoir for a 32 × 32 × 3 image."
