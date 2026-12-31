# pick the start whose hits are best spread out (fast copy of coll without storage)
import re,json,numpy as np
s=open('film.py').read();a=s.index('def coll(');b=s.index('def s_coll');P_={};exec(s[a:b].replace("range(int(10.5*2400))","range(int(7.5*300))").replace("dt=1/2400","dt=1/300").replace("i/2400","i/300").replace("i%80","i%10"))
best=[]
for k in range(60):
    O,h=coll(k);h=np.array(h);m=O[:,:,:2]-O[:,:,:2].mean(1,keepdims=True)*.8;v=(np.abs(m[60:,:,0]).max(1)<7.6)&(np.abs(m[60:,:,1]).max(1)<8);g=len(set((h[h>.6]/.5).astype(int)));best.append((g+3*v.mean(),k,len(h)))
print(sorted(best)[-3:]);p=json.load(open('par.json'));p['cseed']=sorted(best)[-1][1];json.dump(p,open('par.json','w'))
