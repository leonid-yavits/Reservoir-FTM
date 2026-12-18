"""Fading memory of the LocalESN state (Sec. 3.1): drive the reservoir with the same image columns from the
zero state and from states drawn uniformly from (-1, 1), and report the distance of the two state trajectories,
divided by their initial distance, after 14 and 28 columns. 20 training images per dataset, reservoir seed 1."""
import sys, json, numpy as np
from reservoir import LocalESN
from prep_images import load

out = {}
for ds in ('eurosat', 'gtsrb', 'signdigits'):
    xtr, _, _, _ = load(ds)
    X = xtr[:20].astype(np.float32) / 255 - 0.5
    res = LocalESN(32, 5, 4, 0.9, 0.3, 4.0, seed=1); n, H, Wd, C = X.shape; res._init(H, C)
    F, k, a = res.F, res.k, res.leak; Hp, Wp = H - k + 1, Wd - k + 1
    cols = np.lib.stride_tricks.sliding_window_view(X, (k, k), axis=(1, 2)).transpose(0, 1, 2, 4, 5, 3).reshape(n, Hp, Wp, -1)
    U = res.in_scale * (cols @ res.Wf.reshape(F, -1).T) + res.b
    R0, R1, R2 = res.R
    rng = np.random.default_rng(0)
    h1 = np.zeros((n, Hp, F), np.float32); h2 = rng.uniform(-1, 1, (n, Hp, F)).astype(np.float32)
    d0 = np.linalg.norm((h1 - h2).reshape(n, -1), axis=1); r = {}
    for t in range(Wp):
        for h in (h1, h2):
            rec = h @ R1; rec[:, 1:] += h[:, :-1] @ R0; rec[:, :-1] += h[:, 1:] @ R2
            h[:] = (1 - a) * h + a * np.tanh(U[:, :, t] + rec)
        if t + 1 in (14, 28): r[t + 1] = float(np.mean(np.linalg.norm((h1 - h2).reshape(n, -1), axis=1) / d0))
    out[ds] = r; print(ds, r, flush=True)
out['mean'] = {c: float(np.mean([out[d][c] for d in ('eurosat', 'gtsrb', 'signdigits')])) for c in (14, 28)}
json.dump(out, open('../results/esn_convergence.json', 'w'), indent=1); print(out['mean'])
