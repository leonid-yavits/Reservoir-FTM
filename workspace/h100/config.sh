# ---------------------------------------------------------------- RvFTM long runs: settings
# Epochs for every TM model (FPTM, RvFTM, RvFTM-H, vanilla TM, CoTM). 50, 100 or 200.
export EPOCHS=${EPOCHS:-100}
# Seeds. The reservoir seed equals the run seed. Seed 1 reproduces the paper configuration.
export SEEDS=${SEEDS:-"1"}
# Datasets (all 20 of the paper)
export DATASETS=${DATASETS:-"weather mtile carbon signdigits facemask ham10000 brainmri pavements pets crack cub200 animals6 intel6 eurosat malaria gtsrb fmnist fer2013 plantvillage fruits360"}
# FPTM (Julia reference implementation, CPU): parallel jobs x threads per job should not exceed the CPU cores
export FPTM_JOBS=${FPTM_JOBS:-4}
export FPTM_THREADS=${FPTM_THREADS:-8}
export JULIA=${JULIA:-julia}
# Vanilla TM and CoTM (TMU): CUDA on the GPUs listed below, one job per GPU at a time
export TM_PLATFORM=${TM_PLATFORM:-CUDA}
export GPUS=${GPUS:-"0"}
# Count included literals every n epochs (and at every new best epoch). Counting is slow on large models.
export LIT_EVERY=${LIT_EVERY:-10}
# Echo state reservoir (paper configuration)
export RES_N=32 RES_RHO=0.9 RES_LEAK=0.3 RES_INSCALE=4.0 RES_POOL=4 RES_LEVELS=3
# Output folders
export WORK=${WORK:-$PWD/work}
export OUT=${OUT:-$PWD/out}
export LOGDIR=$OUT/logs
mkdir -p "$WORK" "$OUT" "$LOGDIR"
