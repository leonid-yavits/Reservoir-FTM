# RvFTM long runs on an H100 machine

Runs every model of the RvFTM paper for many epochs (default 100; set `EPOCHS=50`, `100` or `200`):

| Model | Bits | Settings | Device |
|---|---|---|---|
| FPTM | pixels | 100 clauses per class (200 Fashion-MNIST), T=20, S=200, L=16, LF=8 | CPU (Julia, multithreaded) |
| RvFTM | echo state reservoir | same | CPU |
| RvFTM-H | pixels + reservoir | same | CPU |
| Vanilla TM | pixels, reservoir | 100 clauses per class, T=25 (200, T=50 Fashion-MNIST), s=10 | GPU (TMU CUDA) |
| Vanilla TM, doubled | reservoir | 200 clauses per class, T=50 (400, T=100 Fashion-MNIST) | GPU |
| CoTM | pixels, reservoir | 2000 shared clauses, T=2000, s=10 | GPU |
| Ridge, LogReg | reservoir states and bits | grids of the paper | CPU |
| FPTM sweep (Fashion-MNIST) | all three | 20 and 512 clauses per class | CPU |

The echo state reservoir is the paper configuration: 32 units per position, 5x5 input filters, recurrent weights to the neighbouring positions, spectral radius 0.9, leak rate 0.3, input scaling 4, 4x4 pooling, 3 bit thermometer code. The FPTM runs use the unmodified reference implementation in `fptm_ref`. Every TM run logs every epoch, so a run stopped early still leaves its learning curve. The test accuracy is reported at the epoch with the highest validation accuracy.

## Steps

1. Copy this folder to the H100 machine, together with the four data parts. Join and unpack them into `data/`:
   `cat rvftm_data.tar.part0* > rvftm_data.tar && mkdir -p data && tar xf rvftm_data.tar -C data`
   so that `data/*.npz` and `data/fmrepo/` exist.
2. `bash setup.sh` installs numpy, scipy, scikit-learn, pycuda, tmu 0.7.1 and Julia, and checks that TMU sees the GPU.
3. Edit `config.sh` if needed: `EPOCHS`, `SEEDS`, `GPUS` (for example `"0 1 2 3"`), `FPTM_JOBS` x `FPTM_THREADS` (keep it at or below the CPU core count).
4. `bash run.sh` prepares the bit sets and starts all runs in the background. Progress: `tail -f out/run_all.log`.
5. `bash collect.sh` packs `out/` (results CSV files and per epoch logs) into one tar.gz to send back.

Examples:

```
EPOCHS=200 GPUS="0 1" FPTM_JOBS=8 FPTM_THREADS=8 bash run.sh
EPOCHS=100 SEEDS="1 2 3" bash run.sh          # three reservoir draws
source config.sh; python3 run_all.py --only cotm,tm   # GPU models only
```

The scripts can be restarted at any time. Finished runs are skipped.

## Outputs (in `out/`)

* `fptm.csv`: FPTM, RvFTM, RvFTM-H and the sweep (tags `F<E>_<dataset>_<raw|res|hyb>_s<seed>`, `S<E>_fmnist_...`).
* `tm.csv`: vanilla TM (`V<E>_`), doubled vanilla TM (`VD<E>_`), CoTM (`C<E>_`).
* `linear.csv`: ridge on states, ridge and logistic regression on bits.
* `logs/`: one CSV per run with validation accuracy, test accuracy, training time and included literals for every epoch.

## Time estimate

On 2 CPU cores the 15 epoch runs of all 20 datasets took about 25 hours, dominated by CoTM. On an H100 with TMU CUDA, CoTM and the vanilla TM run far faster. The FPTM runs scale with the CPU cores: with 32 cores, 100 epochs of FPTM, RvFTM and RvFTM-H on all datasets should take several hours.
