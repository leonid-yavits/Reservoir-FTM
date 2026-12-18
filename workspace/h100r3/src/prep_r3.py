"""Edge filter booleanization of the pixels (FPTM baseline requested by the reviewers).
Usage: prep_r3.py <dataset> <outroot> <variant> <raw_dir>
  edge    : fixed 3x3 Sobel x and Sobel y filters on every channel (valid convolution), 2x2 average pooling,
            3 level thermometer at per feature training quartiles (the code of the reservoir states)   -> edge
  edgehyb : edge bits concatenated with the pixel bits of round 1 (<raw_dir>, the input of the pixel FPTM) -> edgehyb
Splits are the round 1 splits (split_val(ytr, 0.1, 0)). The filters are fixed, so the bits do not depend on the seed.
"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import make_booleanizer
from io_bits import write_split
from prep_images import load, split_val

SX = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], np.float32) / 4
KER = (SX, SX.T)


def edge_features(X, chunk=4000):
    n, H, W, C = X.shape
    Ho, Wo = H - 2, W - 2; Hp, Wp = Ho // 2, Wo // 2
    out = np.empty((n, len(KER) * C * Hp * Wp), np.float32)
    for i in range(0, n, chunk):
        x = X[i:i + chunk]
        win = np.lib.stride_tricks.sliding_window_view(x, (3, 3), axis=(1, 2))  # (m, Ho, Wo, C, 3, 3)
        maps = [np.einsum('mhwcij,ij->mhwc', win, k) for k in KER]
        f = np.stack(maps, -1)[:, :2 * Hp, :2 * Wp]  # (m, Ho', Wo', C, 2)
        f = f.reshape(len(x), Hp, 2, Wp, 2, C, len(KER)).mean((2, 4))
        out[i:i + chunk] = f.reshape(len(x), -1)
    return out


def read_split(d, s):
    n, dim = map(int, open(os.path.join(d, s + '.hdr')).read().split())
    b = np.fromfile(os.path.join(d, s + '.xbin'), np.uint8).reshape(n, -1)
    return np.unpackbits(b, axis=1, count=dim, bitorder='little').astype(bool)


if __name__ == '__main__':
    ds, outroot, var, rawdir = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    t0 = time.time()
    xtr, ytr, xte, yte = load(ds)
    xtr = xtr.astype(np.float32) / 255; xte = xte.astype(np.float32) / 255
    itr, iva = split_val(ytr, 0.1, 0)
    X = {'train': xtr[itr], 'val': xtr[iva], 'test': xte}; Y = {'train': ytr[itr], 'val': ytr[iva], 'test': yte}
    E = {s: edge_features(X[s]) for s in X}
    bz = make_booleanizer('thermo', 3).fit(E['train'])
    B = {s: bz.transform(E[s]) for s in X}
    if var == 'edgehyb':
        for s in X:
            R = read_split(rawdir, s); assert len(R) == len(B[s]), 'raw bits do not match the split'
            B[s] = np.concatenate([R, B[s]], 1)
    for s in X: write_split(os.path.join(outroot, var), s, B[s], Y[s])
    meta = {'ds': ds, 'variant': var, 'edge_features': int(E['train'].shape[1]), 'bits': int(B['train'].shape[1]), 'prep_s': round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(outroot, 'meta.json'), 'w')); print(meta)
