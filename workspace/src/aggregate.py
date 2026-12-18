"""Build the image comparison table from all result CSVs (test accuracy at the validation-selected epoch)."""
import csv, glob, os, collections
R = os.path.join(os.path.dirname(__file__), '..', 'results')
T = collections.defaultdict(dict)
N = {'fmnist': 'Fashion-MNIST', 'plantvillage': 'PlantVillage', 'fruits360': 'Fruits-360', 'mtile': 'Magnetic tile defects',
     'signdigits': 'Sign-language digits', 'facemask': 'Face mask', 'pavements': 'Pavement types', 'pets': 'Oxford-IIIT Pets',
     'animals6': 'Animals (6)', 'cub200': 'CUB birds', 'carbon': 'Carbon defects', 'brainmri': 'Brain MRI', 'intel6': 'Intel scenes',
     'eurosat': 'EuroSAT', 'malaria': 'Malaria cells', 'crack': 'Concrete crack', 'gtsrb': 'GTSRB', 'weather': 'Weather',
     'ham10000': 'HAM10000 (subset)', 'fer2013': 'FER-2013'}


def rows(f):
    return list(csv.DictReader(open(f))) if os.path.exists(f) else []


for f in ['plantvillage.csv', 'fruits360.csv', 'fptm_newimg.csv']:
    for r in rows(os.path.join(R, f)):
        ds, v = r['tag'].split('_')[0], r['tag'].split('_')[1]
        T[ds][{'raw': 'FPTM', 'res': 'RvFTM', 'hyb': 'RvFTM-H'}[v]] = float(r['test_at_best_val'])
for f, tag, key in [('fmnist_stage2.csv', 'fmnist_raw', 'FPTM'), ('fmnist_stage1.csv', 'fmnist_res_F32k5p4L3', 'RvFTM'),
                    ('fmnist_stage2.csv', 'fmnist_hyb_F32k5p4L3', 'RvFTM-H')]:
    for r in rows(os.path.join(R, f)):
        if r['tag'] == tag and r['cfg'] == 'c200': T['fmnist'][key] = float(r['test_at_best_val'])
for f in glob.glob(os.path.join(R, '*baselines*.csv')):
    for r in rows(f):
        ds = r['tag'].split('_')[0]
        if r['readout'] == 'ridge_states': T[ds]['RC-ridge'] = float(r['test_acc'])
        if r['readout'] == 'logreg_bits': T[ds]['LogReg-res'] = float(r['test_acc'])
for r in rows(os.path.join(R, 'tm_compare.csv')):
    ds, v = r['tag'].split('_')
    T[ds][('TM' if r['model'] == 'vanilla' else 'CoTM') + ('' if v == 'raw' else '-res')] = float(r['test_at_best_val'])
cols = ['FPTM', 'RvFTM', 'RvFTM-H', 'TM', 'TM-res', 'CoTM', 'CoTM-res', 'RC-ridge', 'LogReg-res']
with open(os.path.join(R, 'image_comparison.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['dataset'] + cols)
    for ds in N:
        if ds in T: w.writerow([N[ds]] + [f'{100*T[ds][c]:.2f}' if c in T[ds] else '' for c in cols])
print(open(os.path.join(R, 'image_comparison.csv')).read())
