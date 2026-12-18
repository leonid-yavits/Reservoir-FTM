"""Second round of RvFTM experiments, requested by the reviewers. Uses the same config.sh, data/ and work/ as run_all.py.
Jobs (all 100 epochs, seeds from $SEEDS, results in $OUT/r2_*.csv, resume by tag):
  abl   : RvFTM with the recurrence removed (norec: rho=0, a=0.3) and with no state memory (nomem: rho=0, a=1)
  q8    : RvFTM with 8 bit reservoir parameters and 8 bit thresholds
  raw3  : FPTM on pixels with a 3 level thermometer (0.25, 0.5, 0.75), the bit depth of the reservoir code
  rawq  : FPTM on pixels with a 3 level thermometer at per pixel training quartiles, the code of the reservoir states
  lrconv: logistic regression on the reservoir bits refit with 3000 iterations (convergence check)
  lrhyb : logistic regression on the hybrid bits (the input of RvFTM-H)
  conv  : convolutional coalesced TM (TMU) on the pixel bits, 2000 clauses, T=2000, s=10, 10x10 patches
          (GPU, or CPU with TM_PLATFORM=CPU and TM_JOBS parallel jobs)
  tune  : CoTM on the reservoir bits with s in {5, 20} and T in {1000, 4000}, seed 1 only (GPU, optional)
Usage: source config.sh; python3 run_r2.py [--only abl,q8,raw3,rawq,lrhyb,lrconv,conv,tune]"""
import os, sys, csv, subprocess, threading, queue, time
H = os.path.dirname(os.path.abspath(__file__))
E = int(os.environ['EPOCHS']); SEEDS = os.environ['SEEDS'].split(); DS = os.environ['DATASETS'].split()
WORK, OUT, LOGDIR = os.environ['WORK'], os.environ['OUT'], os.environ['LOGDIR']
GPUS = os.environ['GPUS'].split(); NF = int(os.environ['FPTM_JOBS'])
only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else {'abl', 'q8', 'raw3', 'rawq', 'lrhyb', 'lrconv', 'conv'}
RF, RT, RL = (os.path.join(OUT, f) for f in ('r2_fptm.csv', 'r2_tm.csv', 'r2_linear.csv'))
SHAPE = {'fmnist': (28, 28, 1, 4)}  # H, W, C, pixel levels; all other datasets are 32x32x3 with 2 levels


def done(f, tag):
    return os.path.exists(f) and any(r['tag'] == tag for r in csv.DictReader(open(f)))


def prep(d, s, var):
    W = os.path.join(WORK, f'{d}_s{s}_{var}')
    if not os.path.exists(os.path.join(W, 'meta.json')):
        subprocess.run(['python3', f'{H}/src/prep_r2.py', d, W, var, s], check=True,
                       stdout=open(os.path.join(LOGDIR, f'prep_r2_{d}_s{s}_{var}.log'), 'w'), stderr=subprocess.STDOUT)
    return W


cpu, gpu = [], []
for s in SEEDS:
    for d in DS:
        cfg = 'c200' if d == 'fmnist' else 'c100'; W0 = os.path.join(WORK, f'{d}_s{s}')
        vars_ = (['norec', 'nomem'] if 'abl' in only else []) + (['q8'] if 'q8' in only else []) + (['raw3'] if 'raw3' in only and d != 'fmnist' else []) + (['rawq'] if 'rawq' in only else [])
        for v in vars_:
            tag = f'F{E}r2_{d}_{v}_s{s}'
            if not done(RF, tag):
                cpu.append((tag, ['bash', '-c', f'(test -f {WORK}/{d}_s{s}_{v}/meta.json || python3 {H}/src/prep_r2.py {d} {WORK}/{d}_s{s}_{v} {v} {s} > {LOGDIR}/prep_r2_{d}_s{s}_{v}.log 2>&1) && '
                                                f'python3 {H}/src/fptm_run.py {WORK}/{d}_s{s}_{v}/{"raw" if v in ("raw3", "rawq") else "res"} {cfg} {E} {s} {tag} {RF}']))
        if 'lrhyb' in only and not done(RL, f'LH_{d}_s{s}'):
            cpu.append((f'LH_{d}_s{s}', ['python3', f'{H}/src/lin_hyb.py', W0, f'LH_{d}_s{s}', RL]))
        if 'lrconv' in only and not done(RL, f'LC_{d}_s{s}'):
            cpu.append((f'LC_{d}_s{s}', ['bash', '-c', f'LR_ITER=3000 python3 {H}/src/lin_hyb.py {W0} LC_{d}_s{s} {RL} res']))
        if 'conv' in only and not done(RT, f'CV{E}_{d}_s{s}'):
            h, w, c, nl = SHAPE.get(d, (32, 32, 3, 2))
            gpu.append((f'CV{E}_{d}_s{s}', ['python3', f'{H}/src/tm_conv.py', f'{W0}/raw', str(h), str(w), str(c), str(nl), '2000', '2000', '10', '10', str(E), s, f'CV{E}_{d}_s{s}', RT]))
        if 'tune' in only and s == SEEDS[0]:
            for ss in (5, 20):
                for T in (1000, 4000):
                    tag = f'CT{E}_{d}_s{ss}_T{T}_s{s}'
                    if not done(RT, tag):
                        gpu.append((tag, ['python3', f'{H}/src/tm_run_gpu.py', f'{W0}/res', 'coalesced', '2000', str(T), str(ss), str(E), s, tag, RT]))
print(f'{len(cpu)} CPU jobs, {len(gpu)} GPU jobs, {E} epochs', flush=True)
lock = threading.Lock()


def worker(q, extra):
    while True:
        try: tag, cmd = q.get_nowait()
        except queue.Empty: return
        t0 = time.time()
        with open(os.path.join(LOGDIR, f'{tag}.out'), 'w') as fo:
            rc = subprocess.run(cmd, stdout=fo, stderr=subprocess.STDOUT, env=dict(os.environ, **extra)).returncode
        with lock: print(f'{"OK  " if rc == 0 else "FAIL"} {tag} {time.time() - t0:.0f} s', flush=True)


order = {d: i for i, d in enumerate(reversed(DS))}
qc, qg = queue.Queue(), queue.Queue()
for j in sorted(cpu, key=lambda j: order.get(j[0].split('_')[1], 0)): qc.put(j)
for j in sorted(gpu, key=lambda j: order.get(j[0].split('_')[1], 0)): qg.put(j)
if os.environ.get('TM_PLATFORM', 'CUDA') == 'CPU':  # TM jobs on the CPU: $TM_JOBS parallel workers (default 20)
    tmw = [threading.Thread(target=worker, args=(qg, {})) for _ in range(int(os.environ.get('TM_JOBS', '20')))]
else:
    tmw = [threading.Thread(target=worker, args=(qg, {'CUDA_VISIBLE_DEVICES': g})) for g in GPUS]
th = [threading.Thread(target=worker, args=(qc, {})) for _ in range(NF)] + tmw
for t in th: t.start()
for t in th: t.join()
print('ALL_DONE', flush=True)
