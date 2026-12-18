# R4 refs & reproducibility log (round 20)
Started: read main.tex (557 lines). 130+ citation keys. Prior author-side verification table exists (reference_verification.md); I re-verify key refs independently.
## Internal arithmetic checks (done)
- M_R=4(2400+3072+32)=22,016 B=21.5 KB; M_theta=12*1568=18,816 B=18.4 KB; sum 39.9 KB: OK. 8-bit: 10.0 KB OK.
- MACs: input 28*28*32*75=1.88M OK; recurrence 2.35M OK only if boundary positions have 2 neighbours (implies zero padding at i=1 and i=H-k+1; NOT stated in text). tanh 25,088 OK. Working memory 5.4 KB OK.
- Table 5 spot checks (FMNIST RvFTM 130, Face mask 52, CUB 2,167, Ridge 60, LogReg 164, TM 1,531, CoTM 3,078, FPTM 99): OK.
- Dataset split sizes sum to known dataset totals (PlantVillage 54,305; Fruits-360 67,692/22,688; GTSRB 39,209; FER 28,709/7,178; EuroSAT 27,000; Malaria 27,558; Concrete 40,000; Oxford Pet 7,390; Weather 1,125; MagTile 1,344; Sign 2,062): OK.
- Derived differences in Sec 6.1 (7.1, 25.2, 16.1, 2.7, 2.5, 1.2), conv CoTM (2.3, 4.9, 6.0, 16/20), edge (2.0, 5.3, 2.1, 17, 14): OK.
- Sec 6.6 text "other published TM results exceed RvFTM by 1.0% to 4.2%": 94.68-90.11=4.57; 4.2 only if 94.68 is compared to RvFTM peak (90.46), i.e. only if FPTM 94.68 is a peak value. Table 7 does not label it "peak". Drop Clause 92.5 is called "peak" in Sec 2 but not in Table 7. -> labeling inconsistency (to verify against sources).
## Reference checks
- hnilov2025fptm (arXiv 2508.08350, Hnilov, v1 Aug 2025): CONFIRMED title/author/id. Abstract: 92.18% (2 clauses), 93.19% (20), 94.68% (8000). Table 4 caption: test accuracy "after 1,000 training epochs"; 8000-clause model uses augmentation. => Values are final-epoch, NOT peak. Main text Sec 6.6 bound "1.0% to 4.2%" uses RvFTM peak 90.46 for 94.68 (94.68-90.46=4.22); by the paper's own rule (non-peak entries vs validation-selected 90.11) the bound is 4.57 -> 4.6%. Fix: change "4.2%" to "4.6%" (or relabel). Also Table 7 says "after 1000 epochs" for 2/20 clause rows but not for 8000 row: add "1000 epochs" there too. Note the source's 8000-clause booleanization is not stated -> current Table 7 wording "augmentation" acceptable.
- glimsdal2021cotm (arXiv 2108.07594, Glimsdal & Granmo 2021): CONFIRMED. Table 3 (FMNIST, conv.): CoTM 86.79 (50 clauses), 91.18 (8K); mean test accuracy over last 25 epochs. Table 5: CoTM mean 91.83 (+/-0.01), peak 92.0, with 64,000 clauses (from text). Paper's "largest reported configuration, mean accuracy 91.83": CORRECT. Minor: state "64,000 clauses" explicitly in Table 7 and that means are over the last 25 epochs.
- granmo2019ctm (arXiv 1905.09688 v5, 6 authors as in bib): CONFIRMED; abstract "peak test accuracy ... 91.5% on Fashion-MNIST": matches.
- sharma2023dropclause (AAAI 2023, 37(11), pp. 13547-13555, DOI 10.1609/aaai.v37i11.26588, authors match): CONFIRMED via mlanthology; 92.5% "peak accuracy" read in arXiv 2105.14506 (Table 5/7, p=0.25, averaged over 100 runs). Bib lacks pages 13547-13555: add. Table 7 should label the row "peak accuracy" (as Sec 2 does).
- granmo2023composites (arXiv 2309.04801, Granmo 2023): CONFIRMED; 93.0% in Table 2 (after 100 epochs); HoG, adaptive Gaussian thresholding, color thermometers: CONFIRMED.
- tunheim2025asic: CONFIRMED (arXiv 2501.19347; Crossref DOI 10.1109/TCSI.2025.3586698: IEEE TCAS-I vol 73, no 2, pp 1107-1120, Feb 2026; authors match). 128 clauses, conv. coalesced TM, 8.6 nJ/frame MNIST (0.82 V), FMNIST 84.54%: all match. Bib: add volume 73, number 2, pages 1107-1120; key name says 2025 but year 2026 (cosmetic).
- lopezortiz2024mresn: CONFIRMED (Sensors 24(11):3640, 2024, 5 authors match). Table 4: MRESN 20x1000 = 89.13+/-0.09; ESN 1x20,000 = 88.70+/-0.10. Matches.
- rafayelyan2020optical: CONFIRMED (PRX 10(4):041037, Nov 2020, authors match); "up to 50 000 optical nodes" matches.
- lin2020mcunet: CONFIRMED (NeurIPS 2020, 6 authors match). "2-3 orders of magnitude smaller even than mobile phones"; "320kB SRAM and 1MB Flash" (STM32F746) matches. Bib lacks pages (11711-11722) - optional.
- abeyrathna2023csc: CONFIRMED (IJCAI 2023 pp 3395-3403, DOI 10.24963/ijcai.2023/378, 11 authors match). "up to 80 times fewer literals"; "As soon as a clause includes more literals than the constraint allows, it starts expelling literals" -> paper's description in Sec 3.3 matches.
- jarrett2009best: CONFIRMED (ICCV 2009, pp 2146-2153, DOI 10.1109/ICCV.2009.5459469); "almost 63% ... Caltech-101" with random filters matches.
- kundu2026review: CONFIRMED (Crossref: IEEE IoT J 13(10):20105-20127, 2026, 5 authors match).
- duan2026wisard: CONFIRMED (arXiv 2603.24186, Mar 2026, 4 authors match).
- rudin2026ensemble: CONFIRMED (arXiv 2607.20124, Jul 2026, 4 authors match).
- rudin2026tripod: PARTIAL. DOI 10.1080/00207721.2026.2674268 resolves to tandfonline (Int. J. Systems Science prefix), but page/Crossref record not readable (fetch limit / site block). Title and authors not independently confirmed. Flag: verify manually.
- zhang2026convergence: CONFIRMED (ICLR 2026, Zhang, Jiao, Granmo; title matches; covers AND/OR and k-bit operators as stated).
- shrot2026aptm: NOT web-verifiable (no indexed record found by title search). Per the user's stored project notes (memory), published in ESWA; bib has no volume/article number. Fix: add volume/article no. once available, or mark "in press".
- ghazal2025impact: CONFIRMED (PMC: Phil Trans R Soc A 383(2288):20230393, Jan 2025, DOI 10.1098/rsta.2023.0393, authors match). Bib: add volume 383, number 2288, article 20230393.
- gal_rescnn2026: CONFIRMED (Crossref: Comput. Electr. Eng. vol 139, art. 111363, Nov 2026; Pinna, Ceni, Gallicchio). Bib: add volume 139.
- mao2025dtm: CONFIRMED (Newcastle eprints: TCAS-I 72(11):6962-6975, 2025, DOI 10.1109/TCSI.2025.3564875, 7 authors match).
- rahman2025tunable: CONFIRMED as arXiv 2502.07823 (8 authors match); Crossref DOI 10.1109/SAS65169.2025.11105163 exists in search index (SAS 2025). OK.
- lan2025timedomain: CONFIRMED (arXiv 2511.09527, 3 authors).
- helin2025uncertainty: CONFIRMED (arXiv 2507.04175, 8 authors match).
- elmisadr2025asymmetric: CONFIRMED (Frontiers in AI, 2025, DOI 10.3389/frai.2025.1377944, 3 authors). Volume 8 consistent with 2025.
- cheng2024supertsetlin: CONFIRMED via UCSF listing (IEEE TAS 34(3):1-12, 2024, Cheng/Vasudevan/Kirst). Bib lacks DOI (minor).
- qi2025fedtmos: CONFIRMED (ICLR 2025, 4 authors match). gal_hwdeep2026: CONFIRMED (Neural Networks 193:108079, 2026). gal_industrial2026: CONFIRMED (ICAE 33(1):55-71, 2026, 6 authors).
- vestena2024pavements: CONFIRMED (IJGI 13(12):422, 2024). Source dataset is an evolving GitHub repo ("500 samples ... at the time of the experiments"). Fix (S1): give repo URL + commit/date used.
- silenzi2023carbon: CONFIRMED (Sensors 23(17):7607, 2023, 8 authors); 3 classes x 500 images = 1,500: matches Table 2 (1,080+120+300).
- deb2020facemask (GitHub repo): repo states 4,095 images (2,165 with_mask, 1,930 without). Table 2 sums to 4,092. Fix: explain the 3 dropped images in S1 or correct counts.
## Code check
- Local copy of the code archive (uploaded Reservoir-FTM-main.zip, dated 16 Dec) inspected. It does NOT match the manuscript: src/reservoir.py implements a NON-recurrent random conv filter bank (ConvReservoir: filters, tanh, 4x4 pooling; no leak, no recurrent W, no spectral radius, no column scan); README says FPTM 15 epochs, CoTM 5 epochs, JULIA_THREADS default 2; manuscript: leaky ESN (Eq. 1), rho=0.9, a=0.3, g=4, 100 epochs, 8 threads. Code pins FPTM commit e25a51e1 and tmu 0.7.1 (good) but these are not in the paper.
  -> MAJOR reproducibility risk unless the public repo at the cited URL holds the ESN version. Could not open the public URL (proxy 403 / fetch limit). Fix: ensure the cited repo contains the exact code of every table (ESN reservoir, 100-epoch drivers, edge and conv-CoTM drivers), tag a release, cite the tag/commit + archive DOI (e.g., Zenodo) in Data availability.
- Local working tree check: LocalESN (paper's Eq. 1 reservoir) exists in /home/claude/rvftm/h100r2/src/reservoir.py; Sobel edge front end in h100r3/. The release package /home/claude/rvftm/release/Reservoir-FTM (= uploaded zip) contains only the old ConvReservoir and 15-epoch drivers. => The code release cited in the paper must be rebuilt from h100r2/h100r3 before submission. LocalESN confirms two details missing from the text: zero (no wrap) boundary at the top/bottom positions, and spectral radius computed on the dataset-specific (H-k+1)F x (H-k+1)F matrix.
## Reproducibility from text + supplement
- Present: all FPTM/TM/CoTM hyperparameters, epochs, epoch-selection rule, reservoir parameters, threshold rule, split rules, linear-readout grids + extension rule + selected values (Table S2), hardware, seeds count, timing protocol. Good.
- Missing/ambiguous:
  (a) software versions: FPTM commit (code pins e25a51e1), Julia version, TMU 0.7.1 (only in bib note), scikit-learn version, LogReg solver/multinomial/penalty, ridge: RidgeClassifier or regression on one-hot targets.
  (b) recurrent weights distribution (std irrelevant after scaling, but sparsity/density=1 should be stated); boundary handling at positions 1 and H-k+1; spectral radius computed per dataset height.
  (c) validation split: seed, stratified or not, whether it changes with the run seed (code: seed 0, unstratified, fixed).
  (d) "training split" for quartile thresholds: 90% part or full 100%? (code: 90% part).
  (e) dataset versions: Fruits-360 version (131 classes: which release), CUB "distribution" with 199 classes (source/URL; which class is missing), Animals (6) has no source or URL at all, HAM10000 5,008-image subset selection procedure and seed, Pavement repo commit, Face mask count 4,092 vs 4,095.
  (f) image resizing library and antialiasing (PIL bilinear?), grayscale-to-RGB conversion for Brain MRI/FER.
  (g) TMU settings beyond T, s, clauses (platform CPU, weighted clauses on/off for vanilla TM, boost_true_positive_feedback, max_included_literals, conv CoTM patch stride, focused negative sampling), and the TMU seed handling.
  (h) Edge front end: Sobel on [0,1] or shifted pixels; "3 level thermometer" contradicts 3 bits per feature (4,050 = 1,350 features x 3) -> write "3 bit".
  (i) Timing CPU model unspecified ("Intel Xeon 2.1 GHz, two cores").
  (j) Result logs only "on request": provide per-run CSVs in the repo.
- tunheim2024fpga: CONFIRMED (Crossref: TCAS-I 72(2):830-843, Feb 2025, 5 authors).
- kleyko2022intesn: title/venue CONFIRMED (arXiv 1706.00280; PubMed 33351770, TNNLS). Volume/pages not opened.
- Earlier author-side table (reference_verification.md) covers the remaining dataset/classic refs; not re-checked individually here.

## FINAL VERDICT (R4, references and reproducibility)
### Major
M1. Code release does not match the paper (release/Reservoir-FTM and the uploaded zip: non-recurrent ConvReservoir, 15/5 epochs, 2 threads). Paper Sec 3 and Data availability cite this repo. Fix: publish the LocalESN code, the 100-epoch drivers, conv-CoTM and Sobel drivers; tag a release; cite commit/DOI; update README settings to match Table S1.
### Minor
m1. Sec 6.6: "1.0% to 4.2%" -> 4.6% (FPTM 94.68% is after 1000 epochs, not peak; source Table 4). Add "1000 epochs" to the 8000-clause row of Table 7; label Drop Clause row "peak accuracy"; add "64,000 clauses" to the CoTM 91.83 row.
m2. Bib completeness: tunheim2025asic add 73(2):1107-1120; ghazal2025impact add 383(2288):20230393; gal_rescnn2026 add vol 139; sharma2023dropclause add pp. 13547-13555; lin2020mcunet add pages; cheng2024supertsetlin and tong2018cnnrc add DOI; fptmcode add commit e25a51e1; shrot2026aptm add volume/article no. (or "in press"); rudin2026tripod could not be opened, verify title/authors against the publisher page.
m3. Supplement S1: Animals (6) has no source/URL; CUB 199-class distribution source; Fruits-360 release; HAM10000 subset selection rule and seed; Pavement repo commit; Face mask 4,092 vs 4,095 images in the source repo.
m4. Supplement S2: add software versions (Julia, FPTM commit, TMU 0.7.1, scikit-learn), LogReg solver/penalty, ridge formulation, TMU flags (weighted clauses, boosting, max literals, conv stride), validation split seed/stratification and that it is fixed across run seeds, whether the quartiles use the 90% training part.
m5. Sec 3.1: state zero boundary for positions 1 and H-k+1 (needed to reproduce the 2.35M MAC count) and that rho is computed for the dataset-specific matrix size; recurrent density 1.
m6. Supplement S8: "3 level thermometer" -> "3 bit thermometer" (4,050 = 1,350 x 3).
m7. Data availability: deposit per-run result logs in the repo instead of "on request".
m8. Timing CPU: name the Xeon model.
### Questions
Q1. Is the public repo at the cited URL the ESN version? (Could not open it: proxy 403 and fetch limit.)
Q2. Which 199-class CUB distribution and which Animals (6) source were used?
### Reference integrity
No fabricated reference found. 40+ entries checked this round (all key numeric claims in Sec 2 and Table 7 match sources, except the 4.2% bound in m1). One entry (rudin2026tripod) only partly verified (DOI resolves to the T&F journal; record not readable). shrot2026aptm not indexed online.
### Scores
Novelty 3, Soundness 4, Evaluation 4, Clarity 4, Relevance 4.
### Recommendation: Minor revision (conditional on M1 being fixed before submission; if the cited repo stays stale, Major revision for reproducibility).
