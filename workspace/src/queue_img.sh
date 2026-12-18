#!/bin/bash
cd /home/claude/rvftm
export RAW_T=0.33,0.66
for ds in plantvillage fruits360; do
  d=work/${ds}_F32k5p4L3
  [ -f $d/meta.json ] || python3 src/prep_images.py $ds $d 32 5 4 3 1
  for v in raw res hyb; do python3 src/fptm_run.py $d/$v c100 15 1 ${ds}_${v}_F32k5p4L3 results/$ds.csv; done
  python3 src/baselines.py $d ${ds}_F32k5p4L3 results/${ds}_baselines.csv
done
