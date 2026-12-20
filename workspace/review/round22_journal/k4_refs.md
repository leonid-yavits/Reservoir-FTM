# k4_refs — references and reproducibility reviewer (log, incremental)

## Reproducibility checks (from paper + supplementary only)
- Arithmetic re-derived: MACs (1.88M input, 2.35M recurrence), MR=22,016 B (21.5 KB), Mθ=18,816 B (18.4 KB), total 39.9 KB; 4704 bits=588 B; edge bits 4050/1014; Fashion-MNIST RvFTM memory 130 KB from Table S4 literals. All consistent.
- Gap R1: Eq. (1) scope of g ambiguous (does g scale only Win x_t or also W h_{t-1} + c?).
- Gap R2: W is block tridiagonal over H-k+1 positions; its size differs between 32x32 (28 positions) and Fashion-MNIST (24); text does not say whether spectral radius scaling is done per dataset geometry. Recurrent weight distribution before scaling unstated in Supp S1 table.
- Gap R3: FPTM readout relies on reference implementation commit; Type I/II feedback probabilities beyond selection probability are described only qualitatively (e.g., no s-style probabilistic inclusion). Acceptable given pinned commit, but text alone is not sufficient.
- Gap R4: TMU settings beyond T, s, clauses (boost true positive feedback, weighted clauses, max included literals, platform) not stated.
- Gap R5: data: Animals (6) has no source/citation; CUB birds "distribution with 9,417 images of 199 classes" is non-official, no source; HAM10000 5,008-image subset selection rule/seed unstated; resize library unstated; validation split stratification/seed unstated; GTSRB track identification unstated.
- Gap R6: LogReg solver/penalty/multiclass scheme unstated; Xeon model unstated.

## Reference checks
| [12] | 65 nm CoTM chip, 8.6 nJ, 84.54% FMNIST, 128 clauses | arXiv 2501.19347 (DOI 10.1109/TCSI.2025.3586698) | Verified (authors, DOI, 84.54%, 128 clauses). Vol 73(2) pp. not confirmed on arXiv page |
| [14] | CoTM conv FMNIST 86.79% (50/class), 91.18% (8000/class), 91.83% (64k) mean | arXiv 2108.07594 | Verified |
| [16] | FPTM 92.18/93.19/94.68% FMNIST, 1000 epochs, edge kernels, LF clause output | arXiv 2508.08350 | Verified |
| [13] | CTM peak 91.5% FMNIST | arXiv 1905.09688 | Verified |
| [73] | Drop Clause CTM 92.5% FMNIST peak | arXiv 2105.14506 (AAAI page bot-blocked) | Verified (92.5 ±0.25, mean of 100 runs at p=0.25; "peak" refers to best p, acceptable). AAAI vol/pages not confirmed |
| [15] | TM Composites 93.0% FMNIST, HOG/adaptive Gaussian/color thermometers | arXiv 2309.04801 | Verified |
| [104] | MRESN 20x1000 89.13%, single 20,000 units 88.70% | Sensors 24(11) 3640, PMC11175351 | Verified |
| [47] | up to 80x fewer literals | IJCAI 2023 pp. 3395-3403, doi 10.24963/ijcai.2023/378 | Verified |
| [114] | MCU memory 2-3 orders below phones; STM32F746 320 KB SRAM, 1 MB flash | NeurIPS 2020 / arXiv 2007.10319 | Verified |
| [28] | AND/OR and k-bit convergence | ICLR 2026 (mlanthology) | Verified (ICLR virtual page lists an alternate title; minor) |
| [46] | ensemble of TMs, consensus inference | arXiv 2607.20124 | Verified |
