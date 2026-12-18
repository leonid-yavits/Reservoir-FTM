"""Logistic regression on the hybrid (pixel + reservoir) bits or, with a 4th argument "res", on the reservoir bits,
C selected on validation, with edge extension. max_iter from $LR_ITER (default 300).
Usage: lin_hyb.py <workdir> <tag> <results_csv> [hyb|res]"""
import sys, os, csv, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from baselines import load_bits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
wd, tag, out = sys.argv[1:4]; part = sys.argv[4] if len(sys.argv) > 4 else 'hyb'; IT = int(os.environ.get('LR_ITER', '300'))
X, Y = {}, {}
for s in ('train', 'val', 'test'): X[s], Y[s] = load_bits(f'{wd}/{part}', s)
res = {}
def fit(c):
    t0 = time.time(); m = LogisticRegression(C=c, max_iter=IT).fit(X['train'], Y['train']); tt = time.time() - t0
    res[c] = (accuracy_score(Y['val'], m.predict(X['val'])), m, tt); return res[c][0]
grid = [0.001, 0.01, 0.1, 1.0]
for c in grid: fit(c)
for side in (0, 1):  # extend at an edge, one decade at a time, up to three, while validation improves
    best = max(res, key=lambda c: (res[c][0], -grid.index(c) if c in grid else 0))
    if best != (grid[0] if side == 0 else grid[-1]): continue
    c = best
    for _ in range(3):
        c = c / 10 if side == 0 else c * 10
        if fit(c) <= res[c / 10 if side == 1 else c * 10][0]: break
c = max(res, key=lambda c: res[c][0]); va, m, tt = res[c]; p = m.predict(X['test'])
row = dict(tag=tag, readout=f'logreg_{part}_it{IT}', param=c, val_acc=round(va, 5), test_acc=round(accuracy_score(Y['test'], p), 5),
           test_macroF1=round(f1_score(Y['test'], p, average='macro'), 5), fit_s=round(tt, 1), d=X['train'].shape[1])
new = not os.path.exists(out)
with open(out, 'a', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
print(row, flush=True)
