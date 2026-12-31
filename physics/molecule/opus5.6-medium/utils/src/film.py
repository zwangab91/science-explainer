import sys,json,os,numpy as np; sys.path.insert(0,'src')
from world import *; from PIL import Image,ImageDraw,ImageFont; from scipy.ndimage import zoom as ndz, gaussian_filter as gf, map_coordinates as mc
FPS=24; W,H=1920,1080; NS=4
CU={c[0]:(c[1],c[2]) for c in json.load(open('audio/cues.json'))['cues']}; TOTAL=json.load(open('audio/cues.json'))['total']
cfg=json.load(open('src/cfg.json')) if os.path.exists('src/cfg.json') else {}
A=lambda k:CU[k][0]
B=lambda k:CU[k][1]
def lerp(a,b,t): return a+(b-a)*t
def keys(t,ks):  # smooth keyframes [(t,v)...] (v may be arrays), pchip-like monotone
    from scipy.interpolate import PchipInterpolator as Pc
    x=[k[0] for k in ks];y=np.array([k[1] for k in ks],float); return Pc(x,y,axis=0)(np.clip(t,x[0],x[-1]))
def fnt(sz,w=500): return ImageFont.truetype(f'tex/f{w}.ttf',int(sz*W/1920))
_c={}
def cache(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def sub(t): return [t+(i+.5)/NS*.5/FPS for i in range(NS)]   # 180° shutter
def proj(cam,p):
    q=np.asarray(p)-cam[:3]; z=q@cam[9:12]; return np.array([W/2+q@cam[3:6]/z*cam[12]*H/2, H/2-q@cam[6:9]/z*cam[12]*H/2]),z
PT=np.array([2.2,1.15,.3])
LIQ=dict(BASE,lightCol=(1.5,1.36,1.18),skyAmb=(.055,.115,.16),fogDens=1/21,spec=.75,satur=1.0)
# ---------------------------------------------------------------- liquid
LAST=[None,None]
ME='me'   # 'me': a molecule deep in the liquid; 'mev': the one that really evaporates
def use(k): globals()['ME']=k
def liq(): return cache(('liq',ME),lambda:Liquid(cfg[ME]))
SGN=cfg.get('side',1)
def orient(P):  # sim z-up (flip if the molecule left through the lower face) -> render y-up
    P=np.array(P,float,copy=True); P[...,2]-=45.6
    if SGN<0: P[...,2]*=-1; P[...,1]*=-1
    return np.stack([P[...,0],P[...,2],-P[...,1]],-1)
def ltraj(s=12):
    def f():
        T=orient(liq().traj); return smooth(T[:,0],s),smooth((T[:,1]+T[:,2])/2-T[:,0],s),smooth(T[:,1]-T[:,0],s)
    return cache(('tr',s,ME),f)
def ip(a,f): f=np.clip(f,0,len(a)-1.001); i=int(f); return a[i]*(1-(f-i))+a[i+1]*(f-i)
def deor(c): c=np.asarray(c,float); s=np.array([c[0],-c[2],c[1]]); return (s*[1,SGN,SGN])+[0,0,45.6]
def lscene(ts,fs,camf,params,reach=34,bulk=False,clr=2.6,heat=0,hb=None,hbg=1.,pov=False,clamt=1.,r=(.88,.56),plane=None,light=.5,trail=None,yclip=None):
    """fs: sim frames per subsample; camf(i)->cam"""
    L=liq(); cams=[camf(i) for i in range(len(fs))]; c0=ip(ltraj()[0],fs[0]); PP=[];ids=None;center=deor(c0)
    P0,ids=L.at(fs[0],center,reach,bulk); PP=[P0]
    if len(fs)>1:   # move the same molecules (no re-wrapping flicker inside one frame)
        q0=cub(L.D,fs[0])
        for f in fs[1:]: PP.append(P0+(cub(L.D,f)-q0)[ids])
    PP=np.stack([orient(p) for p in PP]); P=PP[0]
    if yclip is not None: k=P[:,0,1]>yclip; k[0]=True; PP=PP[:,k];ids=ids[k];P=PP[0]
    rad,cO,cH,em=style(P,0,r)
    if heat:
        a=int(fs[0]//2*2); w=fs[0]/2-fs[0]//2; v=L.speed(a)*(1-w)+L.speed(a+2)*w; h=sst(.35,1.25,v[ids])*heat; h[0]=0
        cO=cO*(1-h[:,None])+HOT*h[:,None]; cH=cH*(1-.55*h[:,None])+srgb('ffb09a')*.55*h[:,None]; em=em+h*.38
    if pov: rad[0]=[0,.42,.42]; cH[0]=.9*srgb('ffdf94')
    if plane: # hide everything nearer than plane*distance
        q=(P[:,0]-cams[0][:3])@cams[0][9:12]; D=np.linalg.norm(c0-cams[0][:3]); s=np.sqrt(sst(plane[0]*D,plane[1]*D,q)); s[0]=1; rad=rad*s[:,None]
    if clr: rad=clear(rad,P,cams[0],P[0,0],clr,amt=clamt)
    segs=segc=None; S=[];C=[]
    if hb is not None:
        for p in PP: s,c=hbonds(p,near=(p[0,0],hb[1]),idx0=0 if hb[0] else None,gain=hbg); S.append(s);C.append(c)
        n=max(len(s) for s in S); S=[np.concatenate([s,np.zeros((n-len(s),6))]) for s in S];C=max(C,key=len)
        if n: segs,segc=np.stack(S),C
    if trail is not None and len(trail[0]):
        s=np.repeat(trail[0][None],len(PP),0); segs,segc=(s,trail[1]) if segs is None else (np.concatenate([segs,s],1),np.concatenate([segc,trail[1]]))
    LAST[:]=[cams[0],P[0].copy()]
    pr=dict(params,ptPos=P[0,0],ptCol=PT*light,focusPt=P[0,0],seed=int(ts*FPS)%997)
    return render(cams,PP,rad,cO,cH,em,pr,segs,segc,W=W,H=H)
def fl(t): # video time -> liquid sim frame
    fe=cfg['fe']; te=A('esc3')-.2
    ks=[(A('liq1')-2,fe-44*(te-A('esc1'))-29*(A('esc1')-A('liq1')+2)),(A('esc1'),fe-44*(te-A('esc1'))),(te-1.,fe-46),(te+1.2,fe+48),(A('gas1')+3,fe+48+44*(A('gas1')+1.8-te))]
    x=[k[0] for k in ks];y=[k[1] for k in ks]
    if t<x[0]: return y[0]+(t-x[0])*29
    from scipy.interpolate import PchipInterpolator as Pc; return float(Pc(x,y)(min(t,x[-1])))
def povcam(f,fov=82,tr=None):
    o,h,s=(ip(a,f) for a in ltraj(14)); h=h/np.linalg.norm(h); u=np.cross(h,s);u/=np.linalg.norm(u); return look(o-h*.9+u*1.05,o+h*4-u*.35,u,fov)
def orbit(f,D,az,el,fov=48,s=30,off=(0,0,0)):
    o=ip(ltraj(s)[0],f)+np.array(off); return look(o+D*np.array([np.cos(el)*np.sin(az),np.sin(el),np.cos(el)*np.cos(az)]),o,(0,1,0),fov)
def s_pov(t):
    use('me')
    ts=sub(t); c=povcam(fl(t)); L=-.62*c[9:12]+.72*c[6:9]+.30*c[3:6]
    return lscene(t,[fl(x) for x in ts],lambda i:povcam(fl(ts[i])),dict(LIQ,focus=7,nearA=2.3,nearB=3.7,aperture=.075,fogDens=1/17,shadowR=0,lightDir=tuple(L),lightCol=(1.5,1.38,1.2),aoStr=1.25,satur=1.08),reach=30,clr=0,pov=True,light=.06)
def s_hook(t):
    use('me')
    ts=sub(t); f0=60; g=lambda x:f0+(x-4)*30
    return lscene(t,[g(x) for x in ts],lambda i:orbit(g(ts[i]),keys(ts[i],[(3.5,8),(14,15)]),.4+ts[i]*.07,.25),dict(LIQ,lightCol=(1.55,1.4,1.2),satur=1.06,focus=float(keys(t,[(3.5,8),(14,15)])),aperture=.11),reach=34,plane=(.62,.86))
def trailseg(f,t0f,s=6,gain=.8,wd=.09):
    a=ltraj(s)[0]; k=np.arange(max(0,int(t0f)),int(f),6)
    if len(k)<2: return np.zeros((0,6)),np.zeros((0,4))
    p=np.concatenate([a[k],[ip(a,f)]]); n=len(p)-1; age=(f-k)/29.; g=gain*np.exp(-age/9.); return np.concatenate([p[:-1],p[1:]],1),np.concatenate([np.array([1.,.55,.12])[None]*g[:,None],np.full((n,1),wd)],1)
def s_third(t):
    use('me')
    ts=sub(t); q=A('liq3')-.8; D=lambda x:float(keys(x,[(q,9),(B('liq3'),17),(A('liq4'),13),(B('liq4'),12.5),(A('liq5')+.2,14),(A('liq6')+3,46),(A('esc1'),44)]))
    az=lambda x:.5+(x-q)*.045; heat=float(sst(A('liq5')-.2,A('liq5')+1.8,t)); D0=D(t); hb=float(sst(A('liq4')-.6,A('liq4')+.3,t)*(1-sst(B('liq4')+.4,A('liq5')+.6,t)))
    w=float(sst(14,40,D0)); pr=dict(LIQ,focus=D0,aperture=.10*(1-.6*w),fogDens=1/(21+w*46),shadowR=32+w*20)
    tr=trailseg(fl(t),fl(A('liq3')),gain=.9*float(sst(A('liq3')+.5,A('liq3')+3,t)*(1-sst(A('liq4')-.3,A('liq4')+1.,t))))
    return lscene(t,[fl(x) for x in ts],lambda i:orbit(fl(ts[i]),D(ts[i]),az(ts[i]),.28,s=30),pr,reach=34+w*26,bulk=w>0.02 and False,heat=heat,hb=(True,6) if hb>.02 else None,hbg=1.7*hb,trail=tr,plane=(.56+.04*w,.80-.08*w),clamt=1-w*.15)
def surf_y(): return 20.6
def s_esc(t):
    use('mev')
    ts=sub(t); a,h=A('esc1')-.6,surf_y()
    def cam(x):
        f=fl(x); o=ip(ltraj(26)[0],f); D=float(keys(x,[(a,20),(A('esc2'),25),(A('esc3')-1.5,21),(A('esc3')+1.,30),(B('esc4'),36)])); az=.9+(x-a)*.03
        yy=float(keys(x,[(a,0),(A('esc3')+1,.0),(A('esc4')+2,.32),(B('esc4'),.42)])); tg=np.array([o[0],lerp(o[1],h,yy)+1.0,o[2]]); el=float(keys(x,[(a,.30),(A('esc3'),.17),(B('esc4'),.26)]))
        return look(tg+D*np.array([np.cos(el)*np.sin(az),np.sin(el),np.cos(el)*np.cos(az)]),tg,(0,1,0),46)
    c=cam(ts[0]); D0=float(np.linalg.norm(ip(ltraj(26)[0],fl(t))-c[:3])); heat=.9*float(sst(A('esc4')-.3,A('esc4')+1.,t)+0)
    hb=float(1-sst(A('esc3')-.2,A('esc3')+1.,t))
    pr=dict(LIQ,focus=D0,aperture=.09,fogDens=1/52,bgTop=(.006,.02,.045),bgBot=(.004,.03,.045),bgGlow=(.018,.045,.075),glowDir=(-c[9]*0+c[9],.12,c[11]),glowPow=3,shadowR=42)
    return lscene(t,[fl(x) for x in ts],lambda i:cam(ts[i]),pr,reach=72,heat=heat,hb=(True,5.5) if hb>.02 else None,hbg=1.7*hb,clr=2.4,yclip=-6)
# ---------------------------------------------------------------- hero studio
def wat(o,h,s):  # water from O position, bisector h, in-plane side s
    h=h/np.linalg.norm(h); s=s-h*(s@h); s/=np.linalg.norm(s); return np.array([o,o+.586*h+.757*s,o+.586*h-.757*s])
def jit(t,k,a): return a*np.array([np.sin(t*(7+k)+k)+.6*np.sin(t*(12.3+k*.7)+2*k),np.sin(t*(8.1+k)+1+k)+.6*np.sin(t*(13.7+k)+k),np.sin(t*(6.3+k)+2+k)])/1.6
STU=dict(BASE,fogDens=1/200,bgTop=(.010,.03,.045),bgBot=(.004,.008,.014),bgGlow=(.05,.10,.12),glowDir=(0,.15,-1),glowPow=9,lightCol=(1.25,1.12,.95),skyAmb=(.07,.13,.18),spec=.7,ptCol=(0,0,0),satur=1.0,nearA=0,nearB=0)
def heroP(t):
    a=A('you2'); r=.12*np.sin(t*.7); h=np.array([.0,-.55,.75]); s=np.array([np.cos(r),0.05,np.sin(r)*.4]); you=wat(jit(t,0,.03),h+jit(t,1,.05),s+jit(t,2,.05))
    P=[you]
    def nb(H,tin,k,vec):
        u=float(sst(tin,tin+2.6,t)); d=H-you[0]; d/=np.linalg.norm(d); o=you[0]+d*(2.85+9*(1-u)**1.5)+vec*(1-u)*5+jit(t,k,.10*(1.4-u*.4)); hh=d*.6+np.array(vec)*.8; return wat(o,hh+jit(t,k+3,.1),np.cross(d,[.3,1,.2])+jit(t,k+5,.1))
    P.append(nb(you[1],B('you2')-4.2,3,np.array([.5,.3,.2]))); P.append(nb(you[2],A('you3')-.4,4,np.array([-.4,.5,.3]))); return np.array(P)
def herocam(t):
    D=float(keys(t,[(A('you1')-2,13),(A('you1')+1,8.5),(A('you2'),7.6),(B('you2')-4,7.6),(A('you3'),12.5),(B('you3')+1.5,13.5)])); az=-.25+.5*float(sst(A('you1')-2,B('you3')+2,t)); el=.30
    return look(D*np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])+[0,-.2,0],(0,-.25,0),(0,1,0),40)
def s_hero(t):
    ts=sub(t); PP=np.stack([heroP(x) for x in ts]); rad,cO,cH,em=style(PP[0],0,(.98,.58)); em[0]=.16; S,C=zip(*[hbonds(p,idx0=0,rmax=2.9,gain=2.2) for p in PP]); n=min(len(s) for s in S)
    pr=dict(STU,focus=float(np.linalg.norm(herocam(t)[:3])),aperture=.05,ptPos=(0,-.4,0),bloom=.35,seed=int(t*FPS),k=.5)
    return render([herocam(x) for x in ts],PP,rad,cO,cH,em,pr,np.stack([s[:n] for s in S]) if n else None,C[0][:n] if n else None,W=W,H=H)
# ---------------------------------------------------------------- gas
def gas():
    def f():
        D=np.load('sim/gas.npy',mmap_mode='r'); k=np.load('sim/gas_kind.npy'); return D,k,smooth(np.asarray(D[:,cfg['gme'],0],float)*10,8)
    return cache('gas',f)
GR=72.
def gf_(t): return cfg['g0']+(t-A('gas1'))*GR
GAS=dict(BASE,nearA=9,nearB=15,fogDens=1/125,fogPow=1.3,bgTop=(.030,.028,.075),bgBot=(.010,.012,.030),bgGlow=(.17,.085,.075),glowDir=(.5,.1,-.8),glowPow=4,lightCol=(2.5,2.1,1.8),skyAmb=(.13,.13,.24),rim=(.16,.14,.30),spec=.8,satur=1.02,shadowR=20)
GC={0:srgb('6a6fb5'),1:srgb('b5524e'),2:OCOL}
def gscene(t,fs,camf,params,trail=1.,light=.6,hit=0):
    D,k,tr=gas(); me=cfg['gme']; L=280.; c=ip(tr,fs[0]); q0=cub(D,fs[0]); sh=-L*np.round((q0[:,0]-c)/L); sh[me]=0; o=np.r_[me,[i for i in range(len(k)) if i!=me]]
    PP=np.stack([zy(cub(D,f)+sh[:,None])[o] for f in fs]); kk=k[o]; n=len(kk); rad=np.where(kk[:,None]==2,[[.95,.6,.6]],[[.98,.98,0]]); cO=np.array([GC[i] for i in kk]); cH=np.where(kk[:,None]==2,HCOL,cO); em=np.where(kk==2,0,.05); cO[0]=YOU_O;cH[0]=YOU_H;em[0]=.25
    cams=[camf(i) for i in range(len(fs))]; S=C=None
    if trail>0:
        kf=np.arange(max(0,int(fs[0]-420),cfg['g0']),int(fs[0]),6)
        if len(kf)>1:
            p=np.concatenate([zy(np.array([ip(tr,x) for x in kf])),[zy(ip(tr,fs[0]))]]); g=.55*trail*np.exp(-(fs[0]-kf)/170.); S=np.repeat(np.concatenate([p[:-1],p[1:]],1)[None],len(fs),0); C=np.concatenate([np.array([1.,.55,.12])[None]*g[:,None],np.full((len(g),1),.16)],1)
    y=PP[0][0,0]; pr=dict(params,ptPos=y,ptCol=PT*light,focusPt=y,seed=int(t*FPS)%997)
    return render(cams,PP,rad,cO,cH,em,pr,S,C,W=W,H=H)
def s_gas(t):
    ts=[t+(i+.5)/6*.5/FPS for i in range(6)] if NS>2 else sub(t); D,k,tr=gas()
    def cam(x):
        o=zy(ip(cache('gtr',lambda:smooth(tr,40)),gf_(x))); d=float(keys(x,[(A('gas1')-1.5,22),(A('gas2')+3,34),(A('gas3'),30),(B('gas3')+1.5,26)])); az=1.1+(x-A('gas1'))*.05; el=.2; return look(o+d*np.array([np.cos(el)*np.sin(az),np.sin(el),np.cos(el)*np.cos(az)]),o,(0,1,0),50)
    return gscene(t,[gf_(x) for x in ts],lambda i:cam(ts[i]),dict(GAS,focus=float(np.linalg.norm(cam(t)[:3]-zy(ip(tr,gf_(t))))),aperture=.10))
# ---------------------------------------------------------------- ice
def ice(): return cache('ice',lambda:(np.load('sim/ice.npy',mmap_mode='r'),np.load('sim/ice_box.npy')))
ICE=dict(BASE,fogDens=1/60,bgTop=(.02,.06,.12),bgBot=(.008,.03,.065),bgGlow=(.10,.19,.27),glowDir=(-.3,.4,-.8),glowPow=3,lightCol=(1.25,1.32,1.42),skyAmb=(.07,.13,.20),gndAmb=(.02,.05,.09),rim=(.14,.30,.42),spec=.8,satur=1.0,shadowR=40)
ICO=srgb('4a93b8'); ICH=srgb('d6e8f0')
def iscene(t,fs,camf,params,me,reach=60,zlo=None,zhi=None,hb=None,hbg=1.,clr=2.4,center=None,light=.5,hcol=(.55,.85,1.1),r=(.88,.56)):
    D,bx=ice(); Lx,Ly=bx[0]*10,bx[1]*10; n=int(bx[4]); q0=cub(D,fs[0]); c=q0[me,0] if center is None else np.asarray(center); T=np.array([Lx,Ly])
    keep=np.ones(len(q0),bool); keep[me]=False
    if zlo is not None: keep&=q0[:,0,2]>zlo
    if zhi is not None: keep&=q0[:,0,2]<zhi
    base=np.where(keep)[0]; ofs=np.zeros((len(base),3)); ofs[:,:2]=-T*np.round((q0[base,0,:2]-c[:2])/T); I=[np.array([me])];O=[np.zeros((1,3))]; k=int(np.ceil(max(reach-Lx/2,0)/Lx))
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            o=ofs+[i*Lx,j*Ly,0]; m=(np.abs(q0[base,0,:2]+o[:,:2]-c[:2]).max(1)<reach)
            if i or j: m&=base<n
            I.append(base[m]);O.append(o[m])
    I=np.concatenate(I);O=np.concatenate(O); PP=np.stack([zy(cub(D,f)[I]+O[:,None]) for f in fs]); P=PP[0]; rad,cO,cH,em=style(P,0,r); cO[1:]=ICO;cH[1:]=ICH; cams=[camf(i) for i in range(len(fs))]
    if clr: rad=clear(rad,P,cams[0],P[0,0],clr)
    S=C=None
    if hb and hbg>.02:
        S,C=zip(*[hbonds(p,idx0=0 if hb[0] else None,near=(p[0,0],hb[1]),gain=hbg,col=(1.,.62,.2) if hb[0] else hcol) for p in PP]); m=max(map(len,S)); C=max(C,key=len); S=np.stack([np.concatenate([s,np.zeros((m-len(s),6))]) for s in S]) if m else None
    y=P[0,0]; return render(cams,PP,rad,cO,cH,em,dict(params,ptPos=y,ptCol=PT*light,focusPt=y,seed=int(t*FPS)%997),S,C if m_ok(S) else None,W=W,H=H)
def m_ok(S): return S is not None and S.shape[1]>0
def itr(me,s=20): return cache(('itr',me,s),lambda:zy(smooth(np.asarray(ice()[0][:,me,0],float)*10,s)))
def gland(x): L=cfg['lands'][0]; return float(np.interp(x,[A('ice2')-.95,L,A('ice3')+2],[60,305,305+42*(A('ice3')+2-L)]))
def s_land(t):
    ts=sub(t); g=gland; me=int(ice()[1][4])
    def cam(x):
        o=ip(itr(me,30),g(x)); y0=ip(itr(me,30),900)[1]; d=float(keys(x,[(A('ice1')-1,34),(A('ice2'),27),(B('ice2'),15),(A('ice3')+1,16)])); az=.5+(x-A('ice1'))*.035; el=.34; tg=np.array([o[0],lerp(o[1],y0,.5),o[2]]); return look(tg+d*np.array([np.cos(el)*np.sin(az),np.sin(el),np.cos(el)*np.cos(az)]),tg,(0,1,0),46)
    return iscene(t,[g(x) for x in ts],lambda i:cam(ts[i]),dict(ICE,focus=float(np.linalg.norm(cam(t)[:3]-ip(itr(me,30),g(t)))),aperture=.10,bgGlow=(.03,.07,.12),bgTop=(.006,.02,.05),fogDens=1/72),me,reach=70,zlo=8,hb=(True,6),hbg=1.9)
def latt(): # a molecule deep inside the crystal
    def f():
        D,bx=ice(); p=np.asarray(D[2000,:int(bx[4]),0])*10; return int(np.argmin(np.linalg.norm(p-[bx[0]*5,bx[1]*5,14.],axis=1)))
    return cache('lt',f)
def s_latt(t,D_=None,out=False):
    ts=sub(t); me=latt(); g=lambda x:1500+(x-A('ice3'))*(34); o=itr(me,60); a,b=A('ice3')-.6,A('ice4')
    K=2.45; d=lambda x:K*float(keys(x,[(a,15),(a+4,20),(b,19),(b+2.5,11),(B('ice4'),10.5),(B('ice4')+1.0,12),(A('out1')+1.6,140)])); el=lambda x:float(keys(x,[(a,.62),(a+4.0,1.5607),(b+.3,1.5607),(b+2.8,1.25),(B('ice4'),1.30),(A('out1')+.8,1.5607)]))
    def cam(x):
        q=ip(o,g(x)); e=el(x); dd=d(x); E=q+dd*np.array([0,np.sin(e),np.cos(e)]); return look(E,q,(0,np.cos(e)+1e-6,-np.sin(e)),20,roll=.10*np.sin((x-a)*.12))
    D0=d(t); z0=float(np.asarray(ice()[0][1500,me,0,2])*10); w=float(sst(60,200,D0))
    return iscene(t,[g(x) for x in ts],lambda i:cam(ts[i]),dict(ICE,focus=D0,aperture=.09*(1-w)+.004,fogDens=1/(D0+13+w*300),fogPow=float(6+D0*.12) if w<1 else 6,shadowR=26),me,reach=float(min(150,24+D0*.42)),zlo=z0-10.,zhi=z0+1.6,hb=(False,min(26,D0*.5)),hbg=1.3*(1-w),clr=0,light=.45*(1-w),r=(.80,.44))
if __name__=='__main__':
    pass
