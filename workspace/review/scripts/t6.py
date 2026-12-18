import numpy as np
K=np.array([10,38,131,6,10,2,10,37,6,199,3,4,6,10,2,2,43,4,7,7])
lit=np.array([[47511,48669,50216],[103488,105044,109722],[435003,403327,564197],[225330,225374,379244],[36328,33365,144761],[5741,5823,5859],[26384,27183,27811],[163452,107374,164314],[14102,13807,14585],[8136189,5067131,12281615],[9225,8130,8504],[11796,11463,11947],[14379,14380,14938],[23153,24402,25272],[4590,4680,4845],[10741,6036,7429],[108785,122863,124269],[15069,13624,17658],[100594,59346,191427],[15067,14825,14974]])
n=np.full(20,100); n[0]=200
MR=4*(32*75+32); Ns=np.full(20,1568); MRf=4*(32*25+32); Ns[0]=1152
MRv=np.full(20,MR); MRv[0]=MRf
Mth=12*Ns
fptm=(2*lit[:,0]+2*n*K)/1024
rv=(2*lit[:,1]+2*n*K+MRv+Mth)/1024
rvh=(2*lit[:,2]+2*n*K+MRv+Mth)/1024
d_pix=np.full(20,6144); d_pix[0]=3136; d_res=3*Ns
nv=n.copy()
tm=(2*d_pix*nv*K/8)/1024; tmr=(2*d_res*nv*K/8+MRv+Mth)/1024
co=(2*d_pix*2000/8+4*2000*K)/1024; cor=(2*d_res*2000/8+4*2000*K+MRv+Mth)/1024
rid=(4*(Ns+1)*K+MRv)/1024; lr=(4*(d_res+1)*K+MRv+Mth)/1024
T6=np.array([[97,116,119,1531,1704,1609,1782,48,152],[210,240,250,5700,4392,3297,2622,242,726],[875,841,1155,19650,15072,4023,3348,812,2436],[441,469,770,900,717,3047,2372,46,138],[73,95,313,1500,1176,3078,2403,71,212],[12,40,40,300,258,3016,2340,22,65],[53,83,84,1500,1176,3078,2403,71,212],[326,245,356,5550,4277,3289,2614,236,708],[29,56,58,900,717,3047,2372,46,138],[15930,9963,24054,29850,22882,4555,3879,1229,3685],[19,44,45,450,372,3023,2348,28,83],[24,51,52,600,487,3031,2356,34,101],[29,57,58,900,717,3047,2372,46,138],[47,77,79,1500,1176,3078,2403,71,212],[9.4,37,38,300,258,3016,2340,22,65],[21,40,43,300,258,3016,2340,22,65],[221,276,279,6450,4966,3336,2661,273,818],[30,55,63,600,487,3031,2356,34,101],[198,145,403,1050,832,3055,2379,52,157],[31,58,58,1050,832,3055,2379,52,157]])
C=np.c_[fptm,rv,rvh,tm,tmr,co,cor,rid,lr]
np.set_printoptions(suppress=True,linewidth=200)
rel=C/T6-1
names="FMNIST PlantV Fruits MagTile SignDig FaceMask Pavement Pet Animals CUB Carbon BrainMRI Intel EuroSAT Malaria Concrete GTSRB Weather HAM FER".split()
cols="FPTM RvFTM RvFTMH TM TMR CoTM CoTMR RidgeS LogRegR".split()
for i in range(20):
  for j in range(9):
    if abs(C[i,j]-T6[i,j])>max(1,0.01*T6[i,j]): print("MISMATCH",names[i],cols[j],"table",T6[i,j],"recomp",round(C[i,j],1))
print("geo means table", np.exp(np.log(T6).mean(0)).round(0))
print("geo means recomputed", np.exp(np.log(C).mean(0)).round(0))
print("reservoir+thr 32x32x3 KB",(MR+12*1568)/1024, "MR",MR/1024,"Mth",12*1568/1024)
print("RvFTM <=64,128,256:",(T6[:,1]<=64).sum(),(T6[:,1]<=128).sum(),(T6[:,1]<=256).sum())
# int8 linear readouts
lr8=(1*(d_res+1)*K+MRv+Mth)/1024; rid8=(1*(Ns+1)*K+MRv)/1024
print("LogReg int8 weights KB",lr8.round(0)); print("LogReg8 geo",np.exp(np.log(lr8).mean()),"Ridge8 geo",np.exp(np.log(rid8).mean()))
print("LogReg8 smaller than RvFTM on",(lr8<T6[:,1]).sum())
# LogReg8 with 8-bit thresholds too
lr8t=(1*(d_res+1)*K+MRv+3*Ns)/1024; rv8t=(2*lit[:,1]+2*n*K+MRv+3*Ns)/1024
print("both 8-bit thresholds: LogReg8 geo",np.exp(np.log(lr8t).mean()),"RvFTM geo",np.exp(np.log(rv8t).mean()), "LogReg smaller on",(lr8t<rv8t).sum())
print("RvFTM readout-only geo KB",np.exp(np.log((2*lit[:,1]+2*n*K)/1024).mean()),"LogReg fp32 readout only geo",np.exp(np.log(4*(d_res+1)*K/1024).mean()),"int8",np.exp(np.log((d_res+1)*K/1024).mean()))
print("literals per clause",(lit[:,1]/(n*K)).round(1))
# bits ~ 4704 bit-level LogReg in 1-bit? 
