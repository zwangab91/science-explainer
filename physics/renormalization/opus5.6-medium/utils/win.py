import numpy as np,json
p=json.load(open('par.json'))
for n,tg in(('hot',.55),('crit',.56),('cold',.62)):
    a=np.fromfile(f'sim/is_{n}.bin','u1').reshape(6561,6561);b=a.reshape(81,81,81,81).mean((1,3));d=abs(a[:,1:].astype(int)-a[:,:-1])[:6561].sum()/a.size
    c=np.pad(a,1)[1:-1,1:-1]
    # also want structure: many-tile clumps, so match the 9-tile block variance
    e=a.reshape(729,9,729,9).mean((1,3)).reshape(81,9,81,9).std((1,3));s=abs(b-tg)*3+abs(e-.33);
    if n=='crit': # keep the whole picture balanced too, so nothing extra
        pass
    j,i=np.unravel_index(s.argmin(),s.shape);p['win'][n]=[int((i-40)*81),int((j-40)*81)];print(n,a.mean(),b[j,i],e[j,i],e.mean())
json.dump(p,open('par.json','w'))
