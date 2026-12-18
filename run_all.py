"""Run every model of the RvFTM paper for $EPOCHS epochs, with resume.
CPU pool: FPTM, RvFTM, RvFTM-H (Julia reference code) and the linear readouts.
GPU pool: vanilla TM and CoTM (TMU, CUDA), one job per GPU at a time.
A finished run is skipped when its tag is already in the results CSV, so the script can be restarted at any time.
Usage: source config.sh; python3 run_all.py [--only fptm,tm,cotm,linear,sweep]"""
import os, sys, csv, subprocess, threading, queue, time
H = os.path.dirname(os.path.abspath(__file__))
E = int(os.environ['EPOCHS']); SEEDS = os.environ['SEEDS'].split(); DS = os.environ['DATASETS'].split()
WORK, OUT, LOGDIR = os.environ['WORK'], os.environ['OUT'], os.environ['LOGDIR']
GPUS = os.environ['GPUS'].split(); NF = int(os.environ['FPTM_JOBS'])
only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else {'fptm', 'tm', 'cotm', 'linear', 'sweep'}
R_FPTM, R_TM, R_LIN = (os.path.join(OUT, f) for f in ('fptm.csv', 'tm.csv', 'linear.csv'))


def done(csvf, tag, col='tag'):
    if not os.path.exists(csvf): return False
    return any(r[col] == tag for r in csv.DictReader(open(csvf)))


cpu_jobs, gpu_jobs = [], []
for s in SEEDS:
    for d in DS:
        W = os.path.join(WORK, f'{d}_s{s}'); fm = d == 'fmnist'
        cfg = 'c200' if fm else 'c100'
        if 'fptm' in only:
            for v in ('raw', 'res', 'hyb'):
                tag = f'F{E}_{d}_{v}_s{s}'
                if not done(R_FPTM, tag):
                    cpu_jobs.append((tag, ['python3', f'{H}/src/fptm_run.py', f'{W}/{v}', cfg, str(E), s, tag, R_FPTM]))
        if 'linear' in only and not done(R_LIN, f'L_{d}_s{s}'):
            cpu_jobs.append((f'L_{d}_s{s}', ['bash', '-c', f'python3 {H}/src/baselines.py {W} L_{d}_s{s} {R_LIN} && python3 {H}/src/gridext.py {W} L_{d}_s{s} {R_LIN}']))
        tm = []
        if 'tm' in only:
            C, T = (200, 50) if fm else (100, 25)
            tm += [(f'V{E}_{d}_raw_s{s}', f'{W}/raw', 'vanilla', C, T), (f'V{E}_{d}_res_s{s}', f'{W}/res', 'vanilla', C, T),
                   (f'VD{E}_{d}_res_s{s}', f'{W}/res', 'vanilla', 2 * C, 2 * T)]
        if 'cotm' in only:
            tm += [(f'C{E}_{d}_raw_s{s}', f'{W}/raw', 'coalesced', 2000, 2000), (f'C{E}_{d}_res_s{s}', f'{W}/res', 'coalesced', 2000, 2000)]
        for tag, bd, kind, C, T in tm:
            if not done(R_TM, tag):
                gpu_jobs.append((tag, ['python3', f'{H}/src/tm_run_gpu.py', bd, kind, str(C), str(T), '10', str(E), s, tag, R_TM]))
    if 'sweep' in only and 'fmnist' in DS:
        W = os.path.join(WORK, f'fmnist_s{s}')
        for cfg in ('c20', 'c512'):
            for v in ('raw', 'res', 'hyb'):
                tag = f'S{E}_fmnist_{v}_{cfg}_s{s}'
                if not done(R_FPTM, tag):
                    cpu_jobs.append((tag, ['python3', f'{H}/src/fptm_run.py', f'{W}/{v}', cfg, str(E), s, tag, R_FPTM]))
print(f'{len(cpu_jobs)} CPU jobs, {len(gpu_jobs)} GPU jobs, {E} epochs', flush=True)
lock = threading.Lock()


def worker(q, env_extra):
    while True:
        try: tag, cmd = q.get_nowait()
        except queue.Empty: return
        env = dict(os.environ, **env_extra); t0 = time.time()
        with open(os.path.join(LOGDIR, f'{tag}.out'), 'w') as fo:
            rc = subprocess.run(cmd, stdout=fo, stderr=subprocess.STDOUT, env=env).returncode
        with lock: print(f'{"OK  " if rc == 0 else "FAIL"} {tag} {time.time() - t0:.0f} s', flush=True)


qc, qg = queue.Queue(), queue.Queue()
# large datasets first, so that the long jobs start early
order = {d: i for i, d in enumerate(reversed(DS))}
for j in sorted(cpu_jobs, key=lambda j: order.get(j[0].split('_')[1], 0)): qc.put(j)
for j in sorted(gpu_jobs, key=lambda j: order.get(j[0].split('_')[1], 0)): qg.put(j)
th = [threading.Thread(target=worker, args=(qc, {})) for _ in range(NF)]
th += [threading.Thread(target=worker, args=(qg, {'CUDA_VISIBLE_DEVICES': g})) for g in GPUS]
for t in th: t.start()
for t in th: t.join()
print('ALL_DONE', flush=True)
