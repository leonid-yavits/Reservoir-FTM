"""Image-folder dataset -> npz at a fixed resolution (default 32x32 RGB).
Usage: load_imagefolder.py <name> <root> <size> [<test_root>]
Without test_root: stratified 80/20 split with seed 0 (class = top folder under root).
"""
import sys, os, numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor

EXT = ('.jpg', '.jpeg', '.png', '.ppm', '.bmp', '.JPG', '.JPEG', '.PNG')


def scan(root, classes=None):
    classes = classes or sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)) and not d.startswith('.'))
    files, labels = [], []
    for i, c in enumerate(classes):
        for dp, _, fs in os.walk(os.path.join(root, c)):
            for f in sorted(fs):
                if f.endswith(EXT): files.append(os.path.join(dp, f)); labels.append(i)
    return classes, files, np.array(labels)


def load(files, size):
    def one(p):
        return np.asarray(Image.open(p).convert('RGB').resize((size, size), Image.BILINEAR), np.uint8)
    with ThreadPoolExecutor(4) as ex:
        return np.stack(list(ex.map(one, files)))


if __name__ == '__main__':
    name, root, size = sys.argv[1], sys.argv[2], int(sys.argv[3])
    classes, f, y = scan(root)
    if len(sys.argv) > 4:
        _, ft, yt = scan(sys.argv[4], classes)
        xtr, ytr, xte, yte = load(f, size), y, load(ft, size), yt
    else:
        rng = np.random.default_rng(0); te = np.zeros(len(y), bool)
        for c in np.unique(y):
            idx = np.where(y == c)[0]; te[rng.choice(idx, max(1, len(idx) // 5), replace=False)] = True
        X = load(f, size); xtr, ytr, xte, yte = X[~te], y[~te], X[te], y[te]
    out = os.path.join(os.path.dirname(__file__), '..', 'data', f'{name}.npz')
    np.savez(out, xtr=xtr, ytr=ytr, xte=xte, yte=yte, classes=np.array(classes))
    print(name, xtr.shape, xte.shape, 'classes', len(classes))
