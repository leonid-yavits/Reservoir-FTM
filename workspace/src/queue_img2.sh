#!/bin/bash
cd /home/claude/rvftm
d=work/fruits360_F32k5p4L3
for v in raw res hyb; do python3 src/fptm_run.py $d/$v c100 8 1 fruits360_${v}_F32k5p4L3 results/fruits360.csv; done
python3 src/baselines.py $d fruits360_F32k5p4L3 results/fruits360_baselines.csv
