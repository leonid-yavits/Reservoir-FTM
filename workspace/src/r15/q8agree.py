import os, sys, subprocess, numpy as np, json
DS = "weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360".split()
out = {}
for d in DS:
    W = f'/home/claude/rvftm/work/Q8_{d}'
    if not os.path.exists(f'{W}/meta.json'):
        subprocess.run(['python3', '/home/claude/rvftm/h100r2/src/prep_r2.py', d, W, 'q8', '1'], check=True, stdout=subprocess.DEVNULL)
    r = {}
    for s in ('test',):
        n, dd = map(int, open(f'{W}/res/{s}.hdr').read().split())
        a = np.unpackbits(np.fromfile(f'{W}/res/{s}.xbin', np.uint8).reshape(n, -1), axis=1, bitorder='little')[:, :dd]
        b = np.unpackbits(np.fromfile(f'/home/claude/rvftm/work/{d}_LESN/res/{s}.xbin', np.uint8).reshape(n, -1), axis=1, bitorder='little')[:, :dd]
        r[s] = float((a != b).mean())
    out[d] = r['test']; print(d, out[d], flush=True)
    json.dump(out, open('/home/claude/rvftm/results/q8_bitflip.json', 'w'), indent=1)
