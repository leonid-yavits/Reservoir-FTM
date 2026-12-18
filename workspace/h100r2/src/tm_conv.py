"""Convolutional coalesced TM (TMU) on thermometer coded pixel bits, per-epoch log, validation-selected epoch.
Usage: tm_conv.py <rawbitdir> <H> <W> <C> <levels> <clauses> <T> <s> <patch> <epochs> <seed> <tag> <results_csv>
Platform from $TM_PLATFORM (CUDA or CPU, default CUDA)."""
import sys, os, csv, time, numpy as np
from tmu.tsetlin_machine import TMCoalescedClassifier
from sklearn.metrics import f1_score
sys.path.insert(0, os.path.dirname(__file__))
from tm_run import load_bits

if __name__ == '__main__':
    d = sys.argv[1]; H, W, C, nl, nc, T = (int(v) for v in sys.argv[2:8]); s = float(sys.argv[8]); P, E, seed = (int(v) for v in sys.argv[9:12])
    tag, out = sys.argv[12], sys.argv[13]
    np.random.seed(seed); plat = os.environ.get('TM_PLATFORM', 'CUDA')
    def img(X):  # raw bits are [level][H][W][C] -> (n, H, W, level*C)
        return np.ascontiguousarray(X.reshape(len(X), nl, H, W, C).transpose(0, 2, 3, 1, 4).reshape(len(X), H, W, nl * C)).astype(np.uint32)
    (Xtr, ytr), (Xva, yva), (Xte, yte) = (load_bits(d, k) for k in ('train', 'val', 'test'))
    Xtr, Xva, Xte = img(Xtr), img(Xva), img(Xte)
    tm = TMCoalescedClassifier(nc, T, s, platform=plat, patch_dim=(P, P))
    logdir = os.environ.get('LOGDIR', 'logs'); os.makedirs(logdir, exist_ok=True)
    log = os.path.join(logdir, f'{tag}_convcotm_C{nc}_E{E}_s{seed}.csv')
    best = (-1, 0, 0, 0, None); ttr = 0
    with open(log, 'w') as f:
        f.write('epoch,val_acc,test_acc,train_s\n')
        for e in range(1, E + 1):
            t0 = time.time(); tm.fit(Xtr, ytr); t = time.time() - t0; ttr += t
            va = (tm.predict(Xva) == yva).mean(); p = tm.predict(Xte); te = (p == yte).mean()
            f.write(f'{e},{va:.5f},{te:.5f},{t:.1f}\n'); f.flush()
            if va > best[0]: best = (va, e, te, ttr, p)
    va, e, te, tt, p = best
    row = dict(tag=tag, model='conv_coalesced', clauses=nc, T=T, s=s, patch=P, seed=seed, epochs=E, best_val=round(float(va), 5), epoch=e,
               test_at_best_val=round(float(te), 5), test_macroF1=round(f1_score(yte, p, average='macro'), 5), train_s_to_epoch=round(tt, 1), platform=plat)
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)
