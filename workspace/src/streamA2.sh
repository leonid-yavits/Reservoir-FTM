#!/bin/bash
cd /home/claude/rvftm
while pgrep -f streamA.sh >/dev/null; do sleep 60; done
R=results/tm_compare.csv
for ds in carbon brainmri intel6 eurosat malaria crack gtsrb; do
  for v in raw res; do python3 src/tm_run.py work/${ds}_F32k5p4L3/$v vanilla 100 25 10 15 1 ${ds}_$v $R; done
done
