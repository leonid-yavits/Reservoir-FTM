#!/bin/bash
# Build pixel, reservoir and hybrid bit sets for every dataset and seed (runs on CPU, a few minutes per dataset).
cd "$(dirname "$0")"; source config.sh
job() {
  ds=$1; s=$2; W=$WORK/${ds}_s${s}
  [ -f $W/hyb/test.hdr ] && exit 0
  RT=0.33,0.66; [ $ds = fmnist ] && RT=0,0.25,0.5,0.75
  RAW_T=$RT python3 src/prep_esn.py $ds $W $RES_N $RES_RHO $RES_LEAK $RES_INSCALE $RES_POOL local $RES_LEVELS $s > $LOGDIR/prep_${ds}_s${s}.log 2>&1 && echo "prepared $ds seed $s"
}
export -f job
for s in $SEEDS; do for ds in $DATASETS; do echo "$ds $s"; done; done | xargs -P ${PREP_JOBS:-4} -n 2 bash -c 'job "$0" "$1"'
echo PREP_DONE
