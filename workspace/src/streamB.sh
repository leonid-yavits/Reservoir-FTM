#!/bin/bash
# Stream B: FPTM (raw/res/hyb) on the new image sets, then coalesced TM on all image sets (raw + reservoir bits).
cd /home/claude/rvftm
for ds in mtile signdigits facemask pavements pets animals6 cub200; do
  for v in raw res hyb; do python3 src/fptm_run.py work/${ds}_F32k5p4L3/$v c100 15 1 ${ds}_${v}_F32k5p4L3 results/fptm_newimg.csv; done
  python3 src/baselines.py work/${ds}_F32k5p4L3 ${ds}_F32k5p4L3 results/baselines_newimg.csv
done
R=results/tm_compare.csv
run_c(){ python3 src/tm_run.py work/$1/$2 coalesced 2000 $3 10 $4 1 ${1%%_*}_$2 $R; }
for ds in mtile signdigits facemask pavements pets animals6 cub200; do run_c ${ds}_F32k5p4L3 raw 2000 10; run_c ${ds}_F32k5p4L3 res 2000 10; done
run_c fmnist_F32k5p4L3 raw 2000 10; run_c fmnist_F32k5p4L3 res 2000 10
run_c plantvillage_F32k5p4L3 raw 2000 10; run_c plantvillage_F32k5p4L3 res 2000 10
run_c fruits360_F32k5p4L3 raw 2000 8; run_c fruits360_F32k5p4L3 res 2000 8
