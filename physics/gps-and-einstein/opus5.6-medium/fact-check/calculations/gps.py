import re,sys,numpy as np   # usage: gps.py ACY2413_2.TXT timeline.json
c=299792458.;GM=3.986005e14;We=7.2921151467e-5
txt=open(sys.argv[1]).read()
S=[]
for b in txt.split('********')[1:]:
    v=re.findall(r':\s*([-\d.eE+]+)\s*$',b,re.M)
    if len(v)>=12:S.append([float(x) for x in v[:13]])
S=np.array(S);S=S[S[:,1]==0] if (S[:,1]==0).sum()>24 else S
prn,_,e,toa,inc,Od,sA,O0,w,M0=S[:,:10].T;a=sA**2;n=np.sqrt(GM/a**3)
print(len(S),'sats, e max',e.max(),'PRN',prn[e.argmax()])
def pos(t,idx=slice(None)):
    ee,ii,OO,aa,o0,ww,m0,nn,ta=[q[idx] for q in(e,inc,Od,a,O0,w,M0,n,toa)]
    M=m0+nn*(t-ta);E=M+0
    for _ in range(10):E=E-(E-ee*np.sin(E)-M)/(1-ee*np.cos(E))
    x=aa*(np.cos(E)-ee);y=aa*np.sqrt(1-ee**2)*np.sin(E)
    u=np.cos(ww)*x-np.sin(ww)*y;v=np.sin(ww)*x+np.cos(ww)*y;L=o0+(OO-We)*(t-ta)-We*ta
    return np.c_[u*np.cos(L)-v*np.cos(ii)*np.sin(L),u*np.sin(L)+v*np.cos(ii)*np.cos(L),v*np.sin(ii)],E
def llh(lat,lon):
    p,l=np.radians([lat,lon]);f=.00669437999;N=6378137/np.sqrt(1-f*np.sin(p)**2)
    P=np.array([N*np.cos(p)*np.cos(l),N*np.cos(p)*np.sin(l),N*(1-f)*np.sin(p)])
    R=np.array([[-np.sin(l),np.cos(l),0],[-np.sin(p)*np.cos(l),-np.sin(p)*np.sin(l),np.cos(p)],[np.cos(p)*np.cos(l),np.cos(p)*np.sin(l),np.sin(p)]]);return P,R
def geom(x,t):  # distance incl Earth rotation; receivers position x at time t (rx)
    tau=np.full(len(a),.07)
    for _ in range(4):
        X,E=pos(t-tau);th=We*tau;Y=np.c_[X[:,0]*np.cos(th)+X[:,1]*np.sin(th),-X[:,0]*np.sin(th)+X[:,1]*np.cos(th),X[:,2]];d=np.linalg.norm(Y-x,axis=1);tau=d/c
    return Y,d,tau,E
def fix(P,R,t,off):   # off: function(E)-> clock ahead seconds (true physics) not corrected by receiver
    Y,d,tau,E=geom(P,t);el=np.arcsin(((Y-P)/d[:,None])@R[2]);vis=el>np.radians(10)
    o=off(E);stamp=t-tau+o            # what the message says
    pr=c*(t-stamp)                    # receiver with a perfect clock
    x=P.copy();b=0.
    X,_=pos(stamp)                    # ephemeris evaluated at wrong time
    for _ in range(6):
        d0=np.linalg.norm(X-x,axis=1);th=We*d0/c;Z=np.c_[X[:,0]*np.cos(th)+X[:,1]*np.sin(th),-X[:,0]*np.sin(th)+X[:,1]*np.cos(th),X[:,2]]
        d1=np.linalg.norm(Z-x,axis=1);H=np.c_[(x-Z)/d1[:,None],np.ones(len(a))]
        s=np.linalg.lstsq(H[vis],(pr-d1-b)[vis],rcond=None)[0];x=x+s[:3];b+=s[3]
    return R@(x-P),b/c,vis.sum()
P,R=llh(40.758,-73.9855);T0=405504.
net=lambda:( 62636856.0-1.5*GM/a)/c**2
ts=T0+np.arange(0,86400,600.)
z=fix(P,R,T0,lambda E:0*E);print('control',z)
q=np.array([fix(P,R,t,lambda E:net()*86400)[0] for t in ts]);h=np.hypot(q[:,0],q[:,1]);print('common error after 1 day: at T0',h[0],'over the day min/mean/max',h.min(),h.mean(),h.max(),'3D mean',np.linalg.norm(q,axis=1).mean())
m=net().mean();q=np.array([fix(P,R,t,lambda E:0*E+m*86400)[0] for t in ts]);h=np.hypot(q[:,0],q[:,1]);print(' exactly equal clocks: mean/max',h.mean(),h.max(),'us/day',m*86400e6)
F=-4.442807633e-10
for nm,la,lo in(('New York',40.758,-73.9855),('Equator',0,0),('London',51.5,0)):
    P,R=llh(la,lo);q=np.array([fix(P,R,t,lambda E:F*e*sA*np.sin(E))[0] for t in ts]);h=np.hypot(q[:,0],q[:,1]);print(nm,'eccentric term ignored: horiz mean',h.mean(),'95%',np.percentile(h,95),'max',h.max(),'vert max',abs(q[:,2]).max(),'share>10m',(h>10).mean())
# film labels at 183 s
import json;tl=json.load(open(sys.argv[2]))
t0=[l['t0'] for l in tl['lines'] if l['scene']=='ecc2'][0]-.4
for tt in(183.,185.):
    l=tt-t0;_,E=pos(T0+l*2300+6000);true=F*e*sA*np.sin(E)*1e9;o=np.argsort(-e)[:12]
    print(tt,'true ns (12 most eccentric):',[(int(prn[k]),round(float(true[k]))) for k in o])
