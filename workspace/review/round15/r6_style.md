# R6 style review (round 15): careful scientific editor

## SUMMARY (written last)
Recommendation: MINOR revision (house style is largely met; several factual cross-document inconsistencies must be fixed before submission).
House rules: no semicolons, no "pp", no mid-sentence dashes, no forbidden positioning phrases, no interpretability claim, AI statement exact. Non recurrent maps are never called reservoirs.
MAJOR consistency defects:
1. Cover letter stale: 18 (paper 19) of 20 datasets, 7.3% (paper 7.1%), 1.41% (paper 1.24%).
2. Seeds: Sec 3.1 "the seed is 1" / "one seed serve all 20 datasets", Table S1 "reservoir seed 1", "FPTM seed 1" contradict Sec 5.4, Table S7 and results (seeds 1,2,3).
3. Sec 6.3 literal counts contradict Table S4 (19 datasets lie in 22.1-37.2, only CUB birds is outside; Magnetic tile and HAM10000 are not outliers).
4. "TMR" names two models (n and 2n clauses); Fig.3 caption wrongly says Table 7 reports TMR of Table 3.
5. Abstract claims RvFTM is more accurate than LogRegR without "on average" (LogRegR wins 6 of 20).
6. Sec 6.3 "reservoir pass ... dominates the inference time" false on CUB birds (2,037 us readout).
7. Sec 5.3 hardware sentence: verify the machine of the 100 epoch runs.
MINOR: symbol collisions (s/S/s, C, W, L), volunteered caveats (Sec 3.1 ESP sentence, Sec 5.1 GTSRB/Fruits validation, Sec 6.1 Pet/CUB, Sec 6.5 excuse list), repetition ("only the readout is trained" x7, "thus" x20, 588 vs 3072 bytes x2, "16 datasets" x4), empty supplementary headings S3/S4/S6.

## 15 MOST VALUABLE REWRITES (exact old -> new)
R1 Cover letter: "is the most accurate on 18 of the 20 datasets" -> "is the most accurate on 19 of the 20 datasets"
R2 Cover letter: "pixels by 7.3% on average" -> "pixels by 7.1% on average"; "It is 1.41% more accurate" -> "It is 1.24% more accurate"
R3 Sec 3.1: "The reservoir is drawn once from a seed and never changes. In this paper F = 32, k = 5, p = 4, ρ = 0.9, a = 0.3, g = 4 and the seed is 1." -> "For a given seed, the reservoir is drawn once and never changes. In this paper F = 32, k = 5, p = 4, ρ = 0.9, a = 0.3 and g = 4. The three runs of Section 5.4 use the seeds 1, 2 and 3."
R4 Sec 3.1: "One reservoir configuration and one seed serve all 20 datasets." -> "One reservoir configuration serves all 20 datasets."  Table S1: "reservoir seed 1" -> "reservoir seeds 1, 2 and 3"; "FPTM seed 1" -> "seeds 1, 2 and 3".
R5 Sec 6.3: "On 17 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average (Supplementary Table S4). The clauses grow larger on three datasets. CUB birds has about 37 training images per class. In Magnetic tile and HAM10000, the largest class holds 71% and 67% of the training images. On CUB birds, RvFTM stores 1.1 million literals, or 2,167 KB." -> "On 19 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average (Supplementary Table S4). On CUB birds, with about 37 training images per class, a clause includes 53.7 literals on average. RvFTM then stores 1.1 million literals, or 2,167 KB."
R6 Abstract: "It is also more accurate than a logistic regression readout of the same reservoir bits." -> "On average, it is also 1.24% more accurate than a logistic regression readout of the same reservoir bits."
R7 Fig.3 caption: "Table 7 reports TMR and CoTMR in the sparse format." -> "Table 7 reports CoTMR and TMR with 2n clauses in the sparse format."  Sec 6.6: "In that format, TMR and CoTMR need 2.7× and 1.7× the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 16 datasets." -> "In that format, TMR with 2n clauses and CoTMR need 2.7× and 1.7× the memory of RvFTM as a geometric mean."
R8 Sec 6.3: "The software reservoir pass takes 0.53 to 1.00 ms per image on this processor and thus dominates the inference time of an all digital implementation." -> "The software reservoir pass takes 0.53 to 1.00 ms per image on this processor. It exceeds the readout time on 19 of the 20 datasets."
R9 Sec 6.4: "RvFTM thus combines the highest TM accuracy with" -> "RvFTM thus combines the highest mean accuracy with"
R10 Sec 2.1: "and the specificity s controls how many literals a clause includes." -> "and the specificity controls how many literals a clause includes." Table 7 caption: "and s = 10" -> "and specificity s_TM = 10 (TMU parameterization)" (same in Table S1).
R11 Sec 1, bullet 4: "and with repeated runs of the FPTM models and the linear readouts under different reservoir draws." -> "and with three runs of every model under different reservoir draws."
R12 Sec 6.5: "They evaluate clauses on image patches, combine TMs that operate on image transforms, use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration for all 20 datasets, trains for 100 epochs and uses no augmentation." -> "Table 8 lists their settings. RvFTM uses one reservoir configuration for all 20 datasets, 100 training epochs and no augmentation."
R13 Sec 3.1: "This rule is neither necessary nor sufficient for the echo state property [116]. Each image starts from the zero state, so the feature map is well defined." -> "Each image starts from the zero state, so the feature map is well defined."  and "with a memory that fades over about 10 columns." -> "with a memory that fades over the previous columns." (0.16 at 14 columns does not support "about 10").
R14 Sec 6.1: delete "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at 32 × 32 pixels, all nine models stay below 16% accuracy."  Macro-F1: "RvFTM-H has the highest mean macro-F1 of the seven TMs." -> "RvFTM-H has the highest mean macro-F1 of all nine models."
R15 Highlights: "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" -> "More accurate than five baseline Tsetlin machines on 16 of 20 datasets"; "7.1% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" -> "7.1% more accurate on average than the Fuzzy-Pattern Tsetlin Machine on pixels"
Further: Sec 2.3 "save up to 32 times the weight memory" -> "reduce the weight memory by up to 32 times"; Sec 3.1 "Each design choice serves the readout." -> "The design choices serve the readout as follows."; Sec 6.3 "at most 90 s" -> "at most 90.4 s"; Table S7 Weather RvFTM-H 88.09 -> 88.10 (match Table 3); define C (channels) in Sec 3.1 and rename LogRegR regularization to λ; rename Fig.1 width W or the recurrent matrix; Sec 5.1 move the GTSRB/Fruits-360 validation sentences to Supplementary S1; add one sentence under S3, S4, S6 headings; define the paired t interval and which p values are Holm corrected in Sec 5.4.


## Log (incremental)

### Read: abstract, Sec 1-5, Table 1-3 (paper.txt lines 1-700)
Candidate findings (to verify):
- [MAJOR? consistency] Sec 3.1 "The reservoir is drawn once from a seed and never changes ... the seed is 1" and "One reservoir configuration and one seed serve all 20 datasets" vs Sec 5.4 "Every model runs with three seeds. Each seed draws a new reservoir". Contradiction. Also Fig.1 caption "The reservoir is the same for all datasets".
- [symbol] specificity is "s" in Sec 2.1 but "S" in Sec 3.3/5.3; "s" is also the pooled reservoir state (Sec 3.1). Collision.
- [symbol] "L" used for clause literal set (|L|, Eq.3) and for literal budget (L=16)? check tex (may be \bar L).
- [claim] Sec 3.1 "normalized distance falls to 0.16 after 14 columns ... memory that fades over about 10 columns": 0.16 at 14 columns does not support "about 10 columns"; "300 columns" exceeds 28 image columns, needs one clause on how the input was extended.
- [volunteered caveat] Sec 3.1 "This rule is neither necessary nor sufficient for the echo state property [116]." and Sec 5.1 "On GTSRB, the validation images thus come from the same tracks ... On Fruits-360, they come from the same image sequences." Self-limiting under house rules (keep only if a reviewer asked).
- [hardware statement] Sec 5.3 "All experiments run on an Intel Xeon processor at 2.1 GHz with two cores and 7 GB" vs results dir named h100: verify.
- [repetition] "one reservoir configuration serves all (20) datasets/tasks": abstract, Sec 1 contribution 1, Fig.1 caption, Sec 3.1 end, Sec 5.3. Trim to abstract, contribution, Sec 3.1.
- [positioning in method] Sec 3.3 "Clause size constrained TMs also condition the first feedback type on the clause length. Once a clause exceeds their limit, its automata start to exclude literals [47]." Comparison inside method; move to Sec 2.1 or delete.
- [wording] Sec 2.3 "save up to 32 times the weight memory" -> "reduce the weight memory by up to 32 times".
- [wording] Sec 3.1 "Each design choice serves the readout." figurative.
- [ref style] "Section S5 of the supplementary material" vs "Supplementary Section S1/S2/S5" mixed.
- Arithmetic checked OK: MR+Mtheta = 22016+18816 B = 39.9 KB; 2400 filter, 3072 recurrent weights; 1.9M/2.4M MACs; 4704 and 10,848 bits; 588 B; HAM10000 split sums 5008; gains 7.14/25.24/4.93/6.79.

### Read: Sec 6-7 (paper.txt 700-1400); Table 3 recount by script
- Table 3 recount: best of 9 = 12 OK; best of 7 TMs = 19 OK; RvFTM > 5 baselines = 16 OK; RvFTM > LogRegR on 14 OK; TMR>TM 18, CoTMR>CoTM 19 OK; RvFTMV/H on 15 OK.
- [INCONSISTENCY] Sec 6.1 "RvFTM exceeds the ridge readout of the real valued states on 14 datasets": Table 3 gives 13 wins and 1 tie (FER-2013, 45.50 vs 45.50). Verify unrounded values; otherwise write "on 13 datasets and ties on FER-2013".
- [INCONSISTENCY] Abstract "It is also more accurate than a logistic regression readout of the same reservoir bits." Unqualified, but LogRegR wins 6 of 20 (Fruits-360, Sign digits, Pet, CUB, Weather, HAM10000). Conclusion correctly says "on average". Add "on average, by 1.24%".
- [NOTATION] "TMR" denotes the n-clause model (Table 3) and the 2n-clause model (Table 7, Sec 6.4, Sec 6.6 "TMR and CoTMR need 2.7x and 1.7x"). Fig.3 caption "Table 7 reports TMR and CoTMR in the sparse format" is wrong for TMR (Table 7 has only the 2n model). Use "TMR(2n)" in Table 7, Sec 6.4, 6.6, Conclusion.
- [SYMBOL] Table 7 caption "s = 10" (TMU specificity) vs FPTM "S = 200" vs reservoir state "s". Three meanings.
- [CLAIM] Sec 6.3 "The software reservoir pass takes 0.53 to 1.00 ms per image ... and thus dominates the inference time": readout reaches 2,037 us on CUB birds, so "dominates" is false there. Rewrite: "exceeds the readout time on 19 datasets" (verify) or "exceeds the median readout time by about 40 times".
- [CLAIM] Sec 6.4 "RvFTM thus combines the highest TM accuracy": CoTMR is more accurate on 4 datasets in Table 7. Write "the highest mean TM accuracy".
- [self-excusing] Sec 6.5 "They evaluate clauses on image patches, combine TMs ..., use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs. RvFTM uses one reservoir configuration ..., trains for 100 epochs and uses no augmentation." Reads as excuse for lower accuracy; house rule: only state own improvements. Table 8 'Setting' column already carries this.
- [repetition] "most accurate on 16 datasets" in abstract, 6.1, 6.6 (last sentence, out of place in the third observation), Conclusion. Drop from 6.6.
- [repetition] 588 bytes vs 3072 bytes sentence appears in Sec 1 and Sec 6.6 verbatim.
- Checked OK: 64/128/256 KB counts (5 at <=64 if Brain MRI 64 rounds down; text says 4: verify raw), 1.06x-10.6x, 0.80x-2.7x, 3.3%, 1.1%-4.6%, 101 KB for 20-clause Fashion-MNIST (consistent with 28x28x1 reservoir 29.4 KB), 37 images/class CUB.

### Read: highlights, cover letter, supplementary
- [MAJOR INCONSISTENCY] Cover letter is stale vs paper: "most accurate on 18 of the 20 datasets" (paper: 19 of 20 among the seven TMs), "by 7.3% on average" (paper/highlights: 7.1%), "1.41% more accurate than logistic regression" (paper: 1.24%). Update all three.
- [MAJOR INCONSISTENCY] Paper Sec 6.3 "On 17 of the 20 datasets, an RvFTM clause includes 22.1 to 37.2 literals on average ... The clauses grow larger on three datasets. ... Magnetic tile and HAM10000 ..." vs Table S4 last column: Magnetic tile 37.1, HAM10000 27.9 lie inside 22.1-37.2; only CUB birds (53.7) is outside. Correct to "On 19 of the 20 datasets ... 22.1 to 37.2 ... CUB birds clauses hold 53.7 literals on average".
- [MAJOR INCONSISTENCY] Seeds: Table S1 "reservoir seed 1" and "FPTM seed 1", Sec 3.1 "the seed is 1", vs Sec 5.4 and Table S7 caption "Each seed draws a new reservoir". 
- [minor] Table S7 Weather RvFTM-H 88.09 vs Table 3 88.10.
- [minor] Sec 6.3 "the reservoir pass over a dataset takes at most 90 s": Table S6 max is 90.4 s (Fruits-360). Write "at most 90.4 s".
- [minor] S3, S4, S6 headings have no text; add one sentence each pointing to Tables S3, S4, S6 (Table S2 also has no referring text in S2).
- [minor] Table S1 LogRegR row "one more decade, with up to 5000 iterations, where an edge value is selected" is unclear. Rewrite: "the grid is extended by one decade, with up to 5000 iterations, when the selected C lies at a grid edge".
- [minor] Highlight 3 "Exceeds five baseline Tsetlin machines on 16 of 20 datasets" lacks subject and "accuracy": "RvFTM is more accurate than five baseline Tsetlin machines on 16 of 20 datasets". Highlight 4 "7.1% more accurate" should say "on average".
- Checked OK: Table S6 medians (4.0 s epoch, 12.7 us inference), 19 faster epochs, std range 0.02-1.55, median 0.54, Pet exception, CUB 9,417 images.
- AI statement verified exact: "AI was used in preparation of this work."

### Checks on LaTeX source and data (main.tex, supplementary.tex, paper/gen, results/h100)
- Seeds: results/h100/fptm.csv has seeds 1,2,3 per model. So Sec 5.4/Table S7 are correct; Sec 3.1 "the seed is 1", "one seed serve all 20 datasets" and Table S1 "reservoir seed 1", "FPTM seed 1" are wrong. Fig.4 caption "seed 1" is correct (sweep run).
- Ridge vs RvFTM on FER-2013: unrounded 45.4957 vs 45.4953, so "14 datasets" is correct but Table 3 shows a tie. Optional: say "on 14 datasets, on FER-2013 by less than 0.01%".
- 64 KB count: Brain MRI = 65,762 B = 64.2 KB, so "within 64 KB on 4 datasets" is correct.
- Platform: logs/h100/*.out report 'platform': 'CPU'; main runs sit in a directory named h100 and Julia FPTM default 8 threads. Sec 5.3 says "All experiments run on an Intel Xeon ... two cores". VERIFY which machine ran the 100 epoch runs; if not the 2 core Xeon, write "Table S6 timings run on an Intel Xeon processor at 2.1 GHz with two cores" and name the training machine separately.
- Semicolons: none. "pp": none. Mid-sentence dashes: none. Hyphenated prose compounds: none except names and the Elsevier funding boilerplate. Forbidden positioning phrases ("building on", "following", "closest to", "we extend"): none. Interpretability claim: none (Sec 2.1 cites explainability of prior hardware only). AI statement exact.
- "thus" appears about 20 times in main.tex; cut about half.
- "only the (logic) readout is trained" appears 7 times (abstract, Sec 1 x2, Fig.1 caption, Sec 2.3, Sec 3, Conclusion).
- Symbol collisions: C = image channels (Sec 3.1, Table 1, never defined in text) and C = LogRegR regularization (Table S1, S2); W = image width (Fig.1 "H x W x C") and W = recurrent matrix; s = TM specificity (Sec 2.1, Table 7, S1), S = FPTM specificity, s = pooled state vector; L (budget) next to calligraphic L (clause literal set). K, l, N_s defined only in Table 1 caption but K used in Sec 4 text first.
- Sec 1 bullet 4 "repeated runs of the FPTM models and the linear readouts" vs Sec 5.4 "Every model runs with three seeds" (and Table S7 includes CoTMR).
- Sec 6.1 "paired t interval" and the use of uncorrected vs Holm p values are not introduced in Sec 5.4; Macro-F1 p = 8.3e-3 does not say whether Holm corrected.
- Sec 6.1 Macro-F1: "RvFTM-H has the highest mean macro-F1 of the seven TMs" understates: it is highest of all nine (70.12 vs LogRegR 67.54).
- Sec 6.1 "On Oxford-IIIT Pet and CUB birds, which require fine grained distinction at 32 x 32 pixels, all nine models stay below 16% accuracy." Volunteered low-result remark, misplaced inside the LogRegR paragraph.
- Overlong: Sec 2.1 paragraphs 2-3 (TM variants and TM hardware, ~40 citations, one sentence each) and Sec 2.2 random feature list. Consider grouping into 3-4 sentences each.
