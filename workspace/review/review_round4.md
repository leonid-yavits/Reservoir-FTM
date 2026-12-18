# Review round 4, Results in Engineering (confidential)

Reviewer log. Written incrementally. Offline review, local files only.

## Part 1. Round 3 issues (R1 to R9; R10 not counted per author decision)

- **R1 (headline count). Partly resolved.** Abstract (l.28) and conclusion (l.474) now say "most accurate TM on 17 of 20, ties on 2". Recomputed from image_comparison.csv and budget_check.csv (15 epoch CoTM_R and matched TM_R where they exist): RvFTM vs all non RvFTM TMs gives 17 wins, 2 ties (Face mask, Weather), 1 loss (Malaria cells). The claim is correct. Open: the body never states the 17/2 count. l.278 still says "most accurate TM on 19 datasets" (Table 3 basis) and l.434 gives only "8 of these 10". The l.289 sentence requested in round 3 ("With 15 training epochs, this gap is 1.8% on 10 datasets (Section 6.4).") is absent. Fix: end l.434 with "Over all 20 datasets, RvFTM is then the most accurate TM on 17 and ties on 2." and add the l.289 sentence.
- **R2 (training time clause). Mostly resolved.** The false causal clause is gone. 0.77x is labeled a geometric mean (stats.json 0.772, faster on 20). Still unstated whether the one time reservoir pass is included in the epoch time. Fix: add one sentence, e.g., "The epoch time excludes the single reservoir pass."
- **R3 (matched budget settings).** (a) Resolved: "15 epochs (8 on Fruits-360)" in l.434 and the Table 7 caption, matches budget_check.csv. (b) Resolved: T = 50 and s = 10 in the caption. (c), (d): see supplementary check below.
- **R4. Resolved.** l.467 reads "without training the reservoir".
- **R5. Resolved.** The mechanism sentence is deleted from l.287.
- **R6. Resolved.** "which have 37 to 199 classes" is deleted (l.291).
- **R7. Partly resolved.** The sentence is split, but "RvFTM exceeds CoTM_R on 8 of 10 datasets, ties on 2." still lacks "and", and "The mean difference is 1.8%." does not say it covers all 10 sets including the ties. Data: mean over 10 = 1.788 (ties contribute 0.001 and -0.004). Fix: "... on 8 of 10 datasets and ties on 2. The mean difference over all 10 datasets is 1.8%."
- **R8. Resolved.** Abstract: "1.7x less memory, as a geometric mean over the sets". Conclusion: "the vanilla machine needs 1.3x the memory of RvFTM". Minor: in the abstract and the conclusion the comparator of "1.7x less memory" is only implied by the previous sentence. Suggest "It needs 1.7x less memory than that readout, as a geometric mean."
- **R3 (c), (d). Resolved.** Table S1 now has rows "Matched budget TM_R" (200 clauses per class, T = 50, s = 10, 15 epochs, 8 for Fruits-360) and "15 epoch CoTM_R". Caption reads "Settings. Exceptions for individual datasets are stated in the table." Matches budget_check.csv.
- **R9. Resolved.** Table S3 Fashion-MNIST row has no bold. Multiseed selection rule is stated (main l.232: "the 10 datasets with the shortest training times"). Verified: summed FPTM wall times in fptm_newimg.csv rank exactly these 10 sets first (Face mask 65 s to Malaria 448 s, next Animals (6) 515 s).
- **R10.** Not counted (author decision: verified online separately).

## Part 2. Abstract, Section 6.4, seed section, conclusion vs data

- Abstract: 17 wins, 2 ties (recomputed, see R1), 7.6% (stats 7.643), LogReg not significant (Holm 0.82), 1.7x geometric mean (1.735). All correct.
- Section 6.4 / Table 7: all filled cells recomputed from budget_check.csv with the Table 1 formulas and the 28,544 B reservoir. 0 mismatches. Text: 19 of 19, 13.9% (13.883); 8 of 10, 2 ties, 1.8% (1.788); 1.3x (1.322, range 0.099 to 9.240); 1.5x (1.471, range 0.270 to 2.459); "RvFTM or RvFTM-H ... 8 of these 10 and ties on 2" (bc recount 8/2). All correct. Epoch statements match budget_check.csv (Fruits-360 vanilla 8 epochs).
- Seed section (l.336, Table 5): 10 of 10, 6.5% (6.483), Wilcoxon p = 2.0e-3 (0.00195), std 0.06% to 2.27%, 29 of 30, Carbon defects exception. All correct.
- Conclusion: 17/2, 7.6%, LogReg indistinguishable, 1.7x geometric mean, matched TM_R 13.9%, 1.3x the memory. All correct.
- l.376: 0.77x geometric mean, faster on 20 (stats 0.772, 20). Correct.
- No numerical mismatch found.

## Part 3. House style

- Em/en dashes in sentences: none in main.tex, supplementary.tex or either PDF text. "--" occurs only in TikZ paths and bibliography page ranges. OK.
- "pp" or "percentage points": none in text. "pp." appears only as page numbers in the bibliography. OK.
- "??", TBD, TODO: none in either PDF. OK.
- Colors: all 28 pages (22 main, 6 supplementary) rendered and scanned. No chromatic pixels. hidelinks set. OK.
- AI statement: exactly "AI was used in preparation of this work." OK.
- References in abstract or contributions: none. OK.
- "extends", "building on", "following [X]", "closest to": none ("In the following" at l.67 is not of that form). OK.
- Limitations section or apologetic language: no limitations section. Three defensive or volunteered-drawback sentences remain (minor):
  - l.127 "..., which is the defining structure of reservoir computing" (defensive). Fix: delete the second sentence of the paragraph.
  - l.463 "The published TM results use convolutional clause evaluation, image transforms, a convolutional booleanization or data augmentation. RvFTM uses a uniform setting across 20 datasets." Defensive, and "uniform setting" is inaccurate (Fashion-MNIST n = 200, Fruits-360 8 epochs). Fix: "RvFTM uses one reservoir and one readout configuration for all 20 datasets, without augmentation."
  - l.385 "On CUB birds, RvFTM stores 5.1 million literals, which exceeds the dense CoTM_R." Volunteered drawback; the value is already in Table 6. Optional: delete.
- Long sentences: the 33 word conclusion sentence is split. Longest remaining: 27 words (l.232, l.336), acceptable.
- Semicolons: one remains in Table S1, row "Pixel booleanization" ("(32x32x3 sets);"). Replace with a period or line break only.
- Grammar: l.434 "exceeds CoTM_R on 8 of 10 datasets, ties on 2." needs "and" (see R7).

## Part 4. Summary and recommendation

All numbers in the abstract, Section 6.4 (Table 7 and text), the seed section and the conclusion reproduce from the data files. No numerical mismatch. Resolved: R3, R4, R5, R6, R8, R9. Mostly resolved: R2 (state whether epoch time includes the reservoir pass). Partly resolved: R1 (the abstract and conclusion count of 17 wins and 2 ties is correct but is never stated in the body, and l.278 still says 19) and R7 (missing "and", 1.8% not stated as a mean over all 10 sets). Remaining style items: l.127, l.463, l.385, Table S1 semicolon. All fixes are single sentence edits.

RECOMMENDATION: minor revision
