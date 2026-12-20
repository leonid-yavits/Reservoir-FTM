"""Fill the LaTeX templates with generated tables and statistics (single-file main.tex, single-file supplementary.tex)."""
import json, os, re, sys
import numpy as _np
from decimal import Decimal, ROUND_HALF_UP
r2=lambda x: str(Decimal(repr(round(x,6))).quantize(Decimal('0.01'),ROUND_HALF_UP))
P = os.path.join(os.path.dirname(__file__), '..', 'paper'); G = os.path.join(P, 'gen')
S = json.load(open(os.path.join(G, 'stats.json'))); SW = json.load(open(os.path.join(G, 'sweep.json')))
acc = json.load(open(os.path.join(G, 'acc.json')))


def pfmt(p):
    if p >= 0.01: return f'{p:.2g}' if p < 0.1 else f'{p:.2f}'
    m, e = f'{p:.1e}'.split('e'); return f'{m}\\times10^{{{int(e)}}}'


def rd(fn): return open(os.path.join(G, fn)).read().rstrip('\n')


A = acc['acc']; ds = acc['ds']; cols = acc['cols']
mal = ds.index('malaria')
lit = [v for k, v in S['lit per clause RvFTM'].items() if k != 'cub200']
sw = {k: {c: (l, a) for l, a, c in v} for k, v in SW.items()}
nb_tm = S['best TM model counts']['RvFTM'] + S['best TM model counts']['RvFTM-H']
nb_all = S['overall best counts']['RvFTM'] + S['overall best counts']['RvFTM-H']
import csv as _csv
def _peak(v):
    r = [float(x['best_test_any_epoch']) for x in _csv.DictReader(open('/home/claude/rvftm/results/h100/fptm.csv')) if x['tag'].startswith(f'F100_fmnist_{v}_')]
    return r2(100 * sum(r) / len(r))
V = {
    'NBESTTM': str(nb_tm), 'NBESTALL': str(nb_all),
    'GAINMEAN': f"{S['gain RvFTM over FPTM']['mean']:.1f}", 'GAINMAX': f"{S['gain RvFTM over FPTM']['max']:.1f}",
    'RATIO_TM': f"{S['memory ratio TM-res / RvFTM (geomean)']:.1f}", 'RATIO_COTM': f"{S['memory ratio CoTM-res / RvFTM (geomean)']:.1f}",
    'RATIO_LR': f"{S['memory ratio LogReg / RvFTM (geomean)']:.1f}", 'RATIO_LR_RANGE': f"{S['memory ratio LogReg / RvFTM range'][0]:.2f}$\\times$ to {S['memory ratio LogReg / RvFTM range'][1]:.1f}$\\times$", 'RESKB': f"{S['reservoir KB (32x32x3)']:.1f}",
    'MALARIA': f"{A[mal][cols.index('CoTM-res')] - A[mal][cols.index('RvFTM')]:.2f}",
    'RANK_H': r2(S['mean rank']['RvFTM-H']), 'RANK_R': r2(S['mean rank']['RvFTM']), 'RANK_LR': r2(S['mean rank']['LogReg-res']),
    'P_RF': pfmt(S['RvFTM vs FPTM']['p']), 'GAIN_TM': f"{S['TM-res vs TM']['mean_diff']:.1f}", 'GAIN_COTM': f"{S['CoTM-res vs CoTM']['mean_diff']:.1f}",
    'D_TMR': f"{S['RvFTM vs TM-res']['mean_diff']:.1f}", 'D_COTMR': f"{S['RvFTM vs CoTM-res']['mean_diff']:.1f}",
    'D_BESTCOTM': f"{S['best Rv over best CoTM']['mean']:.1f}", 'D_BESTTM': f"{S['best Rv over best vanilla TM']['mean']:.1f}",
    'D_RIDGE': f"{S['RvFTM vs RC-ridge']['mean_diff']:.1f}", 'P_RIDGE': pfmt(S['RvFTM vs RC-ridge']['p']),
    'D_LR': f"{S['RvFTM vs LogReg-res']['mean_diff']:.2f}", 'P_LR': pfmt(S['RvFTM vs LogReg-res']['p']),
    'F1_R': f"{S['mean f1']['RvFTM']:.1f}", 'F1_H': f"{S['mean f1']['RvFTM-H']:.1f}", 'F1_LR': f"{S['mean f1']['LogReg-res']:.1f}",
    'F1_RIDGE': f"{S['mean f1']['RC-ridge']:.1f}", 'F1_COTMR': f"{S['mean f1']['CoTM-res']:.1f}",
    'LITPC': f"{min(lit):.1f} to {max(lit):.1f}",
    'SW_R20': f"{sw['RvFTM']['c20'][1]:.2f}", 'SW_R20L': f"{sw['RvFTM']['c20'][0] / 1000:.1f}",
    'Q8_MED': f"{100 * _np.median(list(json.load(open('/home/claude/rvftm/results/q8_bitflip.json')).values())):.1f}", 'Q8_MIN': f"{100 * min(json.load(open('/home/claude/rvftm/results/q8_bitflip.json')).values()):.1f}", 'Q8_MAX': f"{100 * max(json.load(open('/home/claude/rvftm/results/q8_bitflip.json')).values()):.1f}",
    'P_TMTM': pfmt(S['TM-res vs TM']['p']), 'P_COCO': pfmt(S['CoTM-res vs CoTM']['p']),
    'CV_MEAN': r2(S['conv']['mean']), 'CV_OVER_F': f"{S['conv']['over_fptm']:.1f}", 'CV_RW': str(S['conv']['R_wins']), 'CV_RG': f"{S['conv']['R_gain']:.1f}", 'CV_RP': pfmt(S['conv']['R_p']),
    'CV_HW': str(S['conv']['H_wins']), 'CV_HG': f"{S['conv']['H_gain']:.1f}", 'CV_HP': pfmt(S['conv']['H_p']), 'CV_BETTER': (' and '.join(S['conv']['conv_better']) if len(S['conv']['conv_better']) <= 2 else ', '.join(S['conv']['conv_better'][:-1]) + ' and ' + S['conv']['conv_better'][-1]),
    'CONV_ROWS': open(os.path.join(G, 'tab_conv_rows.tex')).read().strip(),
    'EG_MEAN': r2(S['edge']['mean']), 'EGH_MEAN': r2(S['edge']['hyb_mean']), 'EG_OVER_F': f"{S['edge']['over_fptm']:.1f}", 'EG_OVER_FW': str(S['edge']['over_fptm_wins']),
    'EG_RW': str(S['edge']['R_wins']), 'EG_RG': f"{S['edge']['R_gain']:.1f}", 'EG_RP': pfmt(S['edge']['R_p']),
    'EG_HW': str(S['edge']['H_wins']), 'EG_HG': f"{S['edge']['H_gain']:.1f}", 'EG_HP': pfmt(S['edge']['H_p']),
    'EG_BETTER': (' and '.join(S['edge']['edge_better']) if len(S['edge']['edge_better']) <= 2 else ', '.join(S['edge']['edge_better'][:-1]) + ' and ' + S['edge']['edge_better'][-1]),
    'EDGE_ROWS': open(os.path.join(G, 'tab_edge_rows.tex')).read().strip(),
    'EG_R2W': str(S['edge']['R2_wins']), 'EG_R2G': f"{S['edge']['R2_gain']:.1f}", 'EG_R2P': pfmt(S['edge']['R2_p']),
    'EG_H_BEST': (', '.join(S['edge']['hyb_best'][:-1]) + ' and ' + S['edge']['hyb_best'][-1]),
    'FIT1M': str(S['fit1M worst seed']), 'RIDGE_TIES': (f" and ties on {S['RvFTM vs RC-ridge']['ties']}" if S['RvFTM vs RC-ridge']['ties'] else ''),
    'SP_TM': f"{S['sparse geomean KB']['TM']:,.0f}", 'SP_TMR': f"{S['sparse geomean KB']['TM-res']:,.0f}", 'SP_COTM': f"{S['sparse geomean KB']['CoTM']:,.0f}", 'SP_COTMR': f"{S['sparse geomean KB']['CoTM-res']:,.0f}", 'SP_RV': f"{S['sparse geomean KB']['RvFTM']:,.0f}", 'FM_RP': _peak('res'), 'FM_HP': _peak('hyb'),
    'SW_F200': f"{sw['FPTM']['c200'][1]:.2f}", 'SW_F200L': f"{sw['FPTM']['c200'][0] / 1000:.1f}", 'CUB_LPC': f"{S['lit per clause RvFTM']['cub200']:.1f}", 'RES_DOM': ('all 20' if S['reservoir dominates on'] == 20 else str(S['reservoir dominates on'])),
    'SW_F512': f"{sw['FPTM']['c512'][1]:.2f}", 'SW_F512L': f"{sw['FPTM']['c512'][0] / 1000:.1f}",
    'FM_R': f"{A[ds.index('fmnist')][1]:.2f}", 'FM_H': f"{A[ds.index('fmnist')][2]:.2f}",
    'MS_N': str(S['multiseed datasets']),
    'ACC_ROWS': rd('tab_acc_rows.tex'), 'MEM_ROWS': rd('tab_mem_rows.tex'), 'DS_ROWS': rd('tab_ds_rows.tex'), 'SEL_ROWS': rd('tab_sel_rows.tex'),
    'MS_ROWS': rd('tab_ms_rows.tex'), 'F1_ROWS': rd('tab_f1_rows.tex'), 'LIT_ROWS': rd('tab_lit_rows.tex'),
    'REG_ROWS': rd('tab_reg_rows.tex'),
}
import csv
NM = {'Magnetic tile defects': 'Magnetic tile', 'Sign-language digits': 'Sign digits', 'HAM10000 (subset)': 'HAM10000'}
rows = []
for r in csv.DictReader(open(os.path.join(P, '..', 'results', 'ABLATION_NOTANH_table.csv'))):
    vals = [r['RvFTM (tanh)'], r['RvFTM (no tanh)'], r['Delta'], r['RvFTM-H (tanh)'], r['RvFTM-H (no tanh)'], r.get('Delta.1', '')]
    rows.append(r)
lines = []
with open(os.path.join(P, '..', 'results', 'ABLATION_NOTANH_table.csv')) as fh:
    rd_ = csv.reader(fh); next(rd_)
    dl, dlh = [], []
    for row in rd_:
        n_ = NM.get(row[0], row[0]); a, b, d1, c, e, d2 = map(float, row[1:7]); dl.append(d1); dlh.append(d2)
        lines.append(f'{n_} & {a:.2f} & {b:.2f} & {d1:+.2f} & {c:.2f} & {e:.2f} & {d2:+.2f} \\\\')
    lines.append('\\midrule')
    lines.append(f'Mean & & & {sum(dl)/len(dl):+.2f} & & & {sum(dlh)/len(dlh):+.2f} \\\\')
V['ABL_ROWS'] = '\n'.join(lines)
st = []
for r in csv.DictReader(open(os.path.join(P, '..', 'results', 'fmnist_stage1.csv'))):
    t = r['tag'].split('_')[2]
    import re as _re
    m = _re.match(r'F(\d+)k(\d+)p(\d+)L(\d+)', t)
    F_, k_, p_, l_ = m.groups(); ns = int(F_) * ((28 - int(k_) + 1) // int(p_)) ** 2
    st.append(f"{F_} & {k_}$\\times${k_} & {p_}$\\times${p_} & {ns:,} & {3*ns:,} & {100*float(r['best_val']):.2f} & {100*float(r['test_at_best_val']):.2f} \\\\")
V['SWEEP_ROWS'] = '\n'.join(st)
import numpy as _np
FMa = _np.array(acc['f1'], float); keep = ~_np.isnan(FMa).any(1)
from scipy.stats import rankdata
from decimal import Decimal, ROUND_HALF_UP
def _r2(v): return str(Decimal(repr(round(float(v),6))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
_FR = _np.vectorize(lambda v: float(_r2(v)))(_np.nan_to_num(FMa))
rk = _np.array([rankdata(-_FR[i]) for i in range(len(ds)) if keep[i]]).mean(0); mf = FMa[keep].mean(0)
def bold(vals, best): return ' & '.join(('\\textbf{%s}' % _r2(v)) if abs(v - best) < 1e-9 else _r2(v) for v in vals)
V['F1_SUMMARY'] = 'Mean macro-F1 & ' + bold(mf, mf.max()) + ' \\\\\nMean rank & ' + bold(rk, rk.min()) + ' \\\\'
f19 = S['f1 mean19']; ci = {c: i for i, c in enumerate(cols)}
V['F1_D_COTMR'] = f"{f19['RvFTM'] - f19['CoTM-res']:.1f}"; V['F1_D_FPTM'] = f"{f19['RvFTM'] - f19['FPTM']:.1f}"
V['F1_D_LR'] = f"{f19['LogReg-res'] - f19['RvFTM']:.1f}"; V['F1_WINS_LR'] = str(S['f1 RvFTM vs LogReg']['wins']); V['P_F1_LR'] = pfmt(S['f1 RvFTM vs LogReg']['p'])
mt = ds.index('mtile'); mtv = [FMa[mt][ci[c]] for c in ('FPTM', 'CoTM', 'CoTM-res')]
V['MT_F1_RANGE'] = f"{min(mtv):.1f}\\% to {max(mtv):.1f}\\%"; V['MT_F1_R'] = f"{FMa[mt][ci['RvFTM']]:.1f}"
H = S['holm RvFTM']
V.update({'P_FRIED': pfmt(S['friedman p']), 'SEL_H': str(S['val-selected uses H on']), 'SEL_MEAN': f"{S['val-selected mean']:.2f}",
          'P_RF': pfmt(H['FPTM']), 'P_TMR': pfmt(H['TM-res']), 'P_COTMR': pfmt(H['CoTM-res']), 'P_PAIR_TMR': (f"$p={pfmt(H['TM-res'])}$ for both" if pfmt(H['TM-res']) == pfmt(H['CoTM-res']) else f"$p={pfmt(H['TM-res'])}$ and $p={pfmt(H['CoTM-res'])}$"), 'P_RIDGE': pfmt(H['RC-ridge']), 'P_LR': pfmt(H['LogReg-res']),
          'D_SELCOTM': f"{S['sel over best CoTM']:.1f}", 'D_SELTM': f"{S['sel over best TM']:.1f}",
          'TIME_RATIO': f"{S['time per epoch RvFTM/FPTM']['geomean']:.2f}"})
HH = S['holm RvFTM-H']; V['PH_LR'] = pfmt(HH['LogReg-res']); V['PH_RIDGE'] = pfmt(HH['RC-ridge']); V['PH_COTMR'] = pfmt(HH['CoTM-res'])
V['BC_ROWS'] = rd('tab_bc_rows.tex')
V['TIME_ROWS'] = rd('tab_time_rows.tex')
V['RVA_W'] = str(S['RvFTM alone vs five baseline TMs']['wins']); V['RVA_T'] = str(S['RvFTM alone vs five baseline TMs']['ties'])
_rr = {r['tag'].split('_')[1]: 100 * float(r['test_at_best_val']) for r in csv.DictReader(open(os.path.join(P, '..', 'results', 'fmnist_f1rerun.csv')))}
V['FM_RERUN'] = f"{_rr['raw']:.2f}" 
V['TOST2'] = f"{S['RvFTM vs LogReg tost p']['2.0']:.3f}"
V['INT8_RV'] = f"{S['geomean memory KB int8']['RvFTM']:,.0f}"; V['INT8_LR'] = f"{S['geomean memory KB int8']['LogReg-res']:,.0f}"; V['INT8_RIDGE'] = f"{S['geomean memory KB int8']['RC-ridge']:,.0f}"; V['INT8_FPTM'] = f"{S['geomean memory KB int8']['FPTM']:,.0f}"
V['INT8_LR_N'] = str(S['int8 LogReg smaller than RvFTM on']); V['INT8_RES'] = f"{S['int8 reservoir KB (32x32x3)']:.1f}"; V['INT8_FIT128'] = str(S['int8 RvFTM fits within']['128'])
V['COTM_TIME'] = f"{S['CoTM-res fit time / RvFTM training time']['geomean']:.1f}"
V['INT8_ROWS'] = open(os.path.join(G, 'tab_int8_rows.tex')).read().strip()
V['LR_CI_LO'] = f"${S['RvFTM vs LogReg ci95'][0]:.1f}$"; V['LR_CI_HI'] = f"${S['RvFTM vs LogReg ci95'][1]:.1f}$"
V['P_LR_RAW'] = pfmt(S['RvFTM vs LogReg-res']['p']); V['F1N'] = str(S['f1 sets'])
rr = S['RvFTM memory KB range']; V['RV_MEM_RANGE'] = f"from {rr[0]:,.0f}~KB to {rr[1]:,.0f}~KB"
V['FIT64'], V['FIT128'], V['FIT256'] = (str(S['RvFTM fits within'][k]) for k in ('64', '128', '256'))
V['TT_MED'] = f"{S['train time RvFTM s median']:,.1f}"; V['TT_MIN'] = f"{S['train time RvFTM s range'][0]:,.1f}"
V['TT_MAX'] = f"{S['train time RvFTM s range'][1]:,.1f}"; V['INF_MIN'] = f"{S['infer us RvFTM range'][0]:,.1f}"; V['RESPI_MIN'] = f"{S['reservoir ms per image range'][0]:.1f}"; V['RESPI_MAX'] = f"{S['reservoir ms per image range'][1]:.1f}"; V['CUB_KB'] = f"{S['cub RvFTM KB']:,.0f}"; V['INF_MED'] = f"{S['infer us RvFTM median']:,.1f}"; V['INF_MAX'] = f"{S['infer us RvFTM range'][1]:,.0f}"; V['RES_MAX'] = f"{S['reservoir pass s max']:,.1f}"
V['FM20KB'] = f"{S['fmnist RvFTM c20 KB']:.0f}"; V['FILTKB'] = f"{S['filters KB (32x32x3)']:.1f}"; V['THRKB'] = f"{S['thresholds KB (32x32x3)']:.1f}"
ml = S.get('multiseed RvFTM vs LogReg')
V['MS_LR_TEXT'] = (f"Over the three reservoir draws, RvFTM has a higher mean accuracy than LogReg$_\\mathrm{{R}}$ on {ml['wins']} of the {S['multiseed datasets']} datasets. The mean difference is {abs(ml['mean_diff']):.1f}\\% in favor of {'RvFTM' if ml['mean_diff'] > 0 else 'LogReg$_\\mathrm{R}$'} (Wilcoxon $p={pfmt(ml['p'])}$)." if ml else '')
bc = S['bc']
def wtl(who, w, t, l, n):
    s_ = f"RvFTM exceeds {who} on all {n} datasets" if w == n else f"RvFTM exceeds {who} on {w} of {n} datasets"
    if t: s_ += f" and ties on {t}"
    return s_
if bc['n_v'] and bc['n_c']:
    smallest = bc['ratio_v'] > 1 and bc['ratio_c'] > 1
    V['BC_TEXT'] = (f"{wtl('TM$_\\mathrm{R}^{2n}$', bc['wins_v'], bc['ties_v'], bc['losses_v'], bc['n_v'])}, by {bc['acc_gap_v']:.1f}\\% on average. "
                    f"In the same sparse format, TM$_\\mathrm{{R}}^{{2n}}$ needs {bc['ratio_v']:.1f}$\\times$ the memory of RvFTM as a geometric mean "
                    f"({bc['ratio_v_range'][0]:.2f}$\\times$ to {bc['ratio_v_range'][1]:.1f}$\\times$ per dataset), and CoTM$_\\mathrm{{R}}$ needs {bc['ratio_c']:.1f}$\\times$ "
                    f"({bc['ratio_c_range'][0]:.2f}$\\times$ to {bc['ratio_c_range'][1]:.1f}$\\times$). In the sparse format, the memory of the FPTM and the vanilla TM follows the number of included literals, and CoTM$_\\mathrm{{R}}$ adds one 32 bit weight per clause and class. With 8 bit weights and 8 bit reservoir parameters, CoTM$_\\mathrm{{R}}$ needs {bc['ratio_c8']:.2f}$\\times$ the memory of RvFTM as a geometric mean and is smaller on {bc['smaller_c8']} datasets."
                    + (" Among the TMs of Table~\\ref{tab:budget}, RvFTM thus has both the highest mean accuracy and the smallest geometric mean memory in the 32 bit sparse format." if smallest else ""))
    V['RATIO_V'] = f"{bc['ratio_v']:.1f}"; V['RATIO_C'] = f"{bc['ratio_c']:.1f}"
    V['CONC_BC'] = (f"With twice the clauses of RvFTM, the vanilla Tsetlin machine on the same reservoir bits is {bc['acc_gap_v']:.1f}\\% less accurate on average and needs {bc['ratio_v']:.1f}$\\times$ the memory of RvFTM in the same sparse format.")
else:
    V['BC_TEXT'] = 'PENDING'; V['CONC_BC'] = ''; V['RATIO_V'] = V['RATIO_C'] = 'PENDING'
# ---- generated result sentences (echo state reservoir rerun)
import numpy as np
NM_ = {'fmnist': 'Fashion-MNIST', 'plantvillage': 'PlantVillage', 'fruits360': 'Fruits-360', 'mtile': 'Magnetic tile', 'signdigits': 'Sign digits',
       'facemask': 'Face mask', 'pavements': 'Pavement types', 'pets': 'Oxford-IIIT Pet', 'animals6': 'Animals (6)', 'cub200': 'CUB birds',
       'carbon': 'Carbon defects', 'brainmri': 'Brain MRI', 'intel6': 'Intel scenes', 'eurosat': 'EuroSAT', 'malaria': 'Malaria cells',
       'crack': 'Concrete crack', 'gtsrb': 'GTSRB', 'weather': 'Weather', 'ham10000': 'HAM10000', 'fer2013': 'FER-2013'}
TEXN = {'FPTM': 'the FPTM', 'RvFTM': 'RvFTM', 'RvFTM-H': 'RvFTM-H', 'TM': 'the vanilla TM', 'TM-res': 'TM$_\\mathrm{R}$', 'CoTM': 'the CoTM',
        'CoTM-res': 'CoTM$_\\mathrm{R}$', 'RC-ridge': 'Ridge$_\\mathrm{S}$', 'LogReg-res': 'LogReg$_\\mathrm{R}$'}
AA = np.array(A); ci_ = {c: i for i, c in enumerate(cols)}
def lst(names):
    names = list(names)
    return names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]
def cnt(key):
    w = S[key]; n = w['wins'] + w['ties'] + w['losses']
    return f"all {n}" if w['wins'] == n else str(w['wins'])
V['W_RF'] = cnt('RvFTM vs FPTM'); V['W_TMR'] = cnt('RvFTM vs TM-res'); V['W_COTMR'] = cnt('RvFTM vs CoTM-res')
V['W_TMTM'] = cnt('TM-res vs TM'); V['W_COCO'] = cnt('CoTM-res vs CoTM'); V['W_RIDGE'] = cnt('RvFTM vs RC-ridge')
V['RVA_TT'] = (f" and ties on {S['RvFTM alone vs five baseline TMs']['ties']}" if S['RvFTM alone vs five baseline TMs']['ties'] else '')
V['W_LR'] = str(S['RvFTM vs LogReg-res']['wins']); V['L_LR'] = str(S['RvFTM vs LogReg-res']['losses'])
dlr = S['RvFTM vs LogReg-res']['mean_diff']; V['D_LR_ABS'] = f"{abs(dlr):.1f}"; V['D_LR_WHO'] = 'RvFTM' if dlr > 0 else 'LogReg$_\\mathrm{R}$'
V['GAINMAX_DS'] = NM_[S['gain RvFTM over FPTM']['max_ds']]; V['TOP5'] = lst(NM_[d] for d in S['largest RvFTM gains'])
fine = [ds.index('pets'), ds.index('cub200')]; V['FINE_MAX'] = str(int(np.ceil(AA[fine].max())))
# datasets where the best TM is not RvFTM or RvFTM-H
loss = []
for i, d in enumerate(ds):
    tm = AA[i, :7]; j = int(tm.argmax())
    if cols[j] not in ('RvFTM', 'RvFTM-H'):
        loss.append(f"On {NM_[d]}, {TEXN[cols[j]]} exceeds the better of RvFTM and RvFTM-H by {tm[j] - max(tm[1], tm[2]):.2f}\\%.")
V['TMLOSS_TEXT'] = ' '.join(loss)
mr = S['mean rank']; order_ = sorted(mr, key=lambda c: mr[c])
V['RANK_TEXT'] = (f"{TEXN[order_[0]]} has the best mean rank, {r2(mr[order_[0]])}. {TEXN[order_[1]]} follows with {r2(mr[order_[1]])}, and {TEXN[order_[2]]} with {r2(mr[order_[2]])}.")
V['RANK_TEXT'] = V['RANK_TEXT'][0].upper() + V['RANK_TEXT'][1:]
f1m = S['mean f1']; tmf = max(cols[:7], key=lambda c: f1m[c])
V['F1_TOP_TEXT'] = f"{TEXN[tmf][0].upper() + TEXN[tmf][1:]} has the highest mean macro-F1 of the seven TMs." if max(S['mean f1'], key=S['mean f1'].get) != tmf else f"{TEXN[tmf][0].upper() + TEXN[tmf][1:]} has the highest mean macro-F1 of all nine models."
fl = S['f1 RvFTM vs LogReg']; d_ = f19['RvFTM'] - f19['LogReg-res']
V['F1_LR_TEXT'] = (f"The mean macro-F1 of {'RvFTM' if d_ > 0 else 'LogReg$_\\mathrm{R}$'} exceeds that of {'LogReg$_\\mathrm{R}$' if d_ > 0 else 'RvFTM'} by {abs(d_):.1f}\\%, and RvFTM has the higher macro-F1 on {fl['wins']} of the {S['f1 sets']} datasets (Wilcoxon $p={pfmt(fl['p'])}$ without correction).")
mt = ds.index('mtile'); maj = AA[mt, ci_['FPTM']]
mjm = [c for c in cols if FMa[mt][ci_[c]] < 25]
V['MT_TEXT'] = ((f"On Magnetic tile, where {maj:.0f}\\% of the test images belong to one class, {lst(TEXN[c] for c in mjm)} predict mainly that class. "
                 f"Their macro-F1 is {min(FMa[mt][ci_[c]] for c in mjm):.1f}\\% to {max(FMa[mt][ci_[c]] for c in mjm):.1f}\\%. ") if mjm else '') + \
                (f"RvFTM reaches {AA[mt, ci_['RvFTM']]:.2f}\\% accuracy and {FMa[mt][ci_['RvFTM']]:.1f}\\% macro-F1 on this dataset.")
V['CUB_MLIT'] = f"{json.load(open(os.path.join(G, 'mem.json')))['lit']['cub200']['RvFTM'] / 1e6:.1f}"
V['FASTER_ON'] = (lambda n: 'all 20' if n == 20 else str(n))(S['time per epoch RvFTM/FPTM']['faster_on'])
fm = ds.index('fmnist'); rv_, hy_ = AA[fm, 1], AA[fm, 2]
pub_rc = [88.70, 89.13]; pub_tm_hi = [91.5, 91.18, 91.83, 92.5, 93.0, 92.18, 93.19, 94.68]
_rp = float(_peak('res')); _gaps = [x - _rp for x in (91.5, 92.5, 93.0)] + [x - rv_ for x in (91.18, 91.83, 92.18, 93.19, 94.68)]
rc_txt = ('RvFTM and RvFTM-H exceed the echo state network classifiers of Table~\\ref{tab:published}.' if min(rv_, hy_) > max(pub_rc) else
          ('RvFTM-H exceeds the echo state network classifiers of Table~\\ref{tab:published}.' if hy_ > max(pub_rc) else ''))
V['PUB_TEXT'] = (rc_txt + f" The convolutional CoTM with 50 clauses per class and the 65~nm convolutional CoTM chip are {rv_ - 86.79:.1f}\\% and {rv_ - 84.54:.1f}\\% less accurate than RvFTM. "
                 f"Comparing peak entries with the RvFTM peak accuracy and the other entries with the validation selected RvFTM accuracy, the other published TM results exceed RvFTM by {min(_gaps):.1f}\\% to {max(_gaps):.1f}\\%.")
n = S['multiseed datasets']
if n:
    below = S['multiseed gain below max std']
    V['MS_TEXT'] = (f"The standard deviation of RvFTM over the seeds ranges from {S['multiseed RvFTM std range'][0]:.2f}\\% to {S['multiseed RvFTM std range'][1]:.2f}\\%, with a median of {S['RvFTM std median']:.2f}\\%. "
                    f"RvFTM is more accurate than the FPTM with the same seed in {S['multiseed paired RvFTM wins']} of the {S['multiseed paired runs']} paired runs. "
                    + (f"The mean gain exceeds the larger of the two standard deviations on every dataset except {lst(below)}. " if below else
                       "The mean gain exceeds the larger of the two standard deviations on every dataset. ")
                    + f"For seeds 1, 2 and 3 taken separately, RvFTM or RvFTM-H is the most accurate TM on {lst([str(x) for x in S['per seed best TM']])} of the 20 datasets, respectively.")
for name in ('main', 'supplementary', 'highlights'):
    t = os.path.join(P, f'{name}_template.tex')
    if not os.path.exists(t): continue
    s = open(t).read()
    for k, v in V.items(): s = s.replace(f'<<{k}>>', v)
    left = re.findall(r'<<[A-Z0-9_]+>>', s)
    if left: print(name, 'UNFILLED', left); sys.exit(1)
    open(os.path.join(P, f'{name}.tex'), 'w').write(s)
import datetime
V['DATE'] = datetime.date.today().strftime('%B %-d, %Y')
_ct = os.path.join(P, '..', 'submission', 'cover_letter_template.tex')
if os.path.exists(_ct):
    s = open(_ct).read()
    for k, v in V.items(): s = s.replace(f'<<{k}>>', v)
    open(os.path.join(P, '..', 'submission', 'cover_letter.tex'), 'w').write(s)
print(json.dumps({k: v for k, v in V.items() if 'ROWS' not in k}, indent=1))
