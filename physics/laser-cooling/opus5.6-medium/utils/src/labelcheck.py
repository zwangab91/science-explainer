# Checks labels for overlaps and clipping, 12 s of film per call: python3 labelcheck.py N 0, with N from 0 to 23. No output means no problem.
import sys;sys.path.insert(0,'.')
import numpy as np,eng,film,time
S=film.S;SE=film.SE;SE.sea=lambda *a:None
def fr(c,*a,**k):
    # last-resort blank image at the requested size
    v=[x for x in a if isinstance(x,(int,np.integer)) and x>=90];return np.zeros((v[1],v[0],3),'f4')
S.render=fr
film.finish=lambda *a:None;film.read=lambda:np.zeros((2,2,3),'u1')
seen={}
def flush():
    global cur
    cur=[]
    for s,x,y,sz,f,col,a,anc,tr in film.QT:
        k=(s,sz,f,tr)
        if k not in eng._tc: eng._tc[k]=eng.mktext(*k)
        w=eng._tc[k][1];eng._tc[k][0].release() if k not in seen else 0;seen[k]=1;x0=x-(0 if anc=='l' else w/2 if anc=='m' else w)
        if a>.08: cur.append((s,x0,y-.72*sz,x0+w,y+.2*sz,a))
    film.QT.clear()
film.flush=flush
i,n=map(int,sys.argv[1:]);hit={}
for fr_ in range(i*24*12, min(6887,(i+1)*24*12), 6):
    t=fr_/24
    try: film.frame(t)
    except Exception as e: hit.setdefault(('ERR',repr(e)[:90]),[]).append(t);continue
    for p in range(len(cur)):
        A=cur[p]
        if A[1]<20 or A[3]>1900 or A[2]<8 or A[4]>1072: hit.setdefault(('EDGE',A[0]),[]).append(t)
        for q in range(p):
            B=cur[q]
            if A[0]!=B[0] and min(A[3],B[3])>max(A[1],B[1])+2 and min(A[4],B[4])>max(A[2],B[2])+2: hit.setdefault((B[0],A[0]),[]).append(t)
for k,v in hit.items(): print(k,round(min(v),2),round(max(v),2),len(v))
