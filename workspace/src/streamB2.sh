#!/bin/bash
cd /home/claude/rvftm
while pgrep -f streamB.sh >/dev/null; do sleep 60; done
for ds in carbon brainmri intel6 eurosat malaria crack gtsrb; do
  for v in raw res hyb; do python3 src/fptm_run.py work/${ds}_F32k5p4L3/$v c100 15 1 ${ds}_${v}_F32k5p4L3 results/fptm_newimg.csv; done
  python3 src/baselines.py work/${ds}_F32k5p4L3 ${ds}_F32k5p4L3 results/baselines_newimg.csv
done
R=results/tm_compare.csv
for ds in carbon brainmri intel6 eurosat malaria crack gtsrb; do
  for v in raw res; do python3 src/tm_run.py work/${ds}_F32k5p4L3/$v coalesced 2000 2000 10 10 1 ${ds}_$v $R; done
done
