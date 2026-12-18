# Review Round 10: FGCS fifth-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex (541 lines), supplementary.tex, highlights.tex, references.bib.
Data: image_comparison.csv, tm_compare.csv, budget_check.csv, multiseed_fptm.csv, mem.json, stats.json, FuzzyPatternTM_reference.jl.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Log
- Step 1 started: reading review_round9_fgcs.md and the revised main.tex.
- Step 1 data checks done: Table 2 (all means, ranks, win counts, Wilcoxon, Holm, Friedman, CI) recomputed from the table and stats.json: match. Table 4 (all 180 cells, bold minima, geometric means, 64/128/256 KB counts) recomputed from mem.json: match. Literals per clause recomputed from mem.json with nK clauses: 21.2 (FER-2013) to 34.1 (Weather), outliers Magnetic tile 375.6, CUB 254.6, HAM10000 84.8: match l.433. Table 5 recomputed from multiseed_fptm.csv plus seed 1: match within rounding of the CSV. Table S6 medians (113 s, 4.0 us) and ranges match stats.json. mem.json and stats.json are now regenerated (17:22, RvFTM Fashion-MNIST 118,490 B, geo mean 125.3 KB, c20 87.29 KB).
- Repository (read only, main fc1bd04): README readout row now "100 clauses per class, half positive and half negative (200 for Fashion-MNIST)"; pixel row "0.33 and 0.66"; fptm_run.py comment fixed and c512 = (512, 32, 200, 16, 8) added; README documents the sweep (c20/c200/c512, 30/15/30 epochs). paper_analysis.py and aggregate.py still absent (404), but l.127 and Data availability no longer say "complete".
- rudin2026tripod: generic web search (title, venue) still returns no public record; doi.org and Crossref are blocked by the proxy in this session, so the DOI could not be resolved here.

## Part 1. Status of round 9 findings N-1 to N-23

| ID | Status | Reason |
|---|---|---|
| N-1 | Resolved | l.433 now "21.2 to 34.1 literals"; recomputed from mem.json with nK clauses: exact match. Table S4 has no per clause column, see R10-9 (Nit). |
| N-2 | Resolved | l.278 and Table 5 caption: "Each seed draws a new reservoir and sets the sample order and the random feedback draws of the FPTM." Matches run_fptm.jl (Random.seed!) and the deterministic initialize!. |
| N-3 | Resolved | l.164 "The literal budget L thus limits the growth of a clause under the first feedback type." The last sentence of the paragraph explains why clauses can exceed L. |
| N-4 | Resolved | l.442 and l.513 now "20 clauses per class" and "512 clauses per class"; 87 KB matches stats.json (87.29 KB). |
| N-5 | Resolved | l.160 "for a nonempty clause, where L_F is the fuzziness tolerance. An empty clause outputs L_F." |
| N-6 | Resolved | Fig. 4 caption states L=150, L_F=75 (20 clauses) and T=32 (512 clauses); Table S1 has a "Fashion-MNIST clause sweep" row with all settings; repository has c512. |
| N-7 | Partially | Citations are now separated, but the trailing "also with noisy training data" can still be read as applying to IDENTITY/NOT/XOR. See R10-3. |
| N-8 | Resolved | l.198 separates the counted format (16 bit index, 16 bit length) from what the implementation keeps (lists of 16 bit indices). |
| N-9 | Resolved | Repository README and fptm_run.py fixed, c512 added; l.127 and Data availability say "The training and evaluation code", not "complete". The analysis scripts are absent; acceptable with the softened wording. |
| N-10 | Resolved | l.151, Table S1 and README all say 0.33 and 0.66. |
| N-11 | Resolved (as agreed), re-check at submission | Bib entry has note "In press" and the DOI from the Bar-Ilan CRIS record. Not publicly findable in this session (search negative; doi.org blocked here). Confirm the DOI resolves before submission. |
| N-12 | Resolved | Algorithm 1 l.179 "in random order, in parallel threads", l.182 shows P for c=y and otherwise, l.186 to l.188 record validation accuracy and keep the best epoch. The thread count is in Table S6 caption ("two threads") only for inference; acceptable. |
| N-13 | Resolved | l.164 "Clause size constrained TMs use a similar limit [abeyrathna2023csc]." |
| N-14 | Resolved (waived) | Author cannot state the drawing rule; S1 l.32 states only the subset size, the classes and the per class proportion (about half), which is a property, not a drawing rule. Main text does not mention the subset, see R10-10 (Nit). |
| N-15 | Resolved | mao2025dtm now has pages 6962--6975 and DOI 10.1109/TCSI.2025.3564875. |
| N-16 | Resolved | l.424 reports the readout inference time (median 4.0 us, 1 to 595 us); Table S6 has a per dataset column with the measurement protocol (batches of 64, two threads). Lower end is 0.9 us in Table S6, see R10-8 (Nit). |
| N-17 | Partially | s kept (accepted). k for the class index replaced by c, which now clashes with the bias vector c (Eq. 1, Algorithm 1 l.174). The thermometer length now uses q at l.94, but q is also the bit index in Eq. (2) (q=1,2,3) and in l.149. See R10-2. |
| N-18 | Resolved | Algorithm 1 \Require has no semicolons. |
| N-19 | Resolved | Contribution bullet 2 (l.52) now reads correctly. |
| N-20 | Resolved | Section 3.4 heading removed; the non redundant sentences now precede Algorithm 1 (l.166). |
| N-21 | Resolved | Fig. 1 caption states that the thresholds are fitted once per dataset. |
| N-22 | Not done (accepted) | Author requires broad TM coverage. No objection; Section 2.1 is accurate where checked. |
| N-23 | Resolved | mem.json and stats.json regenerated with the corrected convention and match Tables 4 and 7. Stale dense ratio keys remain in stats.json but are unused in the paper. |

Summary Part 1: 19 Resolved (incl. N-11 as agreed and N-14 waived), 2 Partially (N-7, N-17), 1 Not done by agreement (N-22). No round 9 Major item remains open.

## Part 2. Full FGCS pass

- Step 2 started. Checked: novelty and positioning, Section 3 against FuzzyPatternTM_reference.jl (check_clause, vote, feedback! l.248 to l.309), all numbers in text vs Tables 2 to 7, S3, S4, S6, mem.json, stats.json, budget_check.csv, multiseed_fptm.csv; statistics; figures (rendered pages 7, 9, 15, 19, 20); house rules.

Summary of the pass:
- Novelty and positioning: unchanged and acceptable. System combination (fixed random convolutional reservoir, per state quartile thermometer, unmodified FPTM readout), 20 dataset evaluation, model memory metric with a common sparse format. Positioning sentences (l.76, l.86, l.90) state differences without judging prior work. I did not web search for prior reservoir plus TM combinations (confidentiality); the author should check this himself.
- Soundness: Section 3.3 matches the reference code statement by statement, including the new sentence on clauses exceeding L (type I raises all satisfied literals at once after the L check; type II has no L check). Statistics are sound (Friedman, Wilcoxon with Holm over 8 comparisons, paired t interval, 3 seeds on 10 datasets).
- Numbers: every checked number in the text and tables matches the data (see Part 0). No inconsistency found between text, tables, CSV and JSON.
- House rules: no mid sentence dashes, no "pp", no "percentage points", no "building on / following / closest to", no limitations section, no apologetic wording, no citations in abstract or contribution bullets. Semicolons only in TikZ code. Hyphens only in proper names (Fashion-MNIST, RvFTM-H, Fuzzy-Pattern, Oxford-IIIT, FER-2013, Fruits-360, CIFAR-10, Caltech-101, XNOR-Net, Y-Flash, macro-F1, Bar-Ilan, scikit-learn). AI statement exact. Highlights 65 to 77 characters (limit 85). Abstract 178 words.
- Structure and balance: adequate. Section 3 about 3.5 pages with Fig. 1, Eqs. 1 to 3 and Algorithm 1; evaluation about 12 pages; related work broad by the author's choice.
- Figures: all grayscale, legends outside the data region (Figs. 2 to 4), no overlaps.

### Findings

R10-1 (Minor, claim precision). Section 6.6, l.517: "At a comparable memory in that format, RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2." The memory is not comparable per dataset (TM_R/RvFTM 0.10x to 9.5x, Table 7), and the sparse memory of the pixel TMs is not reported.
Replace l.517 third observation with: "Third, in the sparse format the memory of a TM follows the number of included literals rather than the input width. In that format, TM$_\mathrm{R}$ and CoTM$_\mathrm{R}$ need 1.3$\times$ and 1.5$\times$ the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2."

R10-2 (Minor, notation, residual of N-17). Four symbol clashes remain.
(a) q is the thermometer length at l.94 and the bit index in Eq. (2) (l.144, "q=1,2,3") and l.149 ("b_{j,q}"). Fix: Eq. (2) "b_{j,i}=\big[s_j>\theta_{j,i}\big],\quad i=1,2,3," and l.149 "A literal of the form $b_{j,i}$ or its negation". This also matches l.94 ("Bit $i$").
(b) The class index c in Algorithm 1 (l.180 to l.183) clashes with the bias vector $\mathbf{c}$ (Eq. 1, l.136, Algorithm l.174). Fix: "\For{each class $\kappa$}", "$v\gets$ score of class $\kappa$, clipped to $[-T,T]$", "$P\gets(T-v)/2T$ if $\kappa=y$, else $(T+v)/2T$", "Give each clause of class $\kappa$ feedback ...".
(c) l.164 defines $s=\mathrm{round}(d/S)$, the FPTM draw count (24 for d=4704). Elsewhere s is the standard TM specificity (l.64; vanilla TM and CoTM s=10 at l.272, Table 7 caption, Table S1), and bold s is the reservoir state. Keeping s as the standard notation requires not redefining it at l.164. Replace "If the clause output is zero, $2s$ randomly chosen automata move one state toward exclusion, $s$ for the input bits and $s$ for their negations. Here $s=\mathrm{round}(d/S)$, so the parameter $S$ sets the specificity of the clauses." with "If the clause output is zero, $2\,\mathrm{round}(d/S)$ randomly chosen automata move one state toward exclusion, half for the input bits and half for their negations. The parameter $S$ thus sets the specificity of the clauses."
(d) v is a real value at l.94 and the class score at l.162. Fix l.94: "A thermometer code represents a real value $u$ by $q$ bits. Bit $i$ equals one when $u$ exceeds the threshold $\theta_i$~\cite{buckman2018thermometer}." and "A single literal therefore expresses ``$u$ is above $\theta_i$'' or ``$u$ is below $\theta_i$''."

R10-3 (Minor, citation accuracy, residual of N-7). l.66: the trailing "also with noisy training data" can still be read as covering IDENTITY, NOT and XOR. Replace the sentence with: "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}. A further analysis proves convergence for the AND and OR operators and for operators of $k$ bits, also with noisy training data~\cite{zhang2026convergence}."

R10-4 (Minor, completeness of the inference cost). l.424 reports only the readout time (median 4.0 us). Table S6 and Table 1 give the reservoir pass per image directly: 0.19 ms (Fashion-MNIST) to 0.39 ms (GTSRB), median 0.34 ms, which an FGCS reviewer will compute. State it, in the system framing the paper already uses. Also, Table S6 gives 0.9 us as the minimum, not 1 us.
Replace "The trained RvFTM readout classifies a test image in 4.0~$\mu$s as a median over the datasets, from 1~$\mu$s to 595~$\mu$s, on the same processor. The longest time occurs on CUB birds, with 199 classes." with "The trained RvFTM readout classifies a test image in 4.0~$\mu$s as a median over the datasets, from 0.9~$\mu$s to 595~$\mu$s, on the same processor. The longest time occurs on CUB birds, with 199 classes. The software reservoir pass takes 0.19 to 0.39~ms per image on this processor (Supplementary Table~S6). A physical reservoir performs this step in the front end."

R10-5 (Minor, abstract). The title claims memory efficiency, but the abstract reports no memory result. Add after "Its accuracy matches that of a logistic regression readout of the same reservoir bits.": "Its model memory, including the reservoir, fits within 128 KB on 13 of the 20 datasets." (l.424, stats.json: 13). Optionally add the same as a highlight: "Model memory, including the reservoir, within 128 KB on 13 of 20 datasets" (72 characters).

R10-6 (Nit, units). l.433 "On CUB birds, RvFTM stores 5.1 million literals, which exceeds the dense CoTM$_\mathrm{R}$." compares a literal count with a model memory. Replace with "On CUB birds, RvFTM stores 5.1 million literals, or 9,963~KB." (Table 4 already shows the CoTM$_\mathrm{R}$ value.)

R10-7 (Nit, grammar). l.482 "With twice the clauses of RvFTM, RvFTM exceeds TM$_\mathrm{R}$ on 19 of 19 datasets, by 13.9\% on average." (dangling modifier). Replace with "RvFTM exceeds TM$_\mathrm{R}$ with twice its clauses on all 19 datasets, by 13.9\% on average."

R10-8 (Nit, scope). l.484 "RvFTM thus combines the highest TM accuracy with the smallest geometric mean memory among the TMs on the reservoir bits." The sparse memory is reported only for the TMs of Table 7. Replace "among the TMs on the reservoir bits" with "among the TMs of Table~\ref{tab:budget}".

R10-9 (Nit, traceability). l.433 cites Table S4 for "21.2 to 34.1 literals" per clause, but Table S4 lists only totals. Add a column "Literals per RvFTM clause" to Table S4 (literals / nK): Fashion-MNIST 24.3, PlantVillage 27.6, Fruits-360 30.8, Magnetic tile 375.6, Sign digits 33.4, Face mask 29.1, Pavement types 27.2, Oxford-IIIT Pet 29.0, Animals (6) 23.0, CUB birds 254.6, Carbon defects 27.1, Brain MRI 28.7, Intel scenes 24.0, EuroSAT 24.4, Malaria cells 23.4, Concrete crack 30.2, GTSRB 28.6, Weather 34.1, HAM10000 84.8, FER-2013 21.2. Caption: "... and input width in bits. The last column divides the RvFTM literals by the $nK$ clauses."

R10-10 (Nit, datasets). The main text never says that HAM10000 is a subset (Table 1 shows 5,008 images). Add to l.231 before "Supplementary Section~S1 gives further details.": "HAM10000 is used as a subset of 5,008 images with all seven classes."

R10-11 (Nit, wording). l.335 "(Holm corrected $p=1.5\times10^{-5}$ and $p=1.5\times10^{-5}$)" to "(Holm corrected $p=1.5\times10^{-5}$ for both)".

R10-12 (Nit, wording). l.384 "on 10 of the 10 datasets" to "on all 10 datasets".

R10-13 (Nit, precision). l.166 "Most clauses include few literals, so the model is sparse." The mean clause holds 21 to 34 literals (l.433). Replace with "Each clause includes a small fraction of the $2d$ literals, so the model is sparse."

R10-14 (Nit, precision). l.339 "RvFTM leads all TMs." RvFTM-H has the better mean macro-F1 rank (2.00 vs 2.15). Replace with "RvFTM has the highest mean macro-F1 of the seven TMs."

R10-15 (Nit, highlights). Highlight 4 "7.6\% higher accuracy than the same machine on thermometer coded pixels": "the same machine" is unclear. Replace with "7.6\% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (71 characters).

R10-16 (Nit, Elsevier form). No funding statement. Elsevier asks for one. Add a "Funding" section with the grant, or, if there is none, "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."

R10-17 (Reviewer note, citation). rudin2026tripod: confirm before submission that DOI 10.1080/00207721.2026.2674268 resolves; it could not be checked in this session (search negative, doi.org blocked by the proxy).

## Part 3. PDF check (main.pdf 36 pages, supplementary.pdf 6 pages, both built 17:22 from the current sources)
- main.pdf contains the revised text (l.433 "21.2 to 34.1", Algorithm 1 "in parallel threads", "0.33 and 0.66", "nonempty clause", inference time). supplementary.pdf contains the sweep row in Table S1 and the inference column in Table S6.
- No "??", no "[?]", no TBD/TODO/XXX/FIXME, no placeholders in either PDF.
- Text color: all 62,786 glyphs of main.pdf and 9,989 glyphs of supplementary.pdf have gray level 0 (black). Rendered figure pages (7, 9, 15, 19, 20) contain no colored pixels; figures are grayscale.

## Recommendation: MINOR REVISION (text only, no new experiments; close to acceptance)

Counts (round 10): Major 0, Minor 5 (R10-1 to R10-5), Nit 11 (R10-6 to R10-16), reviewer note 1 (R10-17).
Round 9 status: 19 Resolved, 2 Partially (N-7, N-17, carried as R10-3 and R10-2), 1 not done by agreement (N-22).

All Major items of round 9 are resolved. Every number checked in the text, Tables 2 to 7 and the supplementary tables matches the regenerated mem.json and stats.json and the CSV files. Section 3 agrees with the reference FPTM code. The PDFs are clean. The remaining items are wording and notation fixes.

### Required fixes
1. R10-1: l.517, replace "At a comparable memory" with the stated 1.3x and 1.5x geometric mean ratios.
2. R10-2: notation: Eq. (2) index q to i; Algorithm 1 class c to kappa; l.164 drop the redefinition of s; l.94 v to u.
3. R10-3: l.66, split the convergence sentence so noise attaches only to zhang2026convergence.
4. R10-4: l.424, add the reservoir pass time per image (0.19 to 0.39 ms) and correct "1 us" to "0.9 us".
5. R10-5: abstract, add one memory result (within 128 KB on 13 of 20 datasets).
6. R10-17: confirm the rudin2026tripod DOI resolves before submission.

### Recommended
R10-6 to R10-16 (one line text edits, Table S4 column, HAM10000 subset sentence, highlight 4, funding statement).
