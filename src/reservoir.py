"""Fixed (untrained) convolutional reservoir and thermometer booleanization for RvFTM.

All reservoirs are random and never trained. Every fit-on-data step
(booleanization thresholds, scaling) is fit on the training split only.
"""
import numpy as np


# ---------------------------------------------------------------- booleanization
class Thermometer:
    """Per-feature thermometer code with quantile thresholds fit on training data."""

    def __init__(self, levels=3):
        self.levels = levels

    def fit(self, X):
        qs = np.linspace(0, 1, self.levels + 2)[1:-1]
        self.th = np.quantile(X, qs, axis=0).astype(np.float32)  # (levels, d)
        return self

    def transform(self, X):
        return np.concatenate([X > t for t in self.th], axis=1)


def make_booleanizer(kind="thermo", levels=3):
    return Thermometer(levels)


# ---------------------------------------------------------------- image reservoir
class ConvReservoir:
    """Random convolutional reservoir: fixed random k x k x C filters, tanh, average pooling."""

    def __init__(self, n_filters=16, k=3, pool=4, gain=1.0, seed=0, nonlin='tanh'):
        self.F, self.k, self.pool, self.gain, self.seed, self.nonlin = n_filters, k, pool, gain, seed, nonlin

    def _filters(self, C):
        rng = np.random.default_rng(self.seed)
        W = rng.standard_normal((self.F, self.k, self.k, C)).astype(np.float32)
        W -= W.mean(axis=(1, 2, 3), keepdims=True)  # zero-mean, edge-like
        W /= np.sqrt((W ** 2).sum(axis=(1, 2, 3), keepdims=True)) + 1e-8
        b = (0.1 * rng.standard_normal(self.F)).astype(np.float32)
        return W, b

    def transform(self, X, chunk=2000):
        # X: (n, H, W, C) float32 in [0,1]
        n, H, Wd, C = X.shape
        Wf, b = self._filters(C)
        k, p = self.k, self.pool
        Ho, Wo = H - k + 1, Wd - k + 1
        Hp, Wp = Ho // p, Wo // p
        out = np.empty((n, self.F * Hp * Wp), np.float32)
        Wm = Wf.reshape(self.F, -1).T  # (k*k*C, F)
        for s in range(0, n, chunk):
            x = X[s:s + chunk] - 0.5
            cols = np.lib.stride_tricks.sliding_window_view(x, (k, k), axis=(1, 2))  # (m,Ho,Wo,C,k,k)
            cols = cols.transpose(0, 1, 2, 4, 5, 3).reshape(x.shape[0], Ho, Wo, -1)
            z = self.gain * (cols @ Wm + b)
            fm = z if self.nonlin == 'linear' else np.tanh(z)  # (m,Ho,Wo,F); 'linear' = no-tanh ablation
            fm = fm[:, :Hp * p, :Wp * p].reshape(x.shape[0], Hp, p, Wp, p, self.F).mean(axis=(2, 4))
            out[s:s + chunk] = fm.transpose(0, 3, 1, 2).reshape(x.shape[0], -1)
        return out
