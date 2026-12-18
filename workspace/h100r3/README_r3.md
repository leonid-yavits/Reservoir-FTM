# RvFTM third round: FPTM on edge filtered pixels

Copy into the existing H100 folder (the one with config.sh, data/, work/, fptm_ref/ and src/ from round 1):

    run_r3.py          -> H100/run_r3.py
    src/prep_r3.py     -> H100/src/prep_r3.py

Round 1 must have finished: edgehyb reuses the pixel bits in work/<dataset>_s1/raw.

Run (100 epochs, seed 1 is enough; add 2 3 if time allows):

    source config.sh
    EPOCHS=100 SEEDS="1" python3 run_r3.py                  # edge and edgehyb
    EPOCHS=100 SEEDS="1" python3 run_r3.py --only edge      # edge only

| Tag | What |
|---|---|
| F100r3_<ds>_edge_s<k> | FPTM on edge bits: fixed 3x3 Sobel x and Sobel y on every channel, 2x2 average pooling, 3 level thermometer at per feature training quartiles (1,350 features and 4,050 bits for 32x32x3, 1,014 bits for Fashion-MNIST) |
| F100r3_<ds>_edgehyb_s<k> | FPTM on the edge bits plus the round 1 pixel bits (counterpart of RvFTM-H) |

Same splits, FPTM settings (c100, c200 for Fashion-MNIST), epoch selection and Julia driver as round 1. The filters are fixed, so the bits are prepared once per dataset (work/<ds>_edge, work/<ds>_edgehyb) and shared by all seeds.
Results: out/r3_fptm.csv. Send back out/r3_fptm.csv and logs/ (F100r3_*, prep_r3_*) as before, or push them to rvftm-results/round3.

Cost: two FPTM runs per dataset and seed, about the FPTM part of one round 1 seed. Tested end to end on CPU with 2 epochs (weather).
