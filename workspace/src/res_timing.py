"""Reservoir pass time per image (LocalESN, paper configuration), measured alone on 2000 images per image shape."""
import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import LocalESN
out = {}
for name, shape in (('28x28x1', (2000, 28, 28, 1)), ('32x32x3', (2000, 32, 32, 3))):
    X = np.random.default_rng(0).random(shape, dtype=np.float32)
    e = LocalESN(32, 5, 4, 0.9, 0.3, 4.0, seed=1); e.transform(X[:200])
    ts = []
    for _ in range(3):
        t0 = time.time(); e.transform(X); ts.append(time.time() - t0)
    out[name] = 1e3 * min(ts) / shape[0]
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'results', 'res_timing.json'), 'w'))
print(out)
