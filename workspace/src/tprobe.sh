#!/bin/bash
cd /home/claude/rvftm
d=work/fmnist_F32k5p4L3/raw
python3 src/tm_run.py $d vanilla 200 50 10 4 1 tprobe_fm_raw_T50 results/tprobe.csv
python3 src/tm_run.py $d vanilla 200 200 10 4 1 tprobe_fm_raw_T200 results/tprobe.csv
