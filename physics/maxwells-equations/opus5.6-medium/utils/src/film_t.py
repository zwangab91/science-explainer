import json,os,numpy as np
if __name__=='__main__':
    import film as F;t=np.arange(F.q('h1'),F.q('i1'),.05);json.dump(dict(tS=F.tS,tK=F.tK,TSH=F.TSH,SPT=[float(x) for x in F.SPT if x<F.q('g2')-.1],t2h=F.q('g1',2)+1.3,LT=t.tolist(),LX=[F.lf(x) for x in t]),open('times.json','w'))
else: globals().update(json.load(open('times.json')))
