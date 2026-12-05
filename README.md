# Reservoir-FTM

Training and evaluation code for the Reservoir Fuzzy-Pattern Tsetlin Machine (RvFTM).

RvFTM classifies images in three steps:

1. A fixed random convolutional reservoir maps each image to a feature vector. The reservoir is never trained.
2. A per-feature thermometer code converts the features to bits.
3. A Fuzzy-Pattern Tsetlin Machine (FPTM) learns the class rules from these bits. It is the only trained part.

## Pipeline

| Stage | Setting | Code |
|---|---|---|
| Input | RGB, 32×32, values scaled to [0, 1] (Fashion-MNIST: 28×28 grayscale) | `src/load_imagefolder.py`, `src/load_gtsrb.py` |
| Reservoir | 32 filters of 5×5×C, standard normal weights, zero mean, unit norm, bias ~ N(0, 0.1²), tanh, 4×4 average pooling, seed 1. For 32×32 inputs: 32 × 7 × 7 = 1568 states | `src/reservoir.py` (`ConvReservoir`) |
| Booleanization | 3 bit thermometer per state. Thresholds are the quartiles of each state on the training split. 1568 × 3 = 4704 bits | `src/reservoir.py` (`Thermometer`) |
| Pixel bits (FPTM baseline, RvFTM-H) | 2 bit thermometer at 0.33 and 0.66 (Fashion-MNIST: 4 bits at 0, 0.25, 0.5, 0.75) | `src/prep_images.py` |
| Readout | FPTM, 100 clauses per class, half positive and half negative (200 for Fashion-MNIST), T = 20, S = 200, L = 16, L_F = 8, 256 automaton states, include limit 200, 15 epochs | `src/fptm_run.py`, `src/run_fptm.jl` |
| Epoch selection | Highest validation accuracy. Test accuracy is reported at that epoch | all drivers |

The validation split is a random 10% of the training split (seed 0). Every fitted step (thermometer thresholds, standardization) uses the training split only.

## Baselines

| Model | Setting | Code |
|---|---|---|
| Vanilla TM on pixel bits and on reservoir bits | tmu 0.7.1, 100 clauses per class (200 for Fashion-MNIST), T = 25 (50), s = 10 | `src/tm_run.py` |
| Coalesced TM on pixel bits and on reservoir bits | tmu 0.7.1, 2000 shared clauses, T = 2000, s = 10, 5 epochs | `src/tm_run.py` |
| Ridge on standardized reservoir states | α ∈ {0.01, 0.1, 1, 10, 100, 1000}, selected on validation | `src/baselines.py`, `src/gridext.py` |
| Logistic regression on reservoir bits | C ∈ {0.001, 0.01, 0.1, 1}, selected on validation. One more decade, up to 5000 iterations, where an edge value is selected | `src/baselines.py`, `src/gridext.py`, `src/gridext2.py` |
| Literal count, doubled clause budget | Vanilla TM with twice the FPTM clauses and coalesced TM with 15 epochs, with included literal counting | `src/tm_run2.py` |

## Setup

```bash
pip install -r requirements.txt
# FPTM reference implementation (Julia), used unmodified
git clone https://github.com/BooBSD/FuzzyPatternTM.git third_party/FuzzyPatternTM
git -C third_party/FuzzyPatternTM checkout e25a51e1ad6778f503f8725b9d98b60b4904e68b
export JULIA=/path/to/julia     # default: julia on PATH
```

## Data

The datasets are not included in this repository. Their licenses differ. [DATASETS.md](DATASETS.md) lists the source publication of each dataset and the command that converts it to `data/<name>.npz` with the splits used in the paper.

## Running

```bash
# one dataset: reservoir, booleanization, FPTM / RvFTM / RvFTM-H, TM and CoTM baselines, linear readouts
bash scripts/run_dataset.sh eurosat          # 15 FPTM epochs, seed 1
bash scripts/run_dataset.sh fruits360 8      # 8 FPTM epochs
bash scripts/run_dataset.sh eurosat 15 2     # another seed (reservoir seed = FPTM seed = 2)
```

Each driver appends one summary row per run to a CSV file under `results/`, and writes per epoch logs to `logs/`. The summary holds the validation selected epoch, the test accuracy at that epoch, the test macro-F1 (tmu and linear drivers), the training time and the number of included literals.

The Fashion-MNIST clause sweep uses the `c20`, `c200` and `c512` configurations of `src/fptm_run.py` with 30, 15 and 30 epochs.

Individual steps:

```bash
RAW_T=0.33,0.66 python3 src/prep_images.py <dataset> <workdir> 32 5 4 3 <seed>   # writes <workdir>/{raw,res,hyb}
python3 src/fptm_run.py <workdir>/res c100 15 <seed> <tag> results/fptm.csv
python3 src/tm_run.py <workdir>/res vanilla 100 25 10 15 <seed> <tag> results/tm.csv
python3 src/baselines.py <workdir> <tag> results/linear.csv
```

Bit datasets are stored packed (`.xbin`, little endian bit order), with labels as int16 (`.ybin`) and a header with the sample count and bit count (`.hdr`).

## License

MIT, see [LICENSE](LICENSE). The FPTM reference implementation is a separate project under its own MIT license.
