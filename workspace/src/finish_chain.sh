#!/bin/bash
cd /home/claude/rvftm
while pgrep -f "src/resume.py B" >/dev/null; do sleep 60; done
python3 src/resume.py A
python3 src/resume.py B
