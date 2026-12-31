"""Reads the original almanac file into the table used by the simulation and the film.
python almanac.py          writes alm.csv and ../web/alm.json
python almanac.py check    compares alm.csv with the original file instead"""
import json,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K=['ID','Ecc','Orbital','Rate','SQRT','Right','Argument','Mean'];R=[]
for l in open('ACY2413_2.TXT'):
    if ':' not in l: continue
    k,v=[x.strip() for x in l.split(':',1)]
    if k=='ID':R.append([v])
    elif any(k.startswith(p) for p in K):R[-1].append(v)
N=[[float(v) for v in r] for r in R]
if 'check' in sys.argv:
    A=[[float(v) for v in l.split(',')] for l in open('alm.csv')];n=sum(a!=b for p,q in zip(A,N) for a,b in zip(p,q))
    print(len(N),'satellites,',sum(map(len,N)),'numbers,',n,'different')
else:
    open('alm.csv','w').write('\n'.join(','.join([r[0]]+[repr(float(v)) for v in r[1:]]) for r in R)+'\n');json.dump(N,open('../web/alm.json','w'))
