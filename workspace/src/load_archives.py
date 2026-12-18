"""Convert downloaded CIFAR-10/100 python archives to npz and the IMDb archive to the text pickle."""
import sys, os, tarfile, pickle, numpy as np
ROOT = os.path.join(os.path.dirname(__file__), '..', 'data')


def cifar(tgz, name):
    tf = tarfile.open(tgz)
    def get(member):
        d = pickle.load(tf.extractfile(member), encoding='bytes')
        x = d[b'data'].reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1)
        y = np.array(d.get(b'labels', d.get(b'fine_labels')))
        return x, y
    mem = {os.path.basename(m.name): m for m in tf.getmembers() if m.isfile()}
    if name == 'cifar10':
        tr = [get(mem[f'data_batch_{i}']) for i in range(1, 6)]
        xtr, ytr = np.concatenate([a for a, _ in tr]), np.concatenate([b for _, b in tr]); xte, yte = get(mem['test_batch'])
    else:
        (xtr, ytr), (xte, yte) = get(mem['train']), get(mem['test'])
    np.savez(os.path.join(ROOT, name + '.npz'), xtr=xtr, ytr=ytr, xte=xte, yte=yte)
    print(name, xtr.shape, xte.shape, len(set(ytr)))


def imdb(tgz):
    tf = tarfile.open(tgz); D = {'docs_train': [], 'y_train': [], 'docs_test': [], 'y_test': []}
    for m in tf.getmembers():
        p = m.name.split('/')
        if m.isfile() and len(p) == 4 and p[1] in ('train', 'test') and p[2] in ('pos', 'neg'):
            D['docs_' + p[1]].append(tf.extractfile(m).read().decode('utf-8', 'ignore')); D['y_' + p[1]].append(int(p[2] == 'pos'))
    pickle.dump(D, open(os.path.join(ROOT, 'imdb.pkl'), 'wb')); print('imdb', len(D['y_train']), len(D['y_test']))


if __name__ == '__main__':
    kind, path = sys.argv[1], sys.argv[2]
    cifar(path, kind) if kind.startswith('cifar') else imdb(path)
