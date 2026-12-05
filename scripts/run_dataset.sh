#!/bin/bash
# Full RvFTM pipeline for one prepared image dataset (data/<name>.npz, or data/fmrepo for Fashion-MNIST).
# Usage: scripts/run_dataset.sh <dataset> [fptm_epochs] [seed]
# Writes bit datasets to work/<dataset>_F32k5p4L3_s<seed> and appends results to results/*.csv.
set -e
ds=$1; E=${2:-15}; s=${3:-1}
cd "$(dirname "$0")/.."
mkdir -p results work
W=work/${ds}_F32k5p4L3_s${s}
if [ "$ds" = fmnist ]; then RAW=0,0.25,0.5,0.75; CFG=c200; TMC=200; TMT=50
else RAW=0.33,0.66; CFG=c100; TMC=100; TMT=25; fi

# 1. Fixed reservoir (F=32, k=5, 4x4 pooling), 3 bit thermometer; pixel bits for the FPTM and RvFTM-H
[ -f $W/meta.json ] || RAW_T=$RAW python3 src/prep_images.py $ds $W 32 5 4 3 $s

# 2. FPTM on pixel bits (raw), RvFTM on reservoir bits (res), RvFTM-H on both (hyb)
for v in raw res hyb; do python3 src/fptm_run.py $W/$v $CFG $E $s ${ds}_${v}_s${s} results/fptm.csv; done

# 3. Vanilla TM and coalesced TM (tmu) on pixel bits and on reservoir bits
for v in raw res; do
  python3 src/tm_run.py $W/$v vanilla $TMC $TMT 10 $E $s ${ds}_${v}_s${s} results/tm.csv
  python3 src/tm_run.py $W/$v coalesced 2000 2000 10 5 $s ${ds}_${v}_s${s} results/tm.csv
done

# 4. Linear readouts: Ridge on standardized states, logistic regression on reservoir bits
python3 src/baselines.py $W ${ds}_s${s} results/linear.csv
python3 src/gridext.py $W ${ds}_s${s} results/linear.csv      # edge values: Ridge alpha=0.01, LogReg C=1e-3
# If C=1e-3 is selected on validation, extend one more decade:
#   python3 src/gridext2.py $W ${ds}_s${s} results/linear.csv 0.0001
