"""Run the Julia FPTM driver on a prepared bit dataset and append the summary to a CSV."""
import subprocess, sys, os, re, csv, time
ROOT = os.path.join(os.path.dirname(__file__), '..')
JULIA = os.environ.get('JULIA', 'julia')
THREADS = os.environ.get('JULIA_THREADS', '2')
CONFIGS = {  # (clauses per class, half positive and half negative, T, S, L, LF)
    'c20': (20, 20, 200, 150, 75), 'c100': (100, 20, 200, 16, 8), 'c200': (200, 20, 200, 16, 8),
    'c512': (512, 32, 200, 16, 8)}

def run(datadir, cfg, epochs, seed, tag, results_csv, incl=200):
    c = CONFIGS[cfg]
    os.makedirs(os.path.join(ROOT, 'logs'), exist_ok=True)
    log = os.path.join(ROOT, 'logs', f'{tag}_{cfg}_s{seed}.csv')
    t0 = time.time()
    subprocess.run([JULIA, '-t', THREADS, os.path.join(ROOT, 'src', 'run_fptm.jl'), datadir, *map(str, c),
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
