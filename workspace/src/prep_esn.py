"""Prepare raw / ESN reservoir / hybrid boolean datasets for image sets.
Usage: prep_esn.py <dataset> <outroot> <N> <rho> <leak> <in_scale> <win> <topology> <levels> <seed>
"""
import sys, os, numpy as np, json, time
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import ImageESN, LocalESN, make_booleanizer
from io_bits import write_split
from prep_images import load, split_val

RAW_T = tuple(float(v) for v in os.environ.get('RAW_T', '0.33,0.66').split(','))
if __name__ == '__main__':
    ds, outroot = sys.argv[1], sys.argv[2]
    N, rho, leak, ins, win, top, levels, seed = int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), sys.argv[8], int(sys.argv[9]), int(sys.argv[10])
    xtr, ytr, xte, yte = load(ds)
    xtr = xtr.astype(np.float32) / 255; xte = xte.astype(np.float32) / 255
    itr, iva = split_val(ytr, 0.1, 0)
    X = {'train': xtr[itr], 'val': xtr[iva], 'test': xte}; Y = {'train': ytr[itr], 'val': ytr[iva], 'test': yte}
    t0 = time.time()
    res = LocalESN(N, 5, win, rho, leak, ins, seed=seed) if top == 'local' else ImageESN(N, rho, leak, ins, win, ('col', 'row'), top, seed=seed)
    R = {s: res.transform(X[s]) for s in X}
    t_res = time.time() - t0
    bz = make_booleanizer('thermo', levels).fit(R['train'])
    Rb = {s: bz.transform(R[s]) for s in X}
    names = ['res', 'hyb'] if os.environ.get('NO_RAW') else ['raw', 'res', 'hyb']
    raw = {s: np.concatenate([X[s].reshape(len(X[s]), -1) > t for t in RAW_T], 1) for s in X} if names != ['res'] else None
    for name in names:
        D = raw if name == 'raw' else Rb if name == 'res' else {s: np.concatenate([raw[s], Rb[s]], 1) for s in X}
        for s in X:
            write_split(os.path.join(outroot, name), s, D[s], Y[s])
    np.savez_compressed(os.path.join(outroot, 'states.npz'), **{f'R_{s}': R[s] for s in X}, **{f'y_{s}': Y[s] for s in X})
    json.dump({'ds': ds, 'reservoir': type(res).__name__, 'N': N, 'rho': rho, 'leak': leak, 'in_scale': ins, 'win': win,
               'topology': top, 'levels': levels, 'seed': seed, 'reservoir_s': t_res, **res.n_params(),
               'states': int(R['train'].shape[1]), 'bits_res': int(Rb['train'].shape[1])},
              open(os.path.join(outroot, 'meta.json'), 'w'))
    print(open(os.path.join(outroot, 'meta.json')).read())
