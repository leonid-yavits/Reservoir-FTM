#!/bin/bash
# Worker for 15-epoch CoTM_R reruns; claims datasets via mkdir locks so two workers can share the list.
cd /home/claude/rvftm
R=results/budget_check.csv
LIST="$1"
for ds in $LIST; do
  E=15; [ $ds = fruits360 ] && E=8
  grep -q "^BCC_${ds}," $R 2>/dev/null && continue
  mkdir logs/claim_cotm15_${ds} 2>/dev/null || continue
  python3 src/tm_run2.py work/${ds}_F32k5p4L3/res coalesced 2000 2000 10 $E 1 BCC_${ds} $R
done
echo WORKERDONE
