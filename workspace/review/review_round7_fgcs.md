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
