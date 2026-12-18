#!/bin/bash
cd /home/claude/rvftm
for v in raw res hyb; do python3 src/fptm_run.py work/wos11967_esn300/$v wos100 30 1 wos11967_${v}_esn300 results/wos11967.csv; done
python3 src/baselines.py work/wos11967_esn300 wos11967_esn300 results/wos11967_baselines.csv
python3 src/prep_text.py data/wos46985.pkl work/wos46985_esn300 esn 300 3 10000 1
for v in raw res hyb; do python3 src/fptm_run.py work/wos46985_esn300/$v wos100 15 1 wos46985_${v}_esn300 results/wos46985.csv; done
python3 src/baselines.py work/alerce_N1000 alerce_N1000 results/alerce_baselines.csv
python3 src/baselines.py work/wos46985_esn300 wos46985_esn300 results/wos46985_baselines.csv
python3 src/prep_text.py data/wos11967.pkl work/wos11967_rp2000 rproj 2000 2 10000 1
for v in res hyb; do python3 src/fptm_run.py work/wos11967_rp2000/$v wos100 30 1 wos11967_${v}_rp2000 results/wos11967.csv; done
