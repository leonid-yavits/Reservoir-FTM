# f1_final: final pre-submission check (round 17)

## Summary and recommendation: MINOR (ready to submit after the text fixes below; no numerical errors found)
All numbers in the abstract, highlights, cover letter and conclusion match the results text, Tables 3-8, Supplementary Tables S1-S7 and gen/stats.json. No internal contradictions on seeds (1,2,3), epochs (100; 15 for screening; epochs 2-3 for timing), machines (server for training, 2-core Xeon for timing) or model names. Claims match p values (LogReg and ridge comparisons stated as mean differences, Holm p = 0.058 reported, no significance claimed). Highlights are 66-82 characters. AI statement is exact. No dashes, semicolons or "pp" in prose. MAJOR issues: none.

MINOR issues (location / exact fix):
1. Abstract: "One fixed reservoir configuration serves all 20 datasets." precedes the sentence that introduces the 20 datasets. Replace with "One fixed reservoir configuration serves all datasets."
2. Sec 3.1: C is never defined. Replace "filters of size $k\times k\times C$ to the image patch" with "filters of size $k\times k\times C$, where $C$ is the number of image channels, to the image patch".
3. Sec 3.1, last sentence of first paragraph: "on the last 10 or so columns" is informal and does not match the measured 14 columns. Replace with "The state at step $t$ thus depends mainly on the current image patches and on about the last 14 columns."
4. Fig. 1 caption: "The reservoir configuration and seed are the same for all datasets, and the thermometer thresholds are fitted once per dataset and reservoir draw." reads as a single seed (the paper uses three). Replace with "The reservoir configuration and the three seeds are the same for all datasets. The thermometer thresholds are fitted once per dataset and reservoir draw."
5. Sec 6.4, first two sentences: TM_R^2n is defined only in the Table 7 caption, and the text says "gives TM_R twice the clauses". Replace with "Table~\ref{tab:budget} gives the vanilla TM on the reservoir bits twice the clauses per class of RvFTM on all 20 datasets. We denote this model by TM$_\mathrm{R}^{2n}$. The table also reports TM$_\mathrm{R}^{2n}$ and the CoTM$_\mathrm{R}$ of Table~\ref{tab:acc} in the sparse format, from their included literals."
6. Specificity symbol: "s" in Sec 2.1, Table 7 caption and Table S1, but "S" in Sec 3.3 and Alg. 1 (and s/s_j is also the reservoir state). Sec 3.3: replace "The parameter $S$ thus sets the specificity of the clauses." with "The parameter $S$ thus sets the specificity of the clauses, in the role of $s$ in the vanilla TM."
7. Table 8: "ESN" is never defined. Sec 2.2 first sentence: "Echo state networks~[18]" -> "Echo state networks (ESNs)~[18]".
8. Sec 6.3, timing paragraph: "These times are means over training epochs 2 and 3 of the timing run. On 19 of the 20 datasets, the clauses then hold more literals than in the reported models." repeats the epoch statement and "then" is ambiguous. Replace with "The readout time is a mean over the evaluations after training epochs 2 and 3. At these epochs, the clauses hold more literals than in the reported models on 19 of the 20 datasets."
9. Alg. 1, line 6: y is undefined. Replace "for each training sample $(\mathbf{b},y)$ in random order" with "for each training sample $(\mathbf{b},y)$ with class label $y$, in random order".
10. Optional, highlight 5: the 2.7x figure holds in the sparse format (dense is larger still). Exact alternative (83 chars): "Needs 2.7× less memory than a sparse vanilla Tsetlin machine with twice the clauses".
11. Optional, Fig. 1: "H×W×C" uses W for image width, while bold W is the recurrent matrix and the width is never used. Change the image label to "Image\\$H$ rows, $C$ channels" or drop W.
12. Optional, Sec 6.3: the training-time claim also holds with the reservoir pass included (Table S6, 100 epochs: faster on 19 of 20 datasets). Can add "Including the reservoir pass, 100 RvFTM epochs take less time than 100 FPTM epochs on 19 datasets."

## Log
- Read COMMON.md, highlights, cover letter, stats.json (part).
- Highlights: all 5 bullets <= 75 chars incl. bullet; numbers 16/20 (stats "RvFTM alone vs five baseline TMs" wins 16), 7.1% (mean_diff 7.1385), 2.7x (bc ratio_v 2.740) verified.
- Cover letter: 19 of 20 (bc recount best 19), 7.1%, 1.23% (RvFTM vs LogReg-res mean_diff 1.2325) verified.
- Abstract (lines 11-30): 16 datasets, 7.1%, 128 KB on 14/20 (fits within 128: 14) verified. "higher mean accuracy than logistic regression" consistent (72.43 vs 71.20).
- Intro: 588 B reservoir bits (4704/8) and 768 B pixel bits (6144/8) verified.
- Possible symbol clash: "s" = specificity (Sec 2.1, l.125) and "s" = reservoir state (Sec 3.1, l.349); Sec 3.3 uses "S" for specificity parameter. To check in tex.
- Fig. 1 caption "reservoir configuration and seed are the same for all datasets" vs contributions "three seeds ... each with its own reservoir draw": to check wording.
- Sec 6.1 numbers verified vs stats.json: Friedman 7.1e-23; 19 of seven TMs; 12 of nine (2+10); CUB 0.22%; ranks 1.90/2.58/3.15; RvFTM_V 15 datasets, 73.54%; gain 7.1%, max 25.2% GTSRB; top-5 gains list; TM_R>TM 18, 4.9%, CoTM_R>CoTM 19, 6.8%, p 4.8e-5/3.8e-6; vs TM_R 20, 16.1%; vs CoTM_R 16, 2.7%, Holm 1.5e-5/2.8e-3; RvFTM_V +3.8% / +17.1%; ridge 13 wins, 2.5%, Holm 0.058; LogReg 14/6, 1.23%, CI 0.3-2.2, p 0.019, Holm 0.058. All OK.
- Table 3 mean row and mean ranks match stats.json mean acc / mean rank.
- Sec 6.1 macro-F1, 6.2 seeds, 6.3 memory/timing/literals, 6.4 doubled clauses, 6.5 Table 8 differences: all numbers re-derived from stats.json/sweep.json/Table values; all match (e.g., 3.5/10.0/1.7%, 15/20, p 8.3e-3; std 0.02-1.55, median 0.54; 58/60; 18,19,19; 49-2,167 KB; 4/14/16; 19 of 20 in 1 MB; 5.4 KB = 1.7% of 320 KB; 8 bit 10.0 KB, 77 KB, 15, 60 KB, 19, 23 KB; 0.76x, 19, 4.0 s, 0.4-69.0 s, 90.4 s, 12.7 us, 1.0-2,037 us, 0.53-1.00 ms, 19; 22.1-37.2 literals, 53.7, 1.07 M literals; Fig 4 36.6k/49.3k/121.9k; 14.1%, 2.7x (1.06-10.6), 1.7x (0.80-2.7), 1.31x on 6; 3.3/5.6/1.1-4.6%; 101 KB).
- Sec 3.1 arithmetic verified: 1.88 M input MACs, 2.41 M recurrent MACs, M_R = 21.5 KB, M_theta = 18.4 KB, total 39.9 KB; working memory 5,548 B = 5.4 KB.
- Conclusion numbers (16, 7.1%, 1.23%, 14.1%, 2.7x) all consistent.
- Style grep main.tex: no "--"/"---" dashes in prose, no semicolons in prose, no "pp", no \color/TBD/??; AI statement exact (main.tex l.547).
- Symbols: specificity is "s" in Sec 2.1 and Table 7/Table S2 (TMU) but "S" in Sec 3.3/Alg. 1 (FPTM); "s"/s_j also used for reservoir state (bold s / s_j). Minor clash, fix proposed.
- Fig. 1 caption "reservoir configuration and seed are the same for all datasets" reads as one seed; code passes seed 1,2,3 per run (prep_esn.py argv[10]). Fix proposed.
- Supplementary read fully. Cross-refs S2-S7 match main text references. Table S6 numbers reproduce 6.3 timing claims (median inference (8.3+17.0)/2 = 12.65 us; Fashion-MNIST only dataset with slower RvFTM epoch). Table S1 T/s settings consistent with Table 7 caption. HAM10000 5,008 and CUB 9,417 sums match Table 2. Table S5 selected config (g = 4, best val 90.92) matches Sec 3.1.
- Extra checks: Table 8 peak accuracies 90.46/91.12 reproduced from results/h100/fptm.csv (best_test_any_epoch, c200 F100 runs). 8 bit bit flips median 0.88%, range 0.65-2.67% (results/q8_bitflip.json) -> 0.9%, 0.7-2.7% OK. Magnetic tile 71% majority consistent with FPTM 71.41% acc / 21.3% macro-F1.
- "The reservoir also shortens training": recomputed from Table S6 including the reservoir pass over 100 epochs, RvFTM is faster on 19/20 datasets (all except Fashion-MNIST). Claim holds.
- Style greps on supplementary, cover letter, highlights: no semicolons, no dashes, no pp.
- Undefined symbols/acronyms found: C (channels, Sec 3.1), y (Alg. 1), ESN (Table 8), W (image width in Fig. 1, clashes with bold W).
- Awkward text found: abstract "all 20 datasets" before datasets are introduced; Sec 3.1 "last 10 or so columns" (informal, and 14 is the measured figure); Sec 6.3 "These times are means over training epochs 2 and 3 ... clauses then hold"; Sec 6.4 first sentence names TM_R instead of TM_R^2n.
