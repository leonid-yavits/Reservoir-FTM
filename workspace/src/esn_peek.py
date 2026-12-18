import csv, json
old = json.load(open('paper/gen/acc.json')); ds = old['ds']; cols = old['cols']; A = old['acc']
O = {d: dict(zip(cols, A[i])) for i, d in enumerate(ds)}
N = {}
for r in csv.DictReader(open('results/esn_fptm.csv')):
    _, d, v = r['tag'].split('_'); N.setdefault(d, {})['RvFTM' if v == 'res' else 'RvFTM-H'] = 100 * float(r['test_at_best_val'])
bv = {}
for r in csv.DictReader(open('results/esn_baselines.csv')):
    d = r['tag'].split('_')[1]; k = {'ridge_states': 'RC-ridge', 'logreg_bits': 'LogReg-res'}.get(r['readout'])
    if k and float(r['val_acc']) > bv.get((d, k), -1): bv[(d, k)] = float(r['val_acc']); N.setdefault(d, {})[k] = 100 * float(r['test_acc'])
for r in csv.DictReader(open('results/esn_tm.csv')):
    p, d = r['tag'].split('_')
    if p in ('ETV', 'ETC'): N.setdefault(d, {})['TM-res' if p == 'ETV' else 'CoTM-res'] = 100 * float(r['test_at_best_val'])
for r in csv.DictReader(open('results/cotm15_raw.csv')):
    N.setdefault(r['tag'].split('_')[1], {})['CoTM'] = 100 * float(r['test_at_best_val'])
ks = ['RvFTM', 'RvFTM-H', 'TM-res', 'CoTM', 'CoTM-res', 'RC-ridge', 'LogReg-res']
print(f"{'ds':12s} FPTM  " + ' '.join(f'{k:>15s}' for k in ks))
for d in ds:
    if d not in N: continue
    print(f"{d:12s} {O[d]['FPTM']:5.1f} " + ' '.join(f"{N[d].get(k, float('nan')):6.2f}({O[d][k]:6.2f})" for k in ks))
