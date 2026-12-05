"""Prepare raw / reservoir / hybrid boolean datasets for image sets.
Usage: prep_images.py <dataset> <outroot> <F> <k> <pool> <levels> <seed>
"""
import sys, os, gzip, numpy as np, json, time
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import ConvReservoir, make_booleanizer
from io_bits import write_split

DATA = os.path.join(os.path.dirname(__file__), '..', 'data')

def load(ds):
    if ds == 'fmnist':
        d = os.path.join(DATA, 'fmrepo', 'data', 'fashion')
        def img(f): return np.frombuffer(gzip.open(os.path.join(d, f)).read(), np.uint8, offset=16).reshape(-1, 28, 28, 1)
        def lab(f): return np.frombuffer(gzip.open(os.path.join(d, f)).read(), np.uint8, offset=8)
        return img('train-images-idx3-ubyte.gz'), lab('train-labels-idx1-ubyte.gz'), img('t10k-images-idx3-ubyte.gz'), lab('t10k-labels-idx1-ubyte.gz')
    z = np.load(os.path.join(DATA, ds + '.npz'))
    return z['xtr'], z['ytr'], z['xte'], z['yte']

def split_val(y, frac=0.1, seed=0):
    rng = np.random.default_rng(seed); idx = rng.permutation(len(y)); nv = int(len(y) * frac)
    return idx[nv:], idx[:nv]

RAW_T = tuple(float(v) for v in os.environ.get('RAW_T', '0,0.25,0.5,0.75').split(','))
if __name__ == '__main__':
    ds, outroot, F, k, pool, levels, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    xtr, ytr, xte, yte = load(ds)
    xtr = xtr.astype(np.float32) / 255; xte = xte.astype(np.float32) / 255
    itr, iva = split_val(ytr, 0.1, 0)
    X = {'train': xtr[itr], 'val': xtr[iva], 'test': xte}; Y = {'train': ytr[itr], 'val': ytr[iva], 'test': yte}
    t0 = time.time()
    # raw: fixed thresholds as in the reference FPTM image examples
    raw = {s: np.concatenate([X[s].reshape(len(X[s]), -1) > t for t in RAW_T], 1) for s in X}
    res = ConvReservoir(F, k, pool, seed=seed, nonlin=os.environ.get('NONLIN', 'tanh'))
    R = {s: res.transform(X[s]) for s in X}
    t_res = time.time() - t0
    bz = make_booleanizer('thermo', levels).fit(R['train'])
    Rb = {s: bz.transform(R[s]) for s in X}
    for name, D in (('raw', raw), ('res', Rb), ('hyb', {s: np.concatenate([raw[s], Rb[s]], 1) for s in X})):
        for s in X:
            write_split(os.path.join(outroot, name), s, D[s], Y[s])
    np.savez_compressed(os.path.join(outroot, 'states.npz'), **{f'R_{s}': R[s] for s in X}, **{f'y_{s}': Y[s] for s in X})
    json.dump({'ds': ds, 'F': F, 'k': k, 'pool': pool, 'levels': levels, 'seed': seed, 'reservoir_s': t_res,
               'bits': {n: int(D.shape[1]) for n, D in (('raw', raw['train']), ('res', Rb['train']))}},
              open(os.path.join(outroot, 'meta.json'), 'w'))
    print(open(os.path.join(outroot, 'meta.json')).read())
