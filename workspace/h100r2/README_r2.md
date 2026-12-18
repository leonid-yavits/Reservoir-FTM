# RvFTM second round of experiments (reviewer requests)

Copy these files into the existing H100 folder (the one with config.sh, data/, work/ and fptm_ref/):

    run_r2.py            -> H100/run_r2.py
    src/prep_r2.py       -> H100/src/prep_r2.py
    src/tm_conv.py       -> H100/src/tm_conv.py
    src/lin_hyb.py       -> H100/src/lin_hyb.py

The first round must have finished: run_r2.py reuses work/<dataset>_s<seed>/{raw,hyb} from prep_all.sh.

Run (same settings as before, 100 epochs, seeds 1 2 3):

    source config.sh
    EPOCHS=100 SEEDS="1 2 3" python3 run_r2.py                 # abl, q8, raw3, rawq, lrhyb, lrconv, conv
    EPOCHS=100 SEEDS="1" python3 run_r2.py --only tune          # optional CoTM tuning grid

Jobs and output (results in out/r2_fptm.csv, out/r2_tm.csv, out/r2_linear.csv; resume by tag):

| Tag | What | Why |
|---|---|---|
| F100r2_<ds>_norec_s<k> | RvFTM, recurrent weights removed (rho=0), leak 0.3 | shows what the recurrence adds |
| F100r2_<ds>_nomem_s<k> | RvFTM, rho=0 and a=1 (no state memory) | shows what any memory adds |
| F100r2_<ds>_q8_s<k> | RvFTM with 8 bit reservoir weights, biases and thresholds | accuracy behind the 8 bit memory figures |
| F100r2_<ds>_raw3_s<k> | FPTM on pixels with 3 levels (0.25, 0.5, 0.75) | same bit depth as the reservoir code |
| F100r2_<ds>_rawq_s<k> | FPTM on pixels with 3 levels at per pixel training quartiles | same code as the reservoir states |
| LH_<ds>_s<k> | logistic regression on the hybrid bits | linear baseline for RvFTM-H |
| LC_<ds>_s<k> | logistic regression on the reservoir bits, 3000 iterations | convergence check of LogReg_R (300 iterations in round 1) |
| CV100_<ds>_s<k> | convolutional CoTM (TMU), 2000 clauses, T=2000, s=10, 10x10 patches, GPU | convolutional TM baseline |
| CT100_<ds>_s<s>_T<T>_s1 | CoTM on reservoir bits, s in {5,20}, T in {1000,4000} | baseline tuning (optional) |

TM jobs on the CPU: set TM_PLATFORM=CPU and TM_JOBS (number of parallel TM jobs, default 20).

Cost: the five FPTM variants are 4x the FPTM part of the first round; conv CoTM is the slowest GPU job.
Tested end to end on CPU with 2 epochs (weather). Send back out/r2_*.csv and logs/ as before.
