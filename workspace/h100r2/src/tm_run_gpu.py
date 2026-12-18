"""Vanilla TM / CoTM (TMU) on packed bits, one run, per-epoch log, validation-selected epoch.
Usage: tm_run_gpu.py <bitdir> <vanilla|coalesced> <clauses> <T> <s> <epochs> <seed> <tag> <results_csv>
Platform from $TM_PLATFORM (CUDA or CPU, default CUDA). Per-epoch log in $LOGDIR."""
import sys, os, csv, time, numpy as np
from tmu.tsetlin_machine import TMClassifier, TMCoalescedClassifier
from sklearn.metrics import f1_score
sys.path.insert(0, os.path.dirname(__file__))
from tm_run import load_bits


def count_lits(tm, kind, K, C):
    try:
        if kind == 'vanilla':
            return int(sum(tm.number_of_include_actions(k, c) for k in range(K) for c in range(C)))
        return int(sum(tm.number_of_include_actions(c) for c in range(C)))
    except Exception:
        return -1


if __name__ == '__main__':
    d, kind, C, T, s, E, seed, tag, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], sys.argv[9]
    np.random.seed(seed)
    plat = os.environ.get('TM_PLATFORM', 'CUDA')
    (Xtr, ytr), (Xva, yva), (Xte, yte) = (load_bits(d, k) for k in ('train', 'val', 'test'))
    K = int(max(ytr.max(), yva.max(), yte.max()) + 1)
    tm = (TMClassifier if kind == 'vanilla' else TMCoalescedClassifier)(C, T, s, platform=plat)
    logdir = os.environ.get('LOGDIR', 'logs'); os.makedirs(logdir, exist_ok=True)
    log = os.path.join(logdir, f'{tag}_{kind}_C{C}_E{E}_s{seed}.csv')
    lit_every = int(os.environ.get('LIT_EVERY', '1'))  # literal counting can be slow; count every n epochs and at the best epoch
    best = (-1, 0, 0, 0, None, -1); ttr = 0
    with open(log, 'w') as f:
        f.write('epoch,val_acc,test_acc,train_s,literals\n')
        for e in range(1, E + 1):
            t0 = time.time(); tm.fit(Xtr, ytr); t = time.time() - t0; ttr += t
            va = (tm.predict(Xva) == yva).mean(); p = tm.predict(Xte); te = (p == yte).mean()
            lit = count_lits(tm, kind, K, C) if (e % lit_every == 0 or va > best[0]) else -1
            f.write(f'{e},{va:.5f},{te:.5f},{t:.1f},{lit}\n'); f.flush()
            if va > best[0]: best = (va, e, te, ttr, p, lit)
    va, e, te, tt, p, lit = best
    row = dict(tag=tag, model=kind, clauses=C, T=T, s=s, seed=seed, epochs=E, best_val=round(float(va), 5), epoch=e,
               test_at_best_val=round(float(te), 5), test_macroF1=round(f1_score(yte, p, average='macro'), 5),
               train_s_to_epoch=round(tt, 1), literals=lit, d=Xtr.shape[1], platform=plat)
    new = not os.path.exists(out)
    with open(out, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)
