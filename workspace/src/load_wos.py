"""WoS (Kowsari et al. 2017) to pickle; label = Y (fine label); fixed 80/20 random split, seed 0."""
import sys, os, pickle, numpy as np
name = sys.argv[1]; d = os.path.join(os.path.dirname(__file__), '..', 'data/ext/wos', name)
X = open(os.path.join(d, 'X.txt'), encoding='utf-8', errors='ignore').read().splitlines()
y = np.array([int(l) for l in open(os.path.join(d, 'Y.txt')).read().split()])
assert len(X) == len(y), (len(X), len(y))
# dedup exact duplicate abstracts before splitting (leakage control)
seen, keep = set(), []
for i, t in enumerate(X):
    if t not in seen: seen.add(t); keep.append(i)
X = [X[i] for i in keep]; y = y[keep]
rng = np.random.default_rng(0); idx = rng.permutation(len(y)); nt = int(0.2 * len(y))
te, tr = idx[:nt], idx[nt:]
pickle.dump({'docs_train': [X[i] for i in tr], 'y_train': y[tr], 'docs_test': [X[i] for i in te], 'y_test': y[te]},
            open(os.path.join(os.path.dirname(__file__), '..', 'data', name.lower() + '.pkl'), 'wb'))
print(name, 'n=', len(y), 'dups_removed=', len(open(os.path.join(d, 'Y.txt')).read().split()) - len(y), 'classes=', len(set(y)))
