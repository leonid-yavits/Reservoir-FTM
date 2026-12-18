#!/bin/bash
cd /home/claude/rvftm
# 1) extended grids on the 20 image sets
for ds in fmnist plantvillage fruits360 mtile facemask weather carbon brainmri signdigits ham10000 pavements crack malaria animals6 intel6 eurosat gtsrb fer2013 pets cub200; do
  grep -q "^${ds}_F32k5p4L3,logreg_bits" results/gridext.csv 2>/dev/null && continue
  python3 src/gridext.py work/${ds}_F32k5p4L3 ${ds}_F32k5p4L3 results/gridext.csv
done
echo GRID_DONE
# 2) linear readouts on reservoir seeds 2 and 3 (10 seed-study sets)
for ds in mtile facemask weather carbon brainmri signdigits ham10000 pavements crack malaria; do
 for s in 2 3; do
  grep -q "^MS_${ds}_rs${s},logreg_bits" results/multiseed_lin.csv 2>/dev/null && continue
  W=work/MS_${ds}_rs${s}
  RAW_T=0.33,0.66 python3 src/prep_images.py $ds $W 32 5 4 3 $s >/dev/null
  python3 src/baselines.py $W MS_${ds}_rs${s} results/multiseed_lin.csv
  rm -f $W/*/train.xbin $W/states.npz
 done
done
echo SEEDLIN_DONE
# 3) Fashion-MNIST FPTM family reruns for predictions (macro-F1)
python3 src/fptm_run.py work/fmnist_F16k3p4L3/raw c200 15 1 fmnist_raw results/fmnist_f1rerun.csv
python3 src/fptm_run.py work/fmnist_F32k5p4L3/res c200 15 1 fmnist_res_F32k5p4L3 results/fmnist_f1rerun.csv
python3 src/fptm_run.py work/fmnist_F32k5p4L3/hyb c200 15 1 fmnist_hyb_F32k5p4L3 results/fmnist_f1rerun.csv
echo ALLDONE
