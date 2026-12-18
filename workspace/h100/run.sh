#!/bin/bash
# Full pipeline: prepare the bit sets, then run all models. Safe to restart: finished runs are skipped.
cd "$(dirname "$0")"; source config.sh
bash prep_all.sh
nohup python3 run_all.py "$@" > $OUT/run_all.log 2>&1 &
echo "running in the background; progress: tail -f $OUT/run_all.log ; per epoch logs in $LOGDIR"
