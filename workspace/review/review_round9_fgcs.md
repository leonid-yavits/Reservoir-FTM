# Review Round 9: FGCS fourth-round review (confidential, offline)

Manuscript: /home/claude/rvftm/review/main.tex (544 lines), supplementary.tex, highlights.tex.
Reference code: FuzzyPatternTM_reference.jl. Data: CSVs, mem.json, stats.json in the same folder.
Severity: Major / Minor / Nit. Line numbers refer to main.tex unless stated.

## Part 0. Round-8 items (status)
- R8 New-A (Discussion "most accurate TM"): Resolved. l.519 now reads "more accurate than the five baseline TMs on 17 datasets and ties on 2".
- R8 New-B (LogReg_R upper grid edge): Resolved. l.274 states the symmetric one-decade extension. gridext2.csv and multiseed_lin_gridext2.csv hold C=10 runs for Sign digits and Brain MRI (all three draws); C=1 stays selected (Table S2 unchanged), so no numbers change.
- R8 New-C (LogReg_R convergence disclosure): Not done. Optional, unchanged.
- R8 New-D (l.486 wording): Resolved.
- R8 New-E ("on this set"): Resolved (l.341 "on this dataset").
- R8 New-F (HAM10000 subset rule in S1): Not done. Nit, carried over as N-14.
- R8 New-G (Face mask binary twice): Resolved (S1 l.32).
- R8 Item 10 (validation tie rule): Not done. Optional.

## Part 1. Section 3 (design) checked against FuzzyPatternTM_reference.jl and src/reservoir.py

Reference file is byte identical to fptm_ref/src/FuzzyPatternTM.jl used by src/run_fptm.jl (diff: identical). run_fptm.jl calls TMClassifier{Int16}(clauses, T, S, L=L, LF=LF, states_num=256, include_limit=200). The configs in src/fptm_run.py are c100=(100,20,200,16,8), c200=(200,20,200,16,8), c20=(20,20,200,150,75), c512=(512,32,200,16,8).

Statement by statement (main.tex):
- l.131 to l.136 reservoir (standard normal weights, zero mean, unit Euclidean norm, bias N(0,0.1^2), pixel shift to [-0.5,0.5], tanh, non overlapping p x p average pooling, valid convolution, seed 1): Correct against ConvReservoir._filters/transform.
- l.136 arithmetic: 28x28 conv outputs, 7x7 pooled, 32*49 = 1568 states; 28*28*32*75 = 1,881,600 MAC (about 1.9 million); 32*75 = 2400 weights, 32 biases: Correct.
- l.138 "reduces the number of states by a factor of 16": Correct (784 to 49 per filter).
- l.147 quartile thresholds, 3*1568 = 4704 bits: Correct (Thermometer: np.quantile at 0.25, 0.5, 0.75; bit = s > theta).
- l.151 RvFTM-H 2 bit pixel code at 1/3, 2/3: 32*32*3*2 = 6144, 6144 + 4704 = 10,848: Correct. Fashion-MNIST 784*4 = 3136, 3456 + 3136 = 6592: Correct (mem.json bits).
- l.155 n total per class, half positive, half negative: Correct. TATeam allocates floor(clauses_num/2) positive and floor(clauses_num/2) negative clauses.
- l.156 to l.160 Eq. (3) and score: Correct for nonempty clauses (check_clause: c = len if 0 < len < LF else LF; returns max(0, c - m), early exit at c <= 0). Score = pos - neg (vote, predict). Empty clause outputs L_F (len = 0 gives c = LF): Correct, but Eq. (3) itself returns 0 for |L| = 0, see N-5.
- l.162 256 states, include limit 200, start at 199 (all clauses empty): Correct (states_num=256, include_limit=200 passed by run_fptm.jl; TATeam fills include_limit - 1). Note that the reference default include limit is 128, so stating 200 is necessary and right.
- l.162 feedback probability (T - v)/2T for the target class, (T + v)/2T otherwise, v clipped: Correct (feedback!, l.249 to l.250 of the .jl).
- l.162 assignment of feedback types: Correct. train! calls feedback!(positive=true) with clauses1 = positive clauses of y, and feedback!(positive=false) with clauses1 = negative clauses for every other class.
- l.164 first feedback type: inclusion of satisfied literals only while len <= L: Correct. Exclusion of excluded violated literals (deterministic, no 1/s draw): Correct. Zero output: 2s random draws, s on literals, s on negations: Correct (draws with replacement, may hit included automata, which is how literals leave a clause). s = round(d/S): Correct (initialize!).
- l.164 second feedback type: excluded violated literals move toward inclusion when output > 0: Correct. No L check, so a clause can exceed L: Correct.
- l.164 "so the literal budget L limits the clause length": Misleading in light of the measured clause lengths, see N-3.
- l.166 and l.200 sparse storage: the implementation stores two UInt16 index lists per clause (included literals and included negated literals). "each clause with a 16 bit length" is a modeling choice, not what the implementation stores, see N-8.
- Algorithm 1: consistent with train!/feedback! in substance. Two deviations of description: (a) the reference trains samples with Threads.@threads (2 threads here), lock free, so updates are asynchronous; (b) line 10 "Keep the clauses" is not what run_fptm.jl does (it records the test accuracy and literal count at the best validation epoch, which is equivalent for reporting). See N-12 (Nit).
- l.280 and Table 5 caption: "Each seed draws ... a new FPTM initialization". Incorrect. initialize! is deterministic (every automaton at include_limit - 1). The seed (Random.seed! in run_fptm.jl) sets the sample order and the random feedback draws. See N-2.

Findings logged in Part 4.

## Part 2. Clause count convention (n = total per class, half positive, half negative)

Recomputed from mem.json literal counts (lit), class counts (ncls) and reservoir bytes with the corrected formula 2*lit + 2*n*K (+ M_R + M_theta), n = 100 (200 for Fashion-MNIST).
- Table 5 (tab:mem), FPTM, RvFTM and RvFTM-H columns: all 60 cells match the corrected formula (e.g. Fashion-MNIST 96.7/115.7/118.7 KB -> 97/116/119; Malaria FPTM 9.4). Geometric means 83.4/125.3/158.3 -> 83/125/158: match. RvFTM range 37.4 to 9,963.5 KB, fits within 64/128/256 KB on 9/13/16: match.
- Note: mem.json and stats.json in the review folder (11:32) still hold the old convention (e.g. RvFTM Fashion-MNIST 122,490 B, geo mean 127.6 KB, c20 87.68 KB). The paper uses the corrected values. src/paper_analysis.py l.206 to l.207 implement the corrected formula. Reviewer note only, regenerate the JSON files for the archive.
- Table 7 (tab:budget): recomputed from budget_check.csv. All sparse and dense cells match (e.g. Magnetic tile TM_R 64/1,406, CoTM_R 127/2,372). Ratios: TM_R/RvFTM geo mean 1.35 (paper 1.3), range 0.099 to 9.52 (paper 0.10 to 9.5); CoTM_R/RvFTM 1.49 (1.5), range 0.27 to 2.52 (0.27 to 2.5): match. 19 W for TM_R by 13.9% on average, CoTM_R 8 W 2 T, mean 1.8%: match.
- Table 7 caption and l.484 "twice the clauses of RvFTM per class (2n = 200)": consistent with budget_check.csv (clauses = 200, TMU convention is also clauses per class with half per polarity). Table S1 "Doubled budget TM_R, 200 clauses per class": consistent.
- Table 2 caption (n: FPTM clauses per class), l.155, l.274, Table S1 l.52, Table 6 (200 clauses per class), Fig. 4 caption, S5: consistent.
- l.435 "an RvFTM clause includes 10.6 to 17.0 literals on average": NOT updated. src/paper_analysis.py l.234 still divides by 2*n*K. With n*K clauses, the 17 datasets give 21.2 (FER-2013) to 34.1 (Weather) literals per clause. Magnetic tile 375.6, CUB birds 254.6, HAM10000 84.8. See N-1.
- l.444 "RvFTM with 20 clauses per class and polarity" and "512 clauses per class and polarity", l.515 "With 20 clauses per class and polarity": NOT updated. fptm_run.py c20 = clauses_num 20, i.e. 10 per polarity. The stated 87 KB (2*35,916 + 2*20*10 + 17,152 B = 87.3 KB) is computed with 20 clauses per class in total, so text and number disagree. See N-4.
- Fig. 4 settings: c20 uses L = 150 and L_F = 75; c512 uses T = 32 (fptm_run.py). Neither the caption nor Table S1 states this. See N-6.

## Part 3. Spot check of new Section 2.1 TM references (generic title/author web queries only)

- R1 zhang2026convergence: EXISTS, venue/year correct. ICLR 2026 (iclr.cc poster page, mlanthology zhang2026iclr-convergence). Title and authors (Zhang, Jiao, Granmo) match the bib. Content: proves almost sure convergence for the 2 bit AND and OR operators without noise, treats mislabeled samples and irrelevant variables, and generalizes to k bit operators. CITING SENTENCE (l.66) MISMATCH: "a TM learns the IDENTITY, NOT and XOR operators [...], also with noisy training data and inputs of k bits [zhang2026convergence]" attributes the noise and k bit extension to IDENTITY/NOT/XOR. The 2026 paper covers AND/OR and k bit operators. The noisy XOR case is explicitly not covered (XOR analysis is noise free). See N-7.
- R2 elmisadr2025asymmetric: EXISTS. Frontiers in Artificial Intelligence, DOI 10.3389/frai.2025.1377944 (frontiersin.org, NILU record). Title matches.
- R3 helin2025uncertainty: EXISTS. arXiv 2507.04175, "Uncertainty Quantification in the Tsetlin Machine".
- R2 (cont.) elmisadr2025asymmetric: authors Elmisadr, Belaid, Yazidi; vol. 8, 2025. Content: Stochastic Point Location with asymmetric steps changes the automaton states/decisions (AT and APT machines). Citing sentence l.66 matches.
- R3 (cont.) helin2025uncertainty: abstract states a probability score "derived through an analysis of the TM learning dynamics". Citing sentence l.66 matches.
- R4 kundu2026review: EXISTS, all fields correct. Univ. Groningen research portal: Kundu, Patkar, Mishra, Trivedi, Merchant, IEEE IoT J 13(10):20105 to 20127, 2026, DOI 10.1109/JIOT.2026.3665145. Citing sentence (review of concepts, applications, hardware) matches.
- R5 abeyrathna2023csc: EXISTS, all fields correct. ijcai.org proceedings 2023/378, pp. 3395 to 3403, 11 authors as in bib. Abstract: "soft constraint on the clause size", "maintains accuracy with up to 80 times fewer literals". Citing sentence l.68 matches. Observation: the FPTM literal budget L (l.164) plays the same role as the CSC-TM clause size constraint. One clause in Section 3.3 relating L to [abeyrathna2023csc] would credit the idea (N-13, Nit).
- R6 bhattarai2023contracting: EXISTS. arXiv 2310.11481, authors match. Absorbing Exclude (and Include) states remove literals from further consideration. Citing sentence l.68 ("Absorbing automata states remove excluded literals during learning") matches.
- R7 ostby2024sparse: EXISTS. arXiv 2405.02375, "The Sparse Tsetlin Machine: Sparse Representation with Active Literals", submitter S. Østby. Active Literals target sparse inputs (bag of words). Citing sentence l.68 matches.
- R8 gorji2020indexing: EXISTS. arXiv 2004.03188 (Gorji, Granmo, Glimsdal, Edwards, Goodwin), dblp key conf/ieaaie/GorjiGGEG20 confirms IEA/AIE 2020. Pages 695 to 708 not confirmed (dblp page blocked to the fetcher). Content: feature to clause lookup tables, up to 15x faster inference, 3x faster learning. Citing sentence l.68 matches.
- R9 seraj2022bandit: EXISTS, venue correct. NeurIPS 2022 proceedings (proceedings.neurips.cc), authors match. Citing sentence matches.
- R10 abouzeid2022labelcritic: EXISTS, fields correct. ISTM 2022 table of contents (proceedings.com 066033): Abouzeid, Granmo, Goodwin, Webersik, start page 41. Citing sentence ("cluster data without labels") matches.
- R11 rudin2026ensemble: EXISTS. arXiv 2607.20124: Rudin, Keren, Yemini, Fish. Agents with private TMs exchange clause outputs, consensus inference on vote sums. Citing sentence l.68 ("ensembles of TMs learn collaboratively with consensus based inference") matches.
- R12 tarasyuk2024multilayer: EXISTS. Leeds Beckett eprint 11082, ISTM 2024 (29 to 30 Aug 2024). Stacked layers build hierarchical logic. Citing sentence matches. DOI not shown on that page (the author table cites 10.1109/ISTM62799.2024.10931518, not independently confirmed here).
- R13 rudin2026tripod: NOT FOUND by generic web search (title, authors, venue). The author table lists Bar-Ilan CRIS, "accepted, in press", DOI 10.1080/00207721.2026.2674268. I could not confirm the DOI or the record. Flag as unverifiable from public sources at this time, see N-11.
- R14 cheng2024supertsetlin: EXISTS, all fields correct. UCSF listing: Cheng, Vasudevan, Kirst, IEEE Trans. Appl. Supercond. 34(3):1 to 12, 2024. Citing sentence matches.
- R15 mao2025dtm: EXISTS. Newcastle ePrints 305542: IEEE TCAS-I 72(11):6962 to 6975, 2025, DOI 10.1109/TCSI.2025.3564875, authors as in bib. Bib lacks pages and DOI (Nit, N-15). Citing sentence ("reconfigurable on chip training") matches the title/scope.
- R16 duan2026wisard: EXISTS. arXiv 2603.24186, Duan, Sartori, Shafik, Yakovlev. Tsetlin automata train WiSARD weightless networks, FPGA. Citing sentence matches. The author table note "accepted at DAC 2026" is not stated in the arXiv PDF; the bib correctly cites the preprint only.
- R17 qi2025fedtmos: EXISTS, venue correct. ICLR 2025 proceedings and poster page, Southampton ePrints. Citing sentence matches.
- R18 lan2025timedomain: EXISTS. arXiv 2511.09527, title and authors match. Citing sentence matches.

Summary Part 3: 18 references checked. 17 exist with correct venue and year. 1 (rudin2026tripod) could not be found in public sources. 1 citing sentence misattributes content (zhang2026convergence, N-7). 1 bib entry incomplete (mao2025dtm, N-15).

## Part 4. Repository mention (l.127) and Data availability (l.535)

Public repository checked read only (git ls-remote: refs/heads/main e7d76d3; raw files via raw.githubusercontent.com; the github.com HTML page was not readable through the fetch service, rate limit/403 on the proxy side).
- Exists and is public: README.md, LICENSE (MIT), DATASETS.md, requirements.txt, scripts/run_dataset.sh, src/ (reservoir.py, prep_images.py, fptm_run.py, run_fptm.jl, tm_run.py, tm_run2.py, baselines.py, gridext.py, gridext2.py, loaders). It pins the FPTM reference commit e25a51e. Good.
- README "Readout" row: "FPTM, 100 clauses per class and polarity (200 for Fashion-MNIST)". src/fptm_run.py comment: "(clauses per class and polarity, T, S, L, LF)". Both contradict the corrected convention of the paper (n total per class). See N-9.
- README pixel row says "1/3 and 2/3", the README command and all run scripts use RAW_T=0.33,0.66. The paper (l.151, Table S1) says 1/3 and 2/3. Pixel values 85/255 (= 1/3 exactly), 169/255 and 170/255 fall on different sides. See N-10.
- The public fptm_run.py has configs c20, c100, c200 only. The 512 clause runs of Fig. 4 (c512: T = 32) cannot be rerun from the repository. The memory, statistics and table scripts (src/paper_analysis.py, aggregate.py) are not in the repository (raw URL 404). l.127 calls the code "complete". See N-9.
- Data availability (l.535): consistent with the repository and with Table 1 citations. "The result logs are available from the corresponding author on reasonable request" is acceptable for FGCS. Elsevier also accepts this form.

## Part 5. Full FGCS pass (house rules, structure, balance, PDFs)

- House rules: no mid sentence dashes in prose. Hyphens only in proper names (Fashion-MNIST, RvFTM-H, Fuzzy-Pattern, Oxford-IIIT, XNOR-Net, Y-Flash, macro-F1). No "pp" or "percentage points" in main, supplementary or highlights. No "building on", "following", "closest to". No limitations section or apologetic wording. "outside the scope of this comparison" (l.270) is the agreed scope sentence. No citations in the abstract or contribution bullets. AI statement exact. Semicolons: only in the Algorithm 1 \Require line (l.173), see N-18.
- PDFs: main.pdf 36 pages, supplementary.pdf 7 pages. No "??", no TBD/TODO/XXX. All glyphs black (pdfplumber: single non stroking color in both PDFs). main.log has no undefined references. main.pdf is current (contains Algorithm 1, the repository URL and the stale l.435/l.444/l.515 wording).
- Balance: Section 3 now spans about 4 preprint pages (Fig. 1, Eqs. 1 to 3, Algorithm 1) against about 17 pages of evaluation. This is adequate for FGCS. The design rationale paragraph (l.138) and the FPTM feedback description (l.162 to l.164) answer the round 6 request for method detail. Section 3.4 now repeats l.127 and Algorithm 1, see N-20.
- Novelty and positioning: unchanged since round 8. The contribution is a system combination (fixed random convolutional front end, quartile thermometer, unmodified FPTM readout) with a broad 20 dataset evaluation and a model memory metric. Positioning sentences (l.76, l.86, l.90) state the difference without judging prior work. Confidentiality note: I did not web search for prior combinations of reservoir computing and TMs, since the query would expose the idea. The author should run that check himself before submission.
- Section 2.1 now reads partly as a catalog (l.66 to l.70, about 45 citations in "X does Y" sentences). Accurate where checked, see Part 3. Optional trimming, N-22.
- Statistics: unchanged and sound (Friedman, Wilcoxon, Holm, paired t interval, three seeds on 10 datasets). The seed description is wrong, N-2.
- Inference cost: FGCS readers will look for per image inference time or energy on the stated platform. run_fptm.jl already logs test_infer_s per epoch. Recommended, N-16.

## Part 6. Findings (numbered, with severity, location and exact fix)

N-1 (Major, correctness, residual of the clause convention change). Section 6.3, l.435: "On 17 of the 20 datasets, an RvFTM clause includes 10.6 to 17.0 literals on average". These values divide the literal count by 2nK (src/paper_analysis.py l.234), i.e. the old convention. With nK clauses (n = 100, 200 for Fashion-MNIST) the values are 21.2 (FER-2013) to 34.1 (Weather). The three outliers become Magnetic tile 375.6, CUB birds 254.6, HAM10000 84.8.
Fix: replace with "On 17 of the 20 datasets, an RvFTM clause includes 21.2 to 34.1 literals on average (Supplementary Table~S4)." Change paper_analysis.py l.234 to divide by NCLS[d] * (200 if d == 'fmnist' else 100). Optionally add a "Literals per RvFTM clause" column to Table S4.

N-2 (Minor, protocol description). l.280 "Each seed draws a new reservoir and a new FPTM initialization." and Table 5 caption (l.363) "Each seed draws a new reservoir and a new FPTM initialization." The FPTM initialization is deterministic (initialize!/TATeam set every automaton to include limit minus one, as l.162 itself states). The seed sets the sample order and the random feedback draws (Random.seed! in run_fptm.jl).
Fix (both places): "Each seed draws a new reservoir and a new random sequence for FPTM training, that is, a new sample order and new feedback draws."

N-3 (Minor, accuracy of a design statement). l.164 "This step applies only while the clause holds at most $L$ literals, so the literal budget $L$ limits the clause length." After N-1, the mean clause holds 21 to 34 literals with L = 16, so L does not limit the clause length.
Fix: "This step applies only while the clause holds at most $L$ literals. The literal budget $L$ thus limits the growth of a clause under the first feedback type."

N-4 (Major, correctness, residual of the clause convention change). l.444 "RvFTM with 20 clauses per class and polarity reaches 89.70\% ..." and "The FPTM on pixels needs 512 clauses per class and polarity ..."; l.515 "With 20 clauses per class and polarity, RvFTM reaches 89.70\% with a model memory of 87~KB". The runs use clauses_num = 20 and 512 (fptm_run.py c20, c512), i.e. 20 and 512 clauses per class in total. The Fig. 4 caption already says "20, 200 and 512 clauses per class", and the 87 KB figure is computed with 20 clauses per class in total (2*35,916 + 2*20*10 + 17,152 B = 87.3 KB).
Fix: l.444 "RvFTM with 20 clauses per class reaches 89.70\% with 35.9 thousand literals. The FPTM on pixels needs 512 clauses per class and 120.6 thousand literals to reach 89.69\%." l.515 "With 20 clauses per class, RvFTM reaches 89.70\% with a model memory of 87~KB, including the reservoir and the thresholds."

N-5 (Minor, equation). Eq. (3), l.157: $o=\max(0,\min(|\mathcal{L}|,L_F)-m)$ returns 0 for an empty clause, while the next sentence and check_clause give $L_F$.
Fix: after the equation, replace "An empty clause outputs $L_F$." with "Eq.~\eqref{eq:fuzzy} applies to nonempty clauses. An empty clause outputs $L_F$."

N-6 (Minor, reproducibility). Fig. 4 caption (l.440) and Table S1. The 20 clause models use $L=150$ and $L_F=75$, and the 512 clause models use $T=32$ (fptm_run.py c20 and c512). Neither the caption nor Table S1 states this.
Fix: append to the Fig. 4 caption "The 20 clause models use $L=150$ and $L_F=75$, and the 512 clause models use $T=32$. All other settings are those of Section~\ref{sec:method}." Add the same as a Table S1 row "Fashion-MNIST sweep (Fig. 4)".

N-7 (Minor, citation accuracy). l.66 "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}, also with noisy training data and inputs of $k$ bits~\cite{zhang2026convergence}." The 2026 ICLR paper treats the 2 bit AND and OR operators, noisy training and k bit operators. It does not extend the XOR result to noise.
Fix: "Convergence analyses prove that a TM learns the IDENTITY, NOT and XOR operators~\cite{zhang2022identity,jiao2023xor}. A further analysis covers the AND and OR operators, noisy training data and operators over $k$ bits~\cite{zhang2026convergence}."

N-8 (Minor, accuracy of a storage statement). l.200 "The FPTM implementation stores each included literal as a 16 bit index and each clause with a 16 bit length." The implementation keeps two UInt16 index lists per clause (literals and negated literals), each a Julia Vector with its own length field.
Fix: "The FPTM implementation stores the included literals of each clause as lists of 16 bit indices. We count each included literal as a 16 bit index into the $2d$ literals and each clause with one 16 bit length. We call this the sparse format."

N-9 (Minor, repository consistency). Public repository (main, e7d76d3): README "Readout" row says "100 clauses per class and polarity", and src/fptm_run.py says "(clauses per class and polarity, ...)". Both contradict the paper. The c512 configuration of Fig. 4 and the memory/statistics scripts (paper_analysis.py, aggregate.py) are absent, while l.127 says "The complete training and evaluation code".
Fix: in the repository, README row to "FPTM, 100 clauses per class, half positive and half negative (200 for Fashion-MNIST), ..."; fptm_run.py comment to "(clauses per class, half per polarity, T, S, L, LF)"; add 'c512': (512, 32, 200, 16, 8); add the memory and statistics script. In l.127 either keep "complete" after adding them, or write "The training and evaluation code is available at ...".

N-10 (Minor, factual precision). l.151 and Table S1 l.50: pixel thresholds "$1/3$ and $2/3$". All run scripts use RAW_T=0.33,0.66 (pixel values 85/255, 169/255 and 170/255 fall differently).
Fix: l.151 "Each pixel channel value receives a 2 bit thermometer code with fixed thresholds 0.33 and 0.66." Table S1: "2 bit thermometer at 0.33 and 0.66". Repository README likewise.

N-11 (Minor, citation integrity). rudin2026tripod (l.66) could not be found by web search (title, authors, journal, DOI). The author table cites a Bar-Ilan CRIS record "accepted, in press". Four of the new references come from the same group (shrot2026aptm, rudin2026tripod, rudin2024fsm, rudin2026ensemble).
Fix: keep only if the DOI resolves at submission time. Otherwise cite as "in press" with the accepted manuscript record, or remove the sentence "A three action learning automaton serves as the learning element of the TM~\cite{rudin2026tripod}."

N-12 (Nit, Algorithm 1). (a) The reference implementation processes samples in parallel threads without locks (Threads.@threads in train!, two threads here). (b) Line 7 does not show that the feedback probability depends on whether k = y. (c) Line 10 "Keep the clauses" differs from run_fptm.jl, which records the test accuracy and literal count at the best validation epoch (equivalent for reporting).
Fix: line 8 "Apply feedback to the clauses of class $k$ with probability $(T-v)/2T$ if $k=y$ and $(T+v)/2T$ otherwise"; line 10 "Record the test accuracy and the included literals of epoch $e$ if its validation accuracy is the highest so far"; in l.276 add "The FPTM trains with two threads, as in the reference implementation."

N-13 (Nit, credit). The FPTM literal budget L (l.164) is the clause size constraint of CSC-TM. Add at the end of the L sentence "\cite{abeyrathna2023csc}" or "as in clause size constrained TMs~\cite{abeyrathna2023csc}".

N-14 (Nit, carried from round 8 New-F). S1 does not state how the HAM10000 subset was drawn. If a stratified random half: "HAM10000~\cite{tschandl2018ham} is used as a 5,008 image subset, a stratified random half of the full dataset of 10,015 images, with all seven diagnostic classes."

N-15 (Nit, bib). mao2025dtm lacks pages and DOI. Add pages = {6962--6975}, doi = {10.1109/TCSI.2025.3564875} (Newcastle ePrints 305542).

N-16 (Minor, recommended, not blocking). No per image inference time is reported for any model. run_fptm.jl logs test_infer_s per epoch. Add one column to Table S6, "RvFTM inference (ms per image)", from the selected epoch, and one sentence in Section 6.3. This does not conflict with the earlier decision to omit operation counts.

N-17 (Nit, notation). k denotes the kernel size (l.131), the class index (Algorithm 1 l.180) and the thermometer length (l.94, "by $k$ bits"). s denotes the reservoir state (Eq. 1, l.149) and round(d/S) (l.164).
Fix: Algorithm 1 "for each class $c$" is taken by the bias, so use "for each class $\kappa$" and "score of class $\kappa$"; l.94 "by $B$ bits"; l.164 "If the clause output is zero, $2\,\mathrm{round}(d/S)$ randomly chosen automata move one state toward exclusion, half for the input bits and half for their negations. The parameter $S$ thus sets the specificity of the clauses."

N-18 (Nit, house style). Algorithm 1 \Require (l.173) uses semicolons. Replace with "training, validation and test images, reservoir seed, $n$, $T$, $S$, $L$, $L_F$ and the number of epochs $E$".

N-19 (Nit, wording). Contribution bullet 2 (l.52): "We compare it with the FPTM, the vanilla TM and the coalesced TM. Each is trained on pixel bits and on the same reservoir bits." The FPTM on reservoir bits is RvFTM itself.
Fix: "We compare it with the FPTM on pixel bits, and with the vanilla TM and the coalesced TM, each on pixel bits and on the same reservoir bits."

N-20 (Nit, structure). Section 3.4 (l.193) repeats l.127 and Algorithm 1. Keep only the two non redundant sentences and move them before Algorithm 1: "No gradient flows through the reservoir. The reservoir cost is paid once per image, and the FPTM epochs operate on the stored bits." Delete the Section 3.4 heading.

N-21 (Nit, Fig. 1). The thermometer block is dashed ("fixed"), but its thresholds are fitted per dataset (l.147, l.521). Caption fix: "Dashed blocks are not trained. The reservoir is the same for all datasets, and the thermometer thresholds are fitted once per dataset. Only the FPTM readout is trained. RvFTM-H adds the thermometer coded pixels to the reservoir bits."

N-22 (Nit, optional). Section 2.1 l.68 (variants for text, audio, bandits, clustering, federated learning) has little bearing on image classification or memory. Optionally merge into one sentence: "TMs also handle regression, relational and graph data, text, audio, bandit problems, clustering and federated learning~\cite{...}."

N-23 (Reviewer note, archive). mem.json and stats.json in the review folder predate the convention fix (e.g. RvFTM Fashion-MNIST 122,490 B, geo mean 127.6 KB). Regenerate them with the corrected paper_analysis.py so the archived result files match the paper.

## Recommendation: MINOR REVISION

Counts: Major 2 (N-1, N-4), Minor 10 (N-2, N-3, N-5 to N-11, N-16), Nit 11 (N-12 to N-15, N-17 to N-23).

The expanded Section 3 is accurate against the reference FPTM code in every rule it states (clause evaluation, vote, feedback probability, assignment and content of both feedback types, specificity, automaton states, include limit, initialization), and its arithmetic is correct (states, bits, 1.9 million MAC, 2400 weights, 27.9 KB, 588 B). The corrected memory formula is applied correctly in Tables 2, 5 and 7 and in all memory ratios. The convention change was not carried through to two places: the literals per clause (l.435) and the "per class and polarity" wording of the Fashion-MNIST sweep (l.444, l.515). Both are text fixes. The seed sentence misdescribes the FPTM initialization. Of 18 new references checked, 17 exist with correct venue and year, one citing sentence overstates its source (zhang2026convergence) and one reference (rudin2026tripod) cannot be confirmed publicly. The repository is public and matches the paper except for the old clause wording, the pixel thresholds and the missing c512/analysis scripts. No new experiments are required.

### Required fixes
1. N-1: l.435 literals per clause to "21.2 to 34.1"; fix paper_analysis.py l.234.
2. N-4: l.444 and l.515 drop "and polarity" (20 and 512 clauses per class).
3. N-2: l.280 and Table 5 caption, seed sets reservoir and FPTM training randomness, not the initialization.
4. N-3: l.164, L limits clause growth under the first feedback type, not clause length.
5. N-5: state that Eq. (3) applies to nonempty clauses.
6. N-6: state L = 150, L_F = 75 (20 clauses) and T = 32 (512 clauses) in the Fig. 4 caption and Table S1.
7. N-7: l.66, attribute AND/OR, noise and k bit operators to zhang2026convergence.
8. N-8: l.200, describe the 16 bit length as the counted format, not as what the implementation stores.
9. N-9: repository README and fptm_run.py clause wording, add c512 and the analysis script, or drop "complete" at l.127.
10. N-10: pixel thresholds 0.33 and 0.66 (l.151, Table S1).
11. N-11: confirm the rudin2026tripod DOI, otherwise mark in press or remove.

### Recommended
N-16 (inference time per image), N-12, N-13, N-14, N-15, N-17 to N-22, N-23 (regenerate JSON archive).
