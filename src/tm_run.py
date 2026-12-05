"""Vanilla TM and Coalesced TM (tmu 0.7.1, CAIR) on the same packed-bit datasets as the FPTM runs.
One fit() call = one epoch. Epoch selected on the validation split; test reported at that epoch.
Usage: tm_run.py <bitdir> <vanilla|coalesced> <clauses> <T> <s> <epochs> <seed> <tag> <results_csv>
  vanilla:   <clauses> = clauses per class
  coalesced: <clauses> = total clauses shared by all classes
"""
import sys, os, csv, time, numpy as np
from tmu.tsetlin_machine import TMClassifier, TMCoalescedClassifier
from sklearn.metrics import f1_score


def load_bits(d, s):
    n, dd = map(int, open(f'{d}/{s}.hdr').read().split())
    x = np.fromfile(f'{d}/{s}.xbin', np.uint8).reshape(n, -1)
    return np.unpackbits(x, axis=1, bitorder='little')[:, :dd].astype(np.uint32), np.fromfile(f'{d}/{s}.ybin', np.int16).astype(np.uint32)


if __name__ == '__main__':
    d, kind, C, T, s, E, seed, tag, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], sys.argv[9]
    np.random.seed(seed)
    (Xtr, ytr), (Xva, yva), (Xte, yte) = (load_bits(d, k) for k in ('train', 'val', 'test'))
    tm = (TMClassifier if kind == 'vanilla' else TMCoalescedClassifier)(C, T, s, platform='CPU')
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logs'), exist_ok=True)
    log = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logs', f'{tag}_{kind}_C{C}_s{seed}.csv')
    best = (-1, 0, 0, 0, None); ttr = 0
    with open(log, 'w') as f:
        f.write('epoch,val_acc,test_acc,train_s\n')
        for e in range(1, E + 1):
            t0 = time.time(); tm.fit(Xtr, ytr); t = time.time() - t0; ttr += t
            va = (tm.predict(Xva) == yva).mean(); p = tm.predict(Xte); te = (p == yte).mean()
            f.write(f'{e},{va:.5f},{te:.5f},{t:.1f}\n'); f.flush()
            if va > best[0]: best = (va, e, te, ttr, p)
    va, e, te, tt, p = best
    row = dict(tag=tag, model=kind, clauses=C, T=T, s=s, seed=seed, epochs=E, best_val=round(va, 5), epoch=e,
               test_at_best_val=round(te, 5), test_macroF1=round(f1_score(yte, p, average='macro'), 5),
               train_s_to_epoch=round(tt, 1), d=Xtr.shape[1])
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)
