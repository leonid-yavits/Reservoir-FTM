#!/bin/bash
# Main runs with the locally connected ESN reservoir (LocalESN), seed 1, all 20 datasets.
# Usage: esn_main.sh RHO LEAK INSCALE
cd /home/claude/rvftm
RHO=$1; LEAK=$2; INS=$3
RF=results/esn_fptm.csv; RB=results/esn_baselines.csv; RT=results/esn_tm.csv
for ds in weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360; do
  W=work/${ds}_LESN
  E=15; [ $ds = fruits360 ] && E=8
  cfg=c100; [ $ds = fmnist ] && cfg=c200
  RT_=0.33,0.66; [ $ds = fmnist ] && RT_=0,0.25,0.5,0.75
  [ -f $W/hyb/test.hdr ] || RAW_T=$RT_ NO_RAW=1 python3 src/prep_esn.py $ds $W 32 $RHO $LEAK $INS 4 local 3 1 || { echo PREPFAIL $ds; continue; }
  for v in res hyb; do
    grep -q "^E_${ds}_${v}," $RF 2>/dev/null || python3 src/fptm_run.py $W/$v $cfg $E 1 E_${ds}_${v} $RF
  done
  grep -q "^E_${ds},logreg_bits" $RB 2>/dev/null || python3 src/baselines.py $W E_${ds} $RB
  grep -q "^ETV_${ds}," $RT 2>/dev/null || python3 src/tm_run2.py $W/res vanilla 100 25 10 $E 1 ETV_${ds} $RT
  grep -q "^ETC_${ds}," $RT 2>/dev/null || python3 src/tm_run2.py $W/res coalesced 2000 2000 10 $E 1 ETC_${ds} $RT
done
echo ESNMAINDONE
