"""GTSRB official training set -> npz, split 80/20 by physical track (no track in both splits)."""
import os, sys, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from load_imagefolder import load
root, size = sys.argv[1], int(sys.argv[2])
files, y, trk = [], [], []
for c in sorted(os.listdir(root)):
    for f in sorted(glob.glob(os.path.join(root, c, '*.ppm'))):
        files.append(f); y.append(int(c)); trk.append(f'{c}_{os.path.basename(f).split("_")[0]}')
y = np.array(y); trk = np.array(trk); rng = np.random.default_rng(0); te = np.zeros(len(y), bool)
for c in np.unique(y):
    ts = np.unique(trk[y == c]); sel = rng.choice(ts, max(1, len(ts) // 5), replace=False); te |= np.isin(trk, sel)
X = load(files, size)
np.savez(os.path.join(os.path.dirname(__file__), '..', 'data', 'gtsrb.npz'), xtr=X[~te], ytr=y[~te], xte=X[te], yte=y[te])
print('gtsrb', (~te).sum(), te.sum(), 'classes', len(np.unique(y)), 'tracks', len(np.unique(trk)))
