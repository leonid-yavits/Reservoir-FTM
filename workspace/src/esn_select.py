"""Screen ImageESN configurations on the Fashion-MNIST validation split with a ridge readout on the states."""
import sys, os, itertools, json, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import ImageESN
from prep_images import load, split_val
xtr, ytr, _, _ = load('fmnist'); xtr = xtr.astype(np.float32) / 255
itr, iva = split_val(ytr, 0.1, 0)
Xtr, Xva, ytr_, yva = xtr[itr], xtr[iva], ytr[itr], ytr[iva]
K = 10; Y = np.eye(K)[ytr_]
out = open(os.path.join(os.path.dirname(__file__), '..', 'results', 'esn_select.csv'), 'a')
for top, rho, leak, ins in itertools.product(['random', 'cycle'], [0.5, 0.9], [0.3, 0.7], [0.25, 0.5, 1.0]):
    t0 = time.time()
    e = ImageESN(100, rho, leak, ins, 4, ('col', 'row'), top, seed=1)
    A = e.transform(Xtr); B = e.transform(Xva)
    mu, sd = A.mean(0), A.std(0) + 1e-6; A = (A - mu) / sd; B = (B - mu) / sd
    A1 = np.hstack([A, np.ones((len(A), 1))]); B1 = np.hstack([B, np.ones((len(B), 1))])
    G = A1.T @ A1; R = A1.T @ Y; best = 0
    for lam in [1e-1, 1, 10, 100, 1000]:
        Wt = np.linalg.solve(G + lam * np.eye(G.shape[0]), R)
        best = max(best, ((B1 @ Wt).argmax(1) == yva).mean())
    line = f'{top},{rho},{leak},{ins},{A.shape[1]},{best:.4f},{time.time()-t0:.1f}'
    print(line, flush=True); out.write(line + '\n'); out.flush()
