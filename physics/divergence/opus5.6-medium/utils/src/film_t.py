"""Times of on-screen events, for the sound."""
import os,json; os.environ.update(RW='320',RH='180')
from film import *
from film import _sn
f=lambda a:[round(float(x),3) for x in a]; o={}
for n,(a0,a1) in((1,(tb1,tb3+1.)),(2,(tc2,tEnd))): Z=cr(n); o[f'in{n}']=f([x for x in Z['ti'] if a0<x<a1]); o[f'out{n}']=f([x for x in Z['to'] if a0<x<a1])
kk=np.arange(int((T_C-6)*RATE),int(TX*RATE)); J=incone(SDIR[kk%_sn]); tb=((kk+SJ[kk%_sn])/RATE)[J]; tr=2*np.pi/(3*QS)
o['in3']=f([x for x in tb+(R1**3-.12**3)*tr if T_C<x<TX-.3]); o['out3']=f([x for x in tb+(R2**3-.12**3)*tr if T_C<x<TX-.3])
o['HT']=f(HT); o['burn']=[TB0-.4,TB1+.3]; o['shots']=f([a for a,_ in SHOTS]); o['dur']=DUR
json.dump(o,open('times.json','w')); print({k:len(v) if isinstance(v,list) else v for k,v in o.items()})
