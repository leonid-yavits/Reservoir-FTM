#!/bin/bash
# Pack the results (CSV files and per epoch logs) for transfer back.
cd "$(dirname "$0")"; source config.sh
tar czf rvftm_h100_results_E${EPOCHS}.tar.gz -C "$OUT" .
echo "wrote rvftm_h100_results_E${EPOCHS}.tar.gz"
