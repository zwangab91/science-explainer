import os; os.environ['RW']='320';os.environ['RH']='180'
from scenes import *
from scenes import _wt,_gt,_sp
ts=np.linspace(0,14,28001); fin=[float(RS0+np.interp(k,[sfin(RS0+x) for x in ts],ts)) for k in range(2,60) if k<sfin(RS0+14)]
gap=[TS+(k-2.)/3.2 for k in range(3,2+int((S('p1')-.9-TS)*3.2)+1)]
wsp=np.array([float(om(y)) for y in WY])*WON
sub=slice(None,None,12)
f=lambda a:[round(float(x),4) for x in a]
open('cues.py','w').write(f"END={END}\nhook_hits={f(hook_hits)}\nFALLT={FALLT}\nfin_hits={f(fin)}\ngap_hits={f(gap)}\nWT={f(_wt[sub])}\nWSP={f(wsp[sub])}\nGT={f(_gt[sub])}\nGSP={f(_sp[sub])}\nT_FZ={T_FZ}\nT_UF={T_UF}\nCUTS={CUTS}\n")
print('END',END)
