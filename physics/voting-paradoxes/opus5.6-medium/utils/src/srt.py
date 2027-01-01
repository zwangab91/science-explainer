from times import *; import re
def ts(t): return f"{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
o=[];n=1
for id,g,x in L:
    s=re.split(r"(?<=[.?!]) ",x); P=[]
    for q in s:
        while len(q)>84: k=q.rfind(" ",0,max(q[:84].rfind(", ")+2,60)); P.append(q[:k]); q=q[k+1:]
        if P and len(P[-1])+len(q)<58 : P[-1]+=" "+q
        else: P.append(q)
    c=sum(map(len,P)); t=T[id]
    for q in P: d=D[id]*len(q)/c; o.append(f"{n}\n{ts(t)} --> {ts(t+d-.02)}\n{q}\n"); n+=1; t+=d
open(R+"/work/film.srt","w").write("\n".join(o)); print("".join(o)[:0],n-1)
