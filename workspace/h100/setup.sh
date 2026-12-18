#!/bin/bash
# One-time setup on the H100 machine. Needs Python 3.10+, a CUDA toolkit matching the driver, and internet access.
set -e
cd "$(dirname "$0")"
python3 -m pip install --upgrade pip
python3 -m pip install numpy scipy scikit-learn pycuda "tmu==0.7.1"
# Julia (reference FPTM implementation uses only the Julia standard library)
if ! command -v julia >/dev/null; then
  curl -fsSL https://install.julialang.org | sh -s -- --yes
  echo "Open a new shell or run: source ~/.bashrc, so that julia is on the PATH"
fi
# Smoke test: CUDA visible to TMU
python3 - <<'P'
import numpy as np
from tmu.tsetlin_machine import TMClassifier
X = np.random.randint(0, 2, (2000, 64)).astype(np.uint32); y = (X[:, 0] ^ X[:, 1]).astype(np.uint32)
tm = TMClassifier(40, 20, 3.0, platform='CUDA'); tm.fit(X, y)
print('TMU CUDA OK, train accuracy', (tm.predict(X) == y).mean())
P
echo SETUP_OK
