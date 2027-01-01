# Pizza motion for the film, one state every 1/24 s: opening shot, theory shot (with a push on the tip)
from pizza_sim import *
import json
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open(HERE+'/cues.json'))['cues']};q=lambda i,j=0,e=0:C[(i,j)][e]
r,t,rw=mesh();fix=rw>=N-2;FPS=24;ez=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1))
rm=lambda t,a,b:ez((t-a)/(b-a))
def movie(name,t0,t1,Kf,support,push=None):
    s=Sheet(r,t,Eh,nu,B,rho);out=[];st=[];F=[];n=int((t1-t0)*FPS)+1
    for k in range(n):
        T=t0+k/FPS;out.append(s.X.astype(np.float32).copy())
        e=np.zeros(s.n);w=np.zeros(s.n)
        for c in range(3):np.add.at(e,s.t[:,c],s.str[:,0]);np.add.at(w,s.t[:,c],1)
        st.append((e/w).astype(np.float32));K=Kf(T+1/FPS);sup=support(T);X1=np.where(fix[:,None],curl(r,K),s.X)
        fx=fix.copy()
        if sup:fx=np.ones(s.n,bool);X1=curl(r,K)
        ext=np.zeros((s.n,3))
        if push:
            f=push(T);g=np.exp(-((r[:,0]-(R-.035))**2+r[:,1]**2)/.012**2);ext[:,1]=-f*g/g.sum();F.append(f)
        s.run(fx,X1,9.81,1/FPS,2.5e-5,damp=5.5,ext=ext)
    d=np.array(out);i0=0;print(name,n,'tip y cm',[(round(t0+k/FPS,1),round(float(d[k,i0,1])*100,1)) for k in range(0,n,12)],'max strain',np.array(st).max());np.savez(HERE+'/../data/'+name+'.npz',X=d,e=np.array(st),t0=t0,F=np.array(F))
if __name__=='__main__':
    if sys.argv[1]=='A':
        movie('A',0,q('b1'),lambda T:.01+8*rm(T,q('a2')+.25,q('a2')+2.0),lambda T:T<q('a1',1)+.75)
    else:
        pk=q('e4')+.3
        movie(os.environ.get('OUT','B'),(q('e3') if 'OUT' in os.environ else q('e1')-.1),q('e5'),lambda T:.01+8*rm(T,q('e3')+.3,q('e3')+2.6),lambda T:T<q('e2')+.7,lambda T:float(os.environ.get('PUSH','0.13'))*rm(T,pk,pk+2.4)*(1-rm(T,q('e4',1,1)+.1,q('e4',1,1)+.6)))
