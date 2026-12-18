#!/bin/bash
# Follow-up runs with the LocalESN reservoir, started after esn_main.sh finishes.
cd /home/claude/rvftm
while ! grep -q ESNMAINDONE logs/esn_main.out 2>/dev/null; do sleep 60; done
RHO=0.9; LEAK=0.3; INS=4.0
# 0. full regularization grids of the paper: ridge alpha 0.01 and LogReg C 0.001, then one more decade at a selected edge
RB=results/esn_baselines.csv
for ds in weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360; do
  grep -q "^E_${ds},logreg_bits,0.001," $RB || python3 src/gridext.py work/${ds}_LESN E_${ds} $RB
  sel=$(python3 -c "
import csv
r=[x for x in csv.DictReader(open('$RB')) if x['tag']=='E_${ds}' and x['readout']=='logreg_bits']
b=max(r,key=lambda x:float(x['val_acc'])); print(b['param'])")
  if [ "$sel" = "0.001" ]; then grep -q "^E_${ds},logreg_bits,0.0001," $RB || python3 src/gridext2.py work/${ds}_LESN E_${ds} $RB 0.0001; fi
  if [ "$sel" = "1" ] || [ "$sel" = "1.0" ]; then grep -q "^E_${ds},logreg_bits,10.0," $RB || python3 src/gridext2.py work/${ds}_LESN E_${ds} $RB 10; fi
done
# 1. seeds 2 and 3 on the 10 smallest datasets (reservoir seed = FPTM seed = s)
RM=results/esn_multiseed_fptm.csv; RL=results/esn_multiseed_lin.csv
for ds in mtile facemask weather carbon brainmri signdigits ham10000 pavements crack malaria; do
 for s in 2 3; do
  W=work/MSE_${ds}_rs${s}
  [ -f $W/hyb/test.hdr ] || RAW_T=0.33,0.66 NO_RAW=1 python3 src/prep_esn.py $ds $W 32 $RHO $LEAK $INS 4 local 3 $s || continue
  for v in res hyb; do grep -q "^MSE_${ds}_${v}_rs${s}," $RM 2>/dev/null || python3 src/fptm_run.py $W/$v c100 15 $s MSE_${ds}_${v}_rs${s} $RM; done
  grep -q "^MSE_${ds}_rs${s},logreg_bits" $RL 2>/dev/null || python3 src/baselines.py $W MSE_${ds}_rs${s} $RL
  grep -q "^MSE_${ds}_rs${s},logreg_bits,0.001," $RL 2>/dev/null || python3 src/gridext.py $W MSE_${ds}_rs${s} $RL
  rm -f $W/*/train.xbin $W/states.npz
 done
done
# 2. Fashion-MNIST clause sweep (20 and 512 clauses per class, 30 epochs)
RS=results/esn_sweep.csv; W=work/fmnist_LESN
for cfg in c20 c512; do for v in res hyb; do
  grep -q "^ESW_fmnist_${v}_${cfg}," $RS 2>/dev/null || python3 src/fptm_run.py $W/$v $cfg 30 1 ESW_fmnist_${v}_${cfg} $RS
done; done
# 3. vanilla TM on the reservoir bits with twice the clauses per class
RT=results/esn_tm.csv
for ds in weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360; do
  E=15; [ $ds = fruits360 ] && E=8
  if [ $ds = fmnist ]; then C=400; T=100; else C=200; T=50; fi
  grep -q "^ETV2_${ds}," $RT 2>/dev/null || python3 src/tm_run2.py work/${ds}_LESN/res vanilla $C $T 10 $E 1 ETV2_${ds} $RT
done
echo ESNEXTRADONE
