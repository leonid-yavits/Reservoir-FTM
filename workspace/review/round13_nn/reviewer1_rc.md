# Reviewer 1 (reservoir computing / random features), Neural Networks, round 13

## SUMMARY
- Verdict: MAJOR REVISION (borderline reject-and-resubmit). Desk-reject risk: moderate.
- Strengths: 20 datasets, nine models, Friedman/Wilcoxon/Holm, memory accounting, code; table numbers are internally consistent (hand-checked).
- M1: "Reservoir" is a single static random conv + tanh + pooling (no recurrence, no echo state property). By the paper's own Sec. 2.2 definition it is a random feature model. Reframe or add a recurrent variant.
- M2: FPTM readout only matches LogReg on the same bits. LogReg is smaller at 8 bit (19/20 datasets) and also multiplication-free on binary inputs. The "memory efficient" title claim is unsupported against the strongest baseline; interpretability is claimed but not shown.
- M3: No reservoir scaling study (F = 32 only, 4 configs tried).
- M4: Reservoir gain is confounded with adaptive per-state quartile coding vs fixed pixel thresholds.
- M5/M6: Mixed baseline budgets behind the "17 of 20" headline; one seed on main table, 3 seeds on 10 datasets only.
- Missing verified prior work: MiniRocket (KDD 2021, quantile thresholds), LRF-ELM (IEEE CIM 2015), Integer ESN (IEEE TNNLS 2022), Cao et al. review (Neurocomputing 2018), ESN-on-MNIST (Schaetti 2016; Jalalvand, Neurocomputing 2018).

## Running log
- Started review. Files: paper.txt (2138 lines), supplementary.txt (266 lines).

### After reading Abstract, Sec. 1-3 (method)
- Method: fixed random conv layer (F=32, k=5, zero-mean/unit-norm Gaussian filters, bias N(0,0.1^2)), tanh, 4x4 avg pool -> 1568 states (32x32x3), per-state quartile 3-bit thermometer -> 4704 bits -> FPTM readout. RvFTM-H appends 2-bit pixel thermometer.
- RC note: the "reservoir" is a single feedforward random conv + nonlinearity + pooling. No recurrence, no state, no fading memory, no echo state property, no spectral radius/leak rate. In RC terminology this is a random feature map / extreme learning machine / random convolutional network (Saxe et al. 2011; Jarrett et al. 2009; Dimension of ELM literature), not a reservoir. Paper half-acknowledges this ("feed forward, single pass", cites [22,23]) but the title, name and narrative lean on "reservoir". Major positioning issue for NN reviewers.
- Sec 2.2 cites Tong and Tanaka (untrained CNN + RC), Lopez-Ortiz multi-reservoir, ROCKET [103], Jarrett [104], Coates [105], Rahimi-Recht [106], Saade optical RP [107], ELM [108], Saxe [110]. Good coverage of random features; missing ELM-for-images (local receptive field ELM), random-conv ELMs, PCANet-style fixed filter baselines, and ESN-on-images work beyond [102]. To verify.
- Booleanization by training quartiles is data-dependent (thresholds fitted per dataset): so "one fixed reservoir for all tasks" is true for filters only; thresholds (18.4 KB, i.e. 2/3 of the "reservoir" storage) are task specific. Should be stated in abstract.

### After reading Sec. 4-6 (memory, methodology, results)
- Readout comparison: RidgeS on real-valued states vs LogRegR on bits. Missing: logistic regression / ridge on real states (so the effect of booleanization on the linear readout is not isolated), and ridge on bits. RidgeS as "classical RC readout" uses one-hot regression targets presumably; fine but should be stated.
- Missing strong non-TM baselines of the same random-feature family: e.g. more random filters (F=256..1600 as in Coates/Saxe), random conv + linear SVM; also a small trained CNN / BNN of matched memory as an anchor (excluded by scope statement, but NN reviewers will ask how far this is from the trained frontier at equal memory).
- Statistics: one seed for main table; 3 seeds on the 10 cheapest datasets only. Friedman + Wilcoxon + Holm is appropriate (Demsar 2006). TOST equivalence with 2% margin and n=20 datasets: margin choice needs justification; seed-level variance (up to 3.65% std) is comparable to the margin.
- Hyperparameter fairness: TM baselines handicapped (vanilla TM same clauses as FPTM, CoTM 5 epochs) in main table; the abstract's "17 of 20" relies on a hybrid table mixing 15-epoch CoTMR on 10 datasets and 5-epoch elsewhere. Reviewers will see this as baseline under-tuning.
- RvFTM vs FPTM gain (7.6%) partly conflates reservoir vs pixel thermometer: pixel bits use fixed 2-bit thresholds 0.33/0.66, reservoir bits use adaptive per-state quartiles (3 bits). A pixel baseline with per-pixel quartile thresholds is needed to isolate the reservoir effect.
- Absolute accuracies are low on many datasets (CUB 3.6%, Pet 11.6%, Pavement 51%, FER 43%) because of 32x32 resizing; NN editor will see the benchmark suite as weak for fine-grained datasets. CUB at 3.6% with 199 classes and 9.9 MB model is near chance (0.5%) and contradicts the edge narrative.
- Fashion-MNIST: RvFTM 90.02 vs published FPTM 92-94.7 and simple random-feature baselines (e.g. random conv features + linear classifier typically ~90%). No CIFAR-10 / standard RC image benchmarks (MNIST) reported, which hinders comparison to RC literature.

### After reading supplementary material and reference list
- S5 reservoir search: only 4 configurations (F=16..64). F=32 random filters is far below the random-feature regime of Coates et al. [105] and Saxe et al. [110] (hundreds to ~1600 filters). Linear readouts (RidgeS, LogRegR) are therefore evaluated in a deliberately small feature space. A reviewer from RC will ask how both readouts scale with reservoir size (F=64,128,256 ...). The FPTM-vs-LogReg equivalence may not hold at larger F.
- Key logical issue: LogRegR on binary inputs also needs no multiplications (sum of selected weights, i.e. additions only). The "no multiplications / no real valued weights" argument does not separate FPTM from LogRegR. At 8 bit, LogRegR is smaller than RvFTM on 19/20 datasets (Table 7) with equal accuracy. So the title claim "memory efficient" is not supported against the strongest same-reservoir baseline; remaining distinctive advantage is interpretability, which is claimed in the introduction but never demonstrated (no clause visualisation, no rule analysis).
- Table S3: Fashion-MNIST macro-F1 comes from a "repeated run with the same settings" whose accuracies differ from Table 3 (88.59 vs 88.74, 89.71 vs 90.02, 90.34 vs 90.84). Indicates nondeterministic training (parallel threads, Algorithm 1 line 6). Report should be consistent: re-run Table 3 or compute F1 from the same run; state nondeterminism.
- Table S4: Magnetic tile 375.6 literals per clause and CUB 254.6, HAM10000 84.8 versus L=16 budget: the literal budget is not effective on imbalanced/small datasets; this inflates memory (CUB 9.9 MB) and coincides with RvFTM losing to LogRegR (Magnetic tile 88.0 vs 97.4).
- HAM10000 subset (about half of each class) unexplained: why subsample? Needs justification.
- Reference list: RC coverage is broad but strongly concentrated on one group (about 15 refs [79-97], [109] from the same group); missing hardware/digital-efficient RC (integer/binary ESNs), Boolean reservoirs, RC-for-image classic works (ESN scanning MNIST columns), local-receptive-field ELM, MiniRocket (quantile biases + binary-like PPV features, directly related to quantile thermometer coding). To verify via search.

### Verification log of suggested missing references (web checked, generic queries only)
| # | Reference | Venue / year | Status |
|---|---|---|---|
| V1 | Dempster, Schmidt, Webb, "MiniRocket: a very fast (almost) deterministic transform for time series classification" | Proc. 27th ACM SIGKDD (KDD '21), 2021, pp. 248-257 | VERIFIED (Monash repository, arXiv 2012.08791). Full text confirms biases taken from e.g. the [0.25, 0.5, 0.75] quantiles of the convolution output and PPV pooling of thresholded outputs. Directly related to per-state quartile thermometer coding. |
| V2 | G.-B. Huang, Z. Bai, L. L. C. Kasun, C. M. Vong, "Local receptive fields based extreme learning machine" | IEEE Computational Intelligence Magazine 10(2), 2015, pp. 18-29 | VERIFIED (IEEE Xplore 7083684; authors from researchr listing) |
| V3 | D. Kleyko, E. P. Frady, M. Kheffache, E. Osipov, "Integer echo state networks: efficient reservoir computing for digital hardware" | IEEE TNNLS 33(4), 2022, pp. 1688-1701, doi 10.1109/TNNLS.2020.3043309 | VERIFIED (PubMed 33351770, arXiv 1706.00280) |
| V4 | W. Cao, X. Wang, Z. Ming, J. Gao, "A review on neural networks with random weights" | Neurocomputing 275, 2018, pp. 278-287, doi 10.1016/j.neucom.2017.08.040 | VERIFIED |
| V5 | N. Schaetti, M. Salomon, R. Couturier, "Echo state networks-based reservoir computing for MNIST handwritten digits recognition" | IEEE CSE/EUC/DCABES 2016, doi 10.1109/CSE-EUC-DCABES.2016.229 | VERIFIED (title, authors, DOI); page range not checked |
| V6 | A. Jalalvand, K. Demuynck, W. De Neve, J.-P. Martens, "On the application of reservoir computing networks for noisy image recognition" | Neurocomputing 277, 2018, pp. 237-248, doi 10.1016/j.neucom.2016.11.100 | VERIFIED |
| V7 | P. Antonik, N. Marsal, D. Rontani, "Large-scale spatiotemporal photonic reservoir computer for image classification" | arXiv 2004.02542 (2020), invited paper | PARTIALLY VERIFIED: authors and arXiv confirmed; journal version (believed IEEE JSTQE 2020) NOT verified |
| V8 | M. Yildiz, H. Jaeger, S. Kiebel, "Re-visiting the echo state property" | Neural Networks 35, 2012, doi 10.1016/j.neunet.2012.07.005 | VERIFIED (DOI resolves to Neural Networks); volume/pages from memory, pages unverified |
| V9 | D. Snyder, A. Goudarzi, C. Teuscher, "Computational capabilities of random automata networks for reservoir computing" | Physical Review E, 2013 (arXiv 1212.1744) | PARTIALLY VERIFIED: title and arXiv confirmed; volume/article number (believed 87, 042808) NOT verified |
- Novelty check of the specific TM + random-reservoir combination was NOT web searched, to respect confidentiality (query would reveal the idea). Editor should rely on own knowledge.

### Numerical consistency checks (done by hand from Table 3)
- Mean gains 7.64 (RvFTM-FPTM), 4.89 (vs RidgeS), 0.23 (vs LogRegR), 15.02 (vs TMR), 6.32 (vs CoTMR), 5.19 (TMR-TM), 6.77 (CoTMR-CoTM): all match text.
- Win counts vs RidgeS (17) and vs LogRegR (14/6) and "LogRegR leads on 3 of 4 smallest training sets" (Weather, Magnetic tile, Sign digits): match.
- Mean ranks sum to 45.0 (9 models): consistent.
- Holm-corrected p = 1.5e-5 for both TMR and CoTMR is consistent with exact Wilcoxon (four comparisons with 20/20 wins at 1.9e-6, CoTMR at 3.8e-6 x 4). OK.
- No numerical inconsistency found in main tables. Table S3 Fashion-MNIST run mismatch noted above.

---------------------------------------------------------------------
## FULL REVIEW REPORT

### 1. Scope fit and significance (action editor view)
The topic, a trained logic readout on a fixed random feature map, fits the Learning Systems section in principle. The manuscript is well organised, the evaluation is broad (20 datasets, nine models, Friedman/Wilcoxon/Holm, memory accounting, code release). However, the contribution to the reservoir computing community is thin. The "reservoir" is one random convolution layer with tanh and average pooling. There is no dynamics, no analysis of reservoir properties, and only four reservoir configurations were explored. The learning contribution lies in the Tsetlin machine readout, which is used unmodified from [18]. The central comparative finding is that the FPTM readout matches logistic regression on the same bits. An action editor will ask what the reader of Neural Networks learns beyond "TMs benefit from random convolutional features". Desk rejection risk: moderate. The most likely desk reject argument is "incremental combination of existing components (random conv features + existing FPTM), outside the core RC methodology, with absolute accuracies far below the state of the art on most datasets". The breadth of the evaluation and the memory angle probably carry it past the desk, but only if the framing is fixed (see M1, M2).

### 2. Positioning against RC and random feature literature
- Coverage of ESN, deep RC and physical RC is broad but heavily concentrated on one research group (about 15 references). Coverage of random feature and ELM work for images is thin.
- The manuscript itself states (Sec. 2.2) that "random feature models follow the same principle without recurrence". By this definition the proposed reservoir is a random feature model. The positioning is internally inconsistent.
- Missing and verified (see table V1-V9): MiniRocket (KDD 2021; quantile thresholds of random convolution outputs, closest methodological precedent for the quartile thermometer), LRF-ELM (IEEE CIM 2015; random local receptive fields + pooling + trained output layer for images), integer ESN (IEEE TNNLS 2022; digital hardware efficient RC with integer states, directly relevant to the memory/hardware claim), the random weights review of Cao et al. (Neurocomputing 2018), ESN image classification on MNIST (Schaetti et al. 2016; Jalalvand et al., Neurocomputing 2018), photonic RC for image classification (Antonik et al., arXiv 2020, journal version unverified), Boolean/automata reservoirs (Snyder et al., PRE 2013, volume unverified), and the echo state property (Yildiz et al., Neural Networks 2012) if the reservoir term is kept.

### 3. Technical soundness
(a) Is "reservoir" defensible? Only weakly. In RC usage a reservoir is an input-driven dynamical system with fading memory (echo state property). A single feedforward random convolution with a static nonlinearity is an ELM/random-feature hidden layer (Huang 2006 [108]; LRF-ELM 2015; Saxe 2011 [110]). Some physical RC papers call feedforward optical configurations reservoirs (e.g. Antonik et al. 2020 treat a feedforward configuration as a special case), which gives limited cover. Reviewers from the ESN community will object to the title and name. Fix: either (i) reframe as a fixed random convolutional feature map and use "reservoir" only in the physical-RC sense with an explicit statement that it is static, or (ii) add a genuine recurrent/dynamical variant (e.g. a leaky ESN driven by image columns or patches) and show whether the TM readout benefits.
(b) Readout comparison. RidgeS (real states) and LogRegR (bits) differ in two factors at once (booleanization and loss). Missing cells: logistic regression on real states and ridge on bits, and a sparse (L1) logistic regression for the memory comparison. Also, a linear readout of binary inputs needs only additions of selected weights, so the "no multiplications" argument does not separate FPTM from LogRegR. At 8 bit LogRegR is smaller than RvFTM on 19 of 20 datasets (Table 7) with equal accuracy. The title claim "memory efficient" is therefore not supported against the strongest same-reservoir readout.
(c) Reservoir size. F = 32 filters gives 1568 states. Random-feature image work uses hundreds to thousands of filters. A scaling study (F = 32 ... 256 or more) for RvFTM, RidgeS and LogRegR is essential for an RC audience. The equivalence of FPTM and LogRegR may not hold as features grow.
(d) Reservoir versus booleanization confound. Pixel bits use fixed thresholds (2 bits at 0.33/0.66); reservoir bits use per-state training quartiles (3 bits). The 7.6% gain mixes the reservoir effect with adaptive quantile coding. Add a pixel baseline with per-pixel quartile thermometers, and a reservoir with fixed thresholds.
(e) Task specificity. Thresholds are fitted per dataset and occupy 18.4 of 27.9 KB of the "reservoir" memory. The claim that "one fixed reservoir configuration serves all tasks" holds for the filters only. State this in the abstract. Consider per-filter (shared) thresholds, which would shrink 18.4 KB to under 0.4 KB.
(f) Baselines. Main-table TM baselines are resource-limited (vanilla TM with the same clause count, CoTM 5 epochs). The headline "17 of 20, ties on 2" uses a mixed table (15-epoch CoTMR on 10 datasets, 5-epoch elsewhere). Run CoTMR for 15 epochs on all 20 datasets or tune all TM baselines with the same validation budget. Add one trained reference point of matched memory (small CNN or BNN under 128 KB) to anchor the accuracy loss of the untrained front end, even if outside the main comparison.
(g) Statistics. Friedman + Wilcoxon + Holm across datasets is appropriate. Weaknesses: one seed in the main table; three seeds on only the 10 cheapest datasets; TOST margin of 2% is not justified a priori and is comparable to seed SDs (up to 3.65%). Pre-specify and justify the margin, or report the CI only. Training uses parallel threads (Algorithm 1) and Table S3 shows a repeat run with different accuracies; declare nondeterminism and report all runs consistently.
(h) Clause growth. Literals per clause reach 375.6 (Magnetic tile) and 254.6 (CUB) against L = 16. The literal budget does not hold on small or imbalanced sets. This drives the 9.9 MB CUB model and coincides with the largest losses to LogRegR. Explain and bound it.
(i) Benchmarks. Several datasets give near-chance accuracy at 32x32 (CUB 3.6% for 199 classes, Oxford Pet 11.6%). They add little evidence and invite criticism. Report standard RC image benchmarks (MNIST, CIFAR-10) to allow direct comparison with RC literature.

### 4. Major issues (with fixes)
M1. Reservoir terminology and positioning. Fix: reframe as random convolutional features (ELM/random feature family) or add a recurrent reservoir variant; cite V1-V6; discuss MiniRocket explicitly as the precedent for quantile thresholds.
M2. Value of the TM readout over logistic regression is not demonstrated. Equal accuracy, LogRegR smaller at 8 bit, both multiplication-free on bits. Fix: add an operation-count or energy model of both readouts on bits, L1-sparse LogRegR, and a concrete interpretability analysis (example clauses mapped back to filter/position/quantile) since interpretability is the remaining differentiator.
M3. Reservoir scaling study absent (F = 32 only). Fix: accuracy and memory versus F (and pooling size) for RvFTM, RidgeS, LogRegR on at least 5 datasets.
M4. Confound between reservoir and adaptive quantile coding. Fix: per-pixel quartile pixel baseline; fixed-threshold reservoir baseline.
M5. Baseline budgets and the mixed headline count. Fix: uniform tuning budget for all TM baselines on all 20 datasets; recompute counts.
M6. Seed coverage. Fix: at least 3 seeds (new reservoir draws) on all 20 datasets, or justify; report mean ranks over seeds.

### 5. Minor issues (with fixes)
m1. Abstract: state that thermometer thresholds are fitted per dataset.
m2. Table S3: compute Fashion-MNIST macro-F1 from the Table 3 run, or rerun Table 3; declare training nondeterminism.
m3. "A logic based model that stores no weights" (Sec. 6.6): the readout stores no weights, but the pipeline stores 2432 filter weights and 4704 thresholds. Make precise.
m4. Justify the HAM10000 half-size subset.
m5. GTSRB and Fruits-360 validation splits share tracks/sequences with training; note that epoch and regularization selection are therefore optimistic (test is clean).
m6. RidgeS: state the target coding (one-hot, +-1) and whether the bias is regularized.
m7. Reservoir compute cost (1.9 M MAC per image, 0.19-0.39 ms) dominates inference; report it alongside readout time in the memory/edge discussion, not only in the outlook.
m8. Reduce the concentration of RC citations on one group; balance with V3-V9.
m9. Fig. 2: ensure the rotated dataset labels are legible in the PDF.
m10. Table S5: only four configurations; add the full grid or describe the search budget.

### 6. Recommendation: MAJOR REVISION (borderline reject-and-resubmit)
The empirical study is careful, broad and reproducible, and the statistics are mostly sound. The numbers in the tables are internally consistent. However, for Neural Networks the paper must deliver a learning-systems insight, and at present it does not. The "reservoir" is a single static random convolution, so the RC framing is hard to defend and the closest precedents (random-feature and ELM models, MiniRocket's quantile thresholds) are missing. The key comparison shows that the TM readout only matches logistic regression on the same bits, which is smaller at 8 bit and also multiplication-free. This leaves the memory-efficiency claim in the title unsupported against the strongest baseline. A reservoir scaling study, a clean separation of the reservoir effect from quantile coding, uniform baseline budgets and a demonstrated advantage of the logic readout (operation count, energy or interpretability) would make the paper publishable.
