# Review Round 11: FGCS final verification round (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex, supplementary.tex, highlights.tex, references.bib.
Data: image_comparison.csv, tm_compare.csv, budget_check.csv, multiseed_fptm.csv, mem.json, stats.json, FuzzyPatternTM_reference.jl.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Log
- Step 1 started: checking R10-1 to R10-17 against the revised sources.

## Part 1. Status of round 10 findings R10-1 to R10-17

| ID | Status | Reason |
|---|---|---|
| R10-1 | Resolved | l.517 third observation now uses the 1.3x and 1.5x geometric mean ratios in the sparse format; "comparable memory" removed. |
| R10-2 | Resolved | (a) Eq. (2) and l.149 use index i; l.94 "Bit i". (b) Algorithm 1 l.180 to l.183 use kappa. (c) l.164 "2 round(d/S) ... half for the input bits and half for their negations"; s now only the standard TM specificity (l.64, l.272) and bold s the reservoir state. (d) l.94 uses u. |
| R10-3 | Resolved | l.66 split into two sentences; noise attaches only to zhang2026convergence. |
| R10-4 | Resolved | l.424 "from 0.9 us to 595 us" and "The software reservoir pass takes 0.19 to 0.39 ms per image on this processor." The S6 pointer sits in the preceding sentence; acceptable. |
| R10-5 | Resolved | Abstract ends with "Its model memory, including the reservoir, fits within 128 KB on 13 of the 20 datasets." Optional highlight not added (optional). |
| R10-6 | Resolved | l.433 "RvFTM stores 5.1 million literals, or 9,963 KB." |
| R10-7 | Resolved | l.482 "RvFTM exceeds TM_R with twice its clauses on all 19 datasets, by 13.9% on average." |
| R10-8 | Resolved | l.484 "among the TMs of Table 7". |
| R10-9 | Resolved | Table S4 has the "Literals per RvFTM clause" column and the caption sentence (values checked in Part 2). |
| R10-10 | Resolved | l.231 "HAM10000 is used as a subset of 5,008 images with all seven classes." |
| R10-11 | Resolved | l.335 "(Holm corrected p=1.5e-5 for both)". |
| R10-12 | Resolved | l.384 "on all 10 datasets". |
| R10-13 | Resolved | l.166 "Each clause includes a small fraction of the 2d literals, so the model is sparse." |
| R10-14 | Resolved | l.339 "RvFTM has the highest mean macro-F1 of the seven TMs." (66.90 vs RvFTM-H 66.63: correct.) |
| R10-15 | Resolved | Highlight 4 "7.6% more accurate than the Fuzzy-Pattern Tsetlin Machine on pixel bits" (71 characters). |
| R10-16 | Pending author input (not a defect this round) | No Funding section yet. Must be added before submission. |
| R10-17 | Resolved (as agreed) | Bib entry: International Journal of Systems Science, 2026, note "In press", DOI 10.1080/00207721.2026.2674268, consistent with the Bar-Ilan CRIS record supplied by the author. |

Summary Part 1: 15 Resolved, R10-16 pending author input, R10-17 resolved as agreed.
- Step 1 done.
- Step 2 started: numeric checks against mem.json, stats.json, Table S6 and Table S4.

## Part 2. Numeric verification (step 2)

| Claim (location) | Recomputed | Verdict |
|---|---|---|
| TM_R sparse / RvFTM geo mean 1.3x, range 0.10x to 9.5x (l.484, l.517, l.524) | From Table 7 cells: 1.349, 0.099 to 9.52 (19 datasets). stats.json bc: 1.346, 0.0992 to 9.52 | Match |
| CoTM_R sparse / RvFTM geo mean 1.5x, range 0.27x to 2.5x (l.484, l.517) | From Table 7: 1.494, 0.271 to 2.52 (10 datasets). stats.json bc: 1.493 | Match |
| Table 7 sparse and dense cells | Recomputed from budget_check.csv literals with Table 1 formulas (reservoir 28,544 B): all 29 rows match to rounding | Match |
| Reservoir pass 0.19 to 0.39 ms per image (l.424) | Table S6 reservoir s / (train+val+test of Table 2, datasets): min Fashion-MNIST 13.4/70,000 = 0.191 ms, max GTSRB 15.3/39,209 = 0.390 ms, median 0.34 ms. stats.json 0.192 to 0.390 | Match |
| Readout inference 4.0 us median, 0.9 to 595 us (l.424) | Table S6: median 4.0, min 0.9 (Malaria), max 594.9 (CUB). stats.json 0.907 to 594.95 | Match |
| Within 64/128/256 KB on 9/13/16 datasets (abstract, l.424) | Table 6 RvFTM column and mem.json: 9/13/16 | Match |
| CUB birds 9,963 KB, 5.1 million literals (l.407, l.433, Table 7) | 2*5,067,131 + 2*100*199 + 28,544 = 10,202,606 B = 9,963.5 KB | Match |
| RvFTM range 37 to 9,963 KB (l.424) | mem.json 37.4 to 9,963.5 KB | Match |
| Table S4 literals per RvFTM clause | RvFTM literals / nK (n=200 for Fashion-MNIST, else 100): all 20 rows match to one decimal; 17 non outlier rows span 21.2 to 34.1 (l.433) | Match |
| Training 113 s median, 16 to 898 s; reservoir at most 25 s (l.424) | stats.json 113.35, 16.4 to 897.5, 24.97 | Match |

No numeric inconsistency found.
- Step 2 done.
- Step 3 started: full read of main.tex and house rule checks, then PDF checks.
- Note on numbering: in the PDF, Table 1 = memory formulas, Table 2 = datasets, Table 3 = accuracy, Table 4 = macro-F1, Table 5 = seeds, Table 6 = memory, Table 7 = doubled budget, Table 8 = published results. Part 2 uses these numbers.

## Part 3. Full read, house rules and PDF check (step 3)

Checked: abstract, introduction, contributions, Sections 2 to 7, declarations, highlights, supplementary, rendered reference list. Spot recomputed: 13 overall wins (Table 3 bold), 6 LogReg_R wins incl. 3 of the 4 smallest training sets, 12 of 20 macro-F1 wins vs LogReg_R, macro-F1 differences 10.5/10.2/0.6%, Magnetic tile macro-F1 13.9 to 17.0%, 37 images per class on CUB, 1.9 million MACs, 27.9 KB and 588 bytes, 17 wins and 2 ties over the five baselines with the 15 epoch CoTM_R (Malaria is the one loss). All consistent.

House rules:
- Mid sentence dashes: none (only TikZ "--"). "pp" / "percentage points": none. Semicolons: none outside TikZ.
- Hyphens: only proper names and established terms (RvFTM-H, Fashion-MNIST, Fuzzy-Pattern, macro-F1, Fruits-360, Oxford-IIIT, FER-2013, XNOR-Net, Y-Flash, CIFAR-10, Caltech-101, scikit-learn) and the Elsevier heading "AI-assisted".
- No "building on / following / closest to". No limitations section, no apologetic wording. "outside the scope of this comparison" (l.268) and the GTSRB/Fruits-360 validation sentence (l.231) are the agreed factual scope/protocol statements (round 6, round 9).
- No citations in the abstract or the contribution bullets. AI statement exact (l.536).
- Highlights: 5 bullets, 65 to 77 characters (limit 85). Abstract 193 words.

PDF check (main.pdf 36 pages, supplementary.pdf 6 pages, built 17:31 from the current sources; revised text present in both):
- No "??", "[?]", TBD, TODO, FIXME, XXX or placeholders in either PDF.
- Color: main.pdf content streams set only gray 0; all 42 pages rendered show zero colored pixels. Text and figures are black/grayscale.
- Reference list: one typesetting defect, see R11-1.

### Findings

R11-1 (Minor, reference typesetting). Reference [31] (rudin2026tripod) renders as "International Journal of Systems ScienceIn press (2026)". elsarticle-num prints the note field directly after the journal without a separator when volume and pages are absent.
Fix in references.bib: delete the line `note    = {In press},` and set `journal = {International Journal of Systems Science, in press},`. Expected output: "TRIPOD: three-action learning automaton for Tsetlin machine learning, International Journal of Systems Science, in press (2026). doi:10.1080/00207721.2026.2674268." Recompile and check the rendered entry (no TeX in this session, so the fix could not be test compiled here).

R11-2 (Nit, precision). l.519 "With a physical reservoir, the 9.5~KB of filter weights leave the digital memory." The 9.5 KB is 2400 weights plus 32 biases (9,600 + 128 bytes = 9,728 bytes). Replace with "With a physical reservoir, the 9.5~KB of filter weights and biases leave the digital memory."

R11-3 (Nit, reference style). Reference [19] (granmo2025graphtm) renders "arXiv:2507.14874 (2025)", while the other arXiv entries render "arXiv preprint arXiv:... (year)". In references.bib change the entry to @article and replace `howpublished = {arXiv:2507.14874},` with `journal = {arXiv preprint arXiv:2507.14874},` (optionally add `doi = {10.48550/arXiv.2507.14874}` as for granmo2018tm).

R11-4 (Nit, notation, optional). C denotes the number of image channels (l.131, Table 1 caption, Fig. 1) and the LogReg_R regularization value (l.272, Tables S1 and S2). Disambiguate at l.272: replace "and $C\in\{10^{-3},\dots,1\}$ for LogReg$_\mathrm{R}$" with "and the inverse regularization strength $C\in\{10^{-3},\dots,1\}$ for LogReg$_\mathrm{R}$".

- Step 3 done.

## Recommendation: ACCEPT after minor technical corrections (no new experiments, no scientific changes)

Counts (round 11): Major 0, Minor 1 (R11-1), Nit 3 (R11-2 to R11-4).
Round 10 status: 15 Resolved, R10-16 pending author input (funding statement), R10-17 resolved as agreed.

Every round 10 item is resolved. All new numbers (1.3x and 1.5x, 0.19 to 0.39 ms, 0.9 to 595 us, 13 of 20 within 128 KB, 9,963 KB, Table S4 literals per clause) match the data exactly. The PDFs are clean and black only.

### Required before submission
1. R11-1: fix the TRIPOD bib entry so "in press" is separated from the journal name.
2. R10-16: add the Funding statement (author input).
### Recommended
R11-2 (l.519 "weights and biases"), R11-3 (GraphTM arXiv format), R11-4 (C disambiguation).
