#!/bin/bash
# Stream A: vanilla TM on all image sets (raw + reservoir bits), then FPTM on the new image sets.
cd /home/claude/rvftm
R=results/tm_compare.csv
run_v(){ python3 src/tm_run.py work/$1/$2 vanilla $3 $4 10 $5 1 ${1%%_*}_$2 $R; }
run_v fmnist_F32k5p4L3 raw 200 50 15;  run_v fmnist_F32k5p4L3 res 200 50 15
for ds in mtile signdigits facemask pavements pets animals6 cub200; do run_v ${ds}_F32k5p4L3 raw 100 25 15; run_v ${ds}_F32k5p4L3 res 100 25 15; done
run_v plantvillage_F32k5p4L3 raw 100 25 15; run_v plantvillage_F32k5p4L3 res 100 25 15
run_v fruits360_F32k5p4L3 raw 100 25 8; run_v fruits360_F32k5p4L3 res 100 25 8
