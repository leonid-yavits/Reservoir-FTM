#!/bin/bash
cd /home/claude/rvftm
# ALeRCE
python3 src/prep_alerce.py work/alerce_N1000 1000 3 1
for cfg in c200 c512; do for v in raw res hyb; do python3 src/fptm_run.py work/alerce_N1000/$v $cfg 30 1 alerce_${v}_N1000 results/alerce.csv; done; done
python3 src/baselines.py work/alerce_N1000 alerce_N1000 results/alerce_baselines.csv --mlp
# WoS-11967 then WoS-46985
for w in wos11967 wos46985; do
  python3 src/prep_text.py data/$w.pkl work/${w}_esn300 esn 300 3 10000 1
  for v in raw res hyb; do python3 src/fptm_run.py work/${w}_esn300/$v txt200 30 1 ${w}_${v}_esn300 results/$w.csv; done
  python3 src/baselines.py work/${w}_esn300 ${w}_esn300 results/${w}_baselines.csv
done
