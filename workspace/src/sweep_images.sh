#!/bin/bash
# Stage 1: reservoir grid at roughly matched bit budget (~1.7k-3.5k bits), one FPTM config, val-selected.
ds=$1; E=${2:-15}; CFG=${3:-c200}
cd /home/claude/rvftm
R=results/${ds}_stage1.csv
for spec in "16 3 4 3" "32 3 4 3" "32 5 4 3" "64 5 6 3"; do
  set -- $spec; d=work/${ds}_F$1k$2p$3L$4
  [ -f $d/meta.json ] || python3 src/prep_images.py $ds $d $1 $2 $3 $4 1
  python3 src/fptm_run.py $d/res $CFG $E 1 ${ds}_res_F$1k$2p$3L$4 $R
done
