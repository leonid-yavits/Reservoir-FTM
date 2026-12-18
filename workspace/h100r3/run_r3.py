"""Third round: FPTM on edge filtered pixels (reviewer request). Uses the same config.sh, data/ and work/ as run_all.py.
Jobs (100 epochs, seeds from $SEEDS, results in $OUT/r3_fptm.csv, resume by tag):
  edge    : FPTM on Sobel x / Sobel y edge bits (3x3, every channel, 2x2 average pooling, 3 level quartile thermometer)
  edgehyb : FPTM on the edge bits plus the round 1 pixel bits
Usage: source config.sh; python3 run_r3.py [--only edge,edgehyb]"""
import os, sys, csv, subprocess, threading, queue, time
H = os.path.dirname(os.path.abspath(__file__))
E = int(os.environ['EPOCHS']); SEEDS = os.environ['SEEDS'].split(); DS = os.environ['DATASETS'].split()
WORK, OUT, LOGDIR = os.environ['WORK'], os.environ['OUT'], os.environ['LOGDIR']; NF = int(os.environ['FPTM_JOBS'])
only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else ['edge', 'edgehyb']
RF = os.path.join(OUT, 'r3_fptm.csv')


def done(tag):
    return os.path.exists(RF) and any(r['tag'] == tag for r in csv.DictReader(open(RF)))


jobs = []
for s in SEEDS:
    for d in DS:
        cfg = 'c200' if d == 'fmnist' else 'c100'
        for v in only:
            tag = f'F{E}r3_{d}_{v}_s{s}'; W = os.path.join(WORK, f'{d}_{v}')  # bits do not depend on the seed
            if done(tag): continue
            raw = os.path.join(WORK, f'{d}_s1', 'raw')
            prep = f'(test -f {W}/meta.json || python3 {H}/src/prep_r3.py {d} {W} {v} {raw} > {LOGDIR}/prep_r3_{d}_{v}.log 2>&1)'
            jobs.append((tag, ['bash', '-c', f'flock {W}.lock -c "{prep}" && python3 {H}/src/fptm_run.py {W}/{v} {cfg} {E} {s} {tag} {RF}']))
print(f'{len(jobs)} FPTM jobs, {E} epochs', flush=True)
lock = threading.Lock(); q = queue.Queue()
order = {d: i for i, d in enumerate(reversed(DS))}
for j in sorted(jobs, key=lambda j: order.get(j[0].split('_')[1], 0)): q.put(j)


def worker():
    while True:
        try: tag, cmd = q.get_nowait()
        except queue.Empty: return
        t0 = time.time()
        with open(os.path.join(LOGDIR, f'{tag}.out'), 'w') as fo:
            rc = subprocess.run(cmd, stdout=fo, stderr=subprocess.STDOUT).returncode
        with lock: print(f'{"OK  " if rc == 0 else "FAIL"} {tag} {time.time() - t0:.0f} s', flush=True)


th = [threading.Thread(target=worker) for _ in range(NF)]
for t in th: t.start()
for t in th: t.join()
print('ALL_DONE', flush=True)
