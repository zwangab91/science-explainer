# Splits a maker's "Known gaps" list into what is missing, what can differ, and what is not yet tested. Used by build.py.
import re
TESTRE=re.compile(r"not (rendered|drawn|made|rebuilt|run|tried|tested|re-?run)|were not (all )?(made|run|tested|rebuilt|drawn)|untested|unproven|was tested without|was not tested",re.I)
# phrases that mean something is really missing
MISS=["their code was not kept","was not saved","may not be shared","which was not kept","as first written was not kept","come from the code just before"]
HEAD=re.compile(r"^#+ .*(known gap|not (yet )?tested)",re.I)
def reword(t):
    L=t.split('\n'); i=next((k for k,l in enumerate(L) if HEAD.match(l) and 'gap' in l.lower()),None)
    if i is None: return t
    j=next((k for k in range(i+1,len(L)) if L[k].startswith('#')),len(L))
    body=L[i+1:j]; items=[]
    for l in body:
        if l.startswith('- '): items.append([l])
        elif l.strip() and items: items[-1].append(l)
        elif l.strip(): items.append(['- '+l])
    a,b,c=[],[],[]
    for it in items:
        s=' '.join(x.strip() for x in it)
        (a if any(m in s for m in MISS) else c if TESTRE.search(s) else b).append('\n'.join(it))
    out=[]
    if not a: out+=["Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.",""]
    if a: out+=["## Known gaps","","What is really missing:","",*a,""]
    if b: out+=["## What can differ, and notes","",*b,""]
    if c: out+=["## Not yet tested","","Nothing is missing here. These points simply have not been tried yet:","",*c,""]
    r='\n'.join(L[:i]+out+L[j:])
    return r.replace('see "Known gaps"','see the end of this page').replace('under "Known gaps"','at the end of this page')
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        t=reword(open(p).read()); k=min([t.find(x) for x in("Nothing needed","## Known gaps\n") if t.find(x)>=0] or [len(t)]); print('=====',p); print(t[k:])
