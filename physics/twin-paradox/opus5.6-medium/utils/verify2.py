import numpy as np
g=lambda v:1/np.sqrt(1-v*v)
B=lambda T,X,v:np.array([g(v)*(T-v*X),g(v)*(X-v*T)])
S,C,R=(0,0),(5,4),(10,0)
for v in(.8,-.8,0,.5):
    s,c,r=[B(*e,v) for e in(S,C,R)]
    iv=lambda a,b:np.sqrt((b-a)[0]**2-(b-a)[1]**2); sp=lambda a,b:(b-a)[1]/(b-a)[0]
    print(f'frame {v:+}: turn {c.round(3)} reunion {r.round(3)} | Ada legs dt {(c-s)[0]:.3f},{(r-c)[0]:.3f} v {sp(s,c):+.4f},{sp(c,r):+.4f} age {iv(s,c)+iv(c,r):.4f} | Ben v {sp(s,r):+.3f} age {iv(s,r):.4f}')
# Ben's age simultaneous with the turn in each Ada frame
print('Ben age at the turn: out',5-.8*4,' home',5+.8*4,' skipped',2*.8*4)
