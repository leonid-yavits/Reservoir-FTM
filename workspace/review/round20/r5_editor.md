# R5 Editor log (round 20)

## Inputs read
- main.pdf (25 pp + refs), supplementary.pdf, cover_letter.pdf, highlights.pdf (text extracted with pdftotext).

## Check 1: headline claims vs Table 3 (verdict: consistent)
- "Most accurate vs five baseline TMs on 16 datasets": RvFTM loses only to CoTMR on Fruits-360, Sign digits, CUB, Carbon -> 16/20. OK.
- 7.1% mean gain over FPTM on pixels: 72.43-65.29=7.14. OK.
- 128 KB on 14 datasets (Table 5 RvFTM col): count <=128: F-MNIST? 130 no; Mag 84, Sign 102, Face 52, Pav 93, Anim 71, Carb 57, Brain 64, Intel 72, Euro 91, Mal 49, Conc 52, Weath 65, HAM 79, FER 71 = 14. OK.

## Check 2: "memory efficient" title vs evidence (verdict: weakly supported)
- RvFTM is not the smallest model: FPTM pixels 69 KB, RidgeS 91 KB (32 bit). With 8 bit params LogRegR 60 KB is smaller than RvFTM on 19/20 datasets, RidgeS 23 KB.
- Accuracy vs RidgeS and LogRegR: Holm p=0.058 for both -> not significant.
- So the distinguishing property vs real valued reservoir readouts is "no multiplications / no real valued weights in the readout", not memory. Title and abstract do not say this.

## Check 3: is the reservoir (recurrence) the cause of the gain? (verdict: not isolated)
- Main paper has no ablation of the recurrence (W=0) or of random vs deterministic filters. Supp S5 says (F,k,p) were chosen with a non recurrent random filter front end, but reports no accuracy for it.
- Table S9 (seed 1): FPTM on Sobel edge+pixel bits = 71.38% vs RvFTM-H 73.50%, RvFTM-H better on 14, Wilcoxon p=0.097 (n.s.). Edge-only FPTM beats RvFTM on GTSRB by 10.9% (94.36 vs 83.51) and on Magnetic tile.
- So the advantage over a trivial fixed deterministic front end is about 1 to 2% and not significant for the hybrid. The "reservoir" headline needs the recurrence ablation. supplementary_with_ablation.tex holds a tanh ablation but is not the submitted supplement.

## Check 4: statistics (verdict: mostly sound, some single-seed)
- Conv. CoTM and edge FPTM baselines use one seed; main results use three. Cover letter puts these single-seed results in a headline bullet.
- RvFTM vs RidgeS and vs LogRegR: Holm p=0.058 both. Text says so honestly.

## Check 5: edge story vs compute (verdict: gap)
- Reservoir: 4.2 M MAC + 25,088 tanh per image; it dominates inference time on 19 datasets (0.53-1.00 ms vs median readout 12.7 us). The logic-only inference advantage holds only if the reservoir is physical (Outlook, not demonstrated). No MAC/latency comparison against trained small CNN/BNN baselines that the Introduction cites ([2],[3],[114]).

## Check 6: absolute accuracy and dataset choice (verdict: weak spots)
- CUB birds 3.9% (199 classes), Oxford Pet 12.8%, FER 45.5%, Pavement 54.9% at 32x32. These datasets contribute little evidence and invite "toy accuracy" criticism. No trained reference (small CNN) to anchor what 32x32 allows.

## Check 7: fit with KBS (verdict: weakly argued)
- Cover letter claims "logic based, knowledge oriented classifiers". Paper never shows interpretability or extracted knowledge; literals on quantiles of random reservoir states are not human readable. Fit argument rests on TM logic only.
- Web search for TM papers in the journal: inconclusive (generic query, no venue hits). Could not confirm prior KBS TM publications.

## Check 8: structure, abstract, contributions, readability
- Abstract: opens with edge platforms "with fixed front ends", but the evaluated system is all digital. No sentence states the gap (TMs lack a fixed feature extractor / reservoirs lack a logic readout). Key differentiator vs LogRegR/RidgeS (multiplier free readout) missing.
- Contributions 3 (memory metric) and 4 (nonparametric tests) are methodology, not contributions.
- Two main variants (RvFTM, RvFTM-H) plus RvFTMV: abstract/highlights tout RvFTM, Table 3 best is RvFTM-H, mean accuracy headline uses RvFTMV. Diffuse message.
- Sec 2.1 lines on TM variants/hardware are a long citation list (~40 refs in two paragraphs); Sec 2.2 similar (gal_* refs). Readability cost.
- Conclusion devotes a sentence to the doubled-clause TM; weak closing.
- Fig. 3: nine marker shapes, legend only; hard to read. Fig 1, 2 readable.
- Highlights: all <=85 characters (max 83). OK.
- Cover letter: consistent with paper numbers; bullet 3 relies on single-seed results.
- Code URL: could not verify repo accessibility from this session (GitHub access blocked, HTTP 403).

## FINAL VERDICT (R5, associate editor)
### Major issues
M1. Causal claim not isolated (Sec 3.1, 6.1, Table S9). The gain over a trivial fixed Sobel front end is small (RvFTM-H vs edge+pixel FPTM: +2.1%, p=0.097, seed 1), and no recurrence ablation exists. Fix: add, with 3 seeds, (a) the same front end with W=0 (random filters + pooling, no recurrence), (b) edge+pixel FPTM with 3 seeds; report in Table 3 or a new ablation table. State what the recurrence adds.
M2. Title/headline "memory efficient" not differentiated (Tables 5-6, Fig 3). RvFTM is larger than FPTM pixels and RidgeS (32 bit), and than LogRegR on 19/20 datasets at 8 bit; accuracy edge over RidgeS/LogRegR is n.s. after Holm. Fix: lead the abstract, highlights and contributions with the actual differentiator, a multiplier free, real-weight free logic readout on a fixed reservoir, and state memory as competitive, not as the headline; or retitle (e.g., drop "Memory Efficient" for "Logic Readout of a Fixed Reservoir").
M3. Edge/compute story (Sec 6.3, Outlook). Digital reservoir costs 4.2 M MAC + 25k tanh per image and dominates inference time. Fix: give MACs per image for every model in Table 5 and add one trained small CNN/BNN reference (same 32x32 input, same memory budget) so readers can place RvFTM; move the optical front end argument to a single Outlook paragraph (as now) and keep the abstract's first sentence on what is evaluated.
M4. Message diffusion (Sec 5.2, Table 3, abstract). RvFTM, RvFTM-H and RvFTMV compete for the headline. Fix: designate one main model (RvFTM-H is best in mean rank, accuracy, macro-F1) or report RvFTMV consistently in abstract, highlights, conclusion; demote the other to an ablation.
M5. Journal fit (cover letter, Sec 1). KBS fit is argued only by "logic based". Fix: add a short analysis that uses the logic model, e.g., per-class literal inclusion maps projected onto the 7x7 pooled image grid for 1-2 datasets, showing which regions/states the clauses use; cite it in the cover letter.

### Minor issues
m1. Abstract (l.1-2): define the gap in one sentence (TMs on raw/hand-crafted bits vs reservoirs with linear readouts); remove "with fixed front ends" from the opening or justify it.
m2. Contributions (Sec 1): merge bullets 3-4 into the evaluation bullet; add a bullet on the mechanism (quartile thermometer coding of reservoir states for fuzzy clauses).
m3. Datasets (Table 2): CUB (3.9%) and Oxford Pet (12.8%) at 32x32 add little; either justify with chance levels (0.5%, 2.7%) in the table or move to supplement.
m4. Single-seed comparisons (Sec 6.1 Conv. CoTM, edge FPTM): run 3 seeds; until then remove cover letter bullet 3 or flag seed 1 explicitly (it is flagged, keep).
m5. Sec 2.1-2.2: compress the TM hardware and deep reservoir citation lists to one sentence each; keep the papers that position RvFTM.
m6. Fig. 3: add direct text labels next to markers and draw the Pareto front line.
m7. Conclusion: replace the doubled-clause sentence with the main take-away (logic readout on fixed reservoir bits, gain over all TM types).
m8. Sec 5.1: validation drawn from same tracks (GTSRB) and sequences (Fruits-360) affects epoch selection; state that test splits stay disjoint (done) and consider track-wise validation for GTSRB.
m9. Data availability: provide result logs in the repo rather than on request (KBS reviewers expect it).

### Questions
Q1. Sec 3.1/S5: what accuracy does the non recurrent random filter front end reach with the FPTM? It was run; why is it not reported?
Q2. Sec 6.1: why does the edge-only FPTM reach 94.4% on GTSRB vs 83.5% for RvFTM? Does pooling (4x4) destroy sign detail?
Q3. Table 8: could the reservoir bits be combined with the convolutional booleanization of [16] to close the 3% gap to FPTM [16] on Fashion-MNIST?

### Scores
Novelty 3, Soundness 3, Evaluation 3, Clarity 3, Relevance 3.
### Recommendation: Major revision
