import numpy as np, os
def write_split(dirpath, name, Xbool, y):
    os.makedirs(dirpath, exist_ok=True)
    Xbool = np.ascontiguousarray(Xbool.astype(bool))
    n, d = Xbool.shape
    packed = np.packbits(Xbool, axis=1, bitorder='little')
    packed.tofile(os.path.join(dirpath, name + '.xbin'))
    np.asarray(y, dtype=np.int16).tofile(os.path.join(dirpath, name + '.ybin'))
    open(os.path.join(dirpath, name + '.hdr'), 'w').write(f"{n} {d}\n")
