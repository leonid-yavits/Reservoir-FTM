"""Prepare raw / reservoir / hybrid boolean datasets for text sets (IMDb, WoS).

Input: a .npz/.pkl produced by a loader with lists `docs_train, y_train, docs_test, y_test` (raw strings).
Raw path (Ablation A): binary 1-4 gram bag of words, chi2 top-K selected on training data
  (same pipeline as the reference FPTM IMDb example).
Reservoir paths:
  'esn'  : leaky ESN over the token sequence (top-V vocabulary, first T tokens), random input weights.
  'rproj': fixed random tanh projection of the selected bag of words.
Usage: prep_text.py <pickle> <outroot> <mode esn|rproj> <N> <levels> <K> <seed>
"""
import sys, os, re, json, time, pickle, numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import ESN, RandomProjectionReservoir, make_booleanizer
from io_bits import write_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_selection import SelectKBest, chi2

TOK = re.compile(r"[a-z0-9']+")
def tokenize(s): return TOK.findall(s.lower().replace('<br />', ' '))

def split_val(n, frac=0.1, seed=0):
    rng = np.random.default_rng(seed); idx = rng.permutation(n); nv = int(n * frac); return idx[nv:], idx[:nv]

if __name__ == '__main__':
    src, outroot, mode, N, levels, K, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    V, T = 20000, 300
    D = pickle.load(open(src, 'rb'))
    itr, iva = split_val(len(D['y_train']))
    toks_all = [tokenize(d) for d in D['docs_train']]; toks_te = [tokenize(d) for d in D['docs_test']]
    ytr_all = np.asarray(D['y_train'])
    docs = {'train': [toks_all[i] for i in itr], 'val': [toks_all[i] for i in iva], 'test': toks_te}
    Y = {'train': ytr_all[itr], 'val': ytr_all[iva], 'test': np.asarray(D['y_test'])}
    t0 = time.time()
    cv = CountVectorizer(tokenizer=lambda s: s, token_pattern=None, lowercase=False, ngram_range=(1, 4), binary=True, min_df=3)
    Xtr = cv.fit_transform(docs['train'])
    skb = SelectKBest(chi2, k=min(K, Xtr.shape[1])).fit(Xtr, Y['train'])
    BOW = {s: skb.transform(Xtr if s == 'train' else cv.transform(docs[s])).tocsr() for s in docs}
    raw = {s: BOW[s].toarray().astype(bool) for s in docs}
    if mode == 'rproj':
        res = RandomProjectionReservoir(N, seed=seed).fit(BOW['train'].astype(np.float32))
        R = {s: res.transform(BOW[s].astype(np.float32)) for s in docs}
    else:
        cnt = Counter(w for d in docs['train'] for w in d)
        vocab = {w: i for i, (w, _) in enumerate(cnt.most_common(V))}
        def ids(d):
            a = np.full(T, -1, np.int32); v = [vocab[w] for w in d if w in vocab][:T]; a[:len(v)] = v; return a
        esn = ESN(N, rho=0.9, leak=0.2, in_scale=1.0, seed=seed)
        R = {s: esn.run_tokens(np.stack([ids(d) for d in docs[s]]), len(vocab)) for s in docs}
    t_res = time.time() - t0
    bz = make_booleanizer('thermo', levels).fit(R['train'])
    Rb = {s: bz.transform(R[s]) for s in docs}
    for name, Dd in (('raw', raw), ('res', Rb), ('hyb', {s: np.concatenate([raw[s], Rb[s]], 1) for s in docs})):
        for s in docs: write_split(os.path.join(outroot, name), s, Dd[s], Y[s])
    np.savez_compressed(os.path.join(outroot, 'states.npz'), **{f'R_{s}': R[s] for s in docs}, **{f'y_{s}': Y[s] for s in docs})
    json.dump({'src': os.path.basename(src), 'mode': mode, 'N': N, 'levels': levels, 'K': K, 'seed': seed, 'V': V, 'T': T,
               'prep_s': round(t_res, 1), 'bits': {'raw': int(raw['train'].shape[1]), 'res': int(Rb['train'].shape[1])}},
              open(os.path.join(outroot, 'meta.json'), 'w'))
    print(open(os.path.join(outroot, 'meta.json')).read())
