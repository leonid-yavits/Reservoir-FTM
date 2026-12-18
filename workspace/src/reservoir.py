"""Fixed (untrained) reservoirs and booleanization for the RvFTM study.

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


class SignBits:
    """One bit per feature: x > training median."""

    def fit(self, X):
        self.th = np.median(X, axis=0).astype(np.float32)
        return self

    def transform(self, X):
        return X > self.th


def make_booleanizer(kind, levels=3):
    return SignBits() if kind == "sign" else Thermometer(levels)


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


# ---------------------------------------------------------------- random projection (ELM-type) reservoir
class RandomProjectionReservoir:
    """Fixed random dense projection with tanh nonlinearity (extreme learning machine hidden layer)."""

    def __init__(self, n_units=2000, scale=1.0, seed=0):
        self.N, self.scale, self.seed = n_units, scale, seed

    def fit(self, X):
        rng = np.random.default_rng(self.seed)
        d = X.shape[1]
        self.mu = np.asarray(X.mean(axis=0)).ravel().astype(np.float32)
        sd = np.sqrt(np.asarray(X.multiply(X).mean(axis=0)).ravel() - self.mu ** 2) if hasattr(X, "multiply") \
            else X.std(axis=0)
        self.sd = (np.asarray(sd).ravel() + 1e-6).astype(np.float32)
        self.W = (rng.standard_normal((d, self.N)) * self.scale / np.sqrt(d)).astype(np.float32)
        self.b = (0.1 * rng.standard_normal(self.N)).astype(np.float32)
        return self

    def transform(self, X, chunk=5000):
        out = np.empty((X.shape[0], self.N), np.float32)
        Ws = self.W / self.sd[:, None]
        off = (self.mu / self.sd) @ self.W
        for s in range(0, X.shape[0], chunk):
            xs = X[s:s + chunk]
            z = (xs @ Ws) if not hasattr(xs, "toarray") else np.asarray(xs @ Ws)
            out[s:s + chunk] = np.tanh(z - off + self.b)
        return out


# ---------------------------------------------------------------- echo state network
class ESN:
    """Leaky-integrator echo state network (fixed random input and recurrent weights).

    Input: sequences as an int token array (n, T) with padding id -1 and a fixed
    random input embedding (one-hot input times random W_in), or dense float
    sequences (n, T, d_in) with a mask. Output features: final state, mean state
    and max state over valid time steps (3N features).
    """

    def __init__(self, n_units=200, rho=0.9, leak=0.3, in_scale=1.0, density=0.1, seed=0):
        self.N, self.rho, self.leak, self.in_scale, self.density, self.seed = n_units, rho, leak, in_scale, density, seed

    def _init(self, d_in):
        rng = np.random.default_rng(self.seed)
        W = rng.standard_normal((self.N, self.N)) * (rng.random((self.N, self.N)) < self.density)
        ev = np.max(np.abs(np.linalg.eigvals(W)))
        self.W = (W * (self.rho / ev)).astype(np.float32)
        self.Win = (rng.uniform(-1, 1, (d_in, self.N)) * self.in_scale).astype(np.float32)
        self.b = (0.1 * rng.standard_normal(self.N)).astype(np.float32)

    def run_tokens(self, tok, vocab, chunk=4000):
        """tok: (n,T) int32, -1 = padding (right padded)."""
        self._init(vocab)
        n, T = tok.shape
        out = np.empty((n, 3 * self.N), np.float32)
        for s in range(0, n, chunk):
            tk = tok[s:s + chunk]
            m = tk.shape[0]
            h = np.zeros((m, self.N), np.float32)
            hsum = np.zeros_like(h); hmax = np.full_like(h, -np.inf); cnt = np.zeros((m, 1), np.float32)
            for t in range(T):
                valid = tk[:, t] >= 0
                if not valid.any():
                    break
                u = self.Win[np.where(valid, tk[:, t], 0)]
                hn = (1 - self.leak) * h + self.leak * np.tanh(u + h @ self.W + self.b)
                v = valid[:, None]
                h = np.where(v, hn, h)
                hsum += np.where(v, h, 0); cnt += v
                hmax = np.where(v, np.maximum(hmax, h), hmax)
            hmax[~np.isfinite(hmax)] = 0
            out[s:s + chunk] = np.concatenate([h, hsum / np.maximum(cnt, 1), hmax], axis=1)
        return out

    def run_dense(self, X, mask, chunk=4000):
        """X: (n,T,d_in) float32, mask: (n,T) bool."""
        self._init(X.shape[2])
        n, T, _ = X.shape
        out = np.empty((n, 3 * self.N), np.float32)
        for s in range(0, n, chunk):
            x = X[s:s + chunk]; mk = mask[s:s + chunk]
            m = x.shape[0]
            h = np.zeros((m, self.N), np.float32)
            hsum = np.zeros_like(h); hmax = np.full_like(h, -np.inf); cnt = np.zeros((m, 1), np.float32)
            for t in range(T):
                v = mk[:, t][:, None]
                hn = (1 - self.leak) * h + self.leak * np.tanh(x[:, t] @ self.Win + h @ self.W + self.b)
                h = np.where(v, hn, h)
                hsum += np.where(v, h, 0); cnt += v
                hmax = np.where(v, np.maximum(hmax, h), hmax)
            hmax[~np.isfinite(hmax)] = 0
            out[s:s + chunk] = np.concatenate([h, hsum / np.maximum(cnt, 1), hmax], axis=1)
        return out


# ---------------------------------------------------------------- image echo state network
class ImageESN:
    """Leaky-integrator echo state network that reads an image as a sequence.

    Each scan feeds the image one column (or one row) per time step:
    u_t = column t of the image, H*C values shifted to [-0.5, 0.5].
    State update: h_t = (1-a) h_{t-1} + a tanh(W_in u_t + W h_{t-1} + b).
    W is a fixed random recurrent matrix scaled to spectral radius rho < 1
    ('random': sparse Gaussian; 'cycle': simple cycle reservoir, ring with weight rho).
    W_in is a fixed random matrix with entries +-in_scale.
    Features: the states averaged over consecutive windows of `win` time steps,
    for each scan (columns left to right, rows top to bottom). Same reservoir for both scans.
    """

    def __init__(self, n_units=100, rho=0.9, leak=0.5, in_scale=0.5, win=4, scans=('col', 'row'),
                 topology='random', density=0.1, seed=0):
        self.N, self.rho, self.leak, self.in_scale, self.win = n_units, rho, leak, in_scale, win
        self.scans, self.topology, self.density, self.seed = tuple(scans), topology, density, seed

    def _init(self, d_in):
        rng = np.random.default_rng(self.seed)
        N = self.N
        if self.topology == 'cycle':
            W = np.zeros((N, N), np.float32)
            W[np.arange(N), (np.arange(N) + 1) % N] = 1.0
        else:
            W = rng.standard_normal((N, N)) * (rng.random((N, N)) < self.density)
            W = W / np.max(np.abs(np.linalg.eigvals(W)))
        self.W = (self.rho * W).astype(np.float32)
        self.Win = (self.in_scale * rng.choice([-1.0, 1.0], (d_in, N))).astype(np.float32)
        self.b = (0.1 * rng.standard_normal(N)).astype(np.float32)

    def n_params(self):
        nnz = int(np.count_nonzero(self.W))
        return {'Win': int(self.Win.size), 'W_nnz': nnz, 'b': int(self.b.size)}

    def _scan(self, seq):
        # seq: (m, T, d_in)
        m, T, _ = seq.shape
        h = np.zeros((m, self.N), np.float32)
        nw = T // self.win
        out = np.zeros((m, nw, self.N), np.float32)
        a = self.leak
        for t in range(nw * self.win):
            h = (1 - a) * h + a * np.tanh(seq[:, t] @ self.Win + h @ self.W + self.b)
            out[:, t // self.win] += h
        return (out / self.win).reshape(m, -1)

    def transform(self, X, chunk=2000):
        # X: (n, H, W, C) float32 in [0,1]
        n, H, Wd, C = X.shape
        assert H == Wd, 'square images'
        self._init(H * C)
        feats = []
        for s in range(0, n, chunk):
            x = X[s:s + chunk] - 0.5
            m = x.shape[0]
            parts = []
            for sc in self.scans:
                seq = x.transpose(0, 2, 1, 3) if sc == 'col' else x  # col: time = column index
                parts.append(self._scan(seq.reshape(m, Wd if sc == 'col' else H, -1).astype(np.float32)))
            feats.append(np.concatenate(parts, 1))
        return np.concatenate(feats, 0)


# ---------------------------------------------------------------- locally connected image echo state network
class LocalESN:
    """Leaky-integrator echo state network with local, weight-shared input and recurrent connections.

    The image is read column by column (time step t = column index). The state h_t holds F
    units at each of H' = H-k+1 vertical positions. At step t, the input drive at position i is
    the response of F fixed random k x k x C filters to the image patch at (i, t). Unit (i, f)
    receives recurrent input from the units at positions i-1, i, i+1 through three fixed random
    F x F matrices. The full recurrent matrix (H'F x H'F) is scaled to spectral radius rho < 1:
        h_t = (1-a) h_{t-1} + a tanh(in_scale * (W_in * x)_t + W h_{t-1} + b).
    Features: h_t averaged over non-overlapping p x p windows of (row position, time step).
    """

    def __init__(self, n_filters=32, k=5, pool=4, rho=0.9, leak=0.5, in_scale=1.0, rec_density=1.0, seed=0):
        self.F, self.k, self.pool, self.rho, self.leak, self.in_scale = n_filters, k, pool, rho, leak, in_scale
        self.rec_density, self.seed = rec_density, seed

    def _init(self, H, C):
        rng = np.random.default_rng(self.seed)
        F, k = self.F, self.k
        Wf = rng.standard_normal((F, k, k, C)).astype(np.float32)
        Wf -= Wf.mean(axis=(1, 2, 3), keepdims=True)
        Wf /= np.sqrt((Wf ** 2).sum(axis=(1, 2, 3), keepdims=True)) + 1e-8
        self.Wf = Wf
        self.b = (0.1 * rng.standard_normal(F)).astype(np.float32)
        R = rng.standard_normal((3, F, F)) * (rng.random((3, F, F)) < self.rec_density)
        Hp = H - k + 1
        M = np.zeros((Hp * F, Hp * F))
        for i in range(Hp):
            for d in (-1, 0, 1):
                j = i + d
                if 0 <= j < Hp:
                    M[i * F:(i + 1) * F, j * F:(j + 1) * F] = R[d + 1].T  # unit (i,:) <- unit (j,:)
        ev = np.max(np.abs(np.linalg.eigvals(M)))
        self.R = (R * (self.rho / ev)).astype(np.float32)
        self.Hp = Hp

    def n_params(self):
        return {'W_in': int(self.Wf.size), 'W_nnz': int(np.count_nonzero(self.R)), 'b': int(self.b.size)}

    def transform(self, X, chunk=1000):
        n, H, Wd, C = X.shape
        self._init(H, C)
        F, k, p, a = self.F, self.k, self.pool, self.leak
        Hp, Wp = H - k + 1, Wd - k + 1
        nh, nt = Hp // p, Wp // p
        Wm = self.Wf.reshape(F, -1).T
        out = np.empty((n, F * nh * nt), np.float32)
        R0, R1, R2 = self.R  # offsets -1, 0, +1
        for s in range(0, n, chunk):
            x = X[s:s + chunk] - 0.5
            m = x.shape[0]
            cols = np.lib.stride_tricks.sliding_window_view(x, (k, k), axis=(1, 2))
            cols = cols.transpose(0, 1, 2, 4, 5, 3).reshape(m, Hp, Wp, -1)
            U = self.in_scale * (cols @ Wm) + self.b  # (m, Hp, Wp, F)
            h = np.zeros((m, Hp, F), np.float32)
            acc = np.zeros((m, nh, nt, F), np.float32)
            for t in range(nt * p):
                rec = h @ R1
                rec[:, 1:] += h[:, :-1] @ R0   # from position i-1
                rec[:, :-1] += h[:, 1:] @ R2   # from position i+1
                h = (1 - a) * h + a * np.tanh(U[:, :, t] + rec)
                acc[:, :, t // p] += h[:, :nh * p].reshape(m, nh, p, F).mean(axis=2)
            acc /= p
            out[s:s + chunk] = acc.transpose(0, 3, 1, 2).reshape(m, -1)
        return out
