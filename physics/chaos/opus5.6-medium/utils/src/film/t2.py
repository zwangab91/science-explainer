from dp import *
for sub in(20,60,120):
    s0=run(2.1,2.1,T=20,sub=sub);f=[]
    for g in[7e-5,7e-8,1e-10,1.7e-15]:
        d=np.linalg.norm(tip(run(2.1,2.1,g/L1,T=20,sub=sub))-tip(s0),axis=1);f.append((round(np.argmax(d>.1)/240,2),round(np.argmax(d>.03)/240,2)))
    print(sub,f)
def sp(a,T=20,n=20000):
    w=0.;o=[];h=T/n;f=lambda w,a:-G/.6*np.sin(a)
    for i in range(n): w+=h*f(w,a)/2;a+=h*w;w+=h*f(w,a)/2;o.append(a)
    return np.array(o)
for A in(.4,.7):
    d=.6*abs(sp(A)-sp(A+7e-5/.6))*1000;print('simple',A,[round(d[i*1000:(i+1)*1000].max(),3) for i in range(20)])
# many nearby starts -> mean growth per tenfold, robustness
r=np.random.default_rng(1);k=[]
for i in range(60):
    a=2.1+r.normal()*.1;b=2.1+r.normal()*.1;s0=run(a,b,T=25,sub=12);t=[]
    for g in(7e-5,7e-15):
        d=np.linalg.norm(tip(run(a,b,g/L1,T=25,sub=12))-tip(s0),axis=1);t.append(np.argmax(d>.1)/240 if d.max()>.1 else np.nan)
    k.append((t[1]-t[0])/10)
print('s per tenfold over 60 releases: mean',np.nanmean(k),'range',np.nanmin(k),np.nanmax(k))
