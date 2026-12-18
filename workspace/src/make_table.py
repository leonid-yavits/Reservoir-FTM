"""Colored comparison table: best result per dataset in red bold. Outputs .xlsx and LaTeX."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
rows = list(csv.reader(open('results/image_comparison.csv')))
hdr = ['Dataset', 'FPTM', 'RvFTM', 'RvFTM-H', 'Vanilla TM', 'Vanilla TM on reservoir bits', 'Coalesced TM',
       'Coalesced TM on reservoir bits', 'Ridge regression on reservoir outputs (classic RC)', 'Logistic regression on reservoir bits']
wb = Workbook(); ws = wb.active; ws.title = 'Image comparison'
ws.append(hdr)
for c in ws[1]: c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, horizontal='center')
tex = []
for r in rows[1:]:
    vals = [float(v) if v else None for v in r[1:]]
    best = max(v for v in vals if v is not None)
    ws.append([r[0]] + vals)
    for j, v in enumerate(vals):
        cell = ws.cell(row=ws.max_row, column=j + 2); cell.number_format = '0.00'
        if v == best: cell.font = Font(bold=True, color='FF0000')
    tex.append(r[0] + ' & ' + ' & '.join(('\\textcolor{red}{\\textbf{%.2f}}' % v) if v == best else ('%.2f' % v) if v is not None else '--' for v in vals) + ' \\\\')
ws.column_dimensions['A'].width = 24; ws.row_dimensions[1].height = 48
for col in 'BCDEFGHIJ': ws.column_dimensions[col].width = 13
ws.append([]); ws.append(['Test accuracy (%) at the validation-selected epoch, 1 seed, 32x32 RGB. Best result per dataset in red bold.'])
wb.save('/mnt/user-data/outputs/RvFTM image comparison.xlsx')
open('/mnt/user-data/outputs/RvFTM_image_comparison_table.tex', 'w').write(
 '% requires \\usepackage{xcolor}\n\\begin{table*}[t]\n\\centering\n\\caption{Test accuracy (\\%) on image datasets. Best result per dataset in red.}\n\\label{tab:image_comparison}\n\\resizebox{\\textwidth}{!}{%\n\\begin{tabular}{lccccccccc}\n\\hline\n'
 + 'Dataset & FPTM & RvFTM & RvFTM-H & TM & TM (res.) & CoTM & CoTM (res.) & RC (ridge) & LogReg (res.) \\\\\n\\hline\n' + '\n'.join(tex) + '\n\\hline\n\\end{tabular}}\n\\end{table*}\n')
print('ok')
