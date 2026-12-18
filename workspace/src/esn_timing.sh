#!/bin/bash
# Timing pass: FPTM on pixel bits and RvFTM on reservoir bits, 3 epochs each, run back to back with no other job.
cd /home/claude/rvftm
while ! grep -q ESNEXTRADONE logs/esn_extra.out 2>/dev/null; do sleep 60; done
grep -q "^CR15_fruits360," results/cotm15_raw.csv || python3 src/tm_run2.py work/fruits360_F32k5p4L3/raw coalesced 2000 2000 10 8 1 CR15_fruits360 results/cotm15_raw.csv
R=results/esn_timing.csv
for ds in weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360; do
  cfg=c100; [ $ds = fmnist ] && cfg=c200
  grep -q "^TIME_${ds}_raw," $R 2>/dev/null || python3 src/fptm_run.py work/${ds}_F32k5p4L3/raw $cfg 3 1 TIME_${ds}_raw $R
  grep -q "^TIME_${ds}_res," $R 2>/dev/null || python3 src/fptm_run.py work/${ds}_LESN/res $cfg 3 1 TIME_${ds}_res $R
done
echo TIMINGDONE
