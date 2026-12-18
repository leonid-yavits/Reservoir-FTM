Context: you review an unpublished manuscript intended for a high-impact Elsevier journal (JIF percentile above 85; the venue is not fixed). Judge the paper on its scientific merits (novelty, soundness, rigor, significance, clarity), not on fit to any journal scope.

Files (read only):
- /home/claude/rvftm/review/round19/paper.txt (main paper, text extracted from PDF; ligatures "fi"/"ff" may be dropped, e.g. "classication", which is not an error)
- /home/claude/rvftm/review/round19/supplementary.txt, highlights.txt, cover_letter.txt
- LaTeX source: /home/claude/rvftm/paper/main.tex, supplementary.tex
- Code: /home/claude/rvftm/src (reservoir.py class LocalESN, prep_esn.py, paper_analysis.py, fill_paper.py), /home/claude/rvftm/h100/src (TM and FPTM run scripts), FPTM reference code /home/claude/rvftm/fptm_ref
- Results: the paper's main results are 100-epoch runs with 3 seeds in /home/claude/rvftm/results/h100/{fptm.csv,tm.csv,linear.csv}; per-epoch logs and .pred files in /home/claude/rvftm/logs/h100; generated numbers in /home/claude/rvftm/paper/gen/*.json; timing in /home/claude/rvftm/results/esn_timing.csv and res_timing.json; screening in results/esn_select.csv, esn_confirm.csv.

CONFIDENTIALITY (mandatory): the manuscript, code and results are confidential and unpublished. Make NO outbound transfers of any kind (no email, upload, post, repository, form, connector). Web searches only with generic public terms or titles of already published papers; never put this paper's title, method name, results, numbers or distinctive phrases into a query or URL. Do not modify any file except your own log file.

LOGGING (mandatory): write findings incrementally to your log file after each section you read, each check and each verdict, never only at the end. Put a short summary and recommendation (accept / minor / major / reject) at the top when done.

Author's house style (do not flag compliance as a problem): no limitations section and no apologetic language by design; "%" for differences; no mid-sentence dashes; the paper deliberately makes no interpretability claim.

Output: concrete, actionable issues, each with location, evidence and a specific fix (exact replacement text where possible). Separate MAJOR from MINOR. Return a summary of at most 15 lines as your final answer.

Additional results files: /home/claude/rvftm/results/h100/linear_ext.csv (extended regularization grids, merged with linear.csv by validation accuracy, ties to the original grid row).
Additional results: /home/claude/rvftm/results/h100/r2_tm.csv (convolutional CoTM on pixel bits, seed 1, 100 epochs) with per-epoch logs in /home/claude/rvftm/logs/h100r2.
Known items the author will address in a revision with new server runs (you may judge how much they weigh, but do not re-raise them as new findings): 8 bit reservoir accuracy, 3 level pixel code for the FPTM, logistic regression on hybrid bits, logistic regression convergence check, TM baseline tuning, small quantized CNN baseline, additional seeds for the convolutional CoTM.
