#!/bin/bash
cd /home/claude/rvftm
while ! grep -q FIXDONE logs/fix_fmnist.out 2>/dev/null; do sleep 60; done
python3 src/res_timing.py > logs/res_timing.out 2>&1
echo AFTERDONE >> logs/res_timing.out
