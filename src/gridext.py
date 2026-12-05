"""Extended regularization grids at the hit edges: LogReg C=0.001 on bits, Ridge alpha=0.01 on states."""
import sys, os, csv, time, warnings, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from baselines import load_bits
from sklearn.linear_model import RidgeClassifier, LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score
from sklearn.exceptions import ConvergenceWarning
wd, tag, out = sys.argv[1:4]
z = np.load(f'{wd}/states.npz'); S = {s: z[f'R_{s}'] for s in ('train', 'val', 'test')}; Y = {s: z[f'y_{s}'] for s in S}
def rec(name, g, m, X, tt, conv):
    p = m.predict(X['test'])
    row = dict(tag=tag, readout=name, param=g, val_acc=round(accuracy_score(Y['val'], m.predict(X['val'])), 5),
               test_acc=round(accuracy_score(Y['test'], p), 5), test_macroF1=round(f1_score(Y['test'], p, average='macro'), 5),
               fit_s=round(tt, 1), d=X['train'].shape[1], converged=conv)
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)
sc = StandardScaler().fit(S['train']); Sz = {s: sc.transform(S[s]) for s in S}
t0 = time.time(); m = RidgeClassifier(alpha=0.01).fit(Sz['train'], Y['train']); rec('ridge_states', 0.01, m, Sz, time.time() - t0, 1)
B = {s: load_bits(f'{wd}/res', s)[0] for s in S}
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter('always', ConvergenceWarning)
    t0 = time.time(); m = LogisticRegression(C=0.001, max_iter=300).fit(B['train'], Y['train']); tt = time.time() - t0
    conv = int(not any(issubclass(x.category, ConvergenceWarning) for x in w))
rec('logreg_bits', 0.001, m, B, tt, conv)
