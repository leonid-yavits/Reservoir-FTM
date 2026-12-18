#!/bin/bash
# Extra seeds (reservoir seed = FPTM seed = s) for raw / res / hyb FPTM runs.
cd /home/claude/rvftm
R=results/multiseed_fptm.csv
for ds in mtile facemask weather carbon brainmri signdigits ham10000 pavements crack malaria fmnist animals6 intel6 eurosat plantvillage gtsrb fer2013; do
 for s in 2 3; do
  W=work/MS_${ds}_rs${s}
  if [ "$ds" = fmnist ]; then cfg=c200; else cfg=c100; fi
  done_n=$(grep -c "^MS_${ds}_.*_rs${s}," $R 2>/dev/null)
  [ "$done_n" = "3" ] && continue
  if [ ! -f $W/hyb/test.hdr ]; then
    if [ "$ds" = fmnist ]; then RAW_T=0,0.25,0.5,0.75 python3 src/prep_images.py $ds $W 32 5 4 3 $s; else RAW_T=0.33,0.66 python3 src/prep_images.py $ds $W 32 5 4 3 $s; fi
  fi
  for v in raw res hyb; do
    grep -q "^MS_${ds}_${v}_rs${s}," $R 2>/dev/null && continue
    python3 src/fptm_run.py $W/$v $cfg 15 $s MS_${ds}_${v}_rs${s} $R
  done
  rm -f $W/*/train.xbin $W/states.npz
 done
done
echo ALLDONE
