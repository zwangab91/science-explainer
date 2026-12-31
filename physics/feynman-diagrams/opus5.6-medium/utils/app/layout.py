import numpy as np,cv2,pickle
def wig(p,wl=.078,amp=.024):
    """squiggle along polyline p"""
    p=np.asarray(p,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=s[-1];n=max(2,round(L/wl));u=np.linspace(0,L,n*14+1);q=np.stack([np.interp(u,s,p[:,i]) for i in(0,1)],-1);d=np.gradient(q,axis=0);v=np.stack([-d[:,1],d[:,0]],-1);v/=np.linalg.norm(v,axis=1)[:,None]+1e-9
    return q+v*(amp*np.sin(2*np.pi*n*u/L))[:,None]
def arc(a,b,h):
    t=np.linspace(0,np.pi,40);c=(np.add(a,b))/2;r=(np.subtract(b,a))/2;return c+np.outer(-np.cos(t),r)+np.outer(np.sin(t),[0,h])
def loops_place(cs,anch,y0,ys,X=.8):
    """cs: loop sizes; anch: mean x"""
    o=np.argsort(anch);x=np.array(anch,float)
    for _ in range(60):
        for i,j in zip(o,o[1:]):
            g=.40-(x[j]-x[i])
            if g>0: x[i]-=g/2;x[j]+=g/2
        x=np.clip(x,-X+.05,X-.05)
    return x
def draw(c,kind):
    """returns list of (type,poly) : e electron segment, p photon, d dot, x magnet"""
    ks,ls,ph,ext=c;O=[];P={};n0=sum(ks)
    if kind=='g': Y=[-.34];rng=[(-.80,.80)]
    else: Y=[.30,-.30];rng=[(-.62,.62)]*2
    v=0;lines=[]
    for k,y,(a,b) in zip(ks,Y,rng):
        xs=np.linspace(a,b,k) if k>1 else np.array([0.])
        if k==2: xs=np.array([-.45,.45])
        if k==3 : xs=np.array([-.56,0,.56])
        ids=list(range(v,v+k));lines.append(ids)
        for i,x in zip(ids,xs): P[i]=np.array([x,y])
        lo,hi=-.97,.97;tilt=.16 if kind=='b' else 0
        pts=[np.array([lo,y+np.sign(y)*tilt])]+[P[i] for i in ids]+[np.array([hi,y+np.sign(y)*tilt])]
        for p,q in zip(pts,pts[1:]): O.append(('e',np.array([p,q])))
        v+=k
    LP=[]
    for l in ls: LP.append(list(range(v,v+l)));v+=l
    if LP:
        an=[]
        for l in LP:
            w=[P[x][0] for a,b in ph for y_,x in((a,b),(b,a)) if y_ in l and x<n0];an.append(np.mean(w) if w else 0.)
        X=loops_place(ls,an,0,0);yc=.22 if kind=='g' else 0.
        C=[np.array([X[i],yc+(.10*(-1)**i if len(LP)>1 and kind=='g' else 0)]) for i in range(len(LP))];r=.135
        for it in range(3):
            for i,l in enumerate(LP):
                best=None
                for fl in(1,-1):
                    for rot in range(24):
                        th=rot*np.pi/12+fl*np.arange(len(l))*2*np.pi/len(l);q=C[i]+r*np.stack([np.cos(th),np.sin(th)],-1);cst=0
                        for a,b in ph:
                            for y_,x in((a,b),(b,a)):
                                if y_ in l and x not in l and (x in P or x<n0): cst+=np.linalg.norm(q[l.index(y_)]-P[x])
                        if ext in l: cst+=np.linalg.norm(q[l.index(ext)]-[C[i][0],.68])*.8
                        if best is None or cst<best[0]-1e-9: best=(cst,th,fl,q)
                for j,x in enumerate(l): P[x]=best[3][j]
                l_=best[1:3];C_=C[i]
                if it==2:
                    th,fl=l_
                    for j in range(len(l)): t=np.linspace(th[j],th[j]+fl*2*np.pi/len(l),16);O.append(('e',C_+r*np.stack([np.cos(t),np.sin(t)],-1)))
    for a,b in ph:
        A,B=P[a],P[b]
        same=[l for l in lines if a in l and b in l]
        if same:
            d=abs(B[0]-A[0]);y=A[1];s=1 if (kind=='g' or y>0) else -1;h=min(.12+.42*d,.86 if kind=='g' else .36);O.append(('p',wig(arc(A,B,s*h))))
        else: O.append(('p',wig(np.linspace(A,B,20))))
    if kind=='g':
        E=P[ext];e2=np.array([E[0],-.66]) if ext<n0 else E+(np.array([0,1.])*(.66-E[1]))
        O.append(('p',wig(np.linspace(E,e2,20))));O.append(('x',e2[None]))
    for q in P.values(): O.append(('d',q[None]))
    return O
def raster(O,w,h,lw=None,ss=2):
    im=np.zeros((h*ss,w*ss),np.uint8);S=w*ss/2.16;f=lambda p:np.round(np.stack([w*ss/2+p[:,0]*S,h*ss/2-p[:,1]*S],-1)*16).astype(np.int32);lw=lw or max(1,round(w*ss*.0068))
    for k,p in O:
        if k in 'ep': cv2.polylines(im,[f(p)],False,255,lw,cv2.LINE_AA,4)
        if k=='e':
            L=np.hypot(*np.diff(p,axis=0).T).sum()
            if L>.09:
                i=len(p)//2;a,b=(p[0],p[1]) if len(p)==2 else (p[i-1],p[i]);m=a+(b-a)*.55 if len(p)==2 else p[i];u=(b-a)/np.linalg.norm(b-a);n=np.array([-u[1],u[0]]);cv2.fillPoly(im,[f(np.array([m+u*.035,m-u*.025+n*.026,m-u*.025-n*.026]))],255,cv2.LINE_AA,4)
        if k=='d': cv2.circle(im,tuple(int(v) for v in f(p)[0]),int(.017*S*16),255,-1,cv2.LINE_AA,4)
        if k=='x':
            for s in(1,-1): cv2.polylines(im,[f(p+np.array([[-.03,-.03*s],[.03,.03*s]]))],False,255,lw,cv2.LINE_AA,4)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import multiprocessing as mp
    from PIL import Image
    R=pickle.load(open('cache/diag5.pkl','rb'))
    def one(a): return raster(draw(a[0],a[1]),a[2],a[3])
    with mp.Pool(3) as p:
        hi=[(c,'b') for n in(1,2,3) for c in R[('b',n)]]+[(c,'g') for n in range(4) for c in R[('g',n)]];assert len(hi)==99+81
        H=np.stack(p.map(one,[(c,k,816,576) for c,k in hi],4));np.save('cache/hi.npy',H)
        rng=np.random.default_rng(2);g5=[R[('g',5)][i] for i in rng.permutation(12672)]
        Lo=np.stack(p.map(one,[(c,'g',208,144) for c in R[('g',4)]+g5],64));np.save('cache/lo.npy',Lo)
    m=np.vstack([np.hstack([255-cv2.resize(H[i*8+j+(0 if i<3 else 75)],(408,288)) for j in range(8)]) for i in range(5)]);Image.fromarray(m).save('/tmp/l1.png')
    m=np.vstack([np.hstack([255-Lo[k+i*12+j] for j in range(12)]) for k,q in((0,4),(900,6)) for i in range(q)]);Image.fromarray(m).save('/tmp/l2.png')
