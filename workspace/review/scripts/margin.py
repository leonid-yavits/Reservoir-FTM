import numpy as np
A=np.load("/home/claude/rvftm/review/scripts/A.npy")
names="FMNIST PlantV Fruits MagTile SignDig FaceMask Pavement Pet Animals CUB Carbon BrainMRI Intel EuroSAT Malaria Concrete GTSRB Weather HAM FER".split()
ntest=np.array([10000,10849,22688,267,409,818,1000,1477,1845,1227,300,1311,3000,5400,5512,8000,7290,224,999,7178])
co15={3:79.40,4:83.13,5:95.60,6:50.60,7:10.83,10:54.33,11:89.55,15:97.26,17:87.05,18:69.97}
small=0
for i in range(20):
  cor=co15.get(i,A[i,6])
  best=max(A[i,0],A[i,3],A[i,4],A[i,5],cor)
  d=A[i,1]-best; img=d/100*ntest[i]
  p=A[i,1]/100; se=np.sqrt(2*p*(1-p)/ntest[i])*100
  flag= abs(d)<1.96*se
  small+=flag and d>0
  print(f"{names[i]:9s} RvFTM-bestTM={d:6.2f}% ({img:6.1f} imgs) 1.96*SE(diff,indep)={1.96*se:5.2f}%  {'within noise' if flag else ''}")
print("wins within noise:",small)
# Majority-class baselines known from text
print("MagTile majority 71% -> RvFTM",A[3,1]," HAM majority ~67% -> RvFTM",A[18,1])
print("chance Pet",100/37,"CUB",100/199)
