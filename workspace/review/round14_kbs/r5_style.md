# R5 style review, round 14 (KBS) — RvFTM paper.txt + cover_letter.tex

CONFIDENTIAL. Unpublished work. No outbound transfers.

## Summary

- Overall: clean, plain, short sentence IEEE style. No semicolons, no mid-sentence dashes, no "pp", no "building on/following/closest", no limitations section, no judgmental remarks on prior work. Metrics are defined (TOST excepted).
- Interpretability: never claimed. Only the cover letter's "knowledge oriented classifiers" leans that way (C4).
- Reservoir naming: one violation. Sec. 2.2 "These reservoirs feed real valued readouts" follows eight sentences on non recurrent random feature maps (R1).
- Consistency defects: mean rank 2.27 (text) vs 2.28 (Table 3) (K1); "five baseline TMs" vs "Four are TM baselines" and Table 3 header (S12); TM_R with 2n clauses not labelled apart from the Table 3 TM_R, so the 1.5x claim in 6.6 is ambiguous (P1); specificity is s in 2.1 and Table 8, S in 3.3 and 5.3, and s is also the pooled state (B4, P2); Fashion-MNIST 4 bit pixel code missing from Sec. 3.2 (D4); cover letter says 19 of 20, abstract says 17 plus a tie (C1).
- Wording that needs a qualifier: "only the FPTM on pixels needs less memory" holds only for the Table 6 formats (Q1). "Literal budget L = 16" vs 21.7 to 36.8 literals per clause (Q2).
- Borderline limiting or defensive sentences: "outside the scope of this comparison" (D3), the Fashion-MNIST paragraph in 6.5 (W2), the "below 16%" aside (K6).
- Repetition: "17 datasets and ties on 1" four times; 588 vs 3072 bytes twice; "active field" twice; optical inference in Sec. 1, 2.2 and 2.3; "small models and simple inference" twice; "also" 17 times.
- Top 10 rewrites at the end of this log.

---

## Log (incremental)

### Cover letter (read first)
- C1. Count mismatch with abstract. Cover: "RvFTM or its hybrid variant is the most accurate on 19 of the 20 datasets". Abstract: "RvFTM is the most accurate on 17 datasets and ties on 1". Both may be true (different subjects), but a reviewer reading both sees two different numbers. Pick one framing and use it in both, or state both in each.
- C2. Cover bullet 4: "Its accuracy matches that of logistic regression ..." follows a bullet whose subject is "The reservoir". "Its" then refers to the reservoir. Write "RvFTM matches the accuracy of ...".
- C3. Cover bullet 1 is not a result ("RvFTM is evaluated on 20 ..."). Under "The main results are as follows" it reads as filler. Move to the preceding paragraph.
- C4. "logic based, knowledge oriented classifiers": "knowledge oriented" is vague and edges toward an interpretability claim. Suggest "logic based classifiers" only, or "rule based classifiers".
- C5. "full length research article" fine. "The manuscript reaches the journal through the Elsevier transfer service." fine, plain.
- C6. Cover adds "all trained for the same number of epochs"; check the paper states this explicitly too.

### Abstract and keywords
- A1. "RvFTM is the most accurate on 17 datasets and ties on 1." "ties on 1" is informal. Suggest "ties for the highest accuracy on one more". Also see C1 (19 of 20 in cover letter).
- A2. "A fixed, untrained echo state reservoir": "fixed" and "untrained" overlap. Acceptable, but "A fixed random echo state reservoir" is tighter.
- A3. Abstract is clean otherwise: short sentences, no dashes, one result block. No interpretability claim. Verdict: good.

### 1. Introduction
- I1. Repetition: "This calls for classifiers with small models and simple inference." then next paragraph "The Tsetlin machine (TM) [6] is a classifier with small models and simple inference." Same phrase twice in three sentences. Rewrite the second: "The Tsetlin machine (TM) [6] meets both needs."
- I2. Off-thread sentence: "Optics also performs the linear operations of neural network inference [24]." It interrupts the reservoir paragraph and is repeated in Sec. 2.2 (para 2). Delete here.
- I3. "The reservoir gives the clauses pooled local features." Awkward agent. Suggest "The reservoir supplies pooled local features to the clauses."
- I4. "588 bytes of reservoir bits enter the readout, against 3072 bytes of 8 bit pixels." "against" is informal. Suggest "The readout receives 588 bytes of reservoir bits per 32 x 32 x 3 image, compared with 3072 bytes of 8 bit pixels." Also avoid starting a sentence with a numeral.
- I5. "vanilla TM" (contributions and throughout). Common in TM literature, so acceptable. Low priority. If changed, change everywhere.
- I6. Contribution 4: "with repeated runs of the FPTM models and the linear readouts under different reservoir draws" fine. Verdict: Introduction reads well. Main issue is I1, I2.

### 2.1 Tsetlin machines
- B1. Paragraph "TM variants exist for regression ..." (about 15 sentences) and "TM hardware is an active field ..." (about 16 sentences) are citation catalogs of one-clause sentences. They read as lists. Not a rule violation, but long. Consider trimming the hardware list by grouping: "TM inference and training run on microcontrollers [11,58,59], resistive and flash memories [60-62], associative processors [63], FPGAs [64-68], ASICs [12,56,57,71] and superconducting circuits [70]."
- B2. "A hardware adaptive finite state machine uses a TM [69]." Unclear meaning. Rewrite or drop.
- B3. "Software accelerated TMs run on batteryless sensors" fine.
- B4. Symbol clash: Sec. 2.1 "the specificity s controls how many literals a clause includes". Sec. 3.1 uses s for the pooled reservoir state, and Sec. 3.3 uses S for specificity. Use S in Sec. 2.1.
- B5. "The FPTM [16] replaces the all or nothing clause evaluation". Unhyphenated "all or nothing" reads slightly odd, but per house rule it is acceptable. Optionally "binary clause evaluation".
- B6. "Closed form expressions measure the importance of each feature ... [54]" and "Shafik et al. analyze the explainability ..." describe prior work only. No interpretability claim for RvFTM. OK.

### 2.2 Reservoir computing
- R1. RULE CHECK (reservoir naming): line 248 "These reservoirs feed real valued readouts." It closes a paragraph whose last eight sentences describe NON recurrent maps (random convolutional kernels, random filters, unsupervised single layer features, random Fourier features, optical random projections, extreme learning machines, randomized residual nets, Saxe et al.). "These reservoirs" therefore labels non recurrent maps as reservoirs. Violation. Fix: "These reservoirs and random feature models feed real valued readouts."
- R2. The paragraph correctly says "Random feature models follow the same principle without recurrence." Good.
- R3. Repetition: optical inference is mentioned in Sec. 1 ("Optics also performs ..."), Sec. 2.2 para 2 (coherent nanophotonics, diffractive layers, hybrid classifiers [5], review [24]), and Sec. 2.3 ("Hybrid optical electronic networks place an optimized diffractive convolution layer ... [4,5]"). [5] is described twice. Merge the Sec. 2.3 sentence into Sec. 2.2 or cut Sec. 2.2 para 2 to one sentence.
- R4. "Reservoir computing also classifies images." then "Echo state networks also recognize handwritten digits" ("also" twice in two sentences, and "also" again in "Optical hardware also accelerates" and "Reservoirs also process trees"). Trim "also".
- R5. Para 1 again a catalog of short citation sentences; acceptable.

### 2.3 Memory constrained edge inference
- E1. "store binary weights and save up to 32 times the weight memory" is awkward. Suggest "store binary weights and reduce weight memory by up to 32 times".
- E2. "These classifiers train their feature extractor." Fine, neutral, not judgmental.

### 2.4 Booleanization
- Fine. Short and clear.

### Fig. 1 caption
- F1. Caption is clear. "the thermometer thresholds are fitted once per dataset" vs Sec. 3 "The reservoir and the thresholds are set once, before training." Consistent.

### 3.1 Echo state reservoir
- M1. Reservoir is recurrent (W carries state column to column, Eq. 1). Calling it a reservoir is correct.
- M2. "Each design choice serves the readout." Vague topic sentence. Suggest "Each design choice prepares the states for booleanization." or drop.
- M3. Good: short sentences, numbers stated once. "the common design rule for the echo state property" fine.
- M4. Symbols: h_t (state), s (pooled state vector), s_j (state value), N_s (number of states, Table 1 only). N_s is not introduced in the text; the text writes "1568 state values". Introduce N_s in Sec. 3.1: "... thus N_s = 32 x 7 x 7 = 1568 state values."

### 3.2 Booleanization
- M5. Clear. "Every bit thus carries information, whatever the scale and offset of its state." Good.
- M6. "Each pixel channel value receives a 2 bit thermometer code with fixed thresholds 0.33 and 0.66." Fine.

### 3.3 FPTM readout
- M7. Symbol overload: "A clause includes a set L of literals" and "|L|" in Eq. (3), then "the literal budget L" (line 412 to 424). Extraction suggests the budget may be a decorated L (e.g. bar L), but in plain reading the two collide. Use a distinct symbol, e.g. L_max for the budget, and keep L for the set. Also add the budget to the Algorithm 1 input list consistently (it already lists L).
- M8. Flow break: the sentence pair "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." sits in the middle of the first feedback type description. The next sentence ("The excluded literals that the input violates move one state toward exclusion.") then reads as if it belonged to [47]. Move the [47] comparison to the end of the paragraph or to Sec. 2.1.
- M9. "The excluded literals that the input violates move one state toward exclusion." Readers expect "included literals ... toward exclusion" under type I feedback. If this is correct FPTM behavior, add a short clause why (e.g. "so they stay excluded"). Otherwise fix. Hard to read as is.
- M10. "The reservoir cost is paid once per image" is mildly figurative. Suggest "The reservoir runs once per image, and the FPTM epochs operate on the stored bits."
- M11. "The vote threshold T thus stops feedback once a class score is decided." "decided" vague. Suggest "once a class score reaches T (target class) or -T (other classes)".

### Algorithm 1
- G1. Step 4 "Booleanize all images with Eqs. (1) and (2)" omits pooling; Step 2 includes it. Suggest "Compute b for all images with Eq. (1), pooling and Eq. (2)".
- G2. "in parallel threads" is an implementation detail; harmless.

### 4. Model memory
- Y1. "We count each included literal as a 16 bit index and each clause with a 16 bit length." Awkward. Suggest "We count each included literal as a 16 bit index and each clause length as a 16 bit value."
- Y2. "The FPTM implementation keeps the included literals of each clause as lists of 16 bit indices." Repeats the previous sentence and Sec. 3.3 ("The FPTM stores each clause as a list of literal indices"). Merge.
- Y3. Checked: MR + Mtheta = 22,016 + 18,816 = 40,832 B = 39.9 KB. Consistent.
- Y4. "model memory" is a widely used term, not invented. "memory metric" fine.

### 5.1 Datasets / Table 2
- D1. Clear. "HAM10000 is used as a subset of 5,008 images with all seven classes." Fine.
- D2. "On GTSRB, the validation images thus come from the same tracks as the training images. On Fruits-360, they come from the same image sequences." Neutral factual statements. OK.

### 5.2 Models
- D3. RULE CHECK (limiting language), borderline: "Classifiers with trained convolutional feature extractors are outside the scope of this comparison." Reads as a scope restriction a reviewer may seize on. The previous sentence already states the scope positively. Delete this sentence.
- D4. Inconsistency: "The pixel bits of the FPTM are those of RvFTM-H. For Fashion-MNIST they form a 4 bit thermometer with thresholds 0, 0.25, 0.5 and 0.75." Sec. 3.2 defines RvFTM-H pixel bits as a 2 bit code (0.33, 0.66) with no Fashion-MNIST exception, and gives "6144 pixel bits and 10,848 bits in total" for 32x32x3. State the Fashion-MNIST exception in Sec. 3.2, or say here that it applies to the FPTM only.
- D5. Notation: TM_R, CoTM_R, LogReg_R (R = reservoir bits), Ridge_S (S = states), RvFTM_V (V = validation choice). Consistent. But S is also the specificity hyperparameter (S = 200). Subscript vs symbol, acceptable, low priority.

### 5.3 Settings
- D6. Clear. "The FPTM models run on the reference implementation [137], without modification." Fine.
- D7. Cover letter states "all trained for the same number of epochs". Paper states "All TM models train for 15 epochs (8 on Fruits-360)". Consistent (C6 resolved).

### 5.4 Metrics and statistics
- D8. Accuracy, accuracy difference (absolute, in %), Macro-F1, F1, rank, mean rank defined at first use. Good. Precision and recall are not defined, acceptable as standard.
- D9. "The main experiments use one seed." Plain statement, acceptable. It is followed directly by the repeated runs, so it does not read as apologetic.

### 6.1 Accuracy
- K1. NUMBER INCONSISTENCY: text "RvFTM-H has the best mean rank, 2.27." Table 3 gives 2.28. Fix one.
- K2. Checked Table 3 vs text: RvFTM vs five baseline TMs: 17 wins, 1 tie (Weather, 83.93 = CoTM_R), 2 losses (Carbon defects, Malaria cells). Matches "17 datasets and ties on 1". RvFTM or RvFTM-H best TM on 19 (Malaria exception). Matches cover letter "19 of the 20".
- K3. "ties on 1" again informal (see A1). Suggest "and ties with CoTM_R on Weather."
- K4. "The reservoir also lifts the other TMs." "lifts" is figurative. Use "improves".
- K5. "A two one sided test with an equivalence margin of 2% confirms equivalence" Without hyphens, "two one sided test" is hard to parse. The standard name is "two one-sided tests (TOST)". Suggest "The two one sided tests (TOST) procedure, with an equivalence margin of 2%, confirms ..." and define it once. This is the one place where a hyphen may help clarity.
- K6. Flow / borderline self-excusing: "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at 32 x 32 pixels, all nine models stay below 16% accuracy." It sits inside the LogReg equivalence argument and reads as an excuse for low accuracy. Move it to the dataset paragraph or delete. The next sentence ("The FPTM readout thus matches ...") then follows the TOST result directly.
- K7. "It exceeds CoTM_R on 17 datasets, by 3.1% on average. Both differences are significant" Good.

### Tables 4, 5 and macro-F1 paragraph
- K8. Macro-F1 paragraph clear. "On Magnetic tile, where 71% of the test images belong to one class, the FPTM, the vanilla TM and the CoTM predict mainly that class." Good plain statement.

### 6.2 Seed variability
- V1. Clear. Checked Table 5: RvFTM vs LogReg_R over three draws: 3 higher, 2 equal (Brain MRI 94.05, HAM10000 72.24), 5 lower. Text "higher ... on 3 of the 10 datasets" is correct but hides the 2 ties. Suggest "higher on 3, equal on 2".
- V2. Layout: the last 6.2 paragraph ("Over the three reservoir draws ...") is printed after Table 6, far from Table 5. Float placement only. Check in PDF.

### 6.3 Model memory
- Q1. ACCURACY OF WORDING: "Among the TMs, only the less accurate FPTM on pixels needs less memory than RvFTM." True for the formats of Table 6/7 only. In the sparse format (Table 8), TM_R with 2n clauses is smaller than RvFTM on Magnetic tile (84 vs 426), Oxford-IIIT Pet (182 vs 261), CUB birds (1,069 vs 14,842), Carbon defects (53 vs 57) and HAM10000 (112 vs 150). Qualify: "In the formats of Table 6, only ...".
- Q2. Term clash, hard to read: L = 16 is called the "literal budget", yet Sec. 6.3 reports 21.7 to 36.8 literals per clause on average on 17 datasets. Every dataset exceeds the "budget" by 1.4x to 2.3x. Sec. 3.3 explains why, but "budget" invites a reviewer question. Use a neutral term such as "literal limit of the first feedback type" or add one sentence in 6.3 linking the averages to the overshoot mechanism of Sec. 3.3.
- Q3. Implicit causality: "The clauses grow larger on three datasets. CUB birds has about 37 training images per class. In Magnetic tile and HAM10000, the largest class holds 71% and 67% of the training images." The reader must infer the link. Suggest "The clauses grow larger on three datasets with few images per class (CUB birds, about 37) or one dominant class (Magnetic tile 71%, HAM10000 67% of the training images)."
- Q4. "The reservoir also shortens training." Good, plain.
- Q5. "Microcontrollers offer memories of this order [113]." Fine.

### 6.4 Doubled clause budget and sparse format
- P1. TERM INCONSISTENCY: Table 8 introduces TM_R with 2n clauses, but the text and Discussion call it plain "TM_R". Sec. 6.4 sentence "The table also reports TM_R and the CoTM_R of Table 3 in the sparse format" is ambiguous (which TM_R?). Discussion: "In that format, TM_R and CoTM_R need 1.5x and 1.4x the memory of RvFTM" drops the 2n qualifier, so a reader maps it to the Table 3 TM_R. Introduce a distinct label, e.g. TM_R(2n), and use it in 6.4, 6.6, Fig. 3 caption and Conclusion.
- P2. SYMBOL INCONSISTENCY: Table 8 caption "and s = 10" (specificity of TMU, lowercase s), while Sec. 5.3 gives the FPTM "S = 200" and Sec. 3.1 uses s for the pooled state. Use one symbol for specificity across TM types (e.g. s for TMU and note S for FPTM, or unify) and never reuse it for the state vector.
- P3. Section title "Doubled clause budget": "budget" again (see Q2), here meaning clause count. Fine, but two different "budgets" (literal budget L, clause budget n). Suggest "Doubled clause count".

### 6.5 Fashion-MNIST comparison
- W1. Checked numbers: CoTM 50 clauses 86.79 vs 89.80 = 3.0%. Others exceed by 1.38 (CoTM 8000) to 4.88 (FPTM 8000 + aug.). "1.4% to 4.9%" correct.
- W2. RULE CHECK (self-excusing tone), borderline: "They evaluate clauses on image patches, combine TMs ..., use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 15 epochs and uses no augmentation." The three sentences read as a defense of lower accuracy. Keep it factual and short, and lead with the RvFTM position, e.g. "RvFTM reaches 89.80% with one reservoir configuration for all 20 datasets, 15 training epochs and no augmentation. The higher published TM results use patch level clauses, image transforms, up to 8000 clauses per class, edge detection booleanization or 1000 epochs." Table 9 already carries the settings, so the text can be shortened.
- W3. No judgmental comments on prior work. Good.

### 6.6 Discussion and Outlook
- X1. REPETITION: "RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 1." appears in the Abstract, Sec. 6.1, Sec. 6.6 and Sec. 7 (four times). In 6.6 it is appended after the "three observations" and does not belong to any of them. Delete it from 6.6.
- X2. REPETITION: Outlook "For a 32 x 32 x 3 image, 4704 reservoir bits, or 588 bytes, would then enter the readout, against 3072 bytes of 8 bit pixels." repeats the Introduction sentence almost verbatim (with "against" again). Keep one, or shorten the Outlook to "the 588 bytes of reservoir bits (Sec. 1) would enter the readout".
- X3. REPETITION: "physical reservoirs are an active field [21]" and Sec. 2.1 "TM hardware is an active field." Same stock phrase twice. Drop the Outlook instance.
- X4. "compare each state with its three thresholds at the boundary": "at the boundary" is vague. Suggest "at the interface to the digital readout".
- X5. Discussion observation 2 is a careful equivalence statement. Good. No interpretability claim.
- X6. "Outlook: fixed front end." Uses "would" consistently. Not apologetic. Good.

### 7. Conclusion
- Z1. Repeats Abstract numbers nearly verbatim (17 + tie, 7.4%, matches logistic regression). Acceptable for a conclusion, but see X1.
- Z2. "With twice the clauses of RvFTM, the vanilla Tsetlin machine on the same reservoir bits is 13.6% less accurate on average and needs 1.5x the memory of RvFTM in the same sparse format." Clear, and correctly qualified with "twice the clauses". Use the same qualifier in 6.6 (P1).

### Back matter
- Funding, competing interest, data availability, CRediT: standard. AI statement matches the required wording exactly. Good.

### Correction to M7 (after checking main.tex, read only)
- The source uses \mathcal{L} for the clause literal set and plain L for the budget, so the PDF distinguishes them. Downgrade M7 to minor: L, \mathcal{L} and L_F still sit close together in Eq. (3) and the next paragraph. Optional: rename the budget L_max.
- N_s is defined only in the Table 1 caption. Optional: define it in Sec. 3.1.

### Cross-cutting scans (whole body, before References)
- S1. Interpretability: no claim for RvFTM. "explainability" appears only in the description of [55] (prior work). "logic rules" and "class rules" are used, never "interpretable", "transparent" or "human readable". PASS. Cover letter "knowledge oriented classifiers" is the only borderline phrase (C4).
- S2. Reservoir naming: Sec. 3 reservoir is recurrent (W, Eq. 1), so the name is correct. The one violation is "These reservoirs feed real valued readouts." (line 248, R1). The rest of the text keeps random feature models separate ("Random feature models follow the same principle without recurrence"). Outlook says "fixed recurrent system". PASS apart from R1.
- S3. Semicolons in prose: none. PASS.
- S4. Mid-sentence dashes (" - ", "--", em or en dash): none. PASS.
- S5. "percentage points" / "pp": none. All differences in %. "Accuracy differences are absolute differences, in %." PASS.
- S6. Hyphens: compound hyphens in prose are essentially absent (only names such as RvFTM-H, Fashion-MNIST, Fuzzy-Pattern, and the fixed Elsevier heading "AI-assisted"). PASS. One place where a hyphen would help clarity: "two one sided test" (K5).
- S7. "building on", "following", "closest to", "however", "unfortunately", "limitation": none. No limitations section. PASS. Borderline scope or defensive sentences: D3 (outside the scope), W2 (Fashion-MNIST defense), K6 (below 16% aside).
- S8. Judgmental words on prior work (fail, suffer, poor, lack, drawback, naive): none. PASS.
- S9. Metrics defined at first use: accuracy, accuracy difference, Macro-F1, F1, rank, mean rank, model memory, geometric mean (standard). TOST is not named or defined (K5). Holm, Friedman, Wilcoxon are cited. Mostly PASS.
- S10. Sentence length: almost all sentences are under 30 words. Only three exceed 33 words: the 95% CI sentence in 6.1, the training time sentence in 6.3, and the Outlook "21.5 KB ... Tsetlin machine hardware" sentence. Acceptable. Split the Outlook one: "The 21.5 KB of filter weights, recurrent weights and biases would leave the digital memory. The digital side would store only the 18.4 KB of thresholds and the clause lists. This partition suits Tsetlin machine hardware [9, 12]."
- S11. "also" appears 17 times, often in adjacent sentences (Sec. 2.2: three paragraphs open with or contain "also"). Trim about half.
- S12. TERM INCONSISTENCY "baseline": Abstract, 6.1, 6.6 and Conclusion say "five baseline TMs" (FPTM, TM, TM_R, CoTM, CoTM_R). Sec. 5.2 says "Four are TM baselines" and Table 3 headers group FPTM under "FPTM family" and only four models under "TM baselines". A reviewer counting the Table 3 header gets four. Fix: in 5.2 write "Four are vanilla TM and CoTM baselines. Together with the FPTM on pixel bits they form the five baseline TMs." Or rename the Table 3 header.
- S13. Same input named three ways: "pixel bits", "thermometer coded pixels", "booleanized pixels". Pick "pixel bits" after defining it once in Sec. 3.2.
- S14. Supplementary cross references use two styles: "Section S5 of the supplementary material" and "Supplementary Section S1". Unify.
- S15. Informal "ties on 1" appears 4 times (Abstract, 6.1, 6.6, Conclusion). Use "ties on one" or name the dataset (Weather).

## Top 10 concrete rewrites (priority order)

1. Sec. 2.2, line 248 (reservoir naming rule).
   Now: "These reservoirs feed real valued readouts. RvFTM booleanizes the reservoir state and trains a logic based readout."
   New: "These reservoirs and random feature models feed real valued readouts. RvFTM booleanizes the reservoir state and trains a logic based readout."

2. Sec. 6.1 (number mismatch with Table 3).
   Now: "RvFTM-H has the best mean rank, 2.27."
   New: "RvFTM-H has the best mean rank, 2.28." (or correct the table, whichever is right).

3. Sec. 5.2 (four vs five baselines).
   Now: "Four are TM baselines: the vanilla TM and the CoTM, each on pixel bits and on the same reservoir bits as RvFTM."
   New: "Four are vanilla TM and CoTM models, each on pixel bits and on the same reservoir bits as RvFTM. With the FPTM on pixel bits, they form the five baseline TMs."

4. Sec. 6.4, 6.6, Fig. 3 caption (which TM_R).
   Now (6.6): "In that format, TM_R and CoTM_R need 1.5x and 1.4x the memory of RvFTM as a geometric mean."
   New: "In that format, TM_R with twice the clauses (TM_R,2n) and CoTM_R need 1.5x and 1.4x the memory of RvFTM as a geometric mean." Use "TM_R,2n" in 6.4 and Table 8 header too.

5. Sec. 6.3 (claim holds only for Table 6 formats).
   Now: "Among the TMs, only the less accurate FPTM on pixels needs less memory than RvFTM."
   New: "In the formats of Table 6, only the less accurate FPTM on pixels needs less memory than RvFTM among the TMs."

6. Sec. 3.2 (Fashion-MNIST pixel code missing).
   Now: "Each pixel channel value receives a 2 bit thermometer code with fixed thresholds 0.33 and 0.66."
   New: "Each pixel channel value receives a 2 bit thermometer code with fixed thresholds 0.33 and 0.66. Fashion-MNIST pixels receive a 4 bit code with thresholds 0, 0.25, 0.5 and 0.75." Then delete the Fashion-MNIST sentence from 5.2.

7. Sec. 5.2 (scope sentence).
   Now: "We compare classifiers whose feature extractor is fixed and untrained, or absent. Classifiers with trained convolutional feature extractors are outside the scope of this comparison."
   New: "All nine classifiers have a fixed, untrained feature extractor or none." (delete the second sentence).

8. Sec. 6.5 (defensive tone).
   Now: "The other published TM results exceed RvFTM by 1.4% to 4.9%. They evaluate clauses on image patches, ... The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 15 epochs and uses no augmentation."
   New: "RvFTM reaches its accuracy with one reservoir configuration for all 20 datasets, 15 training epochs and no augmentation. The other published TM results use patch level clauses, image transforms, up to 8000 clauses per class, edge detection booleanization or 1000 training epochs. Table 9 lists their settings."

9. Sec. 3.3 (feedback paragraph order and clarity).
   Move "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." to the end of the paragraph (after "... so a clause can exceed L literals."). Then the sentence "The excluded literals that the input violates move one state toward exclusion." directly follows the positive output case. Check that "excluded" is intended here (type I feedback normally pushes violated literals toward exclusion whether or not they are included).

10. Sec. 6.6 and Outlook (repetition).
   Delete "RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 1." from 6.6 (stated in Abstract, 6.1, Conclusion).
   Replace "For a 32 x 32 x 3 image, 4704 reservoir bits, or 588 bytes, would then enter the readout, against 3072 bytes of 8 bit pixels." with "Only the 588 bytes of reservoir bits per 32 x 32 x 3 image would then cross to the digital readout."
   Delete "and physical reservoirs are an active field [21]" (stock phrase also used in Sec. 2.1).

Further quick fixes (not in top 10): specificity symbol s/S (B4, P2); Intro repetition "small models and simple inference" (I1); delete Intro optics sentence (I2); "against" to "compared with" (I4); "lifts" to "improves" (K4); define TOST (K5); move the "below 16%" aside (K6); clause size causality (Q3); "literal budget" vs observed 21.7 to 36.8 literals (Q2); cover letter C1, C2, C4.
