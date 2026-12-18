# j4_refs log
Read paper.txt, supp.txt (done). Plan: verify ~20 key refs + repo.
Observations so far:
- Code: github.com/leonid-yavits/Reservoir-FTM ; result logs only "on request".
- FPTM uses BooBSD/FuzzyPatternTM [119] "without modification"; TMU 0.7.1 [120].
- [16] arXiv 2508.08350 Hnilov FPTM: VERIFIED 92.18/93.19/94.68 (abstract). Epochs/aug not in abstract.
- [13] arXiv 1905.09688 CTM: VERIFIED peak 91.5% FMNIST.
- [15] arXiv 2309.04801 TMComposites: title/author verified; 93.0% corroborated by [16] abstract ("Composite TM 93.00%").
- [14] arXiv 2108.07594 CoTM: abstract says 89.66% FMNIST at 50 clauses/class; paper cites 86.79% (50) mean -> CHECK full text.
- Repo fetch: rate-limited, retry.
- REPO (README): MIT, 5 commits, src/ scripts/ DATASETS.md. README describes "fixed random convolutional reservoir" (filters, tanh, 4x4 pool) with NO mention of recurrence W, spectral radius 0.9, leak 0.3, input scaling g=4; readout "15 epochs" vs paper 100. Possible code/paper mismatch -> inspect src.
- [14] full text: Table 3 conv CoTM FMNIST 50 cl/class 86.79%, 8000 cl/class 91.18% VERIFIED; Table 5 64,000 clauses 91.83±0.01 VERIFIED but table does not state it is convolutional -> paper Table 8 labels it "Convolutional CoTM" (unconfirmed). Abstract of [14] gives 89.66% at 50 cl/class (different setting) - authors should state which.
- Repo src/ listing blocked (robots). Trying raw files.
- REPO CRITICAL: src/prep_images.py builds ConvReservoir(F,k,pool,seed,nonlin) from src/reservoir.py. ConvReservoir = NON-recurrent random conv filters + tanh + avg pool, gain=1.0; NO recurrent W, NO leak a, NO spectral radius rho, NO input scaling g=4. Paper Sec 3.1 Eq.(1) describes a leaky ESN with column-wise recurrence (rho=0.9,a=0.3,g=4). Public code does not implement the paper's method -> results not reproducible from repo. (Matches Supp S5 'non recurrent random filter front end' used for F,k,p screening - repo appears to be the earlier front end.)
- Repo: filters N(0,1), zero mean, unit L2 norm, bias std 0.1, pixel shift -0.5, quartile thermometer: CONSISTENT with paper.
- run_dataset.sh default epochs 15 (paper 100); no pinned FPTM commit in script (README claims pinned commit).
- README: pinned FuzzyPatternTM commit e25a51e1... present; README itself describes reservoir as non-recurrent conv extractor (confirms mismatch with paper Sec 3.1). FPTM wrapper does not modify FPTM (consistent). Epoch selection by validation not visible in wrapper (in run_fptm.jl, not checked).
- [12] arXiv 2501.19347: 8.6 nJ, 65nm, conv CoTM 128 clauses, FMNIST 84.54% VERIFIED; DOI TCSI.2025.3586698 consistent (vol/pages not checked).
- [104] PMC11175351 (Sensors 24(11) 3640): 20x1000 MRESN 89.13±0.09, 1x20000 ESN 88.70±0.10 VERIFIED.
- [47] IJCAI 2023 pp.3395-3403: "up to 80 times fewer literals" VERIFIED.
- [28] ICLR 2026 poster exists (mlanthology title matches) VERIFIED.
- [73] Drop clause AAAI: OJS blocked; arXiv abstract no FMNIST number -> check full text.
- [73] arXiv 2105.14506 full text: CTM+Drop Clause FMNIST peak 92.5% VERIFIED. (arXiv title differs from AAAI title; AAAI page bot-blocked.)
- [114] MCUNet NeurIPS abstract: "2-3 orders of magnitude smaller than mobile phones" VERIFIED. 1MB flash/320KB SRAM not in abstract (STM32F746 in paper body; not re-checked).
- [46] arXiv 2607.20124 Rudin, Keren, Yemini, Fish VERIFIED.
- [72] arXiv 2603.24186 Duan, Sartori, Shafik, Yakovlev VERIFIED.
- [29] TRIPOD DOI 10.1080/00207721.2026.2674268: T&F fetch failed; search no hit -> UNVERIFIED.
- [32] Kundu review IoTJ: rug.nl record exists in search but fetch failed -> check arXiv 2604.03205.
- [75] arXiv 2001.09131 / PRX 10 041037: "up to 50 000 optical nodes" VERIFIED.
- [96] Gallicchio & Soriano "Hardware friendly deep reservoir computing": exists (IFISC, unipi records) - title/authors VERIFIED; vol/article no. not checked.
- [32] Kundu et al. IoTJ review: not found in two searches; one RUG record returned but unreadable -> UNVERIFIED.
- [106] Jarrett et al. ICCV 2009: "almost 63% on Caltech-101 with random filters" VERIFIED (abstract).
- [96] vol 193, 108079, 2026, DOI 10.1016/j.neunet.2025.108079 VERIFIED (IFISC record).
- [111] Pinna, Ceni, Gallicchio "Randomized residual CNNs" CAEE 139 (2026): search found only their Deep Residual ESN (TNNLS). Not yet confirmed.
- [93] ICAE DOI 10.1177/10692509251376129: publisher page behind WAF -> UNVERIFIED so far.
- [113] Integer ESN TNNLS (pubmed 33351770) VERIFIED exists.
- [111] Crossref: Pinna, Ceni, Gallicchio, CAEE 139 (2026) VERIFIED.
- [93] Crossref: ICAE 33(1) 55-71, online 2025/print 2026 VERIFIED.
- [29] Crossref: TRIPOD, Rudin, Yemini, Keren, Fish, IJSS 2026 VERIFIED.
- [32] Crossref: Kundu et al. IoTJ 13(10) 20105-20127, 2026 VERIFIED.
- [11] Crossref REDRESS TPAMI 45(9) 11152-11168 2023 VERIFIED.
- [17] arXiv 2507.14874 authors match VERIFIED (v2 2026).
- [62] IMPACT Y-Flash CoTM: arXiv 2412.05327 + PMC11736465 (Phil Trans A) VERIFIED.
- [119] BooBSD/FuzzyPatternTM: MIT; README mentions 20-clause MNIST example; "200 clause MNIST example" with T=20,S=200,L=16,LF=8 NOT confirmed from README.
- [120] TMU 0.7.1 exists on PyPI (Jan 2023; latest 0.8.3) VERIFIED.

## FINAL REVIEW (j4_refs)
Summary: Fixed random reservoir + 3-bit thermometer + FPTM readout, 20 image datasets, memory analysis. Of 24 references checked, 23 are confirmed, and all quoted Fashion-MNIST numbers match their sources. Reproducibility fails: the public repository implements a non-recurrent random convolutional front end, not the leaky echo state reservoir of Sec. 3.1, Eq. (1).

Major:
M1 (Sec 3.1, Eq.1, Data availability): repo src/reservoir.py ConvReservoir has no recurrent W, no leak a=0.3, no spectral radius 0.9, gain=1.0 not g=4; README describes "fixed random convolutional feature extractor". All reported results can't be rebuilt. Fix: release the exact reservoir code, configs and launch scripts for every table; tag a release matching the manuscript; state the commit in the paper.
M2 (Data availability): result logs "on request". Fix: deposit per-seed logs, selected epochs, trained clause lists (or literal counts) and the timing logs (Zenodo DOI).
M3 (Sec 5.3/Table S1 vs repo): run_dataset.sh and README default to 15 epochs, paper uses 100; no scripts visible for Conv. CoTM (Table S8), Sobel edge FPTM (Table S9), TM_R^2n (Table 7), 8-bit quantization (Table 6), or timing (Table S6). Fix: provide one script per table, with exact args.
Minor:
m1 Table 8: [14] 91.83% (64,000 clauses) is in Table 5 of [14], which does not state that it is convolutional; label as "CoTM". [14] abstract reports 89.66% at 50 clauses/class; clarify why 86.79% (Table 3, conv. coalesced) is chosen.
m2 Sec 5.3: "values of the 200 clause MNIST example of [119]" not confirmable from the reference README (which shows a 20-clause MNIST example). Cite file path and commit (e25a51e…).
m3 Sec 2.1/Table 8: the "1000 training epochs" for the [16] results is not stated in the [16] abstract; cite table/section of [16].
m4 Sec 6.3: the "1 MB flash, 320 KB SRAM" MCU is attributed to [114]. Name the device (STM32F746) and cite its page.
m5 Table 2/S1: Animals (6) has no source. CUB birds is "a distribution" with 199 classes and 9,417 images, not CUB-200-2011 (200 classes, 11,788 images). Face mask, Intel and Brain MRI are Kaggle/GitHub copies. Give exact URLs, versions and file lists or hashes, and the generated split index files.
m6 [73] cite AAAI title consistently (arXiv title differs); [120] TMU 0.7.1 (Jan 2023) is outdated vs 0.8.3; justify or rerun.
m7 Repo fptm_run.py CONFIGS comment lists 6 fields but tuples have 5; fix.
Questions: Q1 Were the Table 3 reservoir results produced with the recurrent ESN or with ConvReservoir? Q2 Which commit of the repo produced Tables 3-7? Q3 Is validation-based epoch selection in run_fptm.jl?
Scores: Novelty 3, Soundness 2, Evaluation 3, Clarity 4, Relevance 4. Recommendation: Major revision. Confidence 4.
