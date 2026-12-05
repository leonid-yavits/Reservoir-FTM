"""Classical readouts on the same reservoir states / bits (Ablation B and controls).
Usage: baselines.py <workdir> <tag> <results_csv> [--mlp]
Uses train for fitting, val for selecting the regularizer, reports test at the val-best setting.
"""
import sys, os, csv, time, numpy as np
from sklearn.linear_model import RidgeClassifier, LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, f1_score

def load_bits(d, s):
    n, dd = map(int, open(f'{d}/{s}.hdr').read().split())
    x = np.fromfile(f'{d}/{s}.xbin', np.uint8).reshape(n, -1)
    X = np.unpackbits(x, axis=1, bitorder='little')[:, :dd].astype(np.float32)
    return X, np.fromfile(f'{d}/{s}.ybin', np.int16)

def evaluate(name, make, grid, X, Y, out, tag):
    best = None
    for g in grid:
        t0 = time.time(); m = make(g).fit(X['train'], Y['train']); tt = time.time() - t0
        va = accuracy_score(Y['val'], m.predict(X['val']))
        if best is None or va > best[0]: best = (va, g, m, tt)
    va, g, m, tt = best; p = m.predict(X['test'])
    row = dict(tag=tag, readout=name, param=g, val_acc=round(va, 5), test_acc=round(accuracy_score(Y['test'], p), 5),
               test_macroF1=round(f1_score(Y['test'], p, average='macro'), 5), fit_s=round(tt, 1), d=X['train'].shape[1])
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)

if __name__ == '__main__':
    wd, tag, out = sys.argv[1], sys.argv[2], sys.argv[3]; mlp = '--mlp' in sys.argv
    z = np.load(f'{wd}/states.npz'); S = {s: z[f'R_{s}'] for s in ('train', 'val', 'test')}; Y = {s: z[f'y_{s}'] for s in S}
    sc = StandardScaler().fit(S['train']); Sz = {s: sc.transform(S[s]) for s in S}
    evaluate('ridge_states', lambda a: RidgeClassifier(alpha=a), [0.1, 1, 10, 100, 1000], Sz, Y, out, tag)
    B = {s: load_bits(f'{wd}/res', s)[0] for s in S}
    evaluate('ridge_bits', lambda a: RidgeClassifier(alpha=a), [0.1, 1, 10, 100, 1000], B, Y, out, tag)
    evaluate('logreg_bits', lambda c: LogisticRegression(C=c, max_iter=300), [0.01, 0.1, 1], B, Y, out, tag)
    if mlp:
        evaluate('mlp_states', lambda h: MLPClassifier((h,), early_stopping=True, max_iter=60, random_state=0), [256, 1024], Sz, Y, out, tag)
