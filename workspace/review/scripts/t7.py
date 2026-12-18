import numpy as np
from scipy import stats
names="PlantV Fruits MagTile SignDig FaceMask Pavement Pet Animals CUB Carbon BrainMRI Intel EuroSAT Malaria Concrete GTSRB Weather HAM FER".split()
T7=np.array([[87.13,240,54.99,542,8756,np.nan,np.nan,np.nan],[94.31,841,52.71,8009,30117]+[np.nan]*3,[88.02,469,70.04,64,1406,79.40,127,2372],[83.37,95,69.68,105,2325,83.13,156,2403],[95.60,40,89.49,54,487,95.60,83,2340],[51.20,83,43.90,271,2325,50.60,209,2403],[11.58,245,10.09,162,8526,10.83,366,2614],[57.94,56,46.83,72,1406]+[np.nan]*3,[3.59,9963,2.28,989,45736]+[np.nan]*3,[55.67,44,50.00,38,717,54.33,80,2348],[93.59,51,74.29,100,947,89.55,99,2356],[66.37,57,56.03,90,1406]+[np.nan]*3,[70.46,77,51.93,371,2325]+[np.nan]*3,[82.22,37,75.73,118,487]+[np.nan]*3,[97.66,40,89.36,69,487,97.26,83,2340],[88.45,276,50.60,831,9904]+[np.nan]*3,[87.05,55,79.02,83,947,87.05,118,2356],[71.87,145,59.46,91,1636,69.97,147,2379],[43.19,58,39.06,70,1636]+[np.nan]*3])
d=T7[:,0]-T7[:,2]; print("RvFTM-TMR2n mean",d.mean(),"all pos",(d>0).all())
r=T7[:,3]/T7[:,1]; print("TMR sparse/RvFTM geo",np.exp(np.log(r).mean()),"min",r.min(),"max",r.max(), "TMR smaller on",(r<1).sum())
m=~np.isnan(T7[:,5]); dc=T7[m,0]-T7[m,5]; print("CoTMR15 diff mean",dc.mean(),"wins",(dc>0).sum(),"ties",(dc==0).sum())
rc=T7[m,6]/T7[m,1]; print("CoTMR sparse/RvFTM geo",np.exp(np.log(rc).mean()),rc.min(),rc.max(), "CoTM smaller on",(rc<1).sum())
print("TMR sparse/RvFTM on same 10",np.exp(np.log(r[m]).mean()))
A=np.load("/home/claude/rvftm/review/scripts/A.npy")
idx=[1+i for i in range(19)]
print("TMR 2n vs TMR 1n gain",(T7[:,2]-A[1:,4]).mean())
# CoTMR 5ep -> 15ep gain on 10 datasets
a_idx=[i+1 for i in np.where(m)[0]]
print("CoTMR 5ep vs 15ep",np.c_[A[a_idx,6],T7[m,5]], "mean gain",(T7[m,5]-A[a_idx,6]).mean())
print("RvFTM-CoTMR5 on same 10:",(A[a_idx,1]-A[a_idx,6]).mean(), " on other 10:", np.mean([A[i,1]-A[i,6] for i in range(20) if i not in a_idx]))
# TMR sparse memory vs dense check: dense = 2*4704*200*K/8 + 27.875KB
K=np.array([38,131,6,10,2,10,37,6,199,3,4,6,10,2,2,43,4,7,7])
dense=(2*4704*200*K/8)/1024+27.875; print("dense recomputed vs table",np.c_[dense.round(0),T7[:,4]][:5])
