"""ABLATION (no-tanh) table: RvFTM / RvFTM-H with tanh (main results) vs linear reservoir (no tanh)."""
import csv
main = {r[0]: r for r in csv.reader(open('results/image_comparison.csv'))}
N = {'fmnist': 'Fashion-MNIST', 'plantvillage': 'PlantVillage', 'fruits360': 'Fruits-360', 'mtile': 'Magnetic tile defects',
     'signdigits': 'Sign-language digits', 'facemask': 'Face mask', 'pavements': 'Pavement types', 'animals6': 'Animals (6)',
     'carbon': 'Carbon defects', 'brainmri': 'Brain MRI', 'intel6': 'Intel scenes', 'eurosat': 'EuroSAT', 'malaria': 'Malaria cells',
     'crack': 'Concrete crack', 'gtsrb': 'GTSRB', 'weather': 'Weather', 'ham10000': 'HAM10000 (subset)', 'fer2013': 'FER-2013'}
abl = {}
for r in csv.DictReader(open('results/ABLATION_NOTANH_fptm.csv')):
    _, _, ds, v = r['tag'].split('_'); abl[(ds, v)] = 100 * float(r['test_at_best_val'])
out = [['Dataset', 'RvFTM (tanh)', 'RvFTM (no tanh)', 'Delta', 'RvFTM-H (tanh)', 'RvFTM-H (no tanh)', 'Delta']]
for ds, name in N.items():
    m = main[name]; a, b = float(m[2]), float(m[3]); x, y = abl.get((ds, 'res')), abl.get((ds, 'hyb'))
    f = lambda v: '' if v is None else f'{v:.2f}'
    out.append([name, f(a), f(x), f(None if x is None else x - a), f(b), f(y), f(None if y is None else y - b)])
w = csv.writer(open('results/ABLATION_NOTANH_table.csv', 'w', newline='')); w.writerows(out)
for r in out: print(','.join(r))
