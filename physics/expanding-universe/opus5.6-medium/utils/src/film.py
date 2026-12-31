from core import *
from core import _bq,_im
from scipy.integrate import quad
TAU=2*np.pi;rg=np.random.default_rng(11)
# ---------------- expansion history: flat LCDM, Planck 2018
H0,Om,Or=67.4,.315,9.2e-5;OL=1-Om-Or
_a=np.geomspace(1e-4,30,20000);_g=1/np.sqrt(Om/_a+Or/_a**2+OL*_a**2);_t=np.concatenate([[0],np.cumsum((_g[1:]+_g[:-1])/2*np.diff(_a))])*977.8/H0
aof=lambda T:float(np.interp(T,_t,_a));age=lambda a:float(np.interp(a,_a,_t));T0=age(1.)
# ---------------- galaxies from the gravity simulation (box = 1 = 484 million light-years)
WZ=np.load('cache/world.npz');WP,SV=WZ['P'].astype('f8'),WZ['sv'];NG=WP.shape[1]
def comov(a): # comoving positions at scale factor a
    a=np.clip(a,SV[0],1);j=min(np.searchsorted(SV,a,side='right')-1,39);f=np.log(a/SV[j])/np.log(SV[j+1]/SV[j]);return WP[j]*(1-f)+WP[j+1]*f
P1=WP[-1]%1
_r=np.random.default_rng(3);GL=_r.integers(0,36,NG);GS=np.where(GL>=28,1.35,1.)*np.exp(_r.normal(0,.25,NG));GR=_r.uniform(0,TAU,NG);GB=np.exp(_r.normal(0,.3,NG))
def nn(p): d=P1-np.asarray(p);d-=np.round(d);return int((d**2).sum(1).argmin())
MW=nn((.5,.5,.5))
# ---------------- sprites
AT=np.load('gal/atlas.npy');AT=AT.copy();AT[28:]*=2.6
at=ctx.texture_array((384,384,36),3,AT.tobytes(),dtype='f2');at.build_mipmaps();at.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR)
HT={}
for k_ in('mw','an','fo','g3'):
    im=np.load(f'gal/h_{k_}.npy');t_=ctx.texture(im.shape[1::-1],3,im.tobytes(),dtype='f2');t_.build_mipmaps();t_.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);HT[k_]=t_
GV='''#version 330
in vec2 q;in vec4 pos;in vec4 col;out vec2 U;flat out vec4 C;flat out float L;flat out float S;
void main(){U=q;C=col;L=pos.w;S=pos.z;float r=max(pos.z,1.6);float c=cos(col.a),s=sin(col.a);vec2 e=vec2(q.x*c-q.y*s,q.x*s+q.y*c)*r;C.rgb*=min(1.,pow(pos.z/1.6,1.4))*mix(.42,1.,smoothstep(3.,45.,pos.z));gl_Position=vec4((pos.x+e.x)/960.-1.,1.-(pos.y+e.y)/540.,0,1);}'''
GF='''#version 330
in vec2 U;flat in vec4 C;flat in float L;flat in float S;out vec4 o;uniform sampler2DArray s;
void main(){vec3 c=texture(s,vec3(U*.5+.5,L)).rgb;if(S<4.){float g=exp(-dot(U,U)*2.2);c=mix(vec3(.30,.27,.27)*g,c*1.2,clamp((S-1.6)/2.4,0.,1.));}o=vec4(c*C.rgb,0);}'''
GP=ctx.program(vertex_shader=GV,fragment_shader=GF);gi=ctx.buffer(reserve=16<<20,dynamic=True);gv=ctx.vertex_array(GP,[(_bq,'2f','q'),(gi,'4f 4f/i','pos','col')])
def gals(cam,P,r,layer,rot,br,near=.02,tint=None,far=None):
    q_=P-cam.pos;zr=q_@cam.R[2];ok=zr>near
    if far is not None: ok&=(q_**2).sum(1)<far*far
    P=P[ok];zr=zr[ok];b=lambda v:np.broadcast_to(np.asarray(v,float),(len(ok),))[ok];r,layer,rot,br=b(r),b(layer),b(rot),b(br)
    xy,z=cam(P);R=cam.f*r/z;v=(xy[:,0]>-R)&(xy[:,0]<1920+R)&(xy[:,1]>-R)&(xy[:,1]<1080+R)&(R*br>.02)
    if not v.any(): return
    k=ss(near,near*2.5,zr[v])
    if far is not None: k=k*(1-ss(far*.55,far,np.sqrt(((P[v]-cam.pos)**2).sum(1))))
    c=np.broadcast_to(np.asarray([1,1,1] if tint is None else tint,float),(len(ok),3))[ok][v]*(br[v]*k)[:,None]
    d=np.concatenate([xy[v],R[v,None],layer[v,None],c,rot[v,None]],1).astype('f4')
    for i in range(0,len(d),400000): e=d[i:i+400000];gi.orphan(16<<20);gi.write(e.tobytes());at.use(0);GP['s']=0;gv.render(moderngl.TRIANGLES,6,instances=len(e))
HP=ctx.program(vertex_shader='#version 330\nin vec2 q;uniform vec4 P;out vec2 U;void main(){U=q;float c=cos(P.w),s=sin(P.w);vec2 e=vec2(q.x*c-q.y*s,q.x*s+q.y*c)*P.z;gl_Position=vec4((P.x+e.x)/960.-1.,1.-(P.y+e.y)/540.,0,1);}',fragment_shader='#version 330\nin vec2 U;out vec4 o;uniform sampler2D s;uniform vec3 k;uniform float oc;void main(){vec3 c=texture(s,U*.5+.5).rgb;o=vec4(c*k,clamp(dot(c,vec3(.6))*oc,0.,1.));}')
hv=ctx.vertex_array(HP,[(_bq,'2f','q')])
def hero2(k,x,y,r,br=1.,rot=0.,tint=(1,1,1),oc=.8):
    if br<=.003 or r<.5: return
    HT[k].use(0);HP['s']=0;HP['P']=(float(x),float(y),float(r),float(rot));HP['k']=tuple(float(c*br) for c in tint);HP['oc']=float(oc*min(br,1));hv.render(moderngl.TRIANGLES,6)
def hero(cam,k,p,r,br=1.,rot=0.,**kw):
    xy,z=cam(np.asarray(p,float));zr=(np.asarray(p)-cam.pos)@cam.R[2]
    if zr<.004: return None
    hero2(k,xy[0],xy[1],cam.f*r/z,br*float(ss(.004,.012,zr)),rot,**kw);return xy,cam.f*r/z
def tiles(P,c,R): # periodic copies of the box within R (comoving) of c
    n=int(np.ceil(R-.5)) if R>.5 else 0;d=P-c;d=d-np.round(d);I=np.arange(-n,n+1);T=np.stack(np.meshgrid(I,I,I,indexing='ij'),-1).reshape(-1,3).astype(float)
    T=T[np.sqrt((np.maximum(np.abs(T)-.5,0)**2).sum(1))<R];return (d[None]+T[:,None]).reshape(-1,3),np.tile(np.arange(len(P)),len(T)),(np.abs(T).sum(1)==0).repeat(len(P))
def lab(s,x,y,k,sz=30,col=tW,f='im',anc='m',tr=0): text(s,x,y,sz,f,col,k,anc,tr)
def ring(x,y,r,col,k,wd=2.): 
    if k>.003: th=np.linspace(0,TAU,97);line(np.stack([x+r*np.cos(th),y+r*np.sin(th)],1),np.asarray(col)*k,wd)
def note(s,k): lab(s,960,1036,k,22,tG,'i')
def seg3(cam,A,B,ca,cb,wd,near=.03):
    za=(A-cam.pos)@cam.R[2];zb=(B-cam.pos)@cam.R[2];o=(za>near)&(zb>near)
    if not o.any(): return
    a,_=cam(A[o]);b,_=cam(B[o]);v=((np.maximum(a[:,0],b[:,0])>-50)&(np.minimum(a[:,0],b[:,0])<1970)&(np.maximum(a[:,1],b[:,1])>-50)&(np.minimum(a[:,1],b[:,1])<1130))
    line(np.stack([a[v],b[v]],1),np.stack([ca[o][v],cb[o][v]],1),wd)
GRr=.0062 # drawn galaxy radius in box units (3 million ly: about 60 times too large)
RATE=.5 # billion years per second in the sped-up shots
# ---------------- opening: from our galaxy, looking around
def dirv(yaw,pit): return np.array([np.sin(yaw)*np.cos(pit),np.sin(pit),-np.cos(yaw)*np.cos(pit)])
HD=[('g3',dirv(0.,.02),.050,2.0,1.),('an',dirv(2.9,.05),.060,.4,1.),('fo',dirv(3.5,1.02),.058,1.,1.)]
def s_open(t):
    e=q('b1',0)-.3
    if t>e: return
    w=float(ss(0,1.4,t)*(1-ss(e-.7,e,t)));T=5.6+RATE*t;a=aof(T)
    po=ss(q('a3',0)-.5,q('a3',1)+1.2,t) # pull out to see us from outside
    y1=q('a2',0);yaw=kf(t,(0,-.10),(y1-.05,.05),(y1+1.35,2.9),(q('a2',2)-.1,2.95),(q('a2',2)+1.1,3.5),(q('a2',4)-.1,3.5),(q('a2',4)+2.6,4.8));pit=kf(t,(0,0),(q('a2',2)-.1,.03),(q('a2',2)+1.1,1.0),(q('a2',4),.98),(q('a2',4)+2.2,-.12),(q('a3',0)+3,-.28))
    f=dirv(float(yaw)+.05*max(0,t-q('a2',4)),float(pit));back=np.array(f)*(-1.05*po);cam=Cam(back,back+f,50)
    td=(1-.72*ss(q('a4',0,1)+.6,q('a4',1,1)+.6,t))*w
    P,i,_c=tiles(P1,P1[MW],1.7/a);far=1.7+.4*po;m=(i!=MW)|(np.abs(P).max(1)>.4);P,i=P[m],i[m]
    m=(P**2).sum(1)*a*a>(.045 if po<.02 else .0)**2;m&=(P**2).sum(1)*a*a<far*far;P,i=P[m],i[m]
    da=(a-aof(T-RATE*.34))*(1+2.2*po)
    k=ss(0,.02,np.abs((P*a-cam.pos)@cam.R[2]))
    c=(np.array([.40,.60,1.])*(.22+.55*po))[None]*(w*td/w if w>0 else 0)*(GB[i]*(1-ss(far*.35,far*.8,np.sqrt((P**2).sum(1))*a)))[:,None]
    if po>.02: ne=(P**2).sum(1)*a*a<.62**2;seg3(cam,P[ne]*(a-da),P[ne]*a,c[ne]*0,c[ne]*po*1.5,.9,near=.12)
    gals(cam,P*a,GRr*GS[i]*(1+.25*po),GL[i],GR[i],GB[i]*td*1.35*(1+.3*po),near=.02+.10*po,far=far+1.05*po)
    for n,(k_,d,r0,ro,b) in enumerate(HD):
        p=d*r0*a/aof(5.6)*(1.)
        s=hero(cam,k_,p,0.0115,1.6*td*(1-ss(.0,.25,po)),ro)
        if s is not None and po<.1:
            t0=[q('a1',1)-.1,q('a2',1)-.1,q('a2',3)-.1][n];t1=[y1+.1,q('a2',2)+.1,q('a2',4)+.2][n];kk=win(t,t0,t1,.35,.35);(x,y),R=s
            lab('moving away',x,y+R*.75+58,kk,34)
    if po>.05:
        s=hero(cam,'mw',(0,0,0),.024,1.5*td*ss(.25,.7,po));
        if s: (x,y),R=s;k=ss(.8,1,po)*td*(1-ss(q('a4',1,1)+.3,q('a4',1,1)+.8,t));ring(x,y,R*1.25,(1,.8,.45),k*.9,1.6);lab('our galaxy',x,y+R*1.25+44,k*(1-ss(q('a4',0),q('a4',0)+.5,t)),30,tAM)
    k=win(t,2.2,q('a4',0)+.3,.8,.5);note('Sped up: one second is half a billion years. Galaxies drawn much larger than life.',k*.9)
    k=win(t,q('a4',1,1)+.5,e+.05,.9,.6);text('The Expanding Universe',960,575,132,'cb',tW,k,'m')
# ---------------- light: lines slide to the red (true wavelengths)
LN=[(3934.8,.85,'calcium'),(3969.6,.8,''),(4305.6,.45,''),(4862.7,.5,'hydrogen'),(5176.,.62,'magnesium'),(5895.6,.7,'sodium'),(6564.6,.6,'hydrogen')]
def wl(l):
    x=np.asarray(l,float)/10;r=np.exp(-((x-612)/50)**2)+.30*np.exp(-((x-425)/24)**2);g=np.exp(-((x-545)/44)**2);b=np.exp(-((x-455)/32)**2);v=np.stack([r,g,b],-1);v/=(v.max(-1,keepdims=True)+.12);return v*(ss(375,410,x)*(1-ss(690,735,x)))[...,None]
SPZ=[0.,.02,.05,.10];Dly=lambda z:quad(lambda x:1/np.sqrt(Om*(1+x)**3+OL),0,z)[0]*299792.458/H0*3.2616 # million ly
SX=lambda l:600+(l-3750)/(7350-3750)*1160
def band(y,h,z,k,wdl=1.):
    if k<=.003: return
    L=np.linspace(3750,7350,900);d=np.ones(len(L))
    for l,dp,_ in LN: d*=1-min(1.,dp*1.15)*np.exp(-((L-l*(1+z))/15.)**2)
    c=wl(L)*d[:,None]*k*.72;fill(np.stack([SX(L),0*L+y-h],1),np.stack([SX(L),0*L+y+h],1),c)
def s_spec(t):
    a=q('b1',0)-.3;b=q('b2',0)-.1;w=win(t,a,b+.4,.7,.5)
    if w<=0: return
    gl=[('mw',.95),('an',.9),('fo',.62),('g3',.45)];ys=[215,430,625,820];go=[a+.5,q('b1',2)+.0,q('b1',2)+.45,q('b1',2)+.9]
    for n in range(4):
        k=w*ss(go[n],go[n]+.7,t);z=SPZ[n]*ss(go[n]+.6,go[n]+2.6,t);band(ys[n],48,z,k)
        hero2(gl[n][0],300,ys[n],[100,92,66,44][n],k*1.4,.0 if n==0 else .5*n)
        if n==0: lab('Not moving away',300,ys[n]+92,k,24,tG,'i')
        else: D=Dly(SPZ[n]);lab(f'{round(D/10)*10:,.0f} million light-years' if D<1000 else f'{D/1000:.1f} billion light-years',300,ys[n]+92,k,24,tG,'i')
        for l,dp,nm in LN:
            x0=float(SX(l));
            if n==0 and nm: kk=w*ss(q('b1',1)+1.6,q('b1',1)+2.3,t);line([[x0,ys[0]-78],[x0,ys[0]-54]],tW*np.ones(1)*kk*.7 if 0 else np.array(tW)*kk*.7,1.2);lab(nm,x0+(-14 if l==4862.7 else 14 if l==5176. else 0),ys[0]-90,kk,25,anc='r' if l==4862.7 else 'l' if l==5176. else 'm')
            if n>0:
                x1=float(SX(l*(1+z)));xp=float(SX(l*(1+SPZ[n-1]*ss(go[n-1]+.6,go[n-1]+2.6,t))));line([[xp,ys[n-1]+50],[x1,ys[n]-50]],np.array([.55,.62,.75])*k*.45,1.)
    note('Calculated positions of real absorption lines, in true color',w*ss(q('b1',2)+1.5,q('b1',2)+2.2,t))
# ---------------- the light wave stretches with space
def s_wave(t):
    a=q('b2',0)-.15;b=q('b3',0)-.05;w=win(t,a,b+.3,.5,.4)
    if w<=0: return
    u=ss(a+.2,b-.6,t);s=1+.62*u;x0,x1=960-430*s,960+430*s
    X=np.linspace(x0+105,x1-105,900);ph=(X-960)/s*TAU/62-t*3.;L=4350*s;c=wl(np.array([L]))[0]
    env_=ss(0,60,X-X[0])*ss(0,60,X[-1]-X)
    # grid behind that stretches by the same factor
    gx=np.arange(-16,17)*62*s+960
    for g in gx:
        if 0<g<1920: line([[g,250],[g,540],[g,830]],np.array([[0,0,0],[.20,.30,.50],[0,0,0]])*w*.9,1.)
    Y=540-78*np.sin(ph)*env_;line(np.stack([X,Y],1),c[None]*(env_*w*1.5)[:,None],3.4);line(np.stack([X,Y],1),c[None]*(env_*w*.25)[:,None],12)
    hero2('fo',x0,540,105,1.4*w,.4);hero2('mw',x1,540,105,1.4*w,0.);lab('distant galaxy',x0,700,w,28,tG);lab('us',x1,700,w,28,tAM)
    lab('Space stretches, and the light stretches with it',960,930,w*ss(a+.5,a+1.2,t),36)
# ---------------- real supernovae (Pantheon+ 2022)
_d=np.genfromtxt('cache/pantheon_plus.dat',names=True,dtype=None,encoding=None);_z=_d['zHD'];_m=(_z>.01)&(_z<.10)
_n={}
for c_,z_,mu_,e_ in zip(_d['CID'][_m],_z[_m],_d['MU_SH0ES'][_m],_d['m_b_corr_err_DIAG'][_m]): _n.setdefault(str(c_).lower(),[]).append((z_,mu_))
SN=np.array([np.mean(v,0) for v in _n.values()]);_q0=-.55;SV_=299792.458*SN[:,0]/(1+SN[:,0])*(1+.5*(1-_q0)*SN[:,0]);SD=10**(SN[:,1]/5-5)/(1+SN[:,0])*3.2616
_o=SD<1000;SD,SV_=SD[_o],SV_[_o];SK=float(np.exp(np.median(np.log(SV_/SD)))) # km/s per million ly
_o=np.argsort(SD);SD,SV_=SD[_o],SV_[_o]
def s_sn(t):
    a=q('b3',0)-.2;b=q('c1',0)-.25;w=win(t,a,b+.3,.5,.45)
    if w<=0: return
    x0,y0,W_,H_=330.,890.,1330.,690.;X=lambda d:x0+d/1000*W_;Y=lambda v:y0-v/23000*H_
    ax=np.array([.55,.6,.7])*w;line([[x0,y0-H_-10],[x0,y0]],ax,1.4);line([[x0,y0],[x0+W_+20,y0]],ax,1.4)
    for d in(200,400,600,800,1000): line([[X(d),y0],[X(d),y0+9]],ax,1.2);lab(f'{d:,}',X(d),y0+42,w,26,tG,'i')
    for v in(5000,10000,15000,20000): line([[x0-9,Y(v)],[x0,Y(v)]],ax,1.2);lab(f'{v:,}',x0-20,Y(v)+9,w,26,tG,'i','r')
    lab('distance (million light-years)',x0+W_/2,y0+92,w,28);lab('speed away from us (km per second)',x0,y0-H_-36,w,28,anc='l')
    p=ss(a+.4,q('b3',1)+2.0,t)*1.05;k=ss(0,.03,p-np.arange(len(SD))/len(SD));fl=np.exp(-((p-np.arange(len(SD))/len(SD))/.035)**2)
    dots(np.stack([X(SD),Y(SV_)],1),4.4,np.array([.55,.80,1.])[None]*(w*k*.85)[:,None],3);dots(np.stack([X(SD),Y(SV_)],1),16,np.array([.35,.6,1.])[None]*(w*(k*.10+fl*.9))[:,None])
    u=q('b3',2);
    for d,k in((400,w*ss(u-.1,u+.3,t)),(800,w*ss(u+.75,u+1.15,t))):
        v=SK*d;c=np.array([1.,.55,.14])*k;line([[X(d),y0],[X(d),Y(v)]],c,2.2);line([[x0,Y(v)],[X(d),Y(v)]],c,2.2);dots([[X(d),Y(v)]],11,c*1.3,3)
    note(f'{len(SD)} supernovae measured from Earth and space (Pantheon+, 2022)',w)
# ---------------- the two maps
SW,SH=9.6,5.5
MP=np.load('cache/map.npy');mi=lambda x,y:int(((MP-[x,y])**2).sum(1).argmin());US=mi(-1.2,-.4);TG=[mi(4.6,2.1),mi(-5.4,2.0),mi(3.0,-2.6)]
S7=1.07;BL=np.array([.20,.62,1.]);OR=np.array([1.,.50,.10])
def s_maps(t):
    a=q('c1',0)-.3;b=q('d1',0)-.25;w=win(t,a,b+.3,.7,.5)
    if w<=0: return
    lift=ss(q('c1',2)+.1,q('c1',2)+1.0,t)*(1-ss(q('c2',0)+.3,q('c2',0)+2.7,t));gr=ss(q('c1',2)+1.2,q('c1',2)+2.6,t);s=1+(S7-1)*gr
    off=lambda i:-(S7-1)*MP[i]*0+(1-S7)*MP[i]
    side=np.array([2.2,1.2])*ss(q('c1',2)+.1,q('c1',2)+1.0,t)*0
    O=kf(t,(q('c1',2),(0,0)),(q('c2',0),(.0,.0)),(q('c2',0)+2.7,off(US)),(q('c3',0)+.9,off(US)),(q('c3',0,1)-.1,off(TG[0])),(q('c5',0)-.05,off(TG[0])),(q('c5',0)+.95,off(TG[1])),(q('c5',1)-.05,off(TG[1])),(q('c5',1)+.95,off(TG[2])),(q('c5',3)-.3,off(TG[2])),(q('c5',3,1)+.2,off(US)))
    tl=ss(a,q('c1',1)+1.4,t)*0+ss(q('c1',2)-.3,q('c1',2)+1.0,t)*(1-ss(q('c2',0)+.4,q('c2',0)+2.5,t))
    D=540/np.tan(np.radians(15))/100;pos=np.array([-9.5*tl,-6.5*tl,D+1.5*tl]);cam=Cam(pos,(0,0,1.2*tl),30)
    cp=q('c1',2)+.1;k2=w*ss(cp,cp+.5,t);z2=3.4*lift+.0
    kl=ss(q('c1',1)-.3,q('c1',1)+.3,t);fl=lambda p:(1-kl*(1-ss(790,850,p[:,0]))*ss(985,1012,p[:,1])*.94)[:,None] # keep the key at the bottom left clear
    def sheet(c,sc,z,col,k):
        if k<=.003: return
        q_=np.array([[-SW,SH],[SW,SH],[SW,-SH],[-SW,-SH],[-SW,SH]])*sc+c;xy,_=cam(np.c_[q_,np.full(5,z)]);e_=np.concatenate([np.linspace(xy[i],xy[i+1],60) for i in range(4)]);line(e_,col[None]*k*.55*fl(e_),1.5)
        v=np.zeros((6,8));v[:,:2]=xy[[0,1,2,0,2,3]];v[:,2:5]=col*k*.012;raw(v,0)
    sheet(np.zeros(2),1.,0.,BL,w)
    A,_=cam(np.c_[MP,np.zeros(len(MP))]);ap=ss(0,1,(t-a)*1.4-np.hypot(*MP.T)*.09)*w
    ap=ap*fl(A)[:,0];dots(A,6.2,BL[None]*(ap*.95)[:,None],3);dots(A,22,BL[None]*(ap*.22)[:,None])
    M2=MP*s+O;B,_=cam(np.c_[M2,np.full(len(MP),z2)]);
    if k2>0:
        sheet(O,s,z2,OR,k2);tr=ss(q('c2',0)+2.7,q('c2',1)+.7,t)
        if tr>0:
            d=B-A;c=np.array([.95,.62,.32]);line(np.stack([A,A+d*tr],1),np.stack([BL[None]*.35*fl(A),c[None]*.95*fl(A+d*tr)],1)*w,2.2)
        dots(B,6.2,OR[None]*k2*.95*fl(B),3);dots(B,22,OR[None]*k2*.22*fl(B))
    def mark(i,s_,k,col):
        if k<=.003: return
        x,y=A[i] if s_!='us2' else B[i];ring(x,y,26,col,k,2.2);
    ku=w*ss(q('c1',1)+1.0,q('c1',1)+1.6,t)*1.;x,y=A[US];kk=ku*(1-tl);ring(x,y,26,(1,1,1),ku*.9,2.2);lab('our galaxy',x,y-42,kk,30)
    for n,(i,t0,t1) in enumerate([(TG[0],q('c3',0,1)-.9,q('c5',0)+.2),(TG[1],q('c5',0)+.6,q('c5',1)+.2),(TG[2],q('c5',1)+.6,q('c5',3)+.0)]):
        k=win(t,t0,t1,.4,.4)*w;x,y=A[i];ring(x,y,26+30*(1-ss(t0,t0+.5,t)),(1.,.85,.4),k*1.1,2.6);lab(['a different galaxy','another','and another'][n],x,y-44,k,30,tAM)
    k=w*(1-ss(b-.6,b,t));k1=k*ss(q('c1',1),q('c1',1)+.6,t);dots([[90,1040]],8,BL*k1,3);lab('today',112,1050,k1,26,tCY,'i','l');k1=k*ss(q('c1',3),q('c1',3)+.6,t);dots([[215,1040]],8,OR*k1,3);lab('in a billion years: every distance 7% larger',237,1050,k1,26,tAM,'i','l')
# ---------------- raisin loaf
PPI=112.;LX=lambda x:960+np.asarray(x)*PPI;LY=lambda z:540-(np.asarray(z)-3.9)*PPI
def rise(t): x=np.clip((t-q('d1',2)-.55)/(q('d1',2,1)+1.1-q('d1',2)-.55),0,1);return x
def lf(u): # plate index -> image
    i=int(round(u*95));return 'loaf/lo.jpg' if i==0 else 'loaf/hi.jpg' if i==95 else f'loaf/r/{i:03d}.jpg'
def plaque(x0,y0,x1,y1,k):
    v=np.zeros((6,8));v[:,:2]=[[x0,y0],[x1,y0],[x0,y1],[x0,y1],[x1,y0],[x1,y1]];v[:,2:5]=np.array([.012,.012,.016])*k;v[:,5]=.80*k;raw(v,0)
def s_loaf(t):
    a=q('d1',0)-.35;b=q('d4',0)-.1;w=win(t,a,b+.4,.6,.7)
    if w>0:
        u=rise(t);e=u*u*(3-2*u);s=1+e;z=1+.0*t;img(lf(u),w,1.,(.5,.5),.50);z_=1.75*s+.05*s;y=float(LY(z_));X=LX((np.arange(4)-1.5)*s)
        k=w*win(t,q('d1',1)+.5,q('d2',0)+.1,.5,.4)
        for i in range(4): ring(X[i],y,46,(1.,.55,.12),k*1.3,2.6)
        if k>0:
            for i in range(3):
                kk=k*ss(q('d1',1)+1.0+i*.25,q('d1',1)+1.4+i*.25,t);yy=y-78;plaque(X[i]+3,yy-22,X[i+1]-3,yy+22,kk);lab(f'{s:.0f} in' if u<=0 or u>=1 else f'{s:.1f} in',(X[i]+X[i+1])/2,yy+10,kk,28 if s>1.5 else 27)
        # measuring bars: dark part = distance before, bright part = distance moved
        flip=ss(q('d3',2)-.1,q('d3',2)+.5,t)
        for F,kf_ in((0,w*(1-flip)),(1,w*flip)):
            org=3 if F else 0;sg=-1 if F else 1
            for n,(t0,t1,t2,yy) in {1:(q('d2',0),q('d2',1),q('d2',2),y-105),3:(q('d2',3),q('d2',4),q('d2',5),y+105)}.items():
                if F: t0=t1=t2=q('d3',2)-.1
                kk=kf_*win(t,t0,b+.3,.4,.4)
                if kk<=.003: continue
                xa=float(LX((org-1.5)*2));xm=xa+sg*n*PPI;xb=xa+sg*2*n*PPI;g=ss(t1-.0,t1+.7,t);h=ss(t2,t2+.4,t);xe=xm+(xb-xm)*g
                lo,hi=min(xa,xe),max(xa,xe);plaque(lo-14,yy-46,hi+14,yy+26,kk)
                line([[xa,yy],[xm,yy]],np.array([.32,.55,.85])*kk,5.);
                if g>0: line([[xm,yy],[xe,yy]],np.array([1.,.50,.10])*kk*(1+.5*h),5.)
                lab(f'{n} in',(xa+xm)/2,yy-16,kk,29,tCY)
                if h>0: lab(f'+{n} in',(xm+xb)/2,yy-16,kk*h,29,tAM)
            for i in([0,1,3] if not F else [3,2,0]): kk=kf_*win(t,q('d2',0 if i!=(3 if not F else 0) else 3)-.1 if not F else q('d3',2)-.1,b+.3);ring(LX((i-1.5)*2),y,46,(1,1,1) if i==org else (1.,.55,.12),kk*1.3,2.6)
    # back for "a loaf has a middle"
    a=q('e1',0)-.35;b=q('e2',0)-.1;w=win(t,a,b+.9,.5,.9)
    if w>0:
        z=float(np.exp(3.2*ss(b-.5,b+1.4,t)**1.3));c=(.5,1-float(LY(3.60+.0))/1080);c=(.5+.0*z,.5+(c[1]-.5)*(1-1/z));img('loaf/hi.jpg',w,z,c,.50)
        k=w*win(t,q('e1',0)+.9,b-.3);x,y=960,float(LY(3.6));ring(x,y,20,(1.,.5,.1),k*1.5,4);plaque(x-75,y+34,x+75,y+80,k);lab('middle',x,y+67,k,30,tAM)
        k=w*win(t,q('e1',0)+1.7,b-.3);X_=LX(np.array(RG[:,0])*2);Y_=LY(3.5+RG[:,1]*2);line(np.stack([np.r_[X_,X_[0]],np.r_[Y_,Y_[0]]],1),np.array([1.,.5,.1])*k*1.3,3.5);plaque(1590,300,1720,346,k);lab('crust',1655,333,k,30,tAM)
def _prof():
    o=[]
    for i in range(160):
        th=TAU*i/160;c,s=np.cos(th),np.sin(th);x=3.05*np.sign(c)*abs(c)**.62;z=1.75*np.sign(s)*abs(s)**(.80 if s>0 else .42)
        if s>0: z*=1+.10*np.cos(x/3.05*1.4)
        o.append((x*1.0,z))
    return np.array(o)
RG=np.load('loaf/ring.npy')
# ---------------- stretching grid with galaxies
def lattice(cam,a,c0,g,R,k,col=(.22,.42,.85),hole=None):
    """comoving lattice (spacing g) around comoving point c0, physical = (x-c0)*a"""
    n=int(R/(g*a))+1;b=np.floor(c0/g);I=np.arange(-n,n+1);V=(np.stack(np.meshgrid(I,I,I,indexing='ij'),-1).reshape(-1,3)+b)*g
    pc=(V-c0)*a;A=[];B=[]
    for ax in range(3): e=np.zeros(3);e[ax]=g*a;A.append(pc);B.append(pc+e)
    A=np.concatenate(A);B=np.concatenate(B);M=4;u=np.linspace(0,1,M+1);A_=np.concatenate([A+(B-A)*u[i] for i in range(M)]);B_=np.concatenate([A+(B-A)*u[i+1] for i in range(M)])
    def br(p):
        r=np.sqrt(((p-cam.pos)**2).sum(1));f=np.clip(1-r/R,0,1)**1.6*ss(.02,.09,r)
        if hole is not None: xy,_=cam(p);f=f*ss(hole[2]*.75,hole[2]*1.5,np.hypot(xy[:,0]-hole[0],(xy[:,1]-hole[1])*(hole[3] if len(hole)>3 else 1)))
        return f[:,None]*np.asarray(col)*k
    ca,cb=br(A_),br(B_);m=(ca.max(1)+cb.max(1))>.004;seg3(cam,A_[m],B_[m],ca[m],cb[m],.95,near=.03)
def field(cam,a,c0,br,far,k_=1.,near=.02,r=GRr):
    P,i,_=tiles(P1,c0,far/a+.05);gals(cam,P*a,r*GS[i],GL[i],GR[i],GB[i]*br,near=near,far=far)
C1=np.array([.31,.44,.63])
def s_grid(t):
    a0=q('d4',0)-.1;b0=q('e1',0)-.1;w=win(t,a0,b0+.3,.8,.5)
    if w>0:
        x=t-a0;a=aof(T0+.55*x);cam=Cam((0,0,0),(np.sin(.3+.03*x),-.10,-np.cos(.3+.03*x)),52);lattice(cam,a,C1,.16,1.2,w*.62);field(cam,a,C1,2.3*w,1.5)
        lab('the space between them is growing',960,960,win(t,q('d4',2)-.05,b0,.5,.4),38)
        note('Sped up: one second is about half a billion years',w*.8)
    a0=q('e2',0)-.0;b0=q('f1',0)-.1;w=win(t,a0,b0+.4,1.3,.6)
    if w>0:
        x=t-a0;v=kf(t,(a0,0),(q('e2',1),.10),(q('e2',2)-.5,.95),(q('e2',4),1.12),(b0+1,1.2));yaw=2.0+.035*x;d=np.array([np.sin(yaw),.05,-np.cos(yaw)]);a=aof(T0+.55*max(0,t-q('e2',3)+1.))
        c=np.array([.12,.61,.27])+np.array([np.sin(2.3),.02,-np.cos(2.3)])*float(v);cam=Cam((0,0,0),d,52);lattice(cam,a,c,.16,1.1,w*.45);field(cam,a,c,2.3*w,1.75)
        lab('no edge ever found',960,960,win(t,q('e2',1)+4.4,q('e2',2)+1.6,.5,.4),38)
# ---------------- backwards
OG=nn((.72,.60,.34))
GLOW=Pass('''uniform float k,t,hot;float h3(vec3 p){vec3 q=fract(p*.1031);q+=dot(q,q.zyx+31.32);return fract((q.x+q.y)*q.z);}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec2 p=(uv-.5)*vec2(1.7778,1.);float a=.5,s=0.;vec3 q=vec3(p*7.,t*.25);for(int i=0;i<5;i++){s+=a*ns(q);q=q*2.03+3.7;a*=.55;}o=vec4(mix(vec3(1.,.13,.02),vec3(1.,.46,.15),hot)*(.80+.30*(s-.55))*k,0);}''')
def gyr(T): return f'{T0-T:.1f} billion years ago' if T0-T>.05 else 'today'
def s_back(t):
    a0=q('f1',0)-.2;b0=q('g1',0)-.2;w=win(t,a0,b0+.4,.7,.6)
    if w<=0: return
    r1,e1=q('f1',1)+.2,q('f1',3)+.05;f1=q('f2',0)-.35;r2,e2=q('f2',0)+2.0,q('f2',1)+1.25;h=q('f3',0)
    # age of the universe on screen
    LO=np.log(1/1090.)
    def la_(t):
        if t<r1: return 0.
        if t<f1: return LO*np.clip((t-r1)/(e1-r1),0,1)**2.6
        if t<r2: return LO*(1-ss(f1,f1+1.5,t))
        if t<h+.6: return LO*np.clip((t-r2)/(e2-r2),0,1)**2.6
        return LO*(1-np.clip((t-q('f3',2)-.1)/(b0+.4-q('f3',2)-.1),0,1))**2.2
    a=float(np.exp(la_(t)));T=age(a);sw=ss(f1+.1,f1+1.5,t);ins=t>h+.6
    k=w
    if not ins:
        X=comov(a);ci=X[MW]*(1-sw)+X[OG]*sw if 0<sw<1 else X[OG] if sw>=1 else X[MW];yaw=.5+.02*t;d=np.array([np.sin(yaw),-.22,-np.cos(yaw)]);d/=np.linalg.norm(d);cam=Cam(-d*1.0,(0,0,0),46);Rf=1.75
        near_=.10
    else:
        X=comov(a);ci=X[MW];yaw=1.2+.03*t;d=np.array([np.sin(yaw),.0,-np.cos(yaw)]);cam=Cam((0,0,0),d,55);Rf=1.5;near_=.02
    Rc=Rf/a+.1;fr=1.;R_=Rc+(.6/a if not ins else 0);R_=min(R_,26.)
    if a<.055: P,i,c=tiles(X[:1],ci,.6)
    else:
        nk=int(max(8,min(NG,7e5/(4.19*R_**3))));P,i,c=tiles(X[:nk],ci,R_)
        if nk<NG: P2,i2,_=tiles(X[nk:],ci,.5);i2=i2+nk;q_=(P2**2).sum(1)<.36**2;P=np.concatenate([P,P2[q_]]);i=np.r_[i,i2[q_]]
    sc_=float(ss(.6,.3,a))
    if sc_>0 and a>=.055: # far copies of the box are scattered, so that no repeating pattern shows
        d_=X[i]-ci;d_-=np.round(d_);T__=np.round(P-d_);h_=T__@np.array([127.1,311.7,74.7])+i*3.17;f_=(T__!=0).any(1)[:,None]
        P=P+f_*sc_*(np.stack([np.sin(h_)*43758.5453%1,np.sin(h_+1.3)*22578.145%1,np.sin(h_+2.7)*19642.349%1],1)-.5)
    r=np.sqrt((P**2).sum(1))
    id_=MW if sw<.5 else OG;me=(r<1e-6)
    # galaxies that start near the chosen one are marked in warm light, so the eye can follow them home
    mk=(np.sqrt(((np.round(P*0)+P)**2).sum(1))<.36)&~me if not ins else np.zeros(len(P),bool)
    fdg=ss(.05,.16,a) # no galaxies in the first few hundred million years
    dm=np.clip(a/.62,.12,1)**1.5
    tint=np.where(mk[:,None],[1.5,1.05,.55],[.75,.9,1.2]) if not ins else None
    if not ins:
        da=.13*a;mv=ss(0,.12,abs(la_(t+.03)-la_(t-.03))/.06)*ss(.1,.3,a);s_=mk&(r>.02);P_=P[s_];A_=P_*a;B_=P_*(a+da*1.6)
        seg3(cam,B_,A_,np.zeros((len(P_),3)),np.tile(np.array([1.,.55,.18])*k*.55*mv*fdg,(len(P_),1)),1.,near=near_)
    gals(cam,P*a,GRr*GS[i]*(1.25 if not ins else 1.)*np.clip(a/.3,.55,1),GL[i],GR[i],GB[i]*k*2.1*dm*fdg*np.where(mk,1.9,.55 if not ins else .62),near=near_,tint=tint,far=2.4 if not ins else Rf)
    if not ins:
        s=hero(cam,'mw' if sw<.5 else 'g3',(0,0,0),.026*(.55+.45*min(1,a/.3)),1.5*k*fdg*(1-win(t,f1+.3,f1+1.3,.3,.3)))
        x,y=960,540;R=cam.f*.026;kr=k*(1-win(t,f1+.1,f1+1.4,.3,.3));ring(x,y,R*1.25,(1,.8,.45) if sw<.5 else (.45,.85,1.),kr,1.8);lab('our galaxy' if sw<.5 else 'a different galaxy',x,y+R*1.25+44,kr,30,tAM if sw<.5 else tCY)
    # the early universe: a glow that is the same everywhere
    global GLK;gl=GLK=w*(1-ss(np.log(.00115),np.log(.0048),np.log(a)))
    if gl>.002: add();ctx.blend_func=(moderngl.ONE,moderngl.ONE);GLOW(fb,k=float(gl)*.46,t=t,hot=float(1-ss(np.log(.00095),np.log(.003),np.log(a))));add()
    lab(gyr(T) if T>.1 else 'about 400,000 years after the beginning' if a<.0011 else f'{T*1000:.1f} million years after the beginning' if T<.01 else f'{T*1000:.0f} million years after the beginning',960,120,w*win(t,r1-.2,h+.3,.4,.4),40)
    lab('It happened everywhere',960,560,win(t,q('f3',1)-.1,q('f3',2)+.0,.4,.4),64,tW,'cb')
# ---------------- why you do not stretch
def helix(t):
    n=44;s_=np.arange(n);A=[];col=[];r=[]
    th=s_*np.radians(100)/3*1.;p=np.stack([2.3*np.cos(th),(s_-n/2)*.50,2.3*np.sin(th)],1);typ=s_%3
    P=[p];C=[np.where((typ==0)[:,None],[.16,.34,1.],[.42,.45,.50])];R=[np.full(n,.62)]
    o=p[typ==2]+np.stack([1.15*np.cos(th[typ==2]+.3),.55+0*th[typ==2],1.15*np.sin(th[typ==2]+.3)],1);P.append(o);C.append(np.tile([.95,.10,.07],(len(o),1)));R.append(np.full(len(o),.56))
    side=p[typ==1];q0=side*[1.62,1,1.62];P.append(q0);C.append(np.tile([.42,.45,.50],(len(q0),1)));R.append(np.full(len(q0),.60));q1=side*[2.05,1,2.05]+[0,.5,0];P.append(q1);C.append(np.tile([.80,.82,.86],(len(q1),1)));R.append(np.full(len(q1),.42))
    P=np.concatenate(P)*np.array([.95,1.,.95]);c,s=np.cos(t*.5),np.sin(t*.5);P=np.stack([P[:,0]*c+P[:,2]*s,P[:,1],-P[:,0]*s+P[:,2]*c],1);ti=.95;return np.stack([P[:,1],P[:,0],P[:,2]],1),np.concatenate(C),np.concatenate(R)
_et=[]
for f_ in('earth-blue-marble','earth-night'): im=Image.open(f'cache/{f_}.jpg').convert('RGB');x_=ctx.texture(im.size,3,im.tobytes());x_.build_mipmaps();x_.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);x_.repeat_x=True;_et.append(x_)
im=Image.open('cache/clouds.png').convert('RGBA').getchannel('A');cl_=ctx.texture(im.size,1,im.tobytes());cl_.build_mipmaps();cl_.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);cl_.repeat_x=True
EA=Pass('''uniform sampler2D d,n,cl;uniform vec3 c;uniform float lon,k;void main(){vec2 p=(vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-c.xy)/c.z;p.y=-p.y;float r2=dot(p,p);vec3 L=normalize(vec3(-.65,.35,.62));
if(r2>1.){float h=sqrt(r2)-1.;float g=exp(-h*26.)*max(0.,.25+dot(normalize(vec3(p,.2)),L));o=vec4(vec3(.16,.42,1.)*g*k*.9,0);return;}
vec3 N=vec3(p,sqrt(1.-r2));float ti=.35;vec3 q=vec3(N.x,N.y*cos(ti)-N.z*sin(ti),N.y*sin(ti)+N.z*cos(ti));vec2 u=vec2(atan(q.x,q.z)/6.28318+lon,.5-asin(clamp(q.y,-1.,1.))/3.14159);
float lod=1.;vec3 D=pow(textureLod(d,u,lod).rgb,vec3(2.2));vec3 Ni=pow(textureLod(n,u,lod).rgb,vec3(2.2));float C=textureLod(cl,u+vec2(.01,0),lod).r;float l=dot(N,L);float e=smoothstep(-.12,.35,l);
vec3 x=mix(D*1.5,vec3(.95),C*.85)*max(l,0.)*1.5+Ni*(1.-e)*1.3*(1.-C*.6);float f=pow(1.-N.z,3.);x+=vec3(.2,.48,1.)*f*e*.9;float a=smoothstep(1.,.985,sqrt(r2));o=vec4(x*k*a,k*a);}''')
def s_hold(t):
    a0=q('g1',0)-.2;b0=q('g2',0)-.1
    # raisins: same size before and after
    w=win(t,a0,q('g1',3)+.1,.5,.5)
    if w>0:
        z=1.03+.012*(t-a0)
        for i,(f,x) in enumerate((('loaf/c0.jpg',490.),('loaf/c1.jpg',1430.))):
            k=w*ss(a0+.1+.5*i,a0+.8+.5*i,t);ctx.scissor=None;fb.scissor=(int(x-430),220,860,680);IMGC(f,k,x,530,1.0*z);fb.scissor=None
            lab(['before','after the dough doubled'][i],x,930+20,k,34,tG)
        lab('the raisins are the same size',960,130,win(t,q('g1',1)+.3,q('g1',3),.5,.4),44)
    w=win(t,q('g1',2)+.8,q('h1',0)-.0,.9,.6)
    if w<=0: return
    x=t-q('g1',2);a=aof(T0+.6*x);mol=win(t,q('g1',2)+.8,q('g1',4)+.1,.7,.5);ea=win(t,q('g1',4)-.2,q('g1',4)+1.75,.6,.5);mw=ss(q('g1',4)+1.5,q('g1',4)+2.3,t)
    zo=ss(q('g2',1)+.4,q('g2',2)+2.2,t) # pull back until our pair is a dot among groups
    cam=Cam((0,0,.0),(np.sin(.9+.02*x),.0,-np.cos(.9+.02*x)),52);hole=(960,540,330) if mw<.5 else (960,540,420*(1-zo)+60)
    if zo<.99: lattice(cam,a,C1+.2,.16,1.1,w*.50*(1-ss(.0,.6,zo)*1.),hole=hole);field(cam,a,C1+.2,1.5*w*(1-ss(.0,.6,zo)),1.4)
    if mol>0:
        P,C,R=helix(t);mc=Cam((0,0,30),(0,0,0),38);balls(mc,P,R,C*.55,mol);lab('atoms, held together by electric forces',960,960,mol,34)
    if ea>0:
        add();EA(fb,d=_et[0],n=_et[1],cl=cl_,c=(960.,520.,300.),lon=.10-.012*x,k=ea);lab('held together by gravity',960,960,ea,34)
    if mw>0 and zo<1:
        g=ss(q('g2',0)-.2,q('g2',0)+1.6,t);ap=.5*max(0,t-q('g2',0))*14;k=mw*w*1.5;S=(1-zo)*1.+zo*.055;off1=(-330*g+ap*.5)*S;off2=(520-ap*.9)*S+(1-g)*900
        hero2('mw',960+off1,540+70*g*S,400*S*(1-.32*g),k*(1-ss(.9,1,zo)));hero2('an',960+off2,540-120*g*S,360*S,k*g*(1-ss(.9,1,zo)))
        lab('our galaxy',960+off1,860,w*mw*g*(1-ss(0,.15,zo)),30,tAM);lab('Andromeda, coming closer at about 110 km per second',1180,1000,w*win(t,q('g2',0)+1.4,q('g2',1)+.6),30,tCY);line([[960+off2-150,790],[960+off2-290,770]],np.array([.4,.8,1.])*0,2)
    if zo>.3:
        k=w*ss(.3,1.,zo);y=t-q('g2',2);ex=aof(T0+1.1*max(0,y+1))
        P=GC[:,None]*ex*1.0+GO;P=P.reshape(-1,3);cm=Cam((0,0,15.),(0,0,0),40);gals(cm,P,.30*np.tile(GS[:6],len(GC)),np.resize(GL,len(P)),np.resize(GR,len(P)),1.9*k,near=1.)
        xy,_=cm(GC*ex);
        for n,(u,v) in enumerate(xy): ring(u,v,cm.f*.92/15*1.0,(.35,.6,1.) if n else (1.,.75,.4),k*.55,1.4)
        if len(xy): lab('our group',xy[0,0],xy[0,1]+92,k,26,tAM)
        lab('each group holds together; the gaps grow',960,1000,k*ss(q('g2',2)+1.4,q('g2',2)+2.,t),36)
_h=np.random.default_rng(6);GC=[np.array([0,0,0.])]
while len(GC)<24:
    p=_h.uniform([-9,-5,-.5],[9,5,.5])
    if all(np.hypot(*(p-o)[:2])>2.15 for o in GC): GC.append(p)
GC=np.array(GC);GO=_h.normal(0,.36,(len(GC),6,3))*np.array([1,1,.3])
IP=ctx.program(vertex_shader='#version 330\nin vec2 q;uniform vec4 P;out vec2 U;void main(){U=q*vec2(.5,.5)+.5;gl_Position=vec4((P.x+q.x*P.z)/960.-1.,1.-(P.y-q.y*P.w)/540.,0,1);}',fragment_shader='#version 330\nin vec2 U;out vec4 o;uniform sampler2D s;uniform float k;void main(){vec3 x=pow(texture(s,U).rgb,vec3(2.2));x=x/(1.12-x*.98)*.55;o=vec4(x*k,k);}')
iv=ctx.vertex_array(IP,[(_bq,'2f','q')])
def IMGC(path,k,x,y,z):
    if k<=.003: return
    if path not in _im: im=Image.open(path).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM);t=ctx.texture(im.size,3,im.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_im[path]=t
    t=_im[path];_im[path].use(0);IP['s']=0;IP['k']=float(k);IP['P']=(x,y,t.width*.5*z,t.height*.5*z);iv.render(moderngl.TRIANGLES,6)
# ---------------- asking the clusters
_c=np.random.default_rng(14);NCg=110;CR=_c.rayleigh(.42,NCg);CT=_c.uniform(0,TAU,NCg);CP_=np.stack([CR*np.cos(CT),CR*np.sin(CT)*.8],1);CSz=np.exp(_c.normal(-.2,.35,NCg));CSz[0]=2.6;CP_[0]=0;CLy=_c.integers(28,36,NCg);PH=_c.random((900,3))
def s_clu(t):
    a0=q('h1',0)-.25;b0=q('i1',0)-.15;w=win(t,a0,b0+.3,.7,.5)
    if w<=0: return
    k0=w*(1-ss(q('h1',2)-.2,q('h1',3)+.6,t))
    if k0>0: extern(t,k0,T0+RATE*(t-a0),MW,0.);
    k=w*ss(q('h1',2)+.3,q('h1',3)+.8,t)*(1-ss(q('h2',1)+.2,q('h2',1)+1.0,t))
    if k>0:
        cx=960+300*ss(q('h1',4)-.4,q('h1',4)+1.,t);cy=510;Rg=330;kc=ss(q('h1',4)-.1,q('h1',4)+1.0,t)
        lop=.85*ss(q('h2',0)+.9,q('h2',0)+2.1,t)
        # before the cluster comes in, the ring is the sky around us
        th=np.linspace(0,TAU,181);I=.62*(1+lop*np.cos(th-.5));base=np.array([1.,.52,.20]);
        for wd,g in((40,.10),(18,.28),(7,.8)): line(np.stack([cx+Rg*np.cos(th),cy-Rg*np.sin(th)],1),base*(I*g*k)[:,None],wd)
        f=(PH[:,0]-t*.22)%1;a_=PH[:,1]*TAU;b_=.5*(1+lop*np.cos(a_-.5));r=f*Rg;m=PH[:,2]<b_*.95;xy=np.stack([cx+r*np.cos(a_),cy-r*np.sin(a_)],1)[m];kk=(k*np.minimum(1,(1-f)*6)*ss(.22,.45,f))[m];dots(xy,7,base*kk[:,None]*1.5);dots(xy,2.,np.array([1.,.8,.55])*kk[:,None],3)
        if kc<1: hero2('mw',cx,cy,95,1.5*k*(1-kc));lab('us',cx,cy+100,k*(1-kc),30,tAM)
        if kc>0:
            blob(cx,cy,62,50,np.array([.28,.36,1.])*k*kc*.42);R=30*CSz;xy=CP_*np.array([215,215])+[cx,cy];d=np.concatenate([xy,R[:,None],CLy[:,None].astype(float),np.tile(np.array([1.,.88,.72])*2.2*k*kc,(NCg,1)),(CT*3)[:,None]],1).astype('f4');gi.orphan(16<<20);gi.write(d.tobytes());at.use(0);GP['s']=0;gv.render(moderngl.TRIANGLES,6,instances=NCg)
            hero2('mw',250,cy,92,1.5*k*kc);lab('us',250,cy+105,k*kc,30,tAM);lab('a giant cluster of galaxies',cx,cy+Rg+74,k*kc*(1-ss(q('h2',0),q('h2',0)+.4,t)),30)
            # scattered light on its way to us
            fs=(np.arange(26)/26+t*.13)%1;x=cx-60-(cx-60-340)*fs;kk=k*kc*ss(0,.1,fs)*(1-ss(.92,1,fs))*ss(q('h1',4)+2.0,q('h1',4)+3.,t);y=cy+7*np.sin(np.arange(26)*2.4);dots(np.stack([x,y],1),13,base*kk[:,None]*1.3);dots(np.stack([x,y],1),2.6,np.array([1.,.85,.6])*kk[:,None],3)
        lab('light left over from the Big Bang',960,cy+Rg+74,k*win(t,q('h1',3)+.9,q('h1',4)+.1,.5,.4),30)
        kk=k*win(t,q('h2',0)+.7,q('h2',1)+.6,.5,.4);lab('what they would see if we sat at a special center',cx,cy+Rg+74,kk,32);lab('brighter',cx+Rg*np.cos(.5)+80,cy-Rg*np.sin(.5)-30,kk,28,tAM);lab('dimmer',cx-Rg*np.cos(.5)-70,cy+Rg*np.sin(.5)+44,kk,28,tG)
    k=w*ss(q('h2',1)+.3,q('h2',1)+1.2,t)
    if k>0:
        x=t-q('h2',1);cam=Cam((3.3*np.sin(.2+.06*x),.9,3.3*np.cos(.2+.06*x)),(0,0,0),45);n=1321;ap=ss(0,1,(x-.3)*1.1-np.sqrt((CLS**2).sum(1))*.8);xy,z=cam(CLS);r=np.minimum(cam.f*.013/z,16)*ss(1.0,1.8,z)
        dots(xy,r*1.3,np.array([.6,.66,1.])*(k*ap*.8)[:,None])
        th=np.linspace(0,TAU,17);rr=r*1.9;L=np.stack([xy[:,0,None]+rr[:,None]*np.cos(th),xy[:,1,None]+rr[:,None]*np.sin(th)],-1);v=(xy[:,0]>-40)&(xy[:,0]<1960)&(xy[:,1]>-40)&(xy[:,1]<1120);line(L[v],np.array([1.,.52,.2])*(k*ap*.55)[v][:,None,None]*np.ones((1,17,1)),1.)
        hero(cam,'mw',(0,0,0),.16,1.5*k);lab('us',960,680,k,28,tAM)
        lab('More than 1,300 clusters checked. On average, no sign of a lopsided view.',960,975,k*ss(q('h2',2)-.2,q('h2',2)+.4,t),40);note('Planck Collaboration, 2014. Cluster positions here are illustrative.',k)
CLS=_c.normal(size=(1321,3));CLS*=((.02+.98*_c.random(1321))**(1/3)*2.3/np.linalg.norm(CLS,axis=1))[:,None]
# ---------------- seen from outside: everything recedes from the chosen galaxy
def extern(t,k,T,idx,sw,cen=None,ringc=(1,.8,.45),name='our galaxy',hk='mw',lb=True,trail=1.):
    a=aof(T)/aof(T0);c=P1[idx] if cen is None else cen;yaw=.6+.03*(t%60);d=np.array([np.sin(yaw),-.24,-np.cos(yaw)]);d/=np.linalg.norm(d);cam=Cam(-d*1.0,(0,0,0),48)
    P,i,_=tiles(P1,c,2.3/a);r=np.sqrt((P**2).sum(1));m=r>1e-5;P,i,r=P[m],i[m],r[m];da=.16*trail;ne=r*a<.62
    c_=np.array([.42,.62,1.])*(k*1.0*(1-ss(.35,.62,r[ne]*a)))[:,None];seg3(cam,P[ne]*(a-da),P[ne]*a,c_*0,c_,1.,near=.12)
    gals(cam,P*a,GRr*GS[i]*1.25,GL[i],GR[i],GB[i]*k*1.9,near=.12,far=2.3)
    if hk:
        s=hero(cam,hk,(0,0,0),.024,1.5*k);R=cam.f*.024
        ring(960,540,R*1.25,ringc,k*.9,1.8);lab(name,960,540+R*1.25+44,k if lb else 0,30,tAM if hk=='mw' else tCY)
    return cam,a,c
def s_end(t):
    a0=q('i1',0)-.3;b0=q('i2',0)-.3;w=win(t,a0,b0+.7,.7,.9)
    if w>0:
        f=ss(q('i1',3,1)-.2,q('i1',4)+1.0,t);dl=P1[OG]-P1[MW];dl-=np.round(dl)
        if f<=0: extern(t,w,T0+RATE*(t-a0),MW,0)
        elif f>=1: extern(t,w,T0+RATE*(t-a0),OG,0,None,(.45,.85,1.),'a different galaxy','g3')
        else:
            cam,a,c=extern(t,w,T0+RATE*(t-a0),MW,0,P1[MW]+dl*f,hk=None,trail=1.)
            hero(cam,'mw',-dl*f*a,.024,1.5*w*(1-f));hero(cam,'g3',dl*(1-f)*a,.024,1.5*w*f)
    a0=q('i2',0)-.2;w=ss(a0,a0+1.4,t)*(1-ss(DUR-2.2,DUR-.5,t))
    if w>0:
        x=t-a0;T=T0+.35*x;a=aof(T);yaw=-.35-.012*x;cam=Cam((0,0,0),(np.sin(yaw),.06,-np.cos(yaw)),50);c=C1+np.array([.4,.1,.2]);field(cam,a,c,2.2*w,1.6)
        p=np.array([np.sin(-.66),.10,-np.cos(-.66)])*.115*a # us, receding
        s=hero(cam,'mw',p,.0075,1.7*w)
        if s: (u,v),R=s;k=w*ss(q('i2',0)+2.6,q('i2',0)+3.4,t);ring(u,v,R*1.35,(1,.8,.45),k*.9,1.8);lab('us',u,v-R*1.35-22,k,34,tAM)
        hero2('g3',1400+3*x,800+2*x,700+5*x,1.25*w,.25,oc=1.6)
SC=[s_open,s_spec,s_wave,s_sn,s_maps,s_grid,s_loaf,s_back,s_hold,s_clu,s_end]
GLK=0.
def frame(t):
    global GLK;GLK=0.;begin()
    for s in SC: s(t)
    for s,x,y,sz,f,c_,a_,anc,tr in QT:
        L=len(s)*(sz*.5+tr);X=x+(L/2 if anc=='l' else -L/2 if anc=='r' else 0);blob(X,y-sz*.34,L*.40+16,sz*.62+8,(0,0,0),min(a_,1)*(.62 if sz<100 else .35)*(1-.75*min(1,GLK)))
    finish(int(t*30),1,1-ss(DUR-1.4,DUR-.3,t),.085);flush()
