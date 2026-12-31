# long-run check of the "1 in 16" claim with nearly point-like atoms
from gas import *
X,P=init(4,.03,.9,1);t=n=0
for k in range(30):
    r=run(X,P,4,.03,int(100/DT),DT,False,600,2.,1.);l=(r[...,0]<1).sum(-1);t+=(l==4).sum();n+=len(l)
print('fraction of time all four on the left',t/n,'expected',1/16)
