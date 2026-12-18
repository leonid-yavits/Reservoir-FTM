#!/bin/bash
# Consolidated stream B: FPTM/RvFTM + baselines on remaining sets, then Coalesced TM (5 epochs) on all 20 sets.
cd /home/claude/rvftm
while pgrep -f "fptm_run.py work/cub200_F32k5p4L3/raw" >/dev/null; do sleep 30; done
for v in res hyb; do python3 src/fptm_run.py work/cub200_F32k5p4L3/$v c100 15 1 cub200_${v}_F32k5p4L3 results/fptm_newimg.csv; done
python3 src/baselines.py work/cub200_F32k5p4L3 cub200_F32k5p4L3 results/baselines_newimg.csv
for ds in weather carbon ham10000 brainmri intel6 eurosat malaria fer2013 crack gtsrb; do
  for v in raw res hyb; do python3 src/fptm_run.py work/${ds}_F32k5p4L3/$v c100 15 1 ${ds}_${v}_F32k5p4L3 results/fptm_newimg.csv; done
  python3 src/baselines.py work/${ds}_F32k5p4L3 ${ds}_F32k5p4L3 results/baselines_newimg.csv
done
for ds in weather carbon mtile signdigits facemask pavements ham10000 pets brainmri animals6 cub200 intel6 eurosat malaria fer2013 crack gtsrb fmnist plantvillage fruits360; do
  for v in raw res; do python3 src/tm_run.py work/${ds}_F32k5p4L3/$v coalesced 2000 2000 10 5 1 ${ds}_$v results/tm_compare.csv; done
done
