"""Paper analysis: tables (LaTeX), statistics, memory model and figures for the reservoir FPTM paper.
All numbers are read from measured result CSVs and logs. Nothing is typed in by hand."""
from decimal import Decimal, ROUND_HALF_UP
RAWACC = {}
import csv, os, glob, json, collections
import numpy as np
from scipy.stats import wilcoxon
from sklearn.metrics import f1_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

ROOT = os.path.join(os.path.dirname(__file__), '..')
R, L, D = (os.path.join(ROOT, x) for x in ('results', 'logs', 'data'))
OUT = os.path.join(ROOT, 'paper'); FIG = os.path.join(OUT, 'figs'); GEN = os.path.join(OUT, 'gen')
os.makedirs(FIG, exist_ok=True); os.makedirs(GEN, exist_ok=True)

DS = ['fmnist', 'plantvillage', 'fruits360', 'mtile', 'signdigits', 'facemask', 'pavements', 'pets', 'animals6', 'cub200',
      'carbon', 'brainmri', 'intel6', 'eurosat', 'malaria', 'crack', 'gtsrb', 'weather', 'ham10000', 'fer2013']
NAME = {'fmnist': 'Fashion-MNIST', 'plantvillage': 'PlantVillage', 'fruits360': 'Fruits-360', 'mtile': 'Magnetic tile',
        'signdigits': 'Sign digits', 'facemask': 'Face mask', 'pavements': 'Pavement types', 'pets': 'Oxford-IIIT Pet',
        'animals6': 'Animals (6)', 'cub200': 'CUB birds', 'carbon': 'Carbon defects', 'brainmri': 'Brain MRI',
        'intel6': 'Intel scenes', 'eurosat': 'EuroSAT', 'malaria': 'Malaria cells', 'crack': 'Concrete crack',
        'gtsrb': 'GTSRB', 'weather': 'Weather', 'ham10000': 'HAM10000', 'fer2013': 'FER-2013'}
DOMAIN = {'fmnist': 'Apparel', 'plantvillage': 'Crop disease', 'fruits360': 'Produce', 'mtile': 'Industrial defects',
          'signdigits': 'Gesture', 'facemask': 'Faces', 'pavements': 'Street surfaces', 'pets': 'Fine grained animals',
          'animals6': 'Animals', 'cub200': 'Fine grained birds', 'carbon': 'Material defects', 'brainmri': 'Medical (MRI)',
          'intel6': 'Natural scenes', 'eurosat': 'Remote sensing', 'malaria': 'Medical (microscopy)',
          'crack': 'Civil infrastructure', 'gtsrb': 'Traffic signs', 'weather': 'Weather', 'ham10000': 'Medical (dermatoscopy)',
          'fer2013': 'Facial expression'}
CITE = {'fmnist': 'xiao2017fmnist', 'plantvillage': 'hughes2015plantvillage', 'fruits360': 'muresan2018fruits',
        'mtile': 'huang2020mtile', 'signdigits': 'mavi2020signdigits', 'pets': 'parkhi2012pets', 'cub200': 'wah2011cub',
        'brainmri': 'nickparvar2021brain', 'intel6': 'intel2018scenes', 'eurosat': 'helber2019eurosat',
        'malaria': 'rajaraman2018malaria', 'crack': 'ozgenel2019crack', 'gtsrb': 'stallkamp2012gtsrb',
        'weather': 'ajayi2018weather', 'ham10000': 'tschandl2018ham', 'fer2013': 'goodfellow2013fer',
        'facemask': 'deb2020facemask', 'pavements': 'vestena2024pavements', 'carbon': 'silenzi2023carbon'}
COLS = ['FPTM', 'RvFTM', 'RvFTM-H', 'TM', 'TM-res', 'CoTM', 'CoTM-res', 'RC-ridge', 'LogReg-res']
TEXCOL = ['FPTM', 'RvFTM', 'RvFTM-H', 'TM', 'TM$_\\mathrm{R}$', 'CoTM', 'CoTM$_\\mathrm{R}$', 'Ridge$_\\mathrm{S}$',
          'LogReg$_\\mathrm{R}$']
TMCOLS = COLS[:7]


def rows(f):
    return list(csv.DictReader(open(f))) if os.path.exists(f) else []


# ------------------------------------------------------------------ accuracy and macro-F1
ACC, F1, LIT, EPO, VAL, TPE = (collections.defaultdict(dict) for _ in range(6))
for f in ['plantvillage.csv', 'fruits360.csv', 'fptm_newimg.csv']:
    for r in rows(os.path.join(R, f)):
        ds, v = r['tag'].split('_')[:2]
        k = {'raw': 'FPTM', 'res': 'RvFTM', 'hyb': 'RvFTM-H'}[v]
        ACC[ds][k] = float(r['test_at_best_val']); LIT[ds][k] = int(r['literals']); EPO[ds][k] = int(r['epochs'])
        VAL[ds][k] = float(r['best_val']); TPE[ds][k] = float(r['wall_s']) / int(r['epochs'])
        p = os.path.join(L, f"{r['tag']}_{r['cfg']}_s1.csv.pred")
        if os.path.exists(p):
            a = np.loadtxt(p, delimiter=',', dtype=int); F1[ds][k] = f1_score(a[:, 1], a[:, 0], average='macro')
for f, tag, key in [('fmnist_stage2.csv', 'fmnist_raw', 'FPTM'), ('fmnist_stage1.csv', 'fmnist_res_F32k5p4L3', 'RvFTM'),
                    ('fmnist_stage2.csv', 'fmnist_hyb_F32k5p4L3', 'RvFTM-H')]:
    for r in rows(os.path.join(R, f)):
        if r['tag'] == tag and r['cfg'] == 'c200':
            ACC['fmnist'][key] = float(r['test_at_best_val']); LIT['fmnist'][key] = int(r['literals']); EPO['fmnist'][key] = 15
            VAL['fmnist'][key] = float(r['best_val']); TPE['fmnist'][key] = float(r['wall_s']) / int(r['epochs'])
            p = os.path.join(L, f"{tag}_c200_s1.csv.pred")
            if os.path.exists(p):
                a = np.loadtxt(p, delimiter=',', dtype=int); F1['fmnist'][key] = f1_score(a[:, 1], a[:, 0], average='macro')
PARAM = collections.defaultdict(dict); BVAL = {}; FIT = collections.defaultdict(dict)
for f in sorted(glob.glob(os.path.join(R, '*baselines*.csv'))) + [os.path.join(R, 'gridext.csv'), os.path.join(R, 'gridext2.csv')]:
    for r in rows(f):
        ds = r['tag'].split('_')[0]
        k = {'ridge_states': 'RC-ridge', 'logreg_bits': 'LogReg-res'}.get(r['readout'])
        if not k: continue
        if (ds, k) in BVAL and float(r['val_acc']) <= BVAL[(ds, k)]: continue  # keep the validation-best setting
        BVAL[(ds, k)] = float(r['val_acc']); FIT[ds][k] = float(r['fit_s'])
        ACC[ds][k] = float(r['test_acc']); F1[ds][k] = float(r['test_macroF1']); PARAM[ds][k] = r['param']
TMEPO = {}
for r in rows(os.path.join(R, 'tm_compare.csv')):
    ds, v = r['tag'].split('_')
    k = ('TM' if r['model'] == 'vanilla' else 'CoTM') + ('' if v == 'raw' else '-res')
    ACC[ds][k] = float(r['test_at_best_val']); F1[ds][k] = float(r['test_macroF1']); TMEPO[(ds, k)] = int(r['epochs'])
    PARAM[ds][k] = r['clauses']

# ---- echo state reservoir (LocalESN) runs replace all reservoir dependent results; CoTM on pixels uses 15 epochs
for r in rows(os.path.join(R, 'esn_fptm.csv')):
    _, ds, v = r['tag'].split('_'); k = {'res': 'RvFTM', 'hyb': 'RvFTM-H'}[v]
    ACC[ds][k] = float(r['test_at_best_val']); LIT[ds][k] = int(r['literals']); EPO[ds][k] = int(r['epochs'])
    VAL[ds][k] = float(r['best_val']); TPE[ds][k] = float(r['wall_s']) / int(r['epochs'])
    p = os.path.join(L, f"{r['tag']}_{r['cfg']}_s1.csv.pred")
    if os.path.exists(p):
        a = np.loadtxt(p, delimiter=',', dtype=int); F1[ds][k] = f1_score(a[:, 1], a[:, 0], average='macro')
for k in ('RC-ridge', 'LogReg-res'):
    for ds in list(ACC):
        BVAL.pop((ds, k), None)
for r in rows(os.path.join(R, 'esn_baselines.csv')):
    ds = r['tag'].split('_')[1]
    k = {'ridge_states': 'RC-ridge', 'logreg_bits': 'LogReg-res'}.get(r['readout'])
    if not k: continue
    if (ds, k) in BVAL and float(r['val_acc']) <= BVAL[(ds, k)]: continue
    BVAL[(ds, k)] = float(r['val_acc']); FIT[ds][k] = float(r['fit_s'])
    ACC[ds][k] = float(r['test_acc']); F1[ds][k] = float(r['test_macroF1']); PARAM[ds][k] = r['param']
ESNTM = {}
for r in rows(os.path.join(R, 'esn_tm.csv')):
    pre, ds = r['tag'].split('_')
    if pre in ('ETV', 'ETC'):
        k = 'TM-res' if pre == 'ETV' else 'CoTM-res'
        ACC[ds][k] = float(r['test_at_best_val']); F1[ds][k] = float(r['test_macroF1']); TMEPO[(ds, k)] = int(r['epochs'])
        PARAM[ds][k] = r['clauses']
    ESNTM[(pre, ds)] = r
for r in rows(os.path.join(R, 'cotm15_raw.csv')):
    ds = r['tag'].split('_')[1]
    ACC[ds]['CoTM'] = float(r['test_at_best_val']); F1[ds]['CoTM'] = float(r['test_macroF1']); TMEPO[(ds, 'CoTM')] = int(r['epochs'])
    ESNTM[('CR15', ds)] = r
import copy as _copy
ACC15 = _copy.deepcopy(ACC)  # 15 epoch single machine results, kept for the multi seed table
# ---- 100 epoch runs (all TM models, all linear readouts, seed 1) replace the main comparison
RH, LH = os.path.join(R, 'h100'), os.path.join(L, 'h100')
E100 = os.environ.get('E100', '1') == '1'
SEEDS = (1, 2, 3)
MS = collections.defaultdict(lambda: collections.defaultdict(dict))    # 100 epoch per seed FPTM family and TM accuracies
LMS = collections.defaultdict(lambda: collections.defaultdict(dict))   # 100 epoch per seed linear readouts
if E100:
    acc_s, val_s, lit_s, epo_s, f1_s = [collections.defaultdict(dict) for _ in range(5)]
    for r in rows(os.path.join(RH, 'fptm.csv')):
        if not r['tag'].startswith('F100_'): continue
        _, ds, v, sd = r['tag'].split('_'); k = {'raw': 'FPTM', 'res': 'RvFTM', 'hyb': 'RvFTM-H'}[v]; sd = int(sd[1:])
        acc_s[(ds, k)][sd] = float(r['test_at_best_val']); val_s[(ds, k)][sd] = float(r['best_val'])
        lit_s[(ds, k)][sd] = int(r['literals']); epo_s[(ds, k)][sd] = int(r['epoch'])
        pf = os.path.join(LH, f"{r['tag']}_{r['cfg']}_s{sd}.csv.pred")
        if os.path.exists(pf):
            a = np.loadtxt(pf, delimiter=',', dtype=int); f1_s[(ds, k)][sd] = f1_score(a[:, 1], a[:, 0], average='macro')
    tmrows = collections.defaultdict(dict); TMLIT_S = collections.defaultdict(dict)
    for r in rows(os.path.join(RH, 'tm.csv')):
        pre, ds, v, sd = r['tag'].split('_'); sd = int(sd[1:])
        if pre == 'VD100': tmrows[('ETV2', ds)][sd] = r; continue
        k = ('TM' if pre == 'V100' else 'CoTM') + ('' if v == 'raw' else '-res')
        acc_s[(ds, k)][sd] = float(r['test_at_best_val']); f1_s[(ds, k)][sd] = float(r['test_macroF1']); epo_s[(ds, k)][sd] = int(r['epoch'])
        PARAM[ds][k] = r['clauses']
        TMLIT_S[(ds, k)][sd] = int(r['literals'])
        if k == 'CoTM-res': tmrows[('ETC', ds)][sd] = r
    lb = {}; PARAM_S = collections.defaultdict(dict)
    for r in rows(os.path.join(RH, 'linear.csv')) + (rows(os.path.join(RH, 'linear_ext.csv')) if os.path.exists(os.path.join(RH, 'linear_ext.csv')) else []):
        if r['tag'] == 'tag': continue
        _, ds, sd = r['tag'].split('_'); sd = int(sd[1:])
        k = {'ridge_states': 'RC-ridge', 'logreg_bits': 'LogReg-res'}.get(r['readout'])
        if not k: continue
        key = (ds, k, sd)
        if key in lb and float(r['val_acc']) <= lb[key]: continue
        lb[key] = float(r['val_acc']); acc_s[(ds, k)][sd] = float(r['test_acc']); f1_s[(ds, k)][sd] = float(r['test_macroF1'])
        val_s[(ds, k)][sd] = float(r['val_acc'])
        PARAM_S[(ds, k)][sd] = r['param']
    for (ds, k), dct in acc_s.items():
        assert len(dct) == 3, (ds, k, dct)
        ACC[ds][k] = float(Decimal(repr(round(float(np.mean(list(dct.values()))), 9))).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))
        RAWACC.setdefault(ds, {})[k] = float(np.mean(list(dct.values())))
        if f1_s[(ds, k)]: F1[ds][k] = float(np.mean(list(f1_s[(ds, k)].values())))
        if lit_s[(ds, k)]: LIT[ds][k] = int(round(np.mean(list(lit_s[(ds, k)].values()))))
        if val_s[(ds, k)]: VAL[ds][k] = float(np.mean(list(val_s[(ds, k)].values())))
        if k in ('FPTM', 'RvFTM', 'RvFTM-H'): EPO[ds][k] = float(np.mean(list(epo_s[(ds, k)].values())))
        elif k in ('TM', 'TM-res', 'CoTM', 'CoTM-res'): TMEPO[(ds, k)] = float(np.mean(list(epo_s[(ds, k)].values())))
        (LMS if k in ('RC-ridge', 'LogReg-res') else MS)[ds][k] = dict(dct)
    ESNTM = {}
    for key, dct in tmrows.items():
        rr = dict(dct[1])
        for f in ('test_at_best_val', 'literals', 'test_macroF1'):
            rr[f] = str(np.mean([float(x[f]) for x in dct.values()]))
        rr['literals'] = str(int(round(float(rr['literals']))))
        ESNTM[key] = rr
    for k in ('RC-ridge', 'LogReg-res'):
        for ds in list(ACC):
            if k in VAL[ds]: BVAL[(ds, k)] = VAL[ds][k]
A = np.array([[100 * ACC[d][c] for c in COLS] for d in DS])
FM = np.array([[100 * F1[d].get(c, np.nan) for c in COLS] for d in DS])
json.dump({'acc': A.tolist(), 'f1': FM.tolist(), 'ds': DS, 'cols': COLS}, open(os.path.join(GEN, 'acc.json'), 'w'))


from decimal import Decimal, ROUND_HALF_UP
def r2(v): return str(Decimal(repr(round(float(v), 6))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def fmt_table(M, fname, caption_note=None, rows_mask=None, raw=None):
    lines = []
    for i, d in enumerate(DS):
        best = np.nanmax(M[i]); cells = []
        for j, c in enumerate(COLS):
            v = M[i, j]
            s = 'n/a' if np.isnan(v) else r2(v)
            if not np.isnan(v) and not np.isnan(M[i]).any() and abs(v - best) < 1e-9: s = '\\textbf{' + s + '}'
            cells.append(s)
        lines.append(f'{NAME[d]} & ' + ' & '.join(cells) + ' \\\\')
    # mean and mean rank
    ranks = np.array([(-np.nan_to_num(M[i], nan=-1)).argsort().argsort() + 1 for i in range(len(DS))], float)
    # average ranks with ties
    from scipy.stats import rankdata
    ranks = np.array([rankdata(-np.nan_to_num(M[i], nan=-1e9), method='average') for i in range(len(DS))])
    keep = ~np.isnan(M).any(1)
    MR = np.vectorize(lambda v: float(r2(v)))(np.where(np.isnan(M), 0, M))
    ranks = np.array([rankdata(-MR[i], method='average') for i in range(len(DS)) if keep[i]])
    mean = (M if raw is None else raw)[keep].mean(0); mr = ranks.mean(0)
    lab = '' if keep.all() else f' ({int(keep.sum())} sets)'
    lines.append('\\midrule')
    lines.append(f'Mean{lab} & ' + ' & '.join(('\\textbf{%s}' if abs(v - mean.max()) < 1e-9 else '%s') % r2(v) for v in mean) + ' \\\\')
    lines.append(f'Mean rank{lab} & ' + ' & '.join(('\\textbf{%s}' if abs(v - mr.min()) < 1e-9 else '%s') % r2(v) for v in mr) + ' \\\\')
    open(os.path.join(GEN, fname), 'w').write('\n'.join(lines) + '\n')
    return mean, mr


AR = np.array([[100 * RAWACC.get(d, {}).get(c, ACC[d][c]) for c in COLS] for d in DS])
meanA, rankA = fmt_table(A, 'tab_acc_rows.tex', raw=AR)
meanF, rankF = fmt_table(FM, 'tab_f1_rows.tex')

# ------------------------------------------------------------------ statistics
S = {}
idx = {c: j for j, c in enumerate(COLS)}
best_rv = np.maximum(A[:, idx['RvFTM']], A[:, idx['RvFTM-H']])


def wil(x, y):
    d = x - y
    w = int((d > 0).sum()); l = int((d < 0).sum()); t = int((d == 0).sum())
    p = wilcoxon(x, y).pvalue if np.any(d != 0) else 1.0
    return dict(wins=w, ties=t, losses=l, p=float(p), mean_diff=float(d.mean()), median_diff=float(np.median(d)))


for a, b in [('RvFTM', 'FPTM'), ('RvFTM-H', 'FPTM'), ('RvFTM', 'TM'), ('RvFTM', 'TM-res'), ('RvFTM', 'CoTM'),
             ('RvFTM', 'CoTM-res'), ('RvFTM', 'RC-ridge'), ('RvFTM', 'LogReg-res'), ('RvFTM-H', 'RC-ridge'),
             ('RvFTM-H', 'LogReg-res'), ('TM-res', 'TM'), ('CoTM-res', 'CoTM')]:
    S[f'{a} vs {b}'] = wil(A[:, idx[a]], A[:, idx[b]])
from scipy.stats import t as _t
_d = A[:, idx['RvFTM']] - A[:, idx['LogReg-res']]; _se = _d.std(ddof=1) / np.sqrt(len(_d)); _q = _t.ppf(0.975, len(_d) - 1)
S['RvFTM vs LogReg ci95'] = [float(_d.mean() - _q * _se), float(_d.mean() + _q * _se)]
_tost = lambda M: float(max(1 - _t.cdf((_d.mean() + M) / _se, len(_d) - 1), _t.cdf((_d.mean() - M) / _se, len(_d) - 1)))
S['RvFTM vs LogReg tost p'] = {'1.5': _tost(1.5), '2.0': _tost(2.0)}
S['grid edge hits'] = dict(logreg_min=sum(1 for d in DS if PARAM[d].get('LogReg-res') in ('0.001',)),
                           ridge_min=sum(1 for d in DS if PARAM[d].get('RC-ridge') in ('0.01',)))
# validation-selected variant (RvFTM or RvFTM-H per dataset, chosen on validation accuracy)
selH = np.array([VAL[d]['RvFTM-H'] > VAL[d]['RvFTM'] for d in DS])
sel = np.where(selH, A[:, idx['RvFTM-H']], A[:, idx['RvFTM']])
S['val-selected uses H on'] = int(selH.sum())
S['val-selected mean'] = float(sel.mean())
for b in ['FPTM', 'RC-ridge', 'LogReg-res', 'CoTM-res', 'TM-res']:
    S[f'sel vs {b}'] = wil(sel, A[:, idx[b]])
S['sel over best CoTM'] = float((sel - A[:, 5:7].max(1)).mean()); S['sel over best TM'] = float((sel - A[:, 3:5].max(1)).mean())
# Friedman test over the nine models and Holm-corrected Wilcoxon tests of RvFTM and of RvFTM-H against the seven baselines
from scipy.stats import friedmanchisquare
S['friedman p'] = float(friedmanchisquare(*[A[:, j] for j in range(9)]).pvalue)
for ref in ('RvFTM', 'RvFTM-H'):
    others = [c for c in COLS if c not in ('RvFTM', 'RvFTM-H')]
    ps = [(c, wilcoxon(A[:, idx[ref]], A[:, idx[c]]).pvalue) for c in others]
    order_ = sorted(ps, key=lambda t: t[1]); m = len(ps); adj = {}; run = 0
    for i, (c, pv) in enumerate(order_):
        run = max(run, min(1.0, (m - i) * pv)); adj[c] = run
    S[f'holm {ref}'] = {c: float(v) for c, v in adj.items()}
# macro-F1 over the datasets where all models have a value
keep = ~np.isnan(FM).any(1); S['f1 sets'] = int(keep.sum())
S['f1 mean19'] = dict(zip(COLS, map(float, FM[keep].mean(0))))
S['f1 RvFTM vs LogReg'] = wil(FM[keep][:, idx['RvFTM']], FM[keep][:, idx['LogReg-res']])
S['f1 RvFTM vs FPTM'] = wil(FM[keep][:, idx['RvFTM']], FM[keep][:, idx['FPTM']])
S['f1 RvFTM vs CoTM-res'] = wil(FM[keep][:, idx['RvFTM']], FM[keep][:, idx['CoTM-res']])
S['f1 RvFTM vs RC-ridge'] = wil(FM[keep][:, idx['RvFTM']], FM[keep][:, idx['RC-ridge']])
# training time per epoch, same FPTM implementation
# epoch times from the dedicated timing pass (FPTM and RvFTM run back to back, no other job): mean of epochs 2 and 3
def _tlog(d, v):
    cfg_ = 'c200' if d == 'fmnist' else 'c100'
    f = os.path.join(L, f'TIME_{d}_{v}_{cfg_}_s1.csv')
    if not os.path.exists(f): return float('nan'), float('nan')
    er = [r for r in csv.DictReader(l for l in open(f) if not l.startswith('#'))][1:]
    return float(np.mean([float(r['train_s']) for r in er])), float(np.mean([float(r['test_infer_s']) for r in er]))
EPT = {d: {'FPTM': _tlog(d, 'raw')[0], 'RvFTM': _tlog(d, 'res')[0]} for d in DS}
INF = {d: _tlog(d, 'res')[1] for d in DS}
tr = np.array([EPT[d]['RvFTM'] / EPT[d]['FPTM'] for d in DS])
S['time per epoch RvFTM/FPTM'] = dict(geomean=float(np.exp(np.log(tr).mean())), faster_on=int((tr < 1).sum()))
S['largest RvFTM gains'] = [DS[i] for i in np.argsort(-(A[:, 1] - A[:, 0]))[:5]]
S['mtile majority baselines'] = {c: [float(A[DS.index('mtile'), idx[c]]), float(FM[DS.index('mtile'), idx[c]])] for c in COLS}
tm_best = A[:, :7].argmax(1)
S['best TM model counts'] = {COLS[j]: int((tm_best == j).sum()) for j in range(7)}
S['overall best counts'] = {COLS[j]: int((A.argmax(1) == j).sum()) for j in range(9)}
S['mean acc'] = dict(zip(COLS, map(float, meanA))); S['mean rank'] = dict(zip(COLS, map(float, rankA)))
S['mean f1'] = dict(zip(COLS, map(float, meanF))); S['mean rank f1'] = dict(zip(COLS, map(float, rankF)))
gain = A[:, idx['RvFTM']] - A[:, idx['FPTM']]; gainH = A[:, idx['RvFTM-H']] - A[:, idx['FPTM']]
S['gain RvFTM over FPTM'] = dict(mean=float(gain.mean()), max=float(gain.max()), max_ds=DS[int(gain.argmax())],
                                 min=float(gain.min()), positive=int((gain > 0).sum()))
S['gain best Rv over FPTM'] = dict(mean=float((best_rv - A[:, 0]).mean()), max=float((best_rv - A[:, 0]).max()))
gc = best_rv - A[:, 5:7].max(1)
S['best Rv over best CoTM'] = dict(mean=float(gc.mean()), max=float(gc.max()), max_ds=DS[int(gc.argmax())])
gv = best_rv - A[:, 3:5].max(1)
S['best Rv over best vanilla TM'] = dict(mean=float(gv.mean()), max=float(gv.max()), max_ds=DS[int(gv.argmax())])

# ------------------------------------------------------------------ memory model (bytes)
def shapes(ds):
    if ds == 'fmnist': return 28, 28, 1
    return 32, 32, 3


NCLS = {}
for d in DS:
    if d == 'fmnist': NCLS[d] = 10
    else:
        z = np.load(os.path.join(D, d + '.npz')); NCLS[d] = len(np.unique(np.concatenate([z['ytr'], z['yte']])))
MEM = collections.defaultdict(dict); BITS = {}
for d in DS:
    H, W, C = shapes(d); K = NCLS[d]
    nstate = 32 * ((H - 4) // 4) * ((W - 4) // 4); dres = 3 * nstate
    draw = H * W * C * (4 if d == 'fmnist' else 2); dhyb = draw + dres
    BITS[d] = dict(raw=draw, res=dres, hyb=dhyb, states=nstate)
    res_bytes = 4 * (32 * 25 * C + 3 * 32 * 32 + 32) + 4 * 3 * nstate  # fp32 input filters, recurrent weights, biases, thresholds
    cpc = 200 if d == 'fmnist' else 100
    for k, dd in (('FPTM', draw), ('RvFTM', dres), ('RvFTM-H', dhyb)):
        lit = LIT[d][k]; nclauses = K * cpc  # cpc = clauses per class, half positive and half negative
        MEM[d][k] = 2 * lit + 2 * nclauses + (res_bytes if k != 'FPTM' else 0)  # 16-bit literal index, 16-bit list length
    tmc = int(PARAM[d].get('TM', 100))
    MEM[d]['TM'] = K * tmc * 2 * draw / 8
    MEM[d]['TM-res'] = K * tmc * 2 * dres / 8 + res_bytes
    MEM[d]['CoTM'] = 2000 * 2 * draw / 8 + 2000 * K * 4
    MEM[d]['CoTM-res'] = 2000 * 2 * dres / 8 + 2000 * K * 4 + res_bytes
    MEM[d]['RC-ridge'] = 4 * (nstate + 1) * K + res_bytes - 4 * 3 * nstate  # real states, no thresholds
    MEM[d]['LogReg-res'] = 4 * (dres + 1) * K + res_bytes
    MEM[d]['_reservoir'] = res_bytes
json.dump({'mem': MEM, 'bits': BITS, 'ncls': NCLS, 'lit': LIT}, open(os.path.join(GEN, 'mem.json'), 'w'), indent=1)
Mk = np.array([[MEM[d][c] / 1024 for c in COLS] for d in DS])
S['median memory KB'] = dict(zip(COLS, map(float, np.median(Mk, 0))))
S['geomean memory KB'] = dict(zip(COLS, map(float, np.exp(np.log(Mk).mean(0)))))
S['memory ratio TM-res / RvFTM (geomean)'] = float(np.exp(np.log(Mk[:, 4] / Mk[:, 1]).mean()))
S['memory ratio CoTM-res / RvFTM (geomean)'] = float(np.exp(np.log(Mk[:, 6] / Mk[:, 1]).mean()))
S['memory ratio LogReg / RvFTM (geomean)'] = float(np.exp(np.log(Mk[:, 8] / Mk[:, 1]).mean()))
S['memory ratio LogReg / RvFTM range'] = [float((Mk[:, 8] / Mk[:, 1]).min()), float((Mk[:, 8] / Mk[:, 1]).max())]
S['memory ratio RC-ridge / RvFTM (geomean)'] = float(np.exp(np.log(Mk[:, 7] / Mk[:, 1]).mean()))
S['memory ratio TM-res / RvFTM range'] = [float((Mk[:, 4] / Mk[:, 1]).min()), float((Mk[:, 4] / Mk[:, 1]).max())]
S['memory ratio CoTM-res / RvFTM range'] = [float((Mk[:, 6] / Mk[:, 1]).min()), float((Mk[:, 6] / Mk[:, 1]).max())]
S['RvFTM memory KB range'] = [float(Mk[:, 1].min()), float(Mk[:, 1].max())]
S['reservoir KB (32x32x3)'] = MEM['plantvillage']['_reservoir'] / 1024
S['filters KB (32x32x3)'] = 4 * (32 * 25 * 3 + 3 * 32 * 32 + 32) / 1024; S['thresholds KB (32x32x3)'] = 12 * 1568 / 1024
S['RvFTM fits within'] = {str(kb): int((Mk[:, 1] <= kb).sum()) for kb in (64, 128, 256)}
_r20 = [r for r in rows(os.path.join(RH, 'fptm.csv')) if r['tag'] == 'S100_fmnist_res_c20_s1'] if E100 else [r for r in rows(os.path.join(R, 'esn_sweep.csv')) if r['tag'] == 'ESW_fmnist_res_c20']
if _r20:
    S['fmnist RvFTM c20 KB'] = (2 * int(_r20[0]['literals']) + 2 * 20 * 10 + MEM['fmnist']['_reservoir']) / 1024
S['lit per clause RvFTM'] = {d: LIT[d]['RvFTM'] / (NCLS[d] * (200 if d == 'fmnist' else 100)) for d in DS}

# memory table rows (KB)
lines = []
for i, d in enumerate(DS):
    mn = Mk[i].min()
    lines.append(f'{NAME[d]} & {NCLS[d]} & ' + ' & '.join(('\\textbf{%s}' if abs(v - mn) < 1e-9 else '%s') % (
        f'{v:,.0f}' if v >= 100 else f'{v:.1f}') for v in Mk[i]) + ' \\\\')
gm = np.exp(np.log(Mk).mean(0))
lines.append('\\midrule')
lines.append('Geo. mean & & ' + ' & '.join(f'{v:,.0f}' for v in gm) + ' \\\\')
open(os.path.join(GEN, 'tab_mem_rows.tex'), 'w').write('\n'.join(lines) + '\n')

# dataset table rows
lines = []
for d in DS:
    if d == 'fmnist': ntr, nte = 60000, 10000
    else:
        z = np.load(os.path.join(D, d + '.npz')); ntr, nte = len(z['ytr']), len(z['yte'])
    maj = 10.0 if d == 'fmnist' else 100.0 * np.bincount(z['yte']).max() / nte
    nva = int(ntr * 0.1); c = f"~\\cite{{{CITE[d]}}}" if d in CITE else ''
    res = '28$\\times$28$\\times$1' if d == 'fmnist' else '32$\\times$32$\\times$3'
    lines.append(f'{NAME[d]}{c} & {DOMAIN[d]} & {NCLS[d]} & {ntr - nva:,} & {nva:,} & {nte:,} & {maj:.1f} \\\\')
open(os.path.join(GEN, 'tab_ds_rows.tex'), 'w').write('\n'.join(lines) + '\n')

# literal / training-time supplementary table
lines = []
for i, d in enumerate(DS):
    lines.append(f'{NAME[d]} & ' + ' & '.join(f"{LIT[d][k]:,}" for k in ('FPTM', 'RvFTM', 'RvFTM-H')) + ' & ' +
                 ' & '.join(f"{BITS[d][k]:,}" for k in ('raw', 'res', 'hyb')) + f" & {LIT[d]['RvFTM'] / (NCLS[d] * (200 if d == 'fmnist' else 100)):.1f}" + ' \\\\')
open(os.path.join(GEN, 'tab_lit_rows.tex'), 'w').write('\n'.join(lines) + '\n')

# training and reservoir time (supplementary)
lines = []; TT = {}
for d in DS:
    wd = f'{d}_LESN'
    mp = os.path.join(ROOT, 'work', wd, 'meta.json')
    _rt = os.path.join(R, 'res_timing.json')
    if os.path.exists(_rt):  # reservoir pass measured alone: ms per image times the number of images
        _ms = json.load(open(_rt))['28x28x1' if d == 'fmnist' else '32x32x3']
        _n = 70000 if d == 'fmnist' else sum(len(np.load(os.path.join(D, d + '.npz'))[k]) for k in ('ytr', 'yte'))
        rs = _ms * _n / 1e3
    else:
        rs = json.load(open(mp))['reservoir_s'] if os.path.exists(mp) else float('nan')
    ep = {k: EPO[d][k] for k in ('FPTM', 'RvFTM')}
    tf, trv = EPT[d]['FPTM'], EPT[d]['RvFTM']  # time per training epoch
    TT[d] = dict(res=rs, fptm=tf, rvftm=trv, logreg=FIT[d].get('LogReg-res', float('nan')))
    cfg = 'c200' if d == 'fmnist' else 'c100'
    nte_ = 10000 if d == 'fmnist' else len(np.load(os.path.join(D, d + '.npz'))['yte'])
    inf_us = 1e6 * INF[d] / nte_
    lg = os.path.join(ROOT, 'logs', f'E_{d}_res_{cfg}_s1.csv')
    TT_CONT = sum(float(r['train_s']) for r in csv.DictReader(l for l in open(lg) if not l.startswith('#'))) if os.path.exists(lg) else float('nan')
    TT[d]['infer_us'] = inf_us; TT[d]['rvftm_cont'] = TT_CONT
    lines.append(f"{NAME[d]} & {rs:,.1f} & {tf:,.1f} & {trv:,.1f} & {TT[d]['logreg']:,.1f} & {inf_us:,.1f} \\\\")
open(os.path.join(GEN, 'tab_time_rows.tex'), 'w').write('\n'.join(lines) + '\n')
S['train time RvFTM s median'] = float(np.median([TT[d]['rvftm'] for d in DS]))
S['infer us RvFTM median'] = float(np.nanmedian([TT[d]['infer_us'] for d in DS]))
S['infer us RvFTM range'] = [float(np.nanmin([TT[d]['infer_us'] for d in DS])), float(np.nanmax([TT[d]['infer_us'] for d in DS]))]
S['train time RvFTM s range'] = [float(min(TT[d]['rvftm'] for d in DS)), float(max(TT[d]['rvftm'] for d in DS))]
S['reservoir pass s max'] = float(np.nanmax([TT[d]['res'] for d in DS]))
_rpi = []
for d in DS:
    if d == 'fmnist': nall = 70000
    else:
        z = np.load(os.path.join(D, d + '.npz')); nall = len(z['ytr']) + len(z['yte'])
    _rpi.append(1e3 * TT[d]['res'] / nall)
S['reservoir ms per image range'] = [float(np.nanmin(_rpi)), float(np.nanmax(_rpi))]
S['reservoir dominates on'] = int(sum(1e3 * _rpi[i] > TT[d]['infer_us'] for i, d in enumerate(DS)))
S['cub RvFTM KB'] = MEM['cub200']['RvFTM'] / 1024
# hyperparameter selections (supplementary)
lines = []
for d in DS:
    _ps = lambda k: ' / '.join(f"{float(PARAM_S[(d, k)][q]):g}" for q in SEEDS) if E100 else PARAM[d].get(k, '--')
    lines.append(f"{NAME[d]} & {_ps('RC-ridge')} & {_ps('LogReg-res')} \\\\")
open(os.path.join(GEN, 'tab_reg_rows.tex'), 'w').write('\n'.join(lines) + '\n')

# ------------------------------------------------------------------ multiseed
if not E100:
    MS = collections.defaultdict(lambda: collections.defaultdict(dict))
    for d in DS:
        for k, v in (('FPTM', 'raw'), ('RvFTM', 'res'), ('RvFTM-H', 'hyb')):
            MS[d][k][1] = ACC15[d][k]
    for r in rows(os.path.join(R, 'multiseed_fptm.csv')):
        _, d, v, rs = r['tag'].split('_')
        if v == 'raw': MS[d]['FPTM'][int(rs[2:])] = float(r['test_at_best_val'])
    for r in rows(os.path.join(R, 'esn_multiseed_fptm.csv')):
        _, d, v, rs = r['tag'].split('_')
        MS[d][{'res': 'RvFTM', 'hyb': 'RvFTM-H'}[v]][int(rs[2:])] = float(r['test_at_best_val'])
    LMS = collections.defaultdict(lambda: collections.defaultdict(dict))
    for d in DS:
        for k in ('RC-ridge', 'LogReg-res'): LMS[d][k][1] = ACC15[d][k]
    _lb = {}
    for r in rows(os.path.join(R, 'esn_multiseed_lin.csv')):
        _, d, rs = r['tag'].split('_'); k = {'ridge_states': 'RC-ridge', 'logreg_bits': 'LogReg-res'}.get(r['readout'])
        if not k: continue
        key = (d, k, int(rs[2:]))
        if key in _lb and float(r['val_acc']) <= _lb[key]: continue
        _lb[key] = float(r['val_acc']); LMS[d][k][int(rs[2:])] = float(r['test_acc'])
lines = []; msds = []
for d in DS:
    if all(len(MS[d][k]) >= 3 for k in ('FPTM', 'RvFTM', 'RvFTM-H')):
        msds.append(d); cells = []
        means = {k: 100 * np.mean(list(MS[d][k].values())) for k in ('FPTM', 'RvFTM', 'RvFTM-H')}
        bm = max(means.values())
        for k in ('FPTM', 'RvFTM', 'RvFTM-H'):
            v = 100 * np.array(list(MS[d][k].values()))
            s = f'{r2(100 * ACC[d][k])} $\\pm$ {r2(v.std(ddof=1))}'
            cells.append('\\textbf{' + s + '}' if abs(v.mean() - bm) < 1e-9 else s)
        v = 100 * np.array(list(MS[d]['CoTM-res'].values())) if 'CoTM-res' in MS[d] else np.array([])
        cells.append(f"{r2(100 * ACC[d]['CoTM-res'])} $\\pm$ {r2(v.std(ddof=1))}" if len(v) >= 3 else 'n/a')
        for k in ('RC-ridge', 'LogReg-res'):
            v = 100 * np.array(list(LMS[d][k].values()))
            cells.append(f"{r2(100 * ACC[d][k])} $\\pm$ {r2(v.std(ddof=1))}" if len(v) >= 3 else 'n/a')
        lines.append(f'{NAME[d]} & ' + ' & '.join(cells) + ' \\\\')
open(os.path.join(GEN, 'tab_ms_rows.tex'), 'w').write('\n'.join(lines) + '\n')
S['multiseed datasets'] = len(msds)
if E100:
    _base = ('FPTM', 'TM', 'TM-res', 'CoTM', 'CoTM-res')
    S['per seed best TM'] = [int(sum(max(MS[d]['RvFTM'][sd], MS[d]['RvFTM-H'][sd]) > max(MS[d][b][sd] for b in _base) for d in DS)) for sd in SEEDS]
    S['per seed RvFTM gain'] = [float(100 * np.mean([MS[d]['RvFTM'][sd] - MS[d]['FPTM'][sd] for d in DS])) for sd in SEEDS]
    S['RvFTM std median'] = float(np.median([100 * np.std(list(MS[d]['RvFTM'].values()), ddof=1) for d in DS]))
if msds:
    fm = np.array([np.mean(list(MS[d]['FPTM'].values())) for d in msds]); rv = np.array([np.mean(list(MS[d]['RvFTM'].values())) for d in msds])
    hy = np.array([np.mean(list(MS[d]['RvFTM-H'].values())) for d in msds])
    S['multiseed RvFTM>FPTM'] = int((rv > fm).sum()); S['multiseed bestRv>FPTM'] = int((np.maximum(rv, hy) > fm).sum())
    sd = [100 * np.std(list(MS[d]['RvFTM'].values()), ddof=1) for d in msds]
    S['multiseed RvFTM std range'] = [float(min(sd)), float(max(sd))]
    # paired per-seed test (pairs: seed s raw vs seed s res)
    pr = [(MS[d]['RvFTM'][s], MS[d]['FPTM'][s]) for d in msds for s in MS[d]['FPTM'] if s in MS[d]['RvFTM']]
    S['multiseed paired runs'] = len(pr)
    S['multiseed per-dataset wilcoxon p'] = float(wilcoxon(rv, fm).pvalue) if len(msds) > 5 else None
    S['multiseed mean gain'] = float(100 * (rv - fm).mean())
    sdf = {d: 100 * np.std(list(MS[d]['FPTM'].values()), ddof=1) for d in msds}
    sdr = {d: 100 * np.std(list(MS[d]['RvFTM'].values()), ddof=1) for d in msds}
    gd = {d: 100 * (np.mean(list(MS[d]['RvFTM'].values())) - np.mean(list(MS[d]['FPTM'].values()))) for d in msds}
    S['multiseed gain below max std'] = [NAME[d] for d in msds if gd[d] < max(sdf[d], sdr[d])]
    S['multiseed paired wilcoxon p'] = float(wilcoxon([a for a, b in pr], [b for a, b in pr]).pvalue)
    S['multiseed paired RvFTM wins'] = int(sum(a > b for a, b in pr))
    if all(len(LMS[d]['LogReg-res']) >= 3 for d in msds):
        lr = np.array([np.mean(list(LMS[d]['LogReg-res'].values())) for d in msds])
        S['multiseed RvFTM vs LogReg'] = dict(wins=int((rv > lr).sum()), mean_diff=float(100 * (rv - lr).mean()), p=float(wilcoxon(rv, lr).pvalue))
# ------------------------------------------------------------------ doubled clause check (TM_R 2x clauses/class, CoTM_R 15 epochs)
BC = {}
for (pre, ds), r in ESNTM.items():
    if pre == 'ETV2': BC[(ds, 'vanilla')] = r
    if pre == 'ETC': BC[(ds, 'coalesced')] = r
bl = []; ratios_v = []; ratios_c = []; ratios_c8 = []; dv = []; dc = []
for d in DS:
    v = BC.get((d, 'vanilla')); c = BC.get((d, 'coalesced'))
    if not v and not c: continue
    K = NCLS[d]; H, W, C_ = shapes(d); nst = BITS[d]['states']; res_b = MEM[d]['_reservoir']
    rv = MEM[d]['RvFTM'] / 1024
    cells = [NAME[d], r2(100 * ACC[d]['RvFTM']), f"{rv:,.0f}"]
    if v:
        nv = int(v['clauses']) * K; sp = (2 * int(v['literals']) + 2 * nv + res_b) / 1024
        dn = (nv * 2 * int(v['d']) / 8 + res_b) / 1024
        cells += [r2(100 * float(v['test_at_best_val'])), f"{sp:,.0f}", f"{dn:,.0f}"]; ratios_v.append(sp / rv); dv.append(100 * (ACC[d]['RvFTM'] - float(v['test_at_best_val'])))
    else: cells += ['n/a'] * 3
    if c:
        sp = (2 * int(c['literals']) + 2 * 2000 + 2000 * K * 4 + res_b) / 1024
        dn = (2000 * 2 * int(c['d']) / 8 + 2000 * K * 4 + res_b) / 1024
        sp8 = (2 * int(c['literals']) + 2 * 2000 + 2000 * K + res_b / 4) / 1024; rv8 = (MEM[d]['RvFTM'] - res_b + res_b / 4) / 1024; ratios_c8.append(sp8 / rv8)
        cells += [r2(100 * ACC[d]['CoTM-res']), f"{sp:,.0f}", f"{dn:,.0f}"]; ratios_c.append(sp / rv); dc.append(100 * (ACC[d]['RvFTM'] - float(c['test_at_best_val'])))
    else: cells += ['n/a'] * 3
    bl.append(' & '.join(cells) + ' \\\\')
open(os.path.join(GEN, 'tab_bc_rows.tex'), 'w').write('\n'.join(bl) + '\n')
gmean = lambda x: float(np.exp(np.mean(np.log(x)))) if len(x) else None
if E100:  # all four TM baselines in the sparse format, mean literals over seeds
    _sp = collections.defaultdict(list)
    for d in DS:
        K = NCLS[d]; res_b = MEM[d]['_reservoir']
        for k in ('TM', 'TM-res', 'CoTM', 'CoTM-res'):
            lit = np.mean(list(TMLIT_S[(d, k)].values())); rb = res_b if k.endswith('-res') else 0
            if k.startswith('CoTM'): b = 2 * lit + 2 * 2000 + 2000 * K * 4 + rb
            else: b = 2 * lit + 2 * int(PARAM[d][k]) * K + rb
            _sp[k].append(b / 1024)
    S['sparse geomean KB'] = {k: gmean(v) for k, v in _sp.items()}
    S['sparse geomean KB']['RvFTM'] = gmean([MEM[d]['RvFTM'] / 1024 for d in DS])
    # worst case over seeds for the 1 MB flash count
    _mx = []
    for d in DS:
        lits = list(lit_s[(d, 'RvFTM')].values())
        _mx.append((MEM[d]['RvFTM'] - 2 * LIT[d]['RvFTM'] + 2 * max(lits)) / 1024)
    S['fit1M worst seed'] = int(sum(x <= 1024 for x in _mx)); S['fit128 worst seed'] = int(sum(x <= 128 for x in _mx))

rc_best = 0; rc_n = 0; rc_ties = 0
for d in DS:
    c = BC.get((d, 'coalesced'))
    if not c: continue
    rc_n += 1; i = DS.index(d); others = list(A[i, [0, 3, 4, 5, 6]]) + [100 * float(c['test_at_best_val'])]
    rv_ = max(A[i, 1], A[i, 2]); mo = max(others)
    if rv_ > mo + 0.005: rc_best += 1
    elif abs(rv_ - mo) <= 0.005: rc_ties += 1
S['bc recount'] = dict(n=rc_n, best=rc_best, ties=rc_ties)
_w = _t2 = 0
for i, d in enumerate(DS):
    c = BC.get((d, 'coalesced')); others = list(A[i, [0, 3, 4, 5, 6]]) + ([100 * float(c['test_at_best_val'])] if c else [])
    mo = max(others)
    if A[i, 1] > mo + 0.005: _w += 1
    elif abs(A[i, 1] - mo) <= 0.005: _t2 += 1
S['RvFTM alone vs five baseline TMs'] = dict(wins=_w, ties=_t2)
gmean = lambda x: float(np.exp(np.mean(np.log(x)))) if len(x) else None
S['bc'] = dict(ratio_c8=gmean(ratios_c8), smaller_c8=int(sum(x < 1 for x in ratios_c8)), n_v=len(ratios_v), n_c=len(ratios_c), ratio_v=gmean(ratios_v), ratio_c=gmean(ratios_c),
               ratio_v_range=[min(ratios_v), max(ratios_v)] if ratios_v else None,
               ratio_c_range=[min(ratios_c), max(ratios_c)] if ratios_c else None,
               acc_gap_v=float(np.mean(dv)) if dv else None, acc_gap_c=float(np.mean(dc)) if dc else None,
               wins_v=int(sum(x > 0.005 for x in dv)), wins_c=int(sum(x > 0.005 for x in dc)), ties_v=int(sum(abs(x) <= 0.005 for x in dv)), ties_c=int(sum(abs(x) <= 0.005 for x in dc)), losses_v=int(sum(x < -0.005 for x in dv)), losses_c=int(sum(x < -0.005 for x in dc)))

# ------------------------------------------------------------------ round 12: equal precision memory (8 bit parameters)
MEM8 = collections.defaultdict(dict)
for d in DS:
    H, W, C = shapes(d); K = NCLS[d]; nstate = BITS[d]['states']; draw = BITS[d]['raw']; dres = BITS[d]['res']; dhyb = BITS[d]['hyb']
    filt8 = (32 * 25 * C + 3 * 32 * 32 + 32); thr8 = 3 * nstate; res8 = filt8 + thr8
    cpc = 200 if d == 'fmnist' else 100
    for k in ('FPTM', 'RvFTM', 'RvFTM-H'):
        MEM8[d][k] = 2 * LIT[d][k] + 2 * K * cpc + (res8 if k != 'FPTM' else 0)
    tmc = int(PARAM[d].get('TM', 100))
    MEM8[d]['TM'] = K * tmc * 2 * draw / 8
    MEM8[d]['TM-res'] = K * tmc * 2 * dres / 8 + res8
    MEM8[d]['CoTM'] = 2000 * 2 * draw / 8 + 2000 * K
    MEM8[d]['CoTM-res'] = 2000 * 2 * dres / 8 + 2000 * K + res8
    MEM8[d]['RC-ridge'] = (nstate + 1) * K + filt8
    MEM8[d]['LogReg-res'] = (dres + 1) * K + res8
M8 = np.array([[MEM8[d][c] / 1024 for c in COLS] for d in DS])
S['geomean memory KB int8'] = dict(zip(COLS, map(float, np.exp(np.log(M8).mean(0)))))
S['int8 LogReg smaller than RvFTM on'] = int((M8[:, 8] < M8[:, 1]).sum())
S['int8 Ridge smaller than RvFTM on'] = int((M8[:, 7] < M8[:, 1]).sum())
S['int8 RvFTM fits within'] = {str(kb): int((M8[:, 1] <= kb).sum()) for kb in (64, 128, 256)}
S['int8 reservoir KB (32x32x3)'] = (32 * 25 * 3 + 3 * 32 * 32 + 32 + 3 * 1568) / 1024
g32 = np.exp(np.log(Mk).mean(0)); g8 = np.exp(np.log(M8).mean(0))
LBL8 = ['FPTM', 'RvFTM', 'RvFTM-H', 'TM', 'TM$_\\mathrm{R}$', 'CoTM', 'CoTM$_\\mathrm{R}$', 'Ridge$_\\mathrm{S}$', 'LogReg$_\\mathrm{R}$']
open(os.path.join(GEN, 'tab_int8_rows.tex'), 'w').write(
    '32 bit parameters & ' + ' & '.join(f'{v:,.0f}' for v in g32) + ' \\\\\n' +
    '8 bit parameters & ' + ' & '.join(f'{v:,.0f}' for v in g8) + ' \\\\\n')
# ------------------------------------------------------------------ round 12: CoTM_R training time relative to RvFTM
_ct = []
for d in DS:
    f = os.path.join(L, f'BC_ETC_{d}_coalesced_C2000_E{15 if d != "fruits360" else 8}_s1.csv')
    if os.path.exists(f):
        t5 = sum(float(r['train_s']) for r in rows(f))
        _ct.append(t5 / TT[d]['rvftm_cont'])  # both measured in the same job stream
S['CoTM-res fit time / RvFTM training time'] = dict(n=len(_ct), geomean=gmean(_ct), range=[min(_ct), max(_ct)] if _ct else None)
# ---- convolutional CoTM on pixel bits, seed 1, against the seed 1 FPTM family
CV = {r['tag'].split('_')[1]: r for r in rows(os.path.join(RH, 'r2_tm.csv')) if r['tag'].startswith('CV100_')} if E100 else {}
if CV:
    cvacc = {d: 100 * float(CV[d]['test_at_best_val']) for d in DS}
    s1 = {(d, k): 100 * MS[d][k][1] for d in DS for k in ('FPTM', 'RvFTM', 'RvFTM-H')}
    lines = []
    for d in DS:
        vals = [s1[(d, 'FPTM')], cvacc[d], s1[(d, 'RvFTM')], s1[(d, 'RvFTM-H')]]
        m = max(round(v, 2) for v in vals)
        lines.append(NAME[d] + ' & ' + ' & '.join((f'\\textbf{{{r2(v)}}}' if round(v, 2) == m else r2(v)) for v in vals) + ' \\\\')
    mv = [np.mean([s1[(d, 'FPTM')] for d in DS]), np.mean(list(cvacc.values())), np.mean([s1[(d, 'RvFTM')] for d in DS]), np.mean([s1[(d, 'RvFTM-H')] for d in DS])]
    lines.append('\\midrule\nMean & ' + ' & '.join(r2(v) for v in mv) + ' \\\\')
    open(os.path.join(GEN, 'tab_conv_rows.tex'), 'w').write('\n'.join(lines) + '\n')
    dR = np.array([s1[(d, 'RvFTM')] - cvacc[d] for d in DS]); dH = np.array([s1[(d, 'RvFTM-H')] - cvacc[d] for d in DS])
    dF = np.array([cvacc[d] - s1[(d, 'FPTM')] for d in DS])
    S['conv'] = dict(mean=float(mv[1]), R_gain=float(dR.mean()), R_wins=int((dR > 0).sum()), R_p=float(wilcoxon(dR).pvalue),
                     H_gain=float(dH.mean()), H_wins=int((dH > 0).sum()), H_p=float(wilcoxon(dH).pvalue),
                     over_fptm=float(dF.mean()), over_fptm_wins=int((dF > 0).sum()),
                     best_rv=int(sum(max(s1[(d, 'RvFTM')], s1[(d, 'RvFTM-H')]) > cvacc[d] for d in DS)),
                     conv_better=[NAME[d] for d in DS if cvacc[d] >= max(s1[(d, 'RvFTM')], s1[(d, 'RvFTM-H')])])

# ---- FPTM on edge filtered pixels (round 3), seed 1, against the seed 1 FPTM family
EG = {}
_r3 = os.path.join(RH, 'r3_fptm.csv')
if E100 and os.path.exists(_r3):
    for r in rows(_r3):
        _, d, v, _s = r['tag'].split('_'); EG[(d, v)] = 100 * float(r['test_at_best_val'])
if EG:
    s1 = {(d, k): 100 * MS[d][k][1] for d in DS for k in ('FPTM', 'RvFTM', 'RvFTM-H')}
    lines = []
    for d in DS:
        vals = [s1[(d, 'FPTM')], EG[(d, 'edge')], EG[(d, 'edgehyb')], s1[(d, 'RvFTM')], s1[(d, 'RvFTM-H')]]
        m = max(round(v, 2) for v in vals)
        lines.append(NAME[d] + ' & ' + ' & '.join((f'\\textbf{{{r2(v)}}}' if round(v, 2) == m else r2(v)) for v in vals) + ' \\\\')
    mv = [np.mean([s1[(d, 'FPTM')] for d in DS]), np.mean([EG[(d, 'edge')] for d in DS]), np.mean([EG[(d, 'edgehyb')] for d in DS]),
          np.mean([s1[(d, 'RvFTM')] for d in DS]), np.mean([s1[(d, 'RvFTM-H')] for d in DS])]
    lines.append('\\midrule\nMean & ' + ' & '.join(r2(v) for v in mv) + ' \\\\')
    open(os.path.join(GEN, 'tab_edge_rows.tex'), 'w').write('\n'.join(lines) + '\n')
    dR = np.array([s1[(d, 'RvFTM')] - EG[(d, 'edge')] for d in DS]); dH = np.array([s1[(d, 'RvFTM-H')] - EG[(d, 'edgehyb')] for d in DS])
    dE = np.array([EG[(d, 'edge')] - s1[(d, 'FPTM')] for d in DS])
    S['edge'] = dict(mean=float(mv[1]), hyb_mean=float(mv[2]), R_gain=float(dR.mean()), R_wins=int((dR > 0).sum()), R_p=float(wilcoxon(dR).pvalue),
                     H_gain=float(dH.mean()), H_wins=int((dH > 0).sum()), H_p=float(wilcoxon(dH).pvalue),
                     over_fptm=float(dE.mean()), over_fptm_wins=int((dE > 0).sum()),
                     edge_better=[NAME[d] for d in DS if EG[(d, 'edge')] > s1[(d, 'RvFTM')]])
    d2 = np.array([s1[(d, 'RvFTM')] - EG[(d, 'edgehyb')] for d in DS])
    S['edge'].update(R2_gain=float(d2.mean()), R2_wins=int((d2 > 0).sum()), R2_p=float(wilcoxon(d2).pvalue),
                     hyb_best=[NAME[d] for d in DS if round(EG[(d, 'edgehyb')], 2) >= max(round(v, 2) for v in (s1[(d, 'FPTM')], EG[(d, 'edge')], s1[(d, 'RvFTM')], s1[(d, 'RvFTM-H')]))])
json.dump(S, open(os.path.join(GEN, 'stats.json'), 'w'), indent=1)

# ------------------------------------------------------------------ figures (grayscale, legends in own GridSpec row)
plt.rcParams.update({'font.size': 9, 'font.family': 'serif', 'axes.linewidth': 0.8, 'pdf.fonttype': 42})
# Fig. 2: accuracy gain over FPTM on raw pixels, per dataset
order = np.argsort(-np.maximum(gain, gainH))
fig = plt.figure(figsize=(7.0, 3.4)); gs = GridSpec(2, 1, height_ratios=[0.12, 1], figure=fig, hspace=0.05)
axl = fig.add_subplot(gs[0]); axl.axis('off'); ax = fig.add_subplot(gs[1])
x = np.arange(len(DS)); w = 0.4
b1 = ax.bar(x - w / 2, gain[order], w, color='0.25', label='RvFTM $-$ FPTM')
b2 = ax.bar(x + w / 2, gainH[order], w, color='white', edgecolor='0.1', hatch='////', linewidth=0.6, label='RvFTM-H $-$ FPTM')
ax.axhline(0, color='k', lw=0.6)
ax.set_xticks(x); ax.set_xticklabels([NAME[DS[i]] for i in order], rotation=55, ha='right', fontsize=7.5)
ax.set_ylabel('Test accuracy difference (%)'); ax.set_xlim(-0.6, len(DS) - 0.4)
ax.grid(axis='y', color='0.85', lw=0.5); ax.set_axisbelow(True)
axl.legend(handles=[b1, b2], loc='center', ncol=2, frameon=False)
fig.savefig(os.path.join(FIG, 'fig_gain.pdf'), bbox_inches='tight'); plt.close(fig)

# Fig. 3: accuracy versus memory, mean over datasets per model
mk = ['o', 's', 'D', 'v', '^', '<', '>', 'P', 'X']
fig = plt.figure(figsize=(7.0, 3.6)); gs = GridSpec(2, 1, height_ratios=[0.14, 1], figure=fig, hspace=0.05)
axl = fig.add_subplot(gs[0]); axl.axis('off'); ax = fig.add_subplot(gs[1])
hs = []
LBL = ['FPTM', 'RvFTM', 'RvFTM-H', 'TM', 'TM$_\\mathrm{R}$', 'CoTM', 'CoTM$_\\mathrm{R}$', 'Ridge$_\\mathrm{S}$', 'LogReg$_\\mathrm{R}$']
for j, c in enumerate(COLS):
    fill = '0.1' if c.startswith('RvFTM') else 'white'
    h = ax.scatter(gm[j], meanA[j], marker=mk[j], s=70 if c.startswith('RvFTM') else 50, facecolor=fill, edgecolor='k',
                   linewidth=0.9, label=LBL[j], zorder=3)
    hs.append(h)
ax.set_xscale('log'); ax.set_xlabel('Model memory, geometric mean over 20 datasets (KB, log scale)')
ax.set_ylabel('Mean test accuracy (%)'); ax.grid(color='0.88', lw=0.5); ax.set_axisbelow(True)
ylo, yhi = meanA.min(), meanA.max(); ax.set_ylim(ylo - 0.12 * (yhi - ylo), yhi + 0.12 * (yhi - ylo))
xlo, xhi = gm.min(), gm.max(); ax.set_xlim(xlo / 2.0, xhi * 2.0)
axl.legend(handles=hs, loc='center', ncol=5, frameon=False, fontsize=8, handletextpad=0.3, columnspacing=1.0)
fig.savefig(os.path.join(FIG, 'fig_mem_acc.pdf'), bbox_inches='tight'); plt.close(fig)

# Fig. 4: Fashion-MNIST clause sweep, accuracy versus included literals
sw = collections.defaultdict(list)
if E100:
    for r in rows(os.path.join(RH, 'fptm.csv')):
        t = r['tag']
        if not (t.startswith('S100_fmnist_') or t.startswith('F100_fmnist_')) or not t.endswith('_s1'): continue
        k = 'FPTM' if '_raw' in t else ('RvFTM' if '_res' in t else 'RvFTM-H')
        sw[k].append((int(r['literals']), 100 * float(r['test_at_best_val']), r['cfg']))
for f in (() if E100 else ('fmnist_stage2.csv', 'fmnist_stage1.csv')):
    for r in rows(os.path.join(R, f)):
        t = r['tag']
        if not t.startswith('fmnist_raw'): continue
        if t == 'fmnist_raw' and r['cfg'] != 'c200': continue
        sw['FPTM'].append((int(r['literals']), 100 * float(r['test_at_best_val']), r['cfg']))
for r in ([] if E100 else rows(os.path.join(R, 'esn_sweep.csv')) + [r for r in rows(os.path.join(R, 'esn_fptm.csv')) if r['tag'].startswith('E_fmnist_')]):
    k = 'RvFTM' if '_res' in r['tag'] else 'RvFTM-H'
    sw[k].append((int(r['literals']), 100 * float(r['test_at_best_val']), r['cfg']))
fig = plt.figure(figsize=(5.2, 3.4)); gs = GridSpec(2, 1, height_ratios=[0.13, 1], figure=fig, hspace=0.05)
axl = fig.add_subplot(gs[0]); axl.axis('off'); ax = fig.add_subplot(gs[1]); hs = []
sty = {'FPTM': ('o', 'white', '--'), 'RvFTM': ('s', '0.1', '-'), 'RvFTM-H': ('D', '0.55', '-.')}
for k in ('FPTM', 'RvFTM', 'RvFTM-H'):
    pts = sorted(set((a, b) for a, b, _ in sw[k]))
    m, fc, ls = sty[k]
    h, = ax.plot([p[0] / 1000 for p in pts], [p[1] for p in pts], ls=ls, color='k', lw=1, marker=m, mfc=fc, mec='k', ms=6, label=k)
    hs.append(h)
ax.set_xscale('log'); ax.set_xlabel('Included literals ($\\times 10^3$, log scale)')
from matplotlib.ticker import FixedLocator, NullLocator, FixedFormatter
ax.xaxis.set_major_locator(FixedLocator([30, 40, 50, 70, 100, 130])); ax.xaxis.set_minor_locator(NullLocator())
ax.xaxis.set_major_formatter(FixedFormatter(['30', '40', '50', '70', '100', '130'])); ax.set_ylabel('Test accuracy (%)')
ax.grid(color='0.88', lw=0.5); ax.set_axisbelow(True)
allp = [p for k in sw for p in sw[k]]
ylo = min(p[1] for p in allp); yhi = max(p[1] for p in allp); ax.set_ylim(ylo - 0.4, yhi + 0.4)
axl.legend(handles=hs, loc='center', ncol=3, frameon=False)
fig.savefig(os.path.join(FIG, 'fig_fmnist_sweep.pdf'), bbox_inches='tight'); plt.close(fig)
json.dump({k: v for k, v in sw.items()}, open(os.path.join(GEN, 'sweep.json'), 'w'))

print(json.dumps(S, indent=1))

_sl = []
for _i, _d in enumerate(DS):
    _h = bool(selH[_i]); _m = MEM[_d]['RvFTM-H' if _h else 'RvFTM'] / 1024
    _sl.append(f"{NAME[_d]} & {100*VAL[_d]['RvFTM']:.2f} & {100*VAL[_d]['RvFTM-H']:.2f} & {'RvFTM-H' if _h else 'RvFTM'} & {sel[_i]:.2f} & {_m:,.0f} \\\\")
_sm = np.array([MEM[_d]['RvFTM-H' if selH[_i] else 'RvFTM'] / 1024 for _i, _d in enumerate(DS)])
_sl.append('\\midrule')
_sl.append(f"Mean / geo. mean & & & & {sel.mean():.2f} & {np.exp(np.log(_sm).mean()):,.0f} \\\\")
S['val-selected geomean KB'] = float(np.exp(np.log(_sm).mean()))
open(os.path.join(GEN, 'tab_sel_rows.tex'), 'w').write('\n'.join(_sl) + '\n')
