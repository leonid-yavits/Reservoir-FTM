"""LogReg on reservoir bits at extra C values with up to 5000 iterations; records convergence."""
import sys, os, csv, time, warnings, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from baselines import load_bits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.exceptions import ConvergenceWarning
wd, tag, out = sys.argv[1:4]; Cs = [float(c) for c in sys.argv[4].split(',')]
z = np.load(f'{wd}/states.npz'); Y = {s: z[f'y_{s}'] for s in ('train', 'val', 'test')}
B = {s: load_bits(f'{wd}/res', s)[0] for s in Y}
for C in Cs:
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always', ConvergenceWarning)
        t0 = time.time(); m = LogisticRegression(C=C, max_iter=5000).fit(B['train'], Y['train']); tt = time.time() - t0
    conv = int(not any(issubclass(x.category, ConvergenceWarning) for x in w)); p = m.predict(B['test'])
    row = dict(tag=tag, readout='logreg_bits', param=C, val_acc=round(accuracy_score(Y['val'], m.predict(B['val'])), 5),
               test_acc=round(accuracy_score(Y['test'], p), 5), test_macroF1=round(f1_score(Y['test'], p, average='macro'), 5),
               fit_s=round(tt, 1), d=B['train'].shape[1], converged=conv)
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(row)); new and wr.writeheader(); wr.writerow(row)
    print(row, flush=True)
