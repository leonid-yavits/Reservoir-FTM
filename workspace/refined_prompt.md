# Refined task: RvFTM empirical study (training, testing, SOTA comparison)

## Objective
Evaluate the Reservoir Fuzzy-Pattern Tsetlin Machine (RvFTM): a fixed, untrained reservoir, a booleanization stage, and a trained FPTM readout. Software simulation only. No hardware implementation, no hardware cost model.

## Model variants
1. RvFTM: reservoir -> booleanization -> FPTM readout.
2. RvFTM-H (hybrid literals): booleanized raw input + booleanized reservoir state -> FPTM.
3. Ablation A: FPTM on booleanized raw input (no reservoir), same clause budget.
4. Ablation B: same reservoir + ridge (linear) readout = classical RC baseline, run by us.

## Reservoirs by data type
- Images (Fashion-MNIST, CIFAR-10, CIFAR-100): random convolutional feature reservoir (fixed random filters, nonlinearity, pooling), and a random nonlinear projection (ELM-type) reservoir.
- Time series (ALeRCE ZTF light curves): leaky echo state network (ESN) over the per-band sequences; irregular sampling handled by resampling or by feeding time gaps as an input channel.
- Text (IMDb, WoS): ESN over token-embedding sequences (dense path), plus a random projection of bag-of-words (sparse path).
- Genomes (bacterial and viral pathogens): ESN over one-hot nucleotide sequences of simulated reads (read-level classification, low coverage).
Hyperparameter sweep: reservoir size, spectral radius, leak rate, input scaling, booleanization (sign, multi-threshold thermometer).

## Datasets and protocol
- Standard train/test splits for Fashion-MNIST, CIFAR-10, CIFAR-100, IMDb (25k/25k), WoS (WOS-11967 and WOS-46985, level-2 labels).
- ALeRCE: the TreeTM dataset Leonid already holds; same split as TreeTM.
- Genomes: reference genomes of bacterial and viral pathogens; simulated reads; class = species.
- Hyperparameters tuned on a validation split carved from training data only. 3 seeds, mean and standard deviation.
- Metrics: top-1 accuracy; macro-F1 for imbalanced sets (ALeRCE, genomes); clause count, literal count, model size, training and inference time on the same CPU.

## Comparison with SOTA
- (1) TM family: best published TM results per dataset (vanilla TM, CoTM, convolutional TM, composite TM, FPTM, other variants).
- (2) Reservoir computing: best published RC results per dataset (ESN, deep ESN, physical/photonic RC, next-generation RC, random-feature models where they are framed as RC).
- Every published number must be found via web search and confirmed at the original venue. Record the exact source, setting and split. Mark unverifiable entries explicitly. Where no published TM or RC result exists for a dataset, state "none found" and rely on our own Ablation A/B runs.

## Fairness and leakage rules (added after independent review)
- Equal tuning budget (same number of trials, same validation split) for every variant, including FPTM clauses, T, s and the ridge regularizer.
- Compare at matched clause count and at matched literal count. Plot accuracy against model size.
- Extra controls: ridge and logistic regression on the booleanized states, an MLP on the same states, sign versus thermometer booleanization, and a reservoir-removal run.
- Fit all preprocessing (quantile thresholds, scaling) on the training data only. Split ALeRCE by object ID, split genomes by non-overlapping reference regions or by strain, and deduplicate WoS.
- Report top-1 accuracy, macro-F1 and top-5 (CIFAR-100). Use 5 seeds, varying the reservoir seed separately from the FPTM seed, and run paired tests.
- Tag every published SOTA number with its protocol (augmentation, pretrained features, split). Compare like-for-like only.
- Fix the genome simulator before running: read length, error rate, coverage and number of classes.
- Feasibility: time a pilot on a subset first. Store bit-packed states and stream them in chunks. Use a coarse-to-fine sweep.

## Constraints
- Compute: 2 CPU cores, 7 GB RAM, no GPU. Scale reservoir size to fit. Report the budget.
- Dataset access: workspace network is restricted. Use mirrors reachable here or files Leonid provides from his computer.
- Confidentiality: web searches use only generic public terms; never the name RvFTM or unpublished details.
- Integrity: no fabricated numbers or references. Measured results only. Anything projected is labeled as such.

## Deliverables
1. Results table: per dataset, all variants, TM SOTA, RC SOTA, with sources.
2. Code and raw logs (CSV) in the session workspace.
3. Short findings summary and a reference verification table.
