#!/bin/bash
# 15-epoch CoTM_R on the 10 datasets not covered by budget_check.sh (FGCS round 12 fix).
cd /home/claude/rvftm
R=results/budget_check.csv
for ds in cub200 animals6 intel6 malaria eurosat fer2013 gtsrb plantvillage fmnist fruits360; do
  E=15; [ $ds = fruits360 ] && E=8
  grep -q "^BCC_${ds}," $R 2>/dev/null || python3 src/tm_run2.py work/${ds}_F32k5p4L3/res coalesced 2000 2000 10 $E 1 BCC_${ds} $R
done
echo COTM15DONE
