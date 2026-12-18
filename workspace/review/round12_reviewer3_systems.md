# Round 12, Reviewer 3 (systems / edge hardware, FGCS editor view)
Manuscript: /home/claude/rvftm/paper/anon/main_anon.pdf (confidential, local only)
Findings are appended incrementally.

## Progress note
- Read abstract, Sections 1 to 7 (text). Starting numeric recomputation of Tables 3, 6, 7 and memory formulas.

## Verified (no issue)
- Reservoir + thresholds for 32x32x3: MR = 4(32*75+32) = 9,728 B (9.5 KB); Mtheta = 12*1568 = 18,816 B (18.4 KB); total 28,544 B = 27.875 KB -> 27.9 KB. Correct.
- Reservoir bits 4704 -> 588 B. Correct. 1.9 M MAC (28*28*32*75 = 1,881,600). Correct.
- Dense TM/CoTM, RidgeS, LogRegR entries for K = 10 (32x32x3 and Fashion-MNIST) recomputed and match Table 6 (1,500/1,176/3,078/2,403/71/212; 1,531/1,704/1,609/1,782/48/152).
- 128 KB claim: RvFTM <= 64 KB on 9, <= 128 KB on 13, <= 256 KB on 16 datasets. Correct.
- Sec. 6.5: 20-clause RvFTM, 35.9 k literals -> 2*35,900 + 400 B + 16.75 KB = 87.3 KB -> 87 KB. Correct.
- CUB: 9,963 KB implies about 5.07 M literals, consistent with "5.1 million".

- Table 3: means, mean ranks, Friedman p = 3.3e-23, Holm p values (1.5e-5, 9.7e-4, 0.70), 95% CI (-1.2, 1.7), 13 overall wins, 19 TM wins, gains 7.6% / 33.0% GTSRB, TMR-TM 5.2%, CoTMR-CoTM 6.8% all reproduced.
- Table 6 FPTM/RvFTM/RvFTM-H entries recomputed from Table S4 literal counts with 2l + 2nK (+27.875 KB or 16.75 KB): all 60 entries match. RidgeS/LogRegR all match. Geometric means match.
- Table 7: TMR(2n) sparse/RvFTM geo mean 1.35x (0.10x to 9.5x), CoTMR(15) 1.49x (0.27x to 2.5x); accuracy gaps 13.9% and 1.8%. Correct.
- Table S6 timing: median training 113.5 s, median inference 4.0 us, reservoir 0.19 to 0.39 ms per image, epoch ratio 0.77 (from totals). Correct.

## Findings

### F1 (major) Fit to FGCS scope and systems contribution
Location: Abstract, Sec. 1, Sec. 6.6 "System perspective", Sec. 7.
Issue: The work is an ML classifier study (accuracy on 20 datasets on a 2-core Xeon). FGCS readers expect a systems contribution: deployment on an edge device (MCU, FPGA, ASIC model), energy, latency, throughput, or an edge/cloud system design. The only systems content is a byte-count metric and one paragraph on a front-end/readout partition. The optical front end is motivation only and is deferred to future work. An editor would see a scope risk (desk reject or "better suited to an ML journal").
Fix: Add at least one concrete systems result: (a) RvFTM readout deployed on a commodity MCU (e.g., Cortex-M class) with measured latency, energy and flash/SRAM use against LogRegR and a TM baseline on the same device; or (b) a hardware cost model (gates/area/energy per inference) for the clause evaluator and threshold comparators; and frame the contribution as an edge-system design (front-end/readout partition, memory hierarchy). Strengthen the FGCS framing in the abstract and introduction (edge computing, IoT sensing pipelines).

### F2 (major) "Memory efficient" claim depends on format and precision choices
Location: Title, Sec. 4, Table 1, Table 6, Fig. 3, Sec. 6.3, Sec. 6.6.
Issue: (a) RidgeS (geo mean 74 KB) and pixel FPTM (83 KB) are smaller than RvFTM (125 KB), so RvFTM is not the most memory-efficient model in Table 6. (b) All linear weights, filters and thresholds are counted at 32 bit. Recomputation: with 8 bit LogRegR weights (reservoir and thresholds kept at 32 bit), LogRegR becomes smaller than RvFTM on 18 of 20 datasets (geo mean 84 KB vs 125 KB), at statistically indistinguishable accuracy (Sec. 6.1). The paper itself notes the 4x shrink but does not apply it. (c) Thresholds are 18.4 KB of the 27.9 KB fixed cost, i.e. 66%. States are bounded in (-1, 1), so 8 bit thresholds are natural; with 8 bit filters and thresholds RvFTM's geo mean falls to about 89 KB (Malaria: 16 KB instead of 37 KB). (d) Table 6 and Fig. 3 compare sparse FPTMs with dense TM/CoTM; the 10x to 20x visual gap in Fig. 3 is mostly a format artifact (sparse ratio is only 1.3x to 1.5x, Table 7).
Fix: Add a precision-normalized memory table (8 bit weights, filters and thresholds; all TMs sparse) and redraw Fig. 3 from it, or add a second panel. State the memory position of RvFTM explicitly against each class of baseline. Measure 8 bit post-training quantization accuracy of LogRegR and of the RvFTM thresholds. Either qualify the title claim (memory efficient among TM classifiers) or support it with the normalized comparison and a multiplication-free argument (no MAC in the readout).

### F3 (major) Physical (optical) front end argument is not substantiated for the reservoir actually used
Location: Abstract sentence 1, Sec. 1 para 1 and 3, Sec. 3.1 Eq. (1), Sec. 6.6 "System perspective", Sec. 7.
Issue: Eq. (1) applies tanh to every convolution output before pooling. A physical realization must therefore apply a nonlinearity (with bias) to 28x28x32 = 25,088 values per image before 4x4 pooling. Free-space optics realizes the linear convolution, but signed, zero-mean filters need coherent detection or differential (two-channel) intensity encoding, and square-law detection gives |.|^2, not tanh. The cited optical systems [4, 23, 75, 107] realize trained diffractive layers or dense random scattering projections, not a signed 5x5 conv + tanh + avg-pool bank. Noise, limited dynamic range and drift are not modeled. Sec. 6.6 states that thresholds remain digital while comparison occurs "at the boundary", which implies 4,704 programmable comparators (in effect a per-state 2 bit flash ADC with nonuniform references); this interface cost is not discussed.
Fix: Either (i) evaluate a physically constrained variant (nonnegative or differential weights, square-law nonlinearity, additive/shot noise at several SNRs, 4 to 6 bit threshold/ADC resolution) on a subset of datasets and report the accuracy change, and describe the analog/digital interface (comparator or ADC count, power); or (ii) reduce the optical motivation in the abstract and introduction to a short outlook, and frame the paper on the digital edge pipeline. Option (i) would also strengthen FGCS fit (F1).

### F4 (major) Inference timing claim is batched throughput, not per-image latency; end-to-end cost is dominated by the reservoir
Location: Sec. 6.3 ("classifies a test image in 4.0 us"), Table S6 caption.
Issue: Table S6 states the readout time is measured with batches of 64 images on two threads. The implied rates (5 to 17 G literal checks per second on 2 cores, e.g. 5.07 M literals in 595 us on CUB) indicate bit-parallel evaluation over the 64-image batch. This is amortized throughput. Edge sensors usually see single-image latency. The main text does not say this. Also, the software reservoir takes 0.19 to 0.39 ms per image, 50x to 100x the readout time, and costs 1.9 M MACs. In an all-digital deployment the "no multiplications" property applies to under 2% of the inference time.
Fix: State "batch 64, two threads, amortized" in the main text. Add single-image (batch 1, one thread) latency. Report end-to-end software latency (reservoir + booleanization + readout) next to LogRegR end-to-end. Present the MAC count of the reservoir next to the readout operation count so the partition argument is quantitative.

### F5 (major) Baseline training budgets are unequal and the strongest same-family baseline is not run
Location: Sec. 5.3, Sec. 6.1, Table 7, Table 8.
Issue: CoTM/CoTMR train for 5 epochs while FPTM models train for 15. On the 10 datasets where CoTMR was rerun with 15 epochs, its accuracy rises by 3.0% on average and the gap to RvFTM shrinks from 6.3% to 1.8%; 2 datasets become ties. The headline in Sec. 6.1 (6.3%, p = 1.5e-5) therefore rests on an under-trained baseline, and the 15-epoch rerun covers only half of the datasets (n/a entries in Table 7). Separately, Table 8 shows the FPTM with convolutional booleanization at 93.19% on Fashion-MNIST with only 20 clauses per class, 3.2% above RvFTM; this baseline is not evaluated on the 20 datasets and its memory is not reported.
Fix: Run 15-epoch CoTMR (and CoTM) on all 20 datasets and use it in Table 3, Table 6 and the statistics; remove the n/a entries. Add the FPTM with convolutional booleanization as a baseline (accuracy and model memory) at least on a representative subset, or explain why it is not applicable on an edge readout.

### F6 (minor) Inconsistent headline counts between Sec. 6.1 and the abstract/conclusion
Location: Abstract ("most accurate on 17 datasets and ties on 2"), Sec. 6.1 ("most accurate of the seven TMs on 19 datasets"), Sec. 6.4, Sec. 7.
Issue: Verified: with Table 3 (5-epoch CoTMR), RvFTM or RvFTM-H is the best TM on 19 datasets (loss on Malaria); RvFTM alone is also best on 19. The abstract's 17 + 2 ties uses the 15-epoch CoTMR for 10 datasets and the 5-epoch one for the rest. A reader checking the abstract against Table 3 cannot reconcile the numbers.
Fix: Use one baseline definition throughout (preferably 15-epoch CoTMR on all datasets, see F5), or state in the abstract "against the best of the 5- and 15-epoch CoTM".

### F7 (minor) "Matches logistic regression" is supported only by a nonsignificant test
Location: Abstract, Sec. 6.1, Sec. 6.6, Sec. 7.
Issue: A nonsignificant Wilcoxon test (p = 0.35, Holm 0.70) does not show equivalence. The CI (-1.2%, 1.7%) is the right evidence (recomputed: -1.21 to 1.68). Over three seeds LogRegR is 0.4% ahead.
Fix: Phrase as "within 1.7% of LogRegR (95% CI -1.2% to 1.7%)" or run a TOST equivalence test with a stated margin (e.g. 2%).

### F8 (minor) Novelty positioning
Location: Sec. 1 contributions, Sec. 2.2 last paragraph, Sec. 2.4.
Issue: Fixed random convolutional features with a trained readout are well established (Jarrett-type random filters [104], Saxe et al. [110], ROCKET [103], random features [106]), and TM Composites already feed TMs with fixed, untrained image transforms [17]. The genuinely new elements are the per-state quartile booleanization of a random reservoir, the fuzzy TM readout on it, the 20-dataset evaluation and the memory accounting. The contribution list does not state this delta crisply, so a reader may judge the work incremental.
Fix: Add two sentences in Sec. 1 stating what is new relative to random-feature models and to TM Composites, and why a logic readout matters for an edge system (no MAC, sparse integer storage, interpretable clauses). Condense the catalogue-style TM variant and hardware lists in Sec. 2.1 (one citation per sentence) and use the space for this positioning and for edge-system related work (in-sensor computing, analog front ends, TinyML deployment).

### F9 (minor) Literal budget L does not bound clause size; Magnetic tile and CUB clauses are very large
Location: Sec. 3.3 ("The literal budget L thus limits the growth of a clause"), Table S4, Sec. 6.3.
Issue: With L = 16, the mean RvFTM clause holds 21.2 to 34.1 literals on 17 datasets, 84.8 on HAM10000, 254.6 on CUB and 375.6 on Magnetic tile. On Magnetic tile the RvFTM (225,374) and pixel FPTM (225,330) literal counts are nearly identical, which suggests a degenerate regime (Type II feedback inflation) rather than learned structure. These datasets dominate the worst-case memory (469 KB, 9,963 KB).
Fix: Explain the mechanism in one or two sentences, and either add a hard cap at inference (prune clauses to their L most confident literals) with its accuracy effect, or remove the claim that L limits clause growth. Recheck the near-identical Magnetic tile counts.

### F10 (minor) Near-chance datasets inflate win counts and worst-case memory
Location: Table 3 (Oxford-IIIT Pet 11.58%, CUB birds 3.59%), Table 6 (CUB 9,963 KB).
Issue: At 32x32 pixels these fine-grained tasks give near-chance accuracy for all nine models. They add little evidence but count in ranks and win totals, and CUB produces a 10 MB model for 3.6% accuracy, which a systems reader will question.
Fix: Move them to the supplementary material or report them separately from the main statistics, or justify their inclusion explicitly.

### F11 (minor) Training-time wording does not match Table S6
Location: Sec. 6.3 ("an RvFTM training epoch takes 0.77x the time of an FPTM epoch. The epoch time excludes the reservoir pass").
Issue: The 0.77x figure reproduces exactly from the full-run totals in Table S6, which include data loading and per-epoch evaluation. It is a total-run ratio, not a pure epoch time. The speedup is also explained by the narrower input (4,704 vs 6,144 bits) and this is not said.
Fix: Write "total training time" and add the input-width explanation.

### F12 (minor) Reproducibility details
Location: Table S3 caption; Sec. 6.1 RvFTM_V; Algorithm 1 line 6.
Issue: (a) Fashion-MNIST macro-F1 comes from a rerun "with the same settings" whose accuracy differs from Table 3 (90.34% vs 90.84% for RvFTM-H), so training is nondeterministic (parallel threads), which is not stated. (b) RvFTM_V (71.77%, RvFTM-H selected on 14 datasets) cannot be checked because validation accuracies are not reported (upper bound from Table 3 is 71.99%, so the value is plausible). (c) Seed repeats cover only the 10 cheapest datasets.
Fix: State the nondeterminism and compute macro-F1 from the same run as Table 3; add a validation-accuracy column for RvFTM and RvFTM-H to the supplement.

### F13 (minor) Figures and tables: legibility and layout
Location: Fig. 1, Fig. 3, Fig. 4, Table 8, Supplementary.
Issue: Fig. 1 block text and Figs. 3 and 4 tick/legend text are about 6 to 7 pt at print size, below the body text. Fig. 3 has nine small markers that are hard to tell apart in print; RvFTM and RvFTM-H nearly overlap with LogRegR at the top. Fig. 4 mixes 15 and 30 epoch runs and different L, LF, T settings, so it is not a controlled clause sweep. Table 8 has a badly justified wrapped cell ("CTM with Drop / Clause [73]") and no memory column, although the text quotes 87 KB for the 20-clause RvFTM. In the supplement, headings S2, S3, S4 and S6 have no body text and Tables S2 to S6 are interleaved with the reference list.
Fix: Increase figure font sizes to match the caption size; use distinct colors plus markers in Fig. 3 and label RvFTM and RvFTM-H inline; use one epoch budget in Fig. 4 or state the confound in the caption. Set Table 8 column 1 ragged-right (p{} with \raggedright) and add a memory column where known. In the supplement, add one sentence per section and place references after all tables (\FloatBarrier).

### F14 (minor) Double-blind compliance
Location: Declaration of competing interest; Data availability; Sec. 3; ref. [63].
Issue: No names, affiliations, acknowledgments, PDF metadata or figure metadata identify the author (checked text, bbl, PDF strings, figure files). Two weak signals: "The author has no known competing ..." reveals a single-author submission, and the code link is said to be on the title page (fine for FGCS if the reviewer copy omits it, but an anonymized repository link would let reviewers check the code). Self-citation [63] is in third person, which is acceptable.
Fix: Use "The authors declare ..." in the anonymized copy; provide an anonymized code link (e.g., an anonymous mirror) for reviewers.

### F15 (minor) Terminology, naming and English
Location: throughout.
Issue: (a) The acronym RvFTM drops the "P" of FPTM; readers may confuse FPTM / FTM. (b) Open compounds that read ambiguously: "non overlapping" (use "nonoverlapping"), "in memory learning", "on chip training", "multiply accumulate operations" (use "multiply-accumulate (MAC) operations" once, then MAC). (c) Sec. 6.5 "RvFTM and RvFTM-H exceed the published reservoir computing classifiers, with a reservoir of 1152 states" is ambiguous (whose reservoir has 1152 states). No broken references (no ??), no TBDs, LaTeX logs clean.
Fix: Consider naming consistency (e.g., state why "Rv"), close the listed compounds, and rewrite the Sec. 6.5 sentence as "With 1152 reservoir states, RvFTM and RvFTM-H exceed the published reservoir computing classifiers, which use 20,000 units."


## Overall recommendation: MAJOR REVISION

Summary. The manuscript proposes a fixed random convolutional reservoir, quartile thermometer booleanization and a fuzzy-pattern TM readout, evaluated on 20 image datasets with a byte-level model memory metric. The experimental work is broad and internally consistent: every accuracy statistic, memory entry (Table 6 from Table S4 literal counts), sparse/dense ratio and timing summary I recomputed matches the text, and the 27.9 KB reservoir figure is correct. The paper is clearly written, free of broken references, and anonymized. For FGCS, however, the systems contribution is thin. The edge and optical front end motivation is not backed by a physically constrained model, a hardware cost estimate or an on-device measurement (F1, F3). The "memory efficient" claim depends on 32 bit weights and thresholds and on comparing sparse FPTMs with dense TMs; with 8 bit linear weights, the equally accurate logistic regression readout is smaller on 18 of 20 datasets (F2). The 4.0 us inference figure is a batched throughput, and the reservoir dominates end-to-end software cost (F4). The CoTM baseline is under-trained in the main tables (F5). These are fixable with targeted experiments and reframing, so I recommend major revision rather than rejection.
