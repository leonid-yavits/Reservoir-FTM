# RvFTM: Reservoir Fuzzy-Pattern Tsetlin Machine

Code for the paper "Reservoir Fuzzy-Pattern Tsetlin Machine for Memory Efficient Image Classification" (H. Shrot, L. Yavits, Bar-Ilan University).

RvFTM feeds the booleanized states of a fixed, untrained echo state reservoir to a Fuzzy-Pattern Tsetlin Machine (FPTM).

## Model

* **Echo state reservoir** (`LocalESN` in `src/reservoir.py`). The image is scanned column by column: one column is one time step. Every vertical position holds 32 units with 5x5 input filters and recurrent weights to the neighbouring positions. Spectral radius 0.9, leak rate 0.3, input scaling 4, tanh, 4x4 average pooling of the states.
* **Booleanization**: 3 level thermometer code at per feature training quartiles (`Thermometer` in `src/reservoir.py`).
* **Readout**: the unmodified reference FPTM (Julia), cloned by `setup.sh` from github.com/BooBSD/FuzzyPatternTM at commit e25a51e1. 100 clauses per class (200 for Fashion-MNIST), T=20, S=200, L=16, LF=8, 100 epochs.
* RvFTM-H uses the reservoir bits plus the pixel bits.
* The reported test accuracy is taken at the first epoch with the highest validation accuracy.

## Reproducing the paper

1. Datasets: see `DATASETS.md`. They are converted to `data/<name>.npz`.
2. `bash setup.sh` installs the Python packages and Julia, and clones the FPTM reference at the pinned commit.
3. Optionally, edit `config.sh` (epochs, seeds, GPUs, CPU jobs and threads).
4. `SEEDS="1 2 3" bash run.sh` prepares the bit sets (`prep_all.sh`, `src/prep_esn.py`) and runs every model of the main tables in the background (`run_all.py`).
5. `bash collect.sh` packs the results.

| Script | Paper content | Output |
|---|---|---|
| `run.sh` / `run_all.py` | FPTM, RvFTM, RvFTM-H, vanilla TM, doubled vanilla TM, CoTM, ridge and logistic regression readouts, Fashion-MNIST clause sweep | `out/fptm.csv`, `out/tm.csv`, `out/linear.csv` |
| `run_r2.py` | Convolutional CoTM, additional readouts and front end variants | `out/r2_*.csv` |
| `run_r3.py` | FPTM on edge filtered pixels (Sobel), alone and with the pixel bits | `out/r3_fptm.csv` |
| `src/res_timing.py` | Reservoir inference time | `results/res_timing.json` |
| `src/esn_convergence.py` | Reservoir state convergence along the scan | `results/esn_convergence.json` |

Every TM run writes a per epoch log (validation accuracy, test accuracy, training time, included literals) to `out/logs/`. The scripts can be restarted. Finished runs are skipped.

`src/prep_images.py` with `ConvReservoir` is the non recurrent random filter front end used to screen the filter count, filter size and pooling (supplementary material).

## Hardware

The paper runs used a server with an NVIDIA H100 (TMU CUDA for the vanilla TM and the CoTM) and multithreaded Julia on the CPU for the FPTM models.

## License

MIT (see `LICENSE`). The FPTM reference implementation and TMU are third party packages under their own licenses.
