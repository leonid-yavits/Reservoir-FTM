#!/bin/bash
# CoTM on pixel bits, 15 epochs (8 on Fruits-360, as the FPTM models), all 20 datasets
cd /home/claude/rvftm
R=results/cotm15_raw.csv
for ds in weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360; do
  E=15; [ $ds = fruits360 ] && E=8
  grep -q "^CR15_${ds}," $R 2>/dev/null || python3 src/tm_run2.py work/${ds}_F32k5p4L3/raw coalesced 2000 2000 10 $E 1 CR15_${ds} $R
done
echo COTMRAWDONE
