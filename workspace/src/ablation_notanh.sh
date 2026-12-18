#!/bin/bash
# ABLATION (no-tanh): linear conv reservoir -> threshold booleanization -> FPTM. Kept separate from the main results.
cd /home/claude/rvftm
R=results/ABLATION_NOTANH_fptm.csv
export NONLIN=linear
run(){ ds=$1; cfg=$2; ep=$3; rt=$4; d=work/ABL_NOTANH_${ds}_F32k5p4L3
  [ -f $d/meta.json ] || RAW_T=$rt python3 src/prep_images.py $ds $d 32 5 4 3 1 > /dev/null
  for v in $5; do python3 src/fptm_run.py $d/$v $cfg $ep 1 ABL_NOTANH_${ds}_$v $R; done; }
# Pass 1: reservoir-only bits on all sets
run fmnist c200 15 0,0.25,0.5,0.75 res
for ds in weather carbon mtile signdigits facemask pavements ham10000 brainmri animals6 intel6 eurosat malaria fer2013 crack gtsrb plantvillage; do run $ds c100 15 0.33,0.66 res; done
run fruits360 c100 8 0.33,0.66 res
# Pass 2: hybrid bits
run fmnist c200 15 0,0.25,0.5,0.75 hyb
for ds in weather carbon mtile signdigits facemask pavements ham10000 brainmri animals6 intel6 eurosat malaria fer2013 crack gtsrb plantvillage; do run $ds c100 15 0.33,0.66 hyb; done
run fruits360 c100 8 0.33,0.66 hyb
