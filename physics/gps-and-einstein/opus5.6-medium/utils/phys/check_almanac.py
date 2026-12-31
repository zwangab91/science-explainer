import re,csv
R=[];cur=None
for l in open('/tmp/orig/a.txt',errors='replace'):
    if ':' not in l: continue
    k,v=l.split(':',1);k=k.strip().lower()
    if k=='id': cur={};R.append(cur)
    if cur is not None: cur[k]=float(v)
print(len(R),list(R[0]))
def g(r,s): return next(v for k,v in r.items() if k.startswith(s))
K=['id','ecc','orbital','rate','sqrt','right','argument','mean']
A={int(float(x[0])):list(map(float,x)) for x in csv.reader(open('/root/film/phys/alm.csv'))}
n=bad=0
for r in R:
    o=[g(r,s) for s in K];m=A.get(int(o[0]))
    if m is None: print('missing',o[0]);continue
    for a,b,s in zip(o,m,K):
        n+=1
        if abs(a-b)>1e-9*max(abs(a),1e-30): bad+=1;print(int(o[0]),s,a,b)
print('compared',n,'different',bad,'extra',set(A)-{int(g(r,'id')) for r in R}, 'toa',{g(r,'time') for r in R},'health',{g(r,'health') for r in R},'week',{g(r,'week') for r in R})
