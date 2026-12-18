"""Resume driver: runs a stream's job list, skipping jobs whose result row already exists."""
import sys, csv, os, subprocess
R = 'results'
def have(f, pred):
    p = os.path.join(R, f)
    return os.path.exists(p) and any(pred(r) for r in csv.DictReader(open(p)))
def fptm(ds, v): 
    if not have('fptm_newimg.csv', lambda r: r['tag'] == f'{ds}_{v}_F32k5p4L3'):
        subprocess.run(['python3', 'src/fptm_run.py', f'work/{ds}_F32k5p4L3/{v}', 'c100', '15', '1', f'{ds}_{v}_F32k5p4L3', f'{R}/fptm_newimg.csv'])
def base(ds):
    if not have('baselines_newimg.csv', lambda r: r['tag'] == f'{ds}_F32k5p4L3'):
        subprocess.run(['python3', 'src/baselines.py', f'work/{ds}_F32k5p4L3', f'{ds}_F32k5p4L3', f'{R}/baselines_newimg.csv'])
def tm(ds, v, kind, C, T, E):
    if not have('tm_compare.csv', lambda r: r['tag'] == f'{ds}_{v}' and r['model'] == kind):
        subprocess.run(['python3', 'src/tm_run.py', f'work/{ds}_F32k5p4L3/{v}', kind, str(C), str(T), '10', str(E), '1', f'{ds}_{v}', f'{R}/tm_compare.csv'])
NEW = ['weather', 'carbon', 'ham10000', 'brainmri', 'intel6', 'eurosat', 'malaria', 'fer2013', 'crack', 'gtsrb']
ALL = ['weather', 'carbon', 'mtile', 'signdigits', 'facemask', 'pavements', 'ham10000', 'pets', 'brainmri', 'animals6', 'cub200',
       'intel6', 'eurosat', 'malaria', 'fer2013', 'crack', 'gtsrb', 'fmnist', 'plantvillage', 'fruits360']
if sys.argv[1] == 'A':
    for v in ('raw', 'res'): tm('fruits360', v, 'vanilla', 100, 25, 8)
    for ds in NEW:
        for v in ('raw', 'res'): tm(ds, v, 'vanilla', 100, 25, 15)
elif sys.argv[1] == 'B':
    for ds in NEW:
        for v in ('raw', 'res', 'hyb'): fptm(ds, v)
        base(ds)
    for ds in ALL:
        for v in ('raw', 'res'): tm(ds, v, 'coalesced', 2000, 2000, 5)
if sys.argv[1] == 'C':
    def running(tag): return subprocess.run(['pgrep', '-f', f' {tag} '], capture_output=True).returncode == 0
    for ds in reversed([d for d in ALL if d != 'fruits360']):
        for v in ('raw', 'res'):
            if not running(f'{ds}_{v}'): tm(ds, v, 'coalesced', 2000, 2000, 5)
