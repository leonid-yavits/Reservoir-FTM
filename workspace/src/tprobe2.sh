#!/bin/bash
cd /home/claude/rvftm
d=work/fmnist_F32k5p4L3/raw
python3 src/tm_run.py $d coalesced 2000 500 10 3 1 tprobe_fm_raw_T500 results/tprobe.csv
python3 src/tm_run.py $d coalesced 2000 2000 10 3 1 tprobe_fm_raw_T2000 results/tprobe.csv
