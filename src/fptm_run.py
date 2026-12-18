"""Run the Julia FPTM driver on a prepared bit dataset and append the summary to a CSV."""
import subprocess, sys, os, re, csv, time
ROOT = os.path.join(os.path.dirname(__file__), '..')
CONFIGS = {  # (clauses per class, T, S, L, LF) -- from the reference FPTM MNIST example settings
    'c20': (20, 20, 200, 150, 75), 'c200': (200, 20, 200, 16, 8),
    'c512': (512, 32, 200, 16, 8), 'c2000': (2000, 64, 400, 12, 4),
    'txt200': (200, 32, 2000, 100, 10), 'txt20': (20, 32, 2000, 100, 10), 'wos100': (100, 32, 400, 40, 20), 'c100': (100, 20, 200, 16, 8)}

def run(datadir, cfg, epochs, seed, tag, results_csv, incl=200):
    c = CONFIGS[cfg]
    logdir = os.environ.get('LOGDIR', os.path.join(ROOT, 'logs')); os.makedirs(logdir, exist_ok=True)
    log = os.path.join(logdir, f'{tag}_{cfg}_s{seed}.csv')
    t0 = time.time()
    subprocess.run([os.environ.get('JULIA', 'julia'), '-t', os.environ.get('FPTM_THREADS', '8'), os.path.join(ROOT, 'src', 'run_fptm.jl'), datadir, *map(str, c),
                    str(epochs), str(seed), log, str(incl)], check=True)
    s = open(log).read().strip().splitlines()[-1]
    kv = dict(re.findall(r'(\w+)=([\d.]+)', s))
    row = {'tag': tag, 'cfg': cfg, 'seed': seed, 'epochs': epochs, 'wall_s': round(time.time() - t0, 1), **kv}
    new = not os.path.exists(results_csv)
    with open(results_csv, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)
    print(row, flush=True)
    return row

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6])
