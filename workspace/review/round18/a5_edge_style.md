# A5 review: edge/embedded ML hardware referee + scientific editor (round 18)

## SUMMARY AND RECOMMENDATION
Recommendation (my remit): MINOR REVISION. Memory model, op counts, 39.9/10.0/21.5/18.4 KB, 5.4 KB working memory, 588 B,
Table 1 formulas, Table 5/6/7 entries, all Sec 6 ratios and p values reproduce from code and gen/*.json. Style compliance is high.
One factual deployment claim is wrong (1 MB flash, 19 of 20), and several deployment statements need tightening for a hardware referee.

### MAJOR
M1. Flash claim (Sec 6.3, main.tex l.408). Fruits-360 RvFTM mean = 1,041,476 B, 7.1 KB below 1 MiB, no room for firmware.
    Seed 1 model alone: 571,322 literals -> 1,209,676 B = 1,181 KB > 1 MB. Memory figures are seed means; no seed mean model exists.
    OLD: "A microcontroller with 1~MB of flash memory and 320~KB of SRAM~\cite{lin2020mcunet} holds RvFTM on 19 of the 20 datasets, and the working memory ..."
    NEW: "A microcontroller with 1~MB of flash memory and 320~KB of SRAM~\cite{lin2020mcunet} holds RvFTM on 18 of the 20 datasets with all three seeds, and the working memory ..."
    (Recount per seed with a firmware allowance before inserting; 18 follows from Table 5 if Fruits-360 is excluded.)
M2. Worst case vs mean memory. CUB literals vary 60x across seeds for RvFTM-H (0.61 M, 15.9 M, 35.8 M) and 3.5x for RvFTM.
    Seed 3 RvFTM-H CUB: 1,800 literals per clause > d/8 = 1,356, so the 16 bit sparse format is larger than the 1 bit dense format.
    Fix: add to Sec 4 after "We call this the sparse format.": "The sparse format is smaller than the dense format while a clause includes fewer than d/8 literals."
    and report the per seed maximum (or min of sparse and dense) in Table 5, or add the per seed range to Table S4.
M3. Timing evidence vs deployment wording (Sec 6.3 l.429, Table S6). Per image readout times are dominated by fixed batch/thread overhead on small
    test sets (FMNIST 3.8 us with 50k literals vs Magnetic tile 76.8 us with 22k, Sign digits 79.5 us). "All digital implementation" generalizes from one Xeon.
    OLD: "...on this processor and thus dominates the inference time of an all digital implementation on 19 datasets."
    NEW: "...on this processor and thus dominates the inference time on 19 datasets. Per image, the reservoir needs about 4.3 million multiply accumulate operations and 25,088 tanh evaluations, while the readout tests the included literals of each clause, 25,429 for EuroSAT."
    (25,088 = 28x28x32; EuroSAT literals from Table S4.)
M4. Outlook paragraph (l.528) is internally inconsistent: thresholds are fitted per dataset, yet "each task would change only the digital readout";
    and comparison "at the boundary" needs analog threshold values while "the digital side would store the 18.4 KB of thresholds".
    OLD: "...and compare each state with its three thresholds at the boundary." NEW: "...and compare each state with its three thresholds in comparators at the boundary, with threshold values loaded from the digital side."
    OLD: "...and each task would change only the digital readout." NEW: "...and each task would change only the thresholds and the clause lists."

### MINOR (hardware)
m1. 8 bit variant (prep_r2.py q8) fake quantizes weights and thresholds; state arithmetic and tanh stay float32. Add after "(seed 1).":
    "The reservoir arithmetic stays in 32 bit floating point."
m2. Working memory 5.4 KB assumes in-place state update; LocalESN computes the recurrence from the old state into a second Hp x F buffer (+3.5 KB).
    Add: "An in-place update that keeps the previous values of one position holds the state in one buffer." Also excludes K class score accumulators (CUB: 796 B).
m3. LogRegR on bits is also multiplication free (sum of selected weights), its op count (<= dK additions) is comparable to the RvFTM literal tests, and
    with 8 bit weights it is smaller on 19 datasets. The text is fair; the cover letter bullet "while its readout stores literal indices and no real valued weights"
    implies a hardware advantage. Keep the claim at accuracy, and note the LogRegR difference is Holm p = 0.058 (abstract states it without qualification).
m4. Table 6 caption omits recurrent weights. OLD: "with 8 bit filter weights, biases, thresholds and readout weights" NEW: "with 8 bit filter weights, recurrent weights, biases, thresholds and readout weights".
m5. "In the formats of Table 5, only the less accurate FPTM on pixels needs less memory than RvFTM among the TMs." True for geometric mean only
    (FPTM is larger on Magnetic tile and CUB). NEW: "...needs less geometric mean memory than RvFTM among the TMs."

### MINOR (editorial)
e1. (T-v)/2T in Sec 3.3 and Algorithm 1 l.9 reads as ((T-v)/2)T. NEW: $(T-v)/(2T)$ and $(T+v)/(2T)$.
e2. Symbol clashes: s = reservoir state and vanilla TM specificity (Sec 2.1, 3.3, Table 7, Table S1); C = channels and LogRegR regularization (Tables S1, S2).
    Fix: call the TM specificity s only in Sec 2.1 and write "specificity 10" in Table 7 and Table S1; write "inverse regularization strength" for C in S1/S2 or use lambda.
e3. Table 1 caption: OLD "ℓ: included literals" NEW "ℓ: included literals over all clauses".
e4. Sec 6.1: OLD "The FPTM readout thus reaches a higher mean accuracy than a trained real valued readout of the same reservoir bits." NEW "On these bits, the FPTM readout thus reaches a higher mean accuracy than logistic regression."
    OLD "The reservoir thus serves as a general input transform for TMs." NEW "The reservoir thus serves as an input transform for all three TM types."
e5. Highlights (66, 78, 70, 82, 83 chars, all <= 85). Highlights 3 to 5 lack a subject; "2.7x less memory" is imprecise. NEW:
    "RvFTM exceeds five baseline Tsetlin machines on 16 of 20 datasets" (65)
    "RvFTM is 7.1% more accurate than the Fuzzy-Pattern TM on pixel bits" (67)
    "A vanilla TM with twice the clauses needs 2.7x the memory of RvFTM" (66)
e6. Cover letter: title says memory efficient but no memory bullet; "CoTM" undefined; conv CoTM bullet omits single seed. Add:
    "Its model memory, including the reservoir, fits within 128 KB on 14 of the 20 datasets." and change to "a convolutional coalesced Tsetlin machine on pixel bits, with one seed, ...".
e7. Cover letter headline (19 of 20, RvFTM or RvFTM-H among seven TMs) differs from abstract/highlights (16 of 20, RvFTM alone). Both correct; use one framing.
Verified compliant: AI statement exact; no "pp"; no mid-sentence dashes; no semicolons in prose; no building on/closest/we extend; no interpretability claim; metrics defined.


## Log
- Started. Read COMMON.md.
- Read paper.txt lines 1-600 (abstract, intro, background, method, memory section, datasets/models/settings start).
  Early notes:
  - Abstract: "ts within 128 KB on 14 of the 20 datasets" -> check mem.json.
  - Intro l.73-75: "588 bytes of reservoir bits ... against 768 bytes of pixel bits for the FPTM on pixels". 4704/8=588 OK. Pixel bits FPTM = 6144 bits (2 bit thermometer x 3072) = 768 bytes OK.
  - Sec 3.1: MAC counts 1.9 M input, 2.4 M recurrence; storage 2400 filter + 3072 recurrent + 32 biases. Check: 32*5*5*3=2400 OK; 3*32*32=3072 OK. MACs input: 28*28*2400=1,881,600 ~1.9M OK. Recurrence: 28*28 positions*3*32*32 = 2,408,448 ~2.4M OK (edge positions have 2 neighbours; slight overcount, fine).
  - Sec 4: reservoir + thresholds = 39.9 KB: MR=4*(2400+3072+32)=22016 B; Mtheta=12*1568=18816 B; total 40832 B = 39.875 KB OK.
  - Working memory 5.4 KB: 5 input cols 8 bit: 5*32*3=480 B; state 28*32*4=3584 B; pooling sums of current window 7*32*4=896 B; bits 588 B; total 5548 B = 5.42 KB OK.
  - Hybrid bits 6144+4704=10848 OK.
- Read paper.txt 600-1650 (results, discussion, conclusion, declarations).
  Checks against Table 5 (paper text): RvFTM <=128 KB on 14 datasets: CONFIRMED by counting Table 5. <=256 KB on 16: CONFIRMED. 8 bit reservoir+thr 10.0 KB: (5504+4704) B = 9.97 KB CONFIRMED. Outlook 21.5 KB / 18.4 KB CONFIRMED.
  Table 7 ratios TM2n/RvFTM 1.06x..10.6x (FMNIST 1384/130) and CoTMR 0.80x..2.7x CONFIRMED from table values.
  CANDIDATE ISSUES (to verify against gen/code):
  (H1) "A microcontroller with 1 MB of flash ... holds RvFTM on 19 of the 20 datasets": Fruits-360 RvFTM = 1,017 KB, leaving ~7 KB of a 1024 KB flash for firmware. Unfair to a hardware referee. Fix: count 18, or phrase as model memory below 1 MB.
  (H2) Sec 6.5: 20 clause RvFTM "89.64% with a model memory of 101 KB", while Sec 6.3 says 36.6 thousand literals. 36,600*2 + 2*20*10 + 40,832 B = 114,432 B = 111.8 KB, not 101 KB. Check sweep.json / fill_paper.py.
  (H3) Timing on Xeon (batched 64, two threads) vs memory related to MCU. No MCU latency or op count for the readout. Readout op count (literal tests per image) not stated. Reservoir 4.3 M MAC/image dominates; on a Cortex-M7 class MCU in fp32 that is tens of ms. Paper should state op counts for readout vs reservoir vs LogRegR.
  (H4) LogRegR on binary inputs is also multiplication free (sum of selected weights). Text l.1093-1094 contrasts FPTM "bit comparisons and small integer counts" with a "trained real valued readout"; a hardware referee will note both are addition only. Fine as stated but an op count would make it fair.
  (H5) Outlook: "compare each state with its three thresholds at the boundary" + "digital side would store the 18.4 KB of thresholds" + "each task would change only the digital readout": thresholds are fitted per dataset, so per task the thresholds change too, and analog comparison needs the thresholds converted to the analog domain (DAC) or the states digitized (ADC). Rewrite.
  (H6) Working memory 5.4 KB: single state buffer; recurrence over neighbours i-1,i,i+1 needs h_{t-1} while writing h_t (second buffer or a small line buffer). Also excludes class score accumulators and the frame buffer when the sensor is row major. Minor.
  Style candidates: symbol s used for reservoir state vector and TM specificity s (Table 7 "s = 10"); L used for clause literal set and literal budget (check LaTeX); p used for pooling window and p values.
- Read highlights, cover letter, supplementary.
  - (H2) RETRACTED: Fashion-MNIST is 28x28x1, so reservoir+thresholds = 4*(800+3072+32)+12*1152 = 29,440 B; 36.6k*2+400+29,440 = 103,040 B = 100.6 KB -> 101 KB is correct. Table 5 FMNIST RvFTM 130 KB also checks (49,976 literals).
  - Highlights lengths (chars): 66, 78, 70, 82, 83. All <= 85. OK.
  - Highlight 5 "Needs 2.7x less memory" : "x times less" is imprecise; also omits geometric mean and reservoir bits context. Highlight 3 and 5 lack a subject (RvFTM).
  - Cover letter: title says "Memory Efficient" but the main results list has no memory result; uses "CoTM" undefined; conv CoTM claim omits "with one seed"; 19 of 20 framing (RvFTM or RvFTM-H among seven TMs) vs abstract 16 (RvFTM alone vs five baselines): consistent with Sec 6.1, but two framings across documents.
  - Supp Table S4: RvFTM-H on CUB has 17.4 M literals (877 per clause with L = 16); FPTM pixels CUB 3.8 M (192/clause). Readout cost per image scales with literals.
  - (H7) Supp Table S6 inference µs/image is not consistent with literal counts: Fashion-MNIST 3.8 us with 50k literals vs Magnetic tile 76.8 us with 22k literals, Sign digits 79.5 us, Weather 26.8 us. Small test sets (224 to 409 images) are dominated by fixed per batch / threading overhead. The "12.7 us median" is thus a software overhead figure, not a readout cost. Report op counts (literal tests per image) or time on a fixed number of images.
  - Reservoir time per image 0.53 ms (FMNIST 37.1 s / 70,000) to 1.00 ms (Fruits 90.4 s / 90,380): CONFIRMED.
- Code checks:
  - Literal count ℓ = diff_count(tm)[1] in fptm_ref = sum of included literals in positive/negative plain and inverted lists. Consistent with Table 1 sparse format (2ℓ + 2nK). CONFIRMED.
  - Table 1 formulas reproduce Table 5 entries (TM pixels FMNIST 1,531 KB; TMR FMNIST 1,716; CoTM Magnetic tile 3,047; RidgeS 83 and LogRegR 224 for K=10 32x32x3). CONFIRMED.
  - 8 bit variant (h100r2/src/prep_r2.py q8): weights fake quantized symmetric per tensor (round(w/s)*s, back to float32); thresholds on a 1/127 grid; reservoir state arithmetic and tanh stay float32. Bit change median 0.88% (paper 0.9%), min 0.65% (0.7%), max 2.67% (2.7%). CONFIRMED numbers. (H8) Paper does not say the reservoir arithmetic stays 32 bit floating point; "8 bit parameters" is storage only. Add one sentence. (8 bit accuracy itself is a known item; not re-raised.)
  - (H1) STRENGTHENED: mem.json Fruits-360 RvFTM = 1,041,476 B, i.e. 7,100 B below 1 MiB. Per seed: seed 1 RvFTM Fruits-360 has 571,322 literals -> 1,142,644 + 26,200 + 40,832 = 1,209,676 B = 1,181 KB > 1 MB. Memory figures are means of literal counts over seeds; a seed mean model does not exist. The seed 1 Fruits model does not fit the 1 MB flash. Claim "holds RvFTM on 19 of the 20 datasets" must become 18 (or be phrased per seed).
  - (H9) Seed variance of memory: CUB RvFTM literals 1.99 M / 0.57 M / 0.65 M; RvFTM-H 0.61 M / 15.9 M / 35.8 M (60x spread). Seed 3 RvFTM-H CUB: 35.8 M literals / 19,900 clauses = 1,800 literals per clause > d/8 = 1,356, so the 16 bit sparse format is larger than the dense 1 bit format (3,600 B vs 2,712 B per clause). Sparse is smaller only while a clause holds fewer than d/8 literals. State the break-even and report min(sparse, dense), or report per seed range. Also L = 16 does not bound clause size (paper says so in Sec 3.3); hardware sizing must use the worst case, not the mean.
  - Fruits-360 validation accuracy reaches 1.000 at epochs 3 to 7; "first epoch with highest validation accuracy" then selects an early, literal rich model (memory implication; selection itself is other referees' remit).
- Reservoir code (src/reservoir.py LocalESN.transform) checks:
  - Eq. (1) matches code: tanh(g*(W_in x) + W h + c), g scales input only. CONFIRMED.
  - MACs: input 28*28*75*32 = 1,881,600 (paper 1.9 M); recurrence per step 28*1024 + 2*27*1024 = 83,968, x28 = 2,351,104 (paper 2.4 M). CONFIRMED. Not stated: 25,088 tanh evaluations per image (28*28*32); relevant for MCU/LUT sizing.
  - (H6) Code computes rec from the old h into a separate buffer of the same size (Hp x F) before the update. A literal implementation needs about 3.5 KB more than the stated 5.4 KB; an in-place update with a one-position line buffer (F values) keeps 5.4 KB. State the assumption.
- stats.json: all ratios and p values in Sec 6.1 to 6.4 CONFIRMED (bc ratio_v 2.74, range 1.057 to 10.63; ratio_c 1.72, 0.80 to 2.67; c8 1.31, smaller on 6; Holm LogRegR and RidgeS 0.0577; conv CoTM gains 4.93/6.00, p 0.012/0.0042).
- Readout op count vs LogRegR (hardware fairness, H4): RvFTM readout tests l literals per image (FMNIST 50k; EuroSAT 25k; CUB 1.07 M). LogRegR on bits needs at most d*K conditional additions (FMNIST 34.6k, 32x32x3 K=10: 47k, CUB 936k), no multiplications either. With 8 bit weights LogRegR is also smaller on 19 datasets (paper states this). The deployment advantage of RvFTM over LogRegR is therefore accuracy (+1.23%, Holm p = 0.058) and no stored real valued weights; arithmetic cost is comparable. Paper text does not overclaim, but the cover letter bullet and Discussion "Second" sentence imply a hardware advantage. Recommend an explicit op count sentence.
- STYLE PASS (main.tex body, comments and math stripped): no semicolons in prose, no "--"/"---" dashes in prose (only TikZ), no "pp", no "building on"/"closest"/"we extend"; one "following effects" (harmless); "state of the art" appears once in related work describing [105] (acceptable); no interpretability claim (only "explainability" in a cited title topic). AI statement exact. Hyphens only in proper names (Fuzzy-Pattern, Fashion-MNIST, scikit-learn, not-for-profit in Elsevier funding boilerplate). Style compliance is high.
  Style/notation items:
  (S1) (T - v)/2T typeset inline reads as ((T - v)/2)*T. Use (T - v)/(2T) in text and Algorithm 1 lines 9.
  (S2) Symbol s used for the reservoir state (bold s, s_j) and for vanilla TM specificity (Sec 2.1, 3.3 "in the role of s", Table 7 "s = 10", Table S1). Also C = image channels and C = LogRegR inverse regularization (Tables S1, S2). p = pooling window and p values.
  (S3) Table 1 caption "l: included literals" should read "l: total included literals over all clauses".
  (S4) Table 6 caption lists "filter weights, biases, thresholds and readout weights", omits recurrent weights (text includes them).
  (S5) Sec 6.1 l.1093: "The FPTM readout thus reaches a higher mean accuracy than a trained real valued readout of the same reservoir bits." Holm p = 0.058; "thus" generalizes from one comparison. Also Sec 6.1 "The reservoir thus serves as a general input transform for TMs."
  (S6) Highlight 5 "2.7x less memory" -> invert. Highlights 3 to 5 have no subject.
  (S7) Cover letter: no memory result although title says memory efficient; CoTM undefined; conv CoTM bullet omits seed 1.
