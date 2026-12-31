"""Enumerate every QED Feynman diagram from first principles (no lookup).
g-2: one open electron line, closed loops (Furry: even number of vertices), external magnet photon on any vertex, proper (1PI) only.
bounce: two open electron lines, one or more photons; loops as above; keeps self-energies (Feynman's own count of nine)."""
import itertools,json,pickle,sys
def parts(m,mx=None):
    if m==0: yield ();return
    for s in range(min(m,mx or m),1,-1):
        if s%2==0:
            for r in parts(m-s,s): yield (s,)+r
def match(v):
    if not v: yield ();return
    a=v[0]
    for i in range(1,len(v)):
        for r in match(v[1:i]+v[i+1:]): yield ((a,v[i]),)+r
def twoedge(n,E):
    # connected and no bridge (multigraph)
    adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(E): adj[a].append((b,i));adj[b].append((a,i))
    low=[-1]*n;num=[-1]*n;c=[0];ok=[True]
    def d(v,pe):
        num[v]=low[v]=c[0];c[0]+=1
        for w,i in adj[v]:
            if i==pe: continue
            if num[w]<0:
                d(w,i);low[v]=min(low[v],low[w])
                if low[w]>num[v]: ok[0]=False
            else: low[v]=min(low[v],num[w])
    d(0,-1);return ok[0] and min(num)>=0,min(num)>=0
def canon(opens,loops,ph,ext):
    """opens: list of vertex lists; loops: list of vertex lists (cyclic order). relabel loops by first visit"""
    mate={}
    for a,b in ph: mate[a]=b;mate[b]=a
    where={v:(i,j) for i,l in enumerate(loops) for j,v in enumerate(l)}
    order=[v for o in opens for v in o];lab={v:i for i,v in enumerate(order)};seen=[];i=0
    while i<len(order):
        w=mate.get(order[i])
        if w is not None and w not in lab:
            k,j=where[w];l=loops[k];rot=l[j:]+l[:j];seen.append(len(l))
            for x in rot: lab[x]=len(order);order.append(x)
        i+=1
    if len(order)<sum(map(len,opens))+sum(map(len,loops)): return None
    return (tuple(map(len,opens)),tuple(seen),tuple(sorted(tuple(sorted((lab[a],lab[b]))) for a,b in ph)),lab.get(ext,-1))
def gen(nph,nopen,ext):
    n=2*nph+ext;out=set()
    for no in range(nopen,n+1):
        for ks in ([(no,)] if nopen==1 else [(k,no-k) for k in range(1,no)]):
            for ls in parts(n-no):
                v=0;ops=[]
                for k in ks: ops.append(list(range(v,v+k)));v+=k
                lps=[]
                for l in ls: lps.append(list(range(v,v+l)));v+=l
                eE=[(o[i],o[i+1]) for o in ops for i in range(len(o)-1)]+[(l[i],l[(i+1)%len(l)]) for l in lps for i in range(len(l))]
                exts=range(n) if ext else [-1]
                for x in exts:
                    for m in match([i for i in range(n) if i!=x]):
                        be,conn=twoedge(n,eE+list(m))
                        if not conn or (ext and not be): continue
                        c=canon(ops,lps,m,x)
                        if c: out.add(c)
    return sorted(out,key=lambda c:(len(c[1]),c))
if __name__=='__main__':
    R={}
    top=int(sys.argv[1])
    for n in range(0,top+1): R[('g',n)]=gen(n,1,1);print('g-2, squiggles',n,len(R[('g',n)]),flush=True)
    for n in (1,2,3): R[('b',n)]=gen(n,2,0);print('bounce, squiggles',n,len(R[('b',n)]),flush=True)
    pickle.dump(R,open(f'cache/diag{top}.pkl','wb'))
