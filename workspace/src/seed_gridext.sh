#!/bin/bash
cd /home/claude/rvftm
for ds in mtile facemask weather carbon brainmri signdigits ham10000 pavements crack malaria; do
 for s in 2 3; do
  grep -q "^MS_${ds}_rs${s},logreg_bits" results/multiseed_lin_gridext.csv 2>/dev/null && continue
  W=work/MS_${ds}_rs${s}
  RAW_T=0.33,0.66 python3 src/prep_images.py $ds $W 32 5 4 3 $s >/dev/null
  python3 src/gridext.py $W MS_${ds}_rs${s} results/multiseed_lin_gridext.csv
  rm -f $W/*/train.xbin $W/states.npz
 done
done
echo ALLDONE
