# renders the gravity simulation: python3 nbr.py rew|web outdir W fps k n [t list]
import numpy as np,numba as nb,sys,json,cv2
from scipy.integrate import quad
mode,out,W,fps,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);H=W*9//16
import os;os.makedirs(out,exist_ok=True);nb.set_num_threads(1 if n>1 else 4)
X=np.load('sim/nb_x.npy',mmap_mode='r');Dn=np.load('sim/nb_d.npy',mmap_mode='r');ed=np.geomspace(.03,1,101);sv=ed[sorted(set(np.linspace(0,100,41).round().astype(int)))];Np=X.shape[1]
Om=.3153;Or=9.1e-5;Gy=977.8/67.36
al=np.geomspace(1e-4,1,4000);ig=1/(al*np.sqrt(Om/al**3+Or/al**4+1-Om-Or));tt=np.concatenate([[0],np.cumsum((ig[1:]+ig[:-1])/2*np.diff(al))])*Gy
@nb.njit(fastmath=True,parallel=False)
def splat(A,B,DA,DB,f,off,R,s,foc,W,H,near,far,img,lo,hi,jit,gain,kc):
    w2=W/2;h2=H/2
    for i in range(A.shape[0]):
        q0=A[i,0];d0=(B[i,0]-q0);q1=A[i,1];d1=(B[i,1]-q1);q2=A[i,2];d2=(B[i,2]-q2)
        # int16 wrap handles periodic interpolation
        x=((np.uint16(q0)/65536.)+np.int16(d0)/65536.*f-off[0]);y=((np.uint16(q1)/65536.)+np.int16(d1)/65536.*f-off[1]);z=((np.uint16(q2)/65536.)+np.int16(d2)/65536.*f-off[2])
        if jit>0:
            h0=np.uint32(i)*np.uint32(2654435761);h0^=h0>>np.uint32(15);h0*=np.uint32(2246822519);h0^=h0>>np.uint32(13);h1=h0*np.uint32(3266489917);h1^=h1>>np.uint32(16);h2_=h1*np.uint32(668265263);h2_^=h2_>>np.uint32(15)
            x+=jit*((h0&np.uint32(65535))/65536.-.5);y+=jit*((h1&np.uint32(65535))/65536.-.5);z+=jit*((h2_&np.uint32(65535))/65536.-.5)
        x-=np.floor(x);y-=np.floor(y);z-=np.floor(z)
        d=DA[i]*(1-f)+DB[i]*f
        for I in range(lo,hi):
            for J in range(lo,hi):
                for K in range(lo,hi):
                    a=(x+I)*s;b=(y+J)*s;c=(z+K)*s
                    w=a*R[2,0]+b*R[2,1]+c*R[2,2]
                    if w<near or w>far:continue
                    u=(a*R[0,0]+b*R[0,1]+c*R[0,2])/w*foc+w2;v=h2-(a*R[1,0]+b*R[1,1]+c*R[1,2])/w*foc
                    if u<1 or v<1 or u>=W-2 or v>=H-2:continue
                    fd=min(1.,(far-w)/(far*.45))*min(1.,(w-near)/(near*3))
                    e=gain*fd/(w*w)*(.35+1.2*max(d,0.)**1.5)*np.exp(kc*d)
                    t=min(1.,max(0.,(d-.2)/1.9))
                    cr=e*(.34+.96*t);cg=e*(.40+.38*t);cb=e*(.80-.30*t)
                    iu=int(u);iv=int(v);p=u-iu;q=v-iv
                    for (jj,ii,g) in((0,0,(1-p)*(1-q)),(0,1,p*(1-q)),(1,0,(1-p)*q),(1,1,p*q)):
                        img[iv+jj,iu+ii,0]+=cr*g;img[iv+jj,iu+ii,1]+=cg*g;img[iv+jj,iu+ii,2]+=cb*g
@nb.njit(fastmath=True)
def gal(P,S,C,Ax,G,R,s,foc,W,H,near,far,img,lo,hi,off,al):
    for i in range(P.shape[0]):
        x=P[i,0]-off[0];y=P[i,1]-off[1];z=P[i,2]-off[2];x-=np.floor(x);y-=np.floor(y);z-=np.floor(z)
        for I in range(lo,hi):
            for J in range(lo,hi):
                for K in range(lo,hi):
                    a=(x+I)*s;b=(y+J)*s;c=(z+K)*s;w=a*R[2,0]+b*R[2,1]+c*R[2,2]
                    if w<near or w>far:continue
                    u=(a*R[0,0]+b*R[0,1]+c*R[0,2])/w*foc+W/2;v=H/2-(a*R[1,0]+b*R[1,1]+c*R[1,2])/w*foc
                    r=S[i]*foc/w;rm=r*4.2+2
                    if u<-rm or v<-rm or u>W+rm or v>H+rm:continue
                    fd=min(1.,(far-w)/(far*.4))*min(1.,(w-near)/(near*2.));r=max(r,.55*W/1920);br=al*fd*min(1.,(S[i]*foc/w/r)**2+.25)
                    ca,sa,q,arm=Ax[i]
                    for jv in range(max(0,int(v-rm)),min(H,int(v+rm)+1)):
                        for ju in range(max(0,int(u-rm)),min(W,int(u+rm)+1)):
                            dx=ju-u;dy=jv-v;e1=(dx*ca+dy*sa)/r;e2=(-dx*sa+dy*ca)/r/q;rr=np.sqrt(e1*e1+e2*e2)
                            if rr>4.2:continue
                            g=np.exp(-rr*1.7);core=np.exp(-(rr*3.6)**2*.5)*1.6
                            if arm>0 and r>2.5:
                                ph=np.arctan2(e2,e1);g*=.45+1.1*(.5+.5*np.cos(2*ph-arm*np.log(rr+.12)*3.4))**1.5*min(1.,rr*1.6)
                            e=br*(1-(rr/4.2)**2)
                            img[jv,ju,0]+=e*(g*C[i,0]+G[i]*core*1.0);img[jv,ju,1]+=e*(g*C[i,1]+G[i]*core*.80);img[jv,ju,2]+=e*(g*C[i,2]+G[i]*core*.55)
TL=json.load(open('timeline.json'))['lines'];ss=lambda a,b,x:(lambda t:t*t*t*(t*(6*t-15)+10))(np.clip((x-a)/(b-a),0,1))
rg=np.random.default_rng(4);rng2=np.random.default_rng(9)
d1=Dn[-1].astype('f4');cand=np.where((d1>1.45))[0];rg.shuffle(cand);x1=X[-1][cand].astype('f4')/65536
sel=[];occ=set()
for j,(p,c) in enumerate(zip(x1,cand)):
    key=tuple((p*46).astype(int))
    if key in occ:continue
    occ.add(key);sel.append(c)
    if len(sel)>=2600:break
sel=np.array(sel);NG=len(sel);S=.0016*np.exp(rg.normal(0,.35,NG));q=rg.uniform(.22,1,NG);el=rg.random(NG)<.3;arm=np.where(el,0,rg.choice([-1,1],NG)*rg.uniform(.8,1.1,NG));an=rg.uniform(0,6.28,NG);Ax=np.stack([np.cos(an),np.sin(an),np.where(el,np.maximum(q,.65),q),arm],1)
C=np.where(el[:,None],[1.,.72,.45],np.array([.50,.66,1.])*rg.uniform(.8,1.1,(NG,1)))
# first light: the densest places switch on first, from about 200 million years (confirmed galaxies: 280 Myr, Naidu et al. 2025)
je=int(np.argmin(abs(sv-.2)));rk=np.argsort(np.argsort(-(Dn[je][sel].astype('f4')+rng2.normal(0,.12,NG))))/NG;birth=.06*(.30/.06)**(rk**.6)
def rot(yaw,pit):
    f=np.array([np.cos(pit)*np.cos(yaw),np.sin(pit),np.cos(pit)*np.sin(yaw)]);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);return np.stack([r,np.cross(r,f),f])
def frame(t):
    if mode=='rew':
        t0,t1=TL[9]['t1']-.9,TL[11]['t0']+5.6;u=t-t0
        go=TL[10]['t0']+1.6 # expansion first plays forward briefly, then runs backward
        a=1-.0*u
        kf=ss(TL[10]['t0']-.2,TL[10]['t0']+4.0,t)
        # loga path: forward drift 0.86->1 while narrator says 'expanding', then backward
        A0=np.log(.80);la=A0+(0-A0)*min(1,max(0,(t-t0)/(TL[10]['t0']+3.6-t0)))
        tb=TL[10]['t0']+3.9;tm=TL[11]['t0']+1.85
        if t>tb:x=(t-tb)/(tm-tb);la=-3.0*min(x,1)**1.3-(3.9/(tm-tb)*1.07*(1-np.exp(-(t-tm)/1.07)) if t>tm else 0)
        a=np.exp(la);zoom=a**-.45;s=a*zoom;yaw=.5+.012*u;pit=.12;off=np.array([.35,.52,.2])+np.array([.004*u,0,.003*u]);far=1.7;near=.02;foc=W*.85
        gA=ss(.10,.30,a);pg=(.55*a**-.0)*(1-.6*gA)
        meta=(a,)
    else:
        t0,t1=TL[27]['t0']-1.0,TL[28]['t0']-.1;u=t-t0;x=np.clip((u-.9)/(TL[27]['t0']+6.6-t0-.9),0,1);a=np.exp(np.log(.031)*(1-x)**1.15)
        s=1.;yaw=2.1+.02*u;pit=-.08;off=np.array([.62,.40,.7])+np.array([-.010*u,0.,.012*u]);far=1.25;near=.02;foc=W*.8;gA=ss(.33,.8,a);pg=.62*(1-.35*gA)
    ar=a;a=np.clip(a,.03,1);j=min(np.searchsorted(sv,a,side='right')-1,len(sv)-2);f=(np.log(a)-np.log(sv[j]))/(np.log(sv[j+1])-np.log(sv[j]));R=rot(yaw,pit)
    img=np.zeros((H,W,3));A=X[j][::1];B=X[j+1][::1];st=1 if W>1000 else 4
    hi=int(np.ceil(far/s*1.05))
    A=A[::st];B=B[::st];DA=Dn[j][::st].astype('f4');DB=Dn[j+1][::st].astype('f4')
    far=min(far,6*s);hi=int(np.ceil(far/s*1.05))
    q=1 if s>=.8 else 3 if s>=.5 else 5 if s>=.3 else 11
    A,B,DA,DB=A[::q],B[::q],DA[::q],DB[::q];pg*=q
    eq=ss(.60,.16,a);kc=eq*min(14.,.30/a);jit=eq*3.5/160
    near=near+.12*eq
    splat(A,B,DA,DB,f,off,R,s,foc,W,H,near,far,img,-hi,hi,jit,pg*st*(W/1920)**2*.030*(4096000/Np)*(s**1 if s<1 else 1),kc)
    sg=W/1920;lo_=ss(.42,.10,a)
    if lo_>0:
        m=img.mean()+1e-9;tg=min(m,.065)*(1-lo_)+lo_*.026;b=cv2.GaussianBlur(img,(0,0),max(.1,(1+6*lo_)*sg));b=m+(b-m)*(1+.6*lo_);img=((1-lo_)*img+lo_*np.maximum(b,0))*tg/m
        fd=.35+.65*ss(.030,.055,ar) if mode=='rew' else 1;img*=.12+.88*fd
    img[:2]=img[2];img[-3:]=img[-4];img[:,:2]=img[:,2:3];img[:,-3:]=img[:,-4:-3]
    img=.55*img+.7*cv2.GaussianBlur(img,(0,0),1.1*sg)+.5*cv2.GaussianBlur(img,(0,0),4*sg)+.25*cv2.GaussianBlur(img,(0,0),18*sg)
    gb=ss(birth*.85,birth*1.15,ar)
    if gb.max()>0:
        o=gb>0;blue=ss(.6,.15,a);Cc=C*(1-blue)+np.array([.62,.76,1.05])*blue;Sz=S*(.55+.45*min(1,a/.4))
        P=X[j][sel].astype('i4');dq=(X[j+1][sel].astype('i4')-P+32768)%65536-32768;P=(P+dq*f)/65536
        gl=np.zeros((H,W,3));gal(P[o].astype('f8'),Sz[o],Cc[o]*gb[o][:,None],Ax[o],gb[o],R,s,foc,W,H,near,far,gl,-hi,hi,off,1.25);img+=gl+.35*cv2.GaussianBlur(gl,(0,0),5*sg)
    img=1-np.exp(-img*1.15);img=np.clip(img,0,1)**(1/2.2)*255+(rg.random((H,W,1))-.5)*1.4
    return np.clip(img,0,255).astype('u1')[:,:,::-1],a,t0,t1
if __name__=='__main__':
    import time
    if len(sys.argv)>7:
        for t in map(float,sys.argv[7].split(',')):
            z=time.time();im,a,_,_=frame(t);cv2.imwrite(f'{out}/{mode}{t:.1f}.jpg',im);print(t,'a',round(a,3),'age',round(float(np.interp(a,al,tt)),2),time.time()-z)
    else:
        _,_,t0,t1=frame(1000. if mode=='web' else 60.);ages=[]
        for i in range(int(t0*fps),int(t1*fps)+1):
            if i%n!=k:continue
            if os.environ.get('ONLY') and str(i) not in os.environ['ONLY'].split(','):continue
            fn=f'{out}/{i:06d}.jpg'
            if os.path.exists(fn):continue
            im,a,_,_=frame(i/fps);cv2.imwrite(fn,im,[1,95])
