"""Pathogen genome read classification (species level), split by genome.

Input: NCBI Datasets zip with GENOME_FASTA for 60 genomes (5 per species x 12 species),
and the QMTM manifest (selected.tsv) for accession -> species.
Per species: 3 genomes train, 1 val, 1 test (no genome shared across splits).
Reads: length L=150, uniform start, random strand, substitution error rate err.
Raw path (Ablation A): presence of hashed k-mers (k=12, canonical) in B bits.
Reservoir: leaky ESN over the one-hot read (4 inputs), features = final/mean/max state.
Usage: prep_genome.py <ncbi.zip> <outroot> <N> <levels> <seed> [reads_train_per_genome] [err]
"""
import sys, os, io, zipfile, gzip, json, csv, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from reservoir import ESN, make_booleanizer
from io_bits import write_split

ROOT = os.path.join(os.path.dirname(__file__), '..')
L, K, B = 150, 12, 4096
LUT = np.full(256, 4, np.uint8)
for i, c in enumerate(b'ACGT'): LUT[c] = i; LUT[c + 32] = i


def load_genomes(zpath):
    man = {r[2]: r[1] for r in csv.reader(open(os.path.join(ROOT, 'data/ext/qmtm/qmtm/genomics/data_manifest/selected.tsv')), delimiter='\t')}
    G = {}
    with zipfile.ZipFile(zpath) as z:
        for n in z.namelist():
            if n.endswith(('.fna', '.fa', '.fasta')):
                acc = n.split('/')[-2]
                seq = b''.join(l.strip() for l in z.read(n).splitlines() if not l.startswith(b'>'))
                G[acc] = (man.get(acc), LUT[np.frombuffer(seq, np.uint8)])
    return G


def sample_reads(seq, n, err, rng):
    starts = rng.integers(0, len(seq) - L, n)
    R = np.stack([seq[s:s + L] for s in starts])
    rc = rng.random(n) < 0.5
    R[rc] = np.where(R[rc] < 4, 3 - R[rc], 4)[:, ::-1]
    m = (rng.random(R.shape) < err) & (R < 4)
    R[m] = (R[m] + rng.integers(1, 4, m.sum())) % 4
    return R


def kmer_bits(R):
    n = len(R); X = np.zeros((n, B), bool)
    w = 4 ** np.arange(K - 1, -1, -1, dtype=np.int64)
    win = np.lib.stride_tricks.sliding_window_view(R.astype(np.int64), K, axis=1)
    ok = (win < 4).all(axis=2)
    f = (win * w).sum(2); r = ((3 - win[:, :, ::-1]) * w).sum(2)
    h = (np.minimum(f, r) * 2654435761 % (2 ** 32)) % B
    rows = np.repeat(np.arange(n), win.shape[1]).reshape(n, -1)
    X[rows[ok], h[ok]] = True
    return X


if __name__ == '__main__':
    zp, out, N, levels, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    ntr = int(sys.argv[6]) if len(sys.argv) > 6 else 1500
    err = float(sys.argv[7]) if len(sys.argv) > 7 else 0.01
    rng = np.random.default_rng(seed)
    G = load_genomes(zp)
    sp = sorted({s for s, _ in G.values() if s}); lab = {s: i for i, s in enumerate(sp)}
    by = {s: sorted(a for a, (t, _) in G.items() if t == s) for s in sp}
    reads = {'train': [], 'val': [], 'test': []}; ys = {k: [] for k in reads}
    for s in sp:
        accs = list(rng.permutation(by[s]))
        assign = {'train': accs[:-2], 'val': accs[-2:-1], 'test': accs[-1:]}
        for split, al in assign.items():
            per = ntr if split == 'train' else ntr // 2
            for a in al:
                r = sample_reads(G[a][1], per, err, rng); reads[split].append(r); ys[split] += [lab[s]] * per
    R = {k: np.concatenate(v) for k, v in reads.items()}; Y = {k: np.array(v) for k, v in ys.items()}
    t0 = time.time()
    raw = {k: kmer_bits(R[k]) for k in R}
    onehot = {k: np.eye(5, dtype=np.float32)[R[k]][:, :, :4] for k in R}
    esn = ESN(N, rho=0.9, leak=0.5, in_scale=1.0, seed=seed)
    S = {k: esn.run_dense(onehot[k], np.ones(R[k].shape, bool)) for k in R}
    bz = make_booleanizer('thermo', levels).fit(S['train']); Sb = {k: bz.transform(S[k]) for k in R}
    for name, D in (('raw', raw), ('res', Sb), ('hyb', {k: np.concatenate([raw[k], Sb[k]], 1) for k in R})):
        for k in R: write_split(os.path.join(out, name), k, D[k], Y[k])
    np.savez_compressed(os.path.join(out, 'states.npz'), **{f'R_{k}': S[k] for k in R}, **{f'y_{k}': Y[k] for k in R})
    json.dump({'species': sp, 'genomes': {s: by[s] for s in sp}, 'N': N, 'levels': levels, 'L': L, 'err': err,
               'n': {k: int(len(Y[k])) for k in Y}, 'prep_s': round(time.time() - t0, 1),
               'bits': {'raw': B, 'res': int(Sb['train'].shape[1])}}, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
    print(json.dumps({'n': {k: int(len(Y[k])) for k in Y}, 'species': len(sp)}))
