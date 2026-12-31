# Electrons as thermal particles (underdamped Langevin, 300 K) on the calculated surface energy landscape. One file per shot.
import numpy as np,json,sys
L=json.load(open('app/timeline-pictures.json'))['lines'];T=lambda i:L[i]['t0'];E_=lambda i:L[i]['t1'];F=24
tab=[np.load(f'out/tab{i}.npz') for i in range(6)];VD_=np.array([0,.05,.15,.3,.45,.65]);VG_=np.array([0,.1,.2,.3,.4,.45,.5,.55,.6,.65,.7,.8]);x1=tab[0]['x']
A1=np.array([t['E']-t['E'][:,:1] for t in tab]);I1=np.array([t['I'] for t in tab])
an=[np.load(f'out/and{i}.npz') for i in range(7)];K=an[0]['K'];A2=np.array([a['E']-a['E'][:,:1] for a in an]);x2=an[0]['x'];I2=np.array([a['I'] for a in an])
def bil(A,p,q,a,b):
    i=min(len(p)-2,max(0,np.searchsorted(p,a)-1));j=min(len(q)-2,max(0,np.searchsorted(q,b)-1));u=(a-p[i])/(p[i+1]-p[i]);v=(b-q[j])/(q[j+1]-q[j]);return (1-u)*((1-v)*A[i,j]+v*A[i,j+1])+u*((1-v)*A[i+1,j]+v*A[i+1,j+1])
one=lambda vg,vd:bil(A1,VD_,VG_,vd,vg);two=lambda a,b:bil(A2,K,K,a,b)
cur=lambda vg,vd:float(np.exp(bil(np.log(np.maximum(I1[1:],1e-12)),VD_[1:],VG_,max(vd,.05),vg)))
def ss(a,b,x):t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
H=4.6;kT=.02585*H;AC=34.;GA=.9;SC=.05
def run(name,t0,t1,prof,hx,N,W,ctl,split=None,seed=1,scale=SC,NM=0,NP=0):
    r=np.random.default_rng(seed);xn=(hx-hx.mean())*scale;X=xn[-1];n=int(round((t1-t0)*F));nx=len(hx);dx=xn[1]-xn[0]
    lanes=len(prof(t0));edge=X-2.6 # lakes: |x|>edge
    NL=(N-NM-NP)//2;x=np.where(np.arange(N)<NL,-1,1)*r.uniform(edge,X-.02,N);x[2*NL:]=r.uniform(-1.0,1.0,NM+NP);z=r.uniform(-W,W,N);v=r.normal(0,np.sqrt(kT*AC),(N,2));pk=np.arange(N)>=N-NP;x[pk]=0;P=np.zeros((n,N,2),np.int16);Q=np.zeros((n,lanes,nx),np.int16);sub=6;dt=1/F/sub;c=np.exp(-GA*dt);s=np.sqrt((1-c*c)*kT*AC);cross=0;mid=0
    for f in range(-60,n):
        t=t0+max(0,f)/F;h=np.array(prof(t))*H;g=-np.gradient(h,dx,axis=1)*AC
        xf=x.copy()
        for k in range(sub):
            u=np.clip((x+X)/dx,0,nx-1.001);i=u.astype(int);w=u-i;ln=(z<0).astype(int) if lanes==2 else np.zeros(N,int);v[:,0]+=((1-w)*g[ln,i]+w*g[ln,i+1])*dt;v[:]=v*c+s*r.normal(size=(N,2));xo=x.copy();ox=xo;oz=z.copy();x=x+v[:,0]*dt;z=z+v[:,1]*dt
            m=x<-X;x[m]=-2*X-x[m];v[m,0]*=-1;m=x>X;x[m]=2*X-x[m];v[m,0]*=-1;m=(np.abs(z)>W)&~pk;z[m]=np.sign(z[m])*(2*W)-z[m];v[m,1]*=-1
            if split:
                ins=(np.abs(x)<split[0])&(np.abs(z)<split[1]);m=ins&(np.abs(ox)>=split[0]);x[m]=ox[m];v[m,0]*=-1;m=ins&~m;z[m]=np.where(np.abs(oz[m])>=split[1],oz[m],np.sign(oz[m]+1e-9)*split[1]);v[m,1]*=-1
        if f>=0:mid+=int(((x>0)&(xf<=0)).sum()-((x<=0)&(xf>0)).sum())
        # contacts: the battery returns electrons from the right lake to the left one
        ex=int((x>edge).sum()-NL)
        if ex>0:
            c_=np.where(x>X-.35)[0];c_=c_[np.argsort(-x[c_])][:ex];x[c_]=-X+r.uniform(0,.12,len(c_));z[c_]=r.uniform(-W,W,len(c_));v[c_,0]=np.abs(v[c_,0]);cross+=len(c_)
        # ... and top up the left lake from a hidden reserve, so it stays electrically neutral while the channels fill
        need=NL-int(((x<-edge)&~pk).sum())
        if NP and need>0:
            c_=np.where(pk)[0][:need];x[c_]=-X+r.uniform(0,.3,len(c_));z[c_]=r.uniform(-W,W,len(c_));v[c_]=r.normal(0,np.sqrt(kT*AC),(len(c_),2));v[c_,0]=np.abs(v[c_,0]);pk[c_]=False
        x[pk]=0;z[pk]=15.;v[pk]=0
        if NM and f>=0 and f%48==0:print(round(t,1),'left',int((x<-edge).sum()),'middle',int(((np.abs(x)<1)&~pk).sum()),'parked',int(pk.sum()),'right',int((x>edge).sum()))
        if f>=0:P[f]=np.round(np.stack([x,z],1)*2000);Q[f]=np.round(h*4000)
    P.tofile(f'app/d/{name}.p');Q.tofile(f'app/d/{name}.h');meta[name]=dict(t0=t0,n=n,N=N,nx=nx,lanes=lanes,X=X,W=W,ctl={k:[round(float(fn(t0+f/F)),4) for f in range(n)] for k,fn in ctl.items()});print(name,n,'recycled',cross,'net across the middle',mid,flush=True)
import os;os.makedirs('app/d',exist_ok=True);meta={};ON=.65
# --- main transistor, lines 7 to 15
def vg(t):return ON*(ss(T(11)+.9,E_(11)+.7,t)*(1-ss(T(13)+.3,E_(13)+.3,t))+ss(T(15)+1.4,T(15)+2.3,t)*(1-ss(T(15)+2.9,T(15)+3.8,t)))
def vd(t):return .3*ss(E_(9)+.1,E_(9)+1.9,t)
S={}
S['main']=lambda:run('main',T(7)-1,E_(15)+1.3,lambda t:[one(vg(t),vd(t))],x1,1100,2.2,dict(vg=vg,vd=vd,I=lambda t:cur(vg(t),max(vd(t),.05)),m=lambda t:ss(T(8)-.2,T(8)+2.4,t)))
a1=lambda t:ON*ss(T(18)+.1,T(18)+1.3,t);b1=lambda t:ON*ss(T(19)+.1,T(19)+1.3,t)
S['and']=lambda:run('and',T(16)-.7,E_(19)+2.6,lambda t:[two(a1(t),b1(t))],x2,2490,2.2,dict(a=a1,b=b1),seed=2,NM=440,NP=900)
q0=T(20);a2=lambda t:ON*(ss(q0+1.7,q0+2.5,t)*(1-ss(q0+3.7,q0+4.4,t)));b2=lambda t:ON*(ss(q0+4.0,q0+4.8,t))
S['or']=lambda:run('or',T(20)-.4,T(21)-.5,lambda t:[one(a2(t),.3),one(b2(t),.3)],x1,1300,3.3,dict(a=a2,b=b2),split=(2.75,.22),seed=3)
g1=lambda t:ON*(ss(T(22)-.1,T(22)+.9,t)*(1-ss(T(23)+2.2,T(23)+3.0,t)));d1=lambda t:.65-.62*(ss(T(22)+.7,T(22)+3.6,t)*(1-ss(T(23)+2.6,T(23)+4.0,t)))
S['not1']=lambda:run('not1',T(21)-.5,T(24)-.5,lambda t:[one(g1(t),d1(t))],x1,800,1.6,dict(a=g1,vd=d1),seed=4)
S['not2']=lambda:run('not2',T(21)-.5,T(24)-.5,lambda t:[one(min(.65,d1(t)),.3)],x1,800,1.6,dict(a=d1),seed=5)
v3=lambda t:ON*(ss(T(26)+3.0,T(26)+4.0,t)*(1-ss(T(26)+6.0,T(26)+6.8,t))+ss(E_(26)-1.0,E_(26)-.2,t))
S['fin']=lambda:run('fin',T(26)-.6,T(27)-.4,lambda t:[one(v3(t),.3)],x1,1500,2.0,dict(a=v3),seed=6)
v4=lambda t:ON*(ss(T(29)+2.4,T(29)+4.4,t)*(1-ss(E_(29)-.5,E_(29)+.4,t))+ss(E_(29)+1.2,E_(29)+1.9,t)*(1-ss(T(30)+2.2,T(30)+2.9,t))+ss(T(30)+3.4,T(30)+4.1,t))
S['end']=lambda:run('end',T(29)-.6,E_(30)+5,lambda t:[one(v4(t),.3)],x1,1100,2.2,dict(vg=v4),seed=7)
w=sys.argv[1]
if w=='merge':
    M={}
    for k in S:M.update(json.load(open(f'out/m_{k}.json')))
    json.dump(M,open('app/d/meta.json','w'))
else:S[w]();json.dump(meta,open(f'out/m_{w}.json','w'))
