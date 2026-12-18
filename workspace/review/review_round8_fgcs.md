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
