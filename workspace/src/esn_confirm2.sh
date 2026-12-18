#!/bin/bash
cd /home/claude/rvftm
R=results/esn_confirm.csv
for c in "local 0.9 0.3 6.0 32 4" "local 0.9 0.3 4.0 32 4" "local 0.99 0.3 4.0 32 4"; do
 set -- $c; tag=fmnist_esn_${1}_r$2_a$3_i$4_N$5_w$6; W=work/ESNC_$tag
 grep -q "^$tag," $R 2>/dev/null && continue
 [ -f $W/res/test.hdr ] || RAW_T=0,0.25,0.5,0.75 python3 src/prep_esn.py fmnist $W $5 $2 $3 $4 $6 $1 3 1 || exit 1
 python3 src/fptm_run.py $W/res c200 15 1 $tag $R
done
echo CONFIRMDONE
