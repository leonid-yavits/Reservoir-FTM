#!/bin/bash
cd /home/claude/rvftm
while ! grep -q TIMINGDONE logs/esn_timing.out 2>/dev/null; do sleep 60; done
if ! grep -q "^ETV_fmnist,vanilla,200," results/esn_tm.csv; then
  grep -v "^ETV_fmnist," results/esn_tm.csv > /tmp/esn_tm.csv && cp /tmp/esn_tm.csv results/esn_tm.csv
  python3 src/tm_run2.py work/fmnist_LESN/res vanilla 200 50 10 15 1 ETV_fmnist results/esn_tm.csv
fi
echo FIXDONE
