"""Extend linear readout grids by one decade beyond every edge selected on validation (up to 3 decades while the edge keeps winning)."""
import sys, os, csv, time, json, subprocess, numpy as np
sys.path.insert(0, '/home/claude/rvftm/h100/src')
from baselines import load_bits
from sklearn.linear_model import RidgeClassifier, LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score
H = '/home/claude/rvftm/results/h100'; OUT = f'{H}/linear_ext.csv'; WK = '/home/claude/rvftm/work'
cases = json.load(open(sys.argv[1]))
def wdir(ds, s):
    if s == 1: return f'{WK}/{ds}_LESN'
    for c in (f'{WK}/MSE_{ds}_rs{s}', f'{WK}/R15_{ds}_s{s}'):
        if os.path.exists(f'{c}/res/test.hdr') and os.path.exists(f'{c}/states.npz'): return c
    c = f'{WK}/R15_{ds}_s{s}'
    subprocess.run(f'cd /home/claude/rvftm/src && NO_RAW=1 python3 prep_esn.py {ds} {c} 32 0.9 0.3 4.0 4 local 3 {s}', shell=True, check=True)
    return c
def rec(tag, name, g, m, X, Y, tt):
    p = m.predict(X['test'])
    row = dict(tag=tag, readout=name, param=g, val_acc=round(accuracy_score(Y['val'], m.predict(X['val'])), 5),
               test_acc=round(accuracy_score(Y['test'], p), 5), test_macroF1=round(f1_score(Y['test'], p, average='macro'), 5), fit_s=round(tt, 1), d=X['train'].shape[1])
    new = not os.path.exists(OUT)
    with open(OUT, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True); return row['val_acc']
done = set()
if os.path.exists(OUT):
    done = {(r['tag'], r['readout'], float(r['param'])) for r in csv.DictReader(open(OUT))}
for ds, k, s, side, best_val, edge in cases:
    tag = f'L_{ds}_s{s}'; wd = wdir(ds, s)
    z = np.load(f'{wd}/states.npz'); S = {q: z[f'R_{q}'] for q in ('train', 'val', 'test')}; Y = {q: z[f'y_{q}'] for q in S}
    if k == 'ridge_states':
        sc = StandardScaler().fit(S['train']); X = {q: sc.transform(S[q]) for q in S}; make = lambda a: RidgeClassifier(alpha=a)
    else:
        X = {q: load_bits(f'{wd}/res', q)[0] for q in S}; make = lambda c: LogisticRegression(C=c, max_iter=300)
    g = edge
    for _ in range(3):
        g = g * 10 if side == 'hi' else g / 10
        if (tag, k, g) in done: break
        t0 = time.time(); m = make(g).fit(X['train'], Y['train']); va = rec(tag, k, g, m, X, Y, time.time() - t0)
        if va <= best_val: break
        best_val = va
