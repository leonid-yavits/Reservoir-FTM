#!/bin/bash
# One-time setup. Needs Python 3.10+, a CUDA toolkit matching the driver, and internet access.
set -e
cd "$(dirname "$0")"
# Reference FPTM implementation (MIT license), pinned to the commit used in the paper
if [ ! -d fptm_ref ]; then
  git clone https://github.com/BooBSD/FuzzyPatternTM.git fptm_ref
  git -C fptm_ref checkout e25a51e1ad6778f503f8725b9d98b60b4904e68b
fi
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
