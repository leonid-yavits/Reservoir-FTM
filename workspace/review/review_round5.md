# Review round 5, Results in Engineering (confidential)

Reviewer log. Written incrementally. Offline review, local files only. Fixed author decisions from round 4 (R10) are not counted.

## Part 1. Remaining fixes from review_round4.md

- **R1 (17/2 count in body). Resolved.** l.434 now ends "Over all 20 datasets, RvFTM or RvFTM-H is then the most accurate TM on 17 and ties on 2." l.289 now has "With 15 training epochs, the gap to CoTM_R is 1.8% on 10 datasets (Section 6.4)." Recomputed from image_comparison.csv and budget_check.csv (15 epoch CoTM_R and matched TM_R substituted where they exist): 17 wins, 2 ties (Face mask, Weather), 1 loss (Malaria cells). Gap 1.788% (stats.json bc.acc_gap_c). l.278 ("most accurate TM on 19 datasets") remains on the 5 epoch basis and is now explicitly reconciled by the l.434 sentence ("then"). OK.
- **R2 (epoch time). Resolved.** l.376: "The epoch time excludes the reservoir pass, which runs once before training." Consistent with Section 3.4 (bits computed once, then FPTM training) and with the per run wall times in fptm_newimg.csv. 0.77x geometric mean, faster on 20 (stats 0.772, 20). OK.
- **R7. Resolved.** l.434: "exceeds CoTM_R on 8 of 10 datasets and ties on 2. The mean difference over all 10 datasets is 1.8%." Data: wins 8, ties 2, losses 0, mean 1.788. OK.
- **R8 (optional comparator). Not changed, acceptable.** Abstract and conclusion still say "1.7x less memory" with the comparator in the preceding sentence. Unambiguous in context. Not a required fix.
- **l.127. Resolved.** The defensive clause is gone. The remaining sentence ("a fixed random high dimensional map followed by a trained readout") is a neutral definition with citations. OK.
- **l.463. Applied as suggested, residual nit.** Now "RvFTM uses one reservoir and one readout configuration for all 20 datasets, without augmentation." Strictly, the readout uses n = 200 on Fashion-MNIST and 8 epochs on Fruits-360 (Section 5.3, Table S1), and Table 8 lists the 200 clause setting directly above this sentence. Optional tightening: "RvFTM uses one reservoir configuration for all 20 datasets and no augmentation." Not blocking.
- **l.385 (CUB 5.1 million literals). Retained, optional item.** Verified: 10,002 KB minus 28,544 B reservoir minus 79,600 B clause lengths gives 5.07 million literals, above the dense CoTM_R (3,879 KB). Factually correct and already in Table 6. Author's choice.
- **Table S1 semicolon. Resolved.** Replaced by a comma (supplementary.tex l.49). No semicolons remain in text of either file.

## Part 2. Changed sentences vs data

- All new or edited sentences (l.289, l.376, l.434, l.463) appear in main.pdf, so the PDF is current.
- l.289: 1.8% on 10 datasets = bc.acc_gap_c 1.788. OK.
- l.376: 0.77x, 20 of 20 = stats 0.7716, 20. OK.
- l.434: 19 of 19, 13.9% (13.883); 8 of 10, 2 ties, 1.8% (1.788); 1.3x (1.322; 0.099 to 9.240); 1.5x (1.471; 0.270 to 2.459); 8 of 10 and 2 ties (bc recount); 17 and 2 over 20 (recomputed). OK.
- Abstract and conclusion: 17/2, 7.6% (7.643), LogReg Holm p 0.82, 1.7x (1.735), 13.9%, 1.3x. OK.
- No numerical mismatch.

## Part 3. House style scan

- Em/en dashes in sentences: none in main.tex, supplementary.tex or PDF text. OK.
- "pp" / "percentage points": none. OK.
- "??", TBD, TODO: none in either PDF. OK.
- Colors: 28 pages (22 main, 6 supplementary) rendered, no chromatic pixels. OK.
- AI statement: exactly "AI was used in preparation of this work." OK.
- References in abstract or contributions list: none. OK.
- "extends", "building on", "following [X]", "closest to": none. OK.
- Limitations section or apologetic language: none. "Future work will realize the fixed reservoir in optics" is forward looking, not a limitation. OK.

## Part 4. Summary

All required round 4 fixes are applied and match the data. No numerical mismatch. No house style violation. One optional wording nit remains (l.463, "one readout configuration" vs the Fashion-MNIST and Fruits-360 exceptions). It does not affect any claim or result.

RECOMMENDATION: accept
