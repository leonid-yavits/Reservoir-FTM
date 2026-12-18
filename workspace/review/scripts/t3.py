import numpy as np
from scipy import stats
names="FMNIST PlantV Fruits MagTile SignDig FaceMask Pavement Pet Animals CUB Carbon BrainMRI Intel EuroSAT Malaria Concrete GTSRB Weather HAM FER".split()
cols="FPTM RvFTM RvFTMH TM TMR CoTM CoTMR RidgeS LogRegR".split()
A=np.array([
[88.74,90.02,90.84,73.78,74.70,85.69,86.71,87.11,88.69],
[74.38,87.13,88.52,43.96,54.11,55.52,68.31,69.64,85.93],
[91.66,94.31,93.57,45.07,40.08,72.12,77.94,87.95,94.72],
[71.16,88.02,83.15,69.66,68.16,71.16,71.16,93.26,97.38],
[72.37,83.37,78.73,56.24,70.17,61.12,76.28,77.26,88.02],
[91.32,95.60,94.25,86.68,89.00,91.44,94.38,90.59,94.01],
[41.40,51.20,58.70,34.10,44.00,36.80,48.60,42.00,48.90],
[11.24,11.58,11.44,9.14,9.41,9.89,8.87,10.97,13.74],
[54.58,57.94,58.92,42.98,45.04,49.21,50.03,53.98,55.83],
[3.34,3.59,3.50,0.98,1.30,2.04,2.36,4.48,6.36],
[51.33,55.67,58.00,51.33,51.00,48.33,53.67,50.00,52.67],
[86.65,93.59,94.66,65.98,73.30,76.28,84.36,90.01,92.98],
[61.07,66.37,67.40,53.07,55.43,58.90,62.50,60.23,64.70],
[51.00,70.46,73.09,41.61,54.19,45.13,64.61,54.93,67.91],
[71.72,82.22,82.00,71.03,76.09,76.91,82.40,78.83,78.39],
[96.21,97.66,98.35,81.68,89.56,96.08,97.26,95.31,95.98],
[55.49,88.45,86.50,28.34,47.70,37.90,71.10,82.94,86.48],
[83.48,87.05,84.82,72.77,78.13,78.13,83.93,79.02,88.84],
[70.07,71.87,72.67,55.46,59.46,67.57,68.87,68.97,70.67],
[39.22,43.19,44.48,31.14,37.92,37.11,39.41,44.01,42.34]])
print("means",dict(zip(cols,A.mean(0).round(2))))
R=np.array([stats.rankdata(-r) for r in A]); print("mean ranks",dict(zip(cols,R.mean(0).round(3))))
best=A.argmax(1); print("best counts",{c:int((best==i).sum()) for i,c in enumerate(cols)})
print("datasets where RvFTM or H is best:",sum(max(r[1],r[2])>=r.max() for r in A))
tm=[0,3,4,5,6]
print("RvFTM or H best of 7 TMs:",sum(max(r[1],r[2])>=r[[0,3,4,5,6]].max() for r in A))
w=sum(r[1]>r[tm].max() for r in A); t=sum(r[1]==r[tm].max() for r in A); print("RvFTM vs 5 baseline TMs (5-epoch CoTMR) wins,ties:",w,t)
print("Friedman",stats.friedmanchisquare(*A.T))
k,N=9,20; chi=stats.friedmanchisquare(*A.T).statistic; FF=(N-1)*chi/(N*(k-1)-chi); print("Iman-Davenport F",FF, stats.f.sf(FF,k-1,(k-1)*(N-1)))
ps=[]
for j in range(9):
  if j==1: continue
  d=A[:,1]-A[:,j]; res=stats.wilcoxon(A[:,1],A[:,j]); ps.append((cols[j],res.pvalue,(d>0).sum(),(d<0).sum(),d.mean().round(3)))
ps.sort(key=lambda x:x[1]); m=len(ps); prev=0
for i,(c,p,wn,ls,md) in enumerate(ps):
  h=min(1,max(prev,(m-i)*p)); prev=h; print(f"RvFTM vs {c}: p={p:.3g} holm={h:.3g} wins={wn} losses={ls} meandiff={md}")
d=A[:,1]-A[:,8]; se=d.std(ddof=1)/np.sqrt(20); print("CI LogReg",d.mean(),d.mean()-stats.t.ppf(.975,19)*se,d.mean()+stats.t.ppf(.975,19)*se)
print("TMR-TM",(A[:,4]-A[:,3]).mean(),"CoTMR-CoTM",(A[:,6]-A[:,5]).mean())
print("RvFTM-FPTM max", (A[:,1]-A[:,0]).max(), names[(A[:,1]-A[:,0]).argmax()])
g=A[:,1]-A[:,0]; print("top5 gains",[names[i] for i in np.argsort(-g)[:5]])
V=np.maximum(A[:,1],A[:,2]); print("upper bound RvFTMV mean (oracle max)",V.mean())
print("RvFTMV vs better of CoTM/CoTMR (oracle V)",(V-np.maximum(A[:,5],A[:,6])).mean(),"TM",(V-np.maximum(A[:,3],A[:,4])).mean())
print("RidgeS wins",(A[:,1]>A[:,7]).sum())
np.save("/home/claude/rvftm/review/scripts/A.npy",A)
