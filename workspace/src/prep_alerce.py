"""ALeRCE (TreeTM prepared split): raw = TreeTM booleanization (1172 bits); reservoir = fixed random tanh projection of the 152 features."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import RandomProjectionReservoir, make_booleanizer
from io_bits import write_split
out, N, levels, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
z = np.load(os.path.join(os.path.dirname(__file__), '..', 'data/ext/TreeTM_datasets/alerce/prepared.npz'))
S = {'train': 'tr', 'val': 'va', 'test': 'te'}
F = {s: z['F' + k] for s, k in S.items()}; B = {s: z['B' + k].astype(bool) for s, k in S.items()}; Y = {s: z['y' + k] for s, k in S.items()}
# robust scaling fit on train only (heavy-tailed astronomical features)
lo, hi = np.percentile(F['train'], 1, axis=0), np.percentile(F['train'], 99, axis=0)
Fz = {s: np.clip((F[s] - lo) / (hi - lo + 1e-9), -0.5, 1.5).astype(np.float32) for s in S}
res = RandomProjectionReservoir(N, scale=2.0, seed=seed).fit(Fz['train'])
R = {s: res.transform(Fz[s]) for s in S}
bz = make_booleanizer('thermo', levels).fit(R['train']); Rb = {s: bz.transform(R[s]) for s in S}
for name, D in (('raw', B), ('res', Rb), ('hyb', {s: np.concatenate([B[s], Rb[s]], 1) for s in S})):
    for s in S: write_split(os.path.join(out, name), s, D[s], Y[s])
np.savez_compressed(os.path.join(out, 'states.npz'), **{f'R_{s}': R[s] for s in S}, **{f'y_{s}': Y[s] for s in S})
json.dump({'N': N, 'levels': levels, 'seed': seed, 'bits': {'raw': B['train'].shape[1], 'res': Rb['train'].shape[1]}}, open(os.path.join(out, 'meta.json'), 'w'))
print(open(os.path.join(out, 'meta.json')).read())
