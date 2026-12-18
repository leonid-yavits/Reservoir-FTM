"""Prepare ablation and control bit sets for the second round of experiments.
Usage: prep_r2.py <dataset> <outroot> <variant> <seed>
Variants (reservoir F=32, k=5, p=4, g=4, 3 level thermometer, same seed and filters as the paper):
  norec : recurrent weights removed (rho=0), leak a=0.3 kept            -> res
  nomem : recurrent weights removed (rho=0) and a=1 (no state memory)   -> res
  q8    : paper reservoir (rho=0.9, a=0.3) with 8 bit filter weights, recurrent weights and biases
          (symmetric per tensor) and 8 bit thresholds (grid of 1/127 on [-1, 1])  -> res
  raw3  : pixels only, 3 level thermometer at 0.25, 0.5, 0.75           -> raw
  rawq  : pixels only, 3 level thermometer at per pixel training quartiles (the code of the reservoir states) -> raw
"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import LocalESN, make_booleanizer
from io_bits import write_split
from prep_images import load, split_val


def q8(w):
    s = float(np.abs(w).max()) / 127 or 1.0
    return (np.round(w / s) * s).astype(np.float32)


class LocalESNq8(LocalESN):
    def _init(self, H, C):
        super()._init(H, C)
        self.Wf, self.R, self.b = q8(self.Wf), q8(self.R), q8(self.b)


if __name__ == '__main__':
    ds, outroot, var, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    xtr, ytr, xte, yte = load(ds)
    xtr = xtr.astype(np.float32) / 255; xte = xte.astype(np.float32) / 255
    itr, iva = split_val(ytr, 0.1, 0)
    X = {'train': xtr[itr], 'val': xtr[iva], 'test': xte}; Y = {'train': ytr[itr], 'val': ytr[iva], 'test': yte}
    meta = {'ds': ds, 'variant': var, 'seed': seed}
    if var == 'rawq':
        P = {s: X[s].reshape(len(X[s]), -1) for s in X}; bz = make_booleanizer('thermo', 3).fit(P['train'])
        for s in X: write_split(os.path.join(outroot, 'raw'), s, bz.transform(P[s]), Y[s])
    elif var == 'raw3':
        for s in X:
            write_split(os.path.join(outroot, 'raw'), s, np.concatenate([X[s].reshape(len(X[s]), -1) > t for t in (0.25, 0.5, 0.75)], 1), Y[s])
    else:
        rho, leak = {'norec': (0.0, 0.3), 'nomem': (0.0, 1.0), 'q8': (0.9, 0.3)}[var]
        t0 = time.time()
        res = (LocalESNq8 if var == 'q8' else LocalESN)(32, 5, 4, rho, leak, 4.0, seed=seed)
        R = {s: res.transform(X[s]) for s in X}
        bz = make_booleanizer('thermo', 3).fit(R['train'])
        if var == 'q8': bz.th = (np.round(bz.th * 127) / 127).astype(np.float32)
        for s in X: write_split(os.path.join(outroot, 'res'), s, bz.transform(R[s]), Y[s])
        np.savez_compressed(os.path.join(outroot, 'states.npz'), **{f'R_{s}': R[s] for s in X}, **{f'y_{s}': Y[s] for s in X})
        meta.update(rho=rho, leak=leak, reservoir_s=time.time() - t0, **res.n_params())
    json.dump(meta, open(os.path.join(outroot, 'meta.json'), 'w')); print(meta)
