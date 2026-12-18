#!/bin/bash
# Build Overleaf-ready zip and final outputs
set -e
cd /home/claude/rvftm/paper
rm -rf /tmp/ovl && mkdir -p /tmp/ovl/figs
cp main.tex supplementary.tex highlights.tex references.bib elsarticle.cls elsarticle-num.bst /tmp/ovl/
cp figs/fig_gain.pdf figs/fig_mem_acc.pdf figs/fig_fmnist_sweep.pdf /tmp/ovl/figs/
cd /tmp/ovl && zip -qr "/mnt/user-data/outputs/RvFTM paper Overleaf.zip" . && cd -
cp main.pdf "/mnt/user-data/outputs/RvFTM paper.pdf"
cp supplementary.pdf "/mnt/user-data/outputs/RvFTM paper supplementary.pdf"
cp highlights.pdf "/mnt/user-data/outputs/RvFTM highlights.pdf"
cp reference_verification.md "/mnt/user-data/outputs/RvFTM reference verification.md"
ls -la /mnt/user-data/outputs | grep -i "paper\|verification"
