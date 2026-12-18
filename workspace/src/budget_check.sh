#!/bin/bash
# Wait for multiseed to finish malaria, stop it, then run budget-matched TM_R and 15-epoch CoTM_R with literal counts.
cd /home/claude/rvftm
R=results/budget_check.csv
while ! grep -q "^MS_malaria_hyb_rs3," results/multiseed_fptm.csv 2>/dev/null; do sleep 30; done
pkill -f multiseed.sh; sleep 2; pkill -f "prep_images.py" ; pkill -f "run_fptm.jl"; sleep 2
SMALL="mtile weather carbon signdigits facemask ham10000 brainmri pavements pets crack"
BIG="cub200 animals6 intel6 malaria eurosat gtsrb fer2013 plantvillage fruits360 fmnist"
for ds in $SMALL; do
  grep -q "^BCV_${ds}," $R 2>/dev/null || python3 src/tm_run2.py work/${ds}_F32k5p4L3/res vanilla 200 50 10 15 1 BCV_${ds} $R
  grep -q "^BCC_${ds}," $R 2>/dev/null || python3 src/tm_run2.py work/${ds}_F32k5p4L3/res coalesced 2000 2000 10 15 1 BCC_${ds} $R
done
for ds in $BIG; do
  E=15; [ $ds = fruits360 ] && E=8
  if [ $ds = fmnist ]; then C=400; T=100; else C=200; T=50; fi
  grep -q "^BCV_${ds}," $R 2>/dev/null || python3 src/tm_run2.py work/${ds}_F32k5p4L3/res vanilla $C $T 10 $E 1 BCV_${ds} $R
done
echo BCDONE
