#!/bin/bash
cd /home/claude/rvftm
while pgrep -f sweep_images.sh >/dev/null; do sleep 20; done
R=results/fmnist_stage2.csv
python3 src/fptm_run.py work/fmnist_F16k3p4L3/raw c200 15 1 fmnist_raw $R
best=$(python3 -c "import csv;r=list(csv.DictReader(open('results/fmnist_stage1.csv')));b=max(r,key=lambda x:float(x['best_val']));print(b['tag'].replace('fmnist_res_',''))")
echo best=$best
for cfg in c20 c512; do
  for v in raw res hyb; do
    python3 src/fptm_run.py work/fmnist_$best/$v $cfg 30 1 fmnist_${v}_$best $R
  done
done
python3 src/fptm_run.py work/fmnist_$best/hyb c200 15 1 fmnist_hyb_$best $R
python3 src/baselines.py work/fmnist_$best fmnist_$best results/fmnist_baselines.csv --mlp
