import numpy as np,json,os
from eng import *
from numpy import sin,cos,pi
NOI='''uniform sampler2D nz;vec4 N(vec2 p){return texture(nz,p);}
vec3 pal(float x){x=clamp(x,0.,1.);vec3 a=vec3(.020,.075,.26),b=vec3(.055,.24,.50),c=vec3(.42,.235,.25),d=vec3(.98,.40,.10),e=vec3(1.25,.86,.45);
return x<.25?mix(a,b,x*4.):x<.5?mix(b,c,x*4.-1.):x<.75?mix(c,d,x*4.-2.):mix(d,e,x*4.-3.);}
'''
def mip(t): t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
_n=np.load('a/noise.npy');nz=mip(tex(1024,1024,4,'f2',_n.tobytes(),True))
def cube(L,c,dt='f2'):
    n=L[0].shape[0];t=ctx.texture_cube((n,n),c,b''.join(np.ascontiguousarray(a).tobytes() for a in L),dtype=dt,alignment=1);t.filter=(moderngl.LINEAR,)*2;return t
_C={}
def lazy(k,f):
    if k not in _C:_C[k]=f()
    return _C[k]
def cubes():
    import cv2
    mw=cube([np.load(f'a/mw{i}.npy') for i in range(6)],3);ce=cube([np.load(f'a/cell{i}.npy') for i in range(6)],3)
    cm=cube([cv2.imread(f'inputs/cmb/{f}.png',0)[...,None] for f in('px','nx','py','ny','pz','nz')],1,'f1');return mw,ce,cm
AGE0=371771.
tab=np.array([(1.0,17.68,2/3.156e7)]+sorted(json.load(open('tab.json'))));_lt=np.log(tab[:,0])
def sep_(age_s): return float(np.exp(np.interp(np.log(age_s),_lt,np.log(tab[:,1]))))
def rea_(age_s): return float(np.exp(np.interp(np.log(age_s),_lt,np.log(tab[:,2])))) if age_s>1 else 2*age_s/3.156e7
YR=3.15576e7
# ------------------------------------------------------------ plates with depth (reprojected)
PL=Pass(NOI+'''uniform sampler2D ca,za,cb,zb;uniform mat3 RT,RA,RB;uniform vec3 pT,pA,pB;uniform float fT,fA,fB,mixb,two,mode,amt,tm,haze,ga;uniform vec2 sz;uniform float reg;
vec4 smp(sampler2D c,sampler2D z,mat3 R,vec3 P,float f,vec3 d,out float err,out vec3 wp){float iz=texture(z,uv).r;vec2 q=uv;
 for(int i=0;i<9;i++){wp=pT+d/max(iz,1e-5);vec3 v=(wp-P)*R;q=vec2(v.x,-v.y)/-v.z*f/sz+.5;q=clamp(q,.001,.999);iz=mix(iz,1./max(1e-3,dot(P+R*vec3((q.x-.5)*sz.x/f,-(q.y-.5)*sz.y/f,-1.)/max(texture(z,q).r,1e-5)-pT,-RT[2])),.75);}
 wp=pT+d/max(iz,1e-5);vec3 v=(wp-P)*R;float e=abs(1./-v.z-texture(z,q).r)*-v.z;err=e;vec2 b=abs((v.xy*vec2(1,-1))/-v.z*f/sz);err+=8.*smoothstep(.494,.5,max(b.x,b.y));return texture(c,q);}
void main(){vec2 s=(vec2(uv.x,1.-uv.y)-.5)*vec2(1920,1080)/fT;vec3 d=RT*vec3(s.x,-s.y,-1.);float ea,eb;vec3 wa,wb;vec4 a=smp(ca,za,RA,pA,fA,d,ea,wa);vec4 c=a;vec3 w=wa;
 if(two>.5){vec4 b=smp(cb,zb,RB,pB,fB,d,eb,wb);float x=(1.-mixb)*exp(-min(ea*14.,16.)),y=mixb*exp(-min(eb*14.,16.));c=(a*x+b*y)/(x+y);w=mixb<.5?wa:wb;}
 float dist=length(w-pT);if(haze>0.){float k=1.-exp(-pow(dist/haze,1.6));c.rgb=mix(c.rgb,vec3(.028,.022,.026),k);}
 if(mode>.5&&mode<1.5){vec2 id=floor(vec2(w.x/2.3+50.5,w.y/2.3+.5));vec2 m=vec2(w.x,w.y)-(id-vec2(50.,0.))*2.3;float r=length(m);float h=fract(sin(dot(id,vec2(12.98,78.23)))*43758.5);
  float in_=smoothstep(.80,.70,r)*smoothstep(.02,.10,w.z)*step(id.x,99.5)*step(-.5,id.x)*step(id.y,99.5)*step(-.5,id.y);vec3 t=pal(.08+.88*h);float L=dot(c.rgb,vec3(.3,.6,.1));c.rgb=mix(c.rgb,t*(L*2.1+.05),in_*amt);}
 o=vec4(c.rgb*ga,c.a);}''')
def ntex(a,c): h,w=a.shape[:2];return tex(w,h,c,'f2' if a.dtype==np.float16 else 'f4',np.ascontiguousarray(a).tobytes())
_K={}
def plate(n):
    if n not in _K:
        for k in [k for k in _K if k.startswith('hall')][:-2]: _K[k][0].release();_K[k][1].release();del _K[k]
        d=np.load(f'a/{n}.npz');c=d['c'].astype('f2');M=d['M'];h,w=c.shape[:2];_K[n]=(ntex(c,c.shape[2]),ntex(d['z'],1),M[:3,:3],M[:3,3],float(d['f']),(w,h))
    return _K[n]
def lookm(p,q):
    p=np.array(p,float);z=p-np.array(q,float);z/=np.linalg.norm(z);x=np.cross([0,0,1.],z);x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z],1)
class PCam:
    def __init__(s,R,p,f): s.R,s.p,s.f=R,np.array(p,float),f
    def __call__(s,P): v=(np.asarray(P,float)-s.p)@s.R;return 960+v[...,0]/-v[...,2]*s.f,540-v[...,1]/-v[...,2]*s.f,-v[...,2]
def shoot(a,b,mixb,cam,mode=0,amt=0,haze=0,ga=1,t=0,fbo=None):
    A=plate(a);B=plate(b) if b else A;ctx.disable(moderngl.BLEND)
    PL(fbo or fb,ca=A[0],za=A[1],cb=B[0],zb=B[1],nz=nz,RT=cam.R,RA=A[2],RB=B[2],pT=cam.p,pA=A[3],pB=B[3],fT=cam.f,fA=A[4],fB=B[4],sz=A[5],mixb=mixb,two=1. if b else 0.,mode=float(mode),amt=float(amt),haze=float(haze),ga=float(ga),tm=float(t))
def still(n,t,dp=(0,0,0),zoom=1.,pan=(0,0),**k):
    A=plate(n);R=A[2];p=A[3]+R@np.array(dp,float);z=R[:,2]+R[:,0]*pan[0]+R[:,1]*pan[1];z/=np.linalg.norm(z);x=np.cross(R[:,1],z);x/=np.linalg.norm(x);c=PCam(np.stack([x,np.cross(z,x),z],1),p,A[4]*1920/A[5][0]*zoom);shoot(n,None,0,c,**k);return c
def sm5(a,b,x):u=min(max((x-a)/(b-a),0),1);return u*u*u*(u*(6*u-15)+10)
def hpath(t):
    k=sm5(3.6,11.5,t);d=t*.03
    return (1.3-1.5*k+.05*t*(1-k),-4.4-8*k+.10*min(t,5)+d*k,2.05+20*k**1.35),(.1,.2+50*k,.5-.5*k)
from scipy.interpolate import PchipInterpolator
KX=sorted([(t,i) for i,t in enumerate(json.load(open('a/hall_t.json')))]+[(1.2,21),(3.75,22),(4.45,23)]);KX=[k for k in KX if os.path.exists(f'a/hall_{k[1]:02d}.npz')];KT=[k[0] for k in KX]
TAU=PchipInterpolator([0,3,5.7,9.7,14.6],[0.1,2.5,4.5,9.7,14.55]) # film time -> crane time
def hall(t,raw=False,**k):
    t=min(max(t if raw else float(TAU(t)),0),KT[-1]);i=min(max(np.searchsorted(KT,t,'right')-1,0),len(KT)-2);p,q_=hpath(t);c=PCam(lookm(p,q_),p,1920*40/36*1.05)
    shoot(f'hall_{KX[i][1]:02d}',f'hall_{KX[i+1][1]:02d}',float((t-KT[i])/(KT[i+1]-KT[i])),c,haze=120,ga=.86,**k);return c
# ------------------------------------------------------------ the lake and the sky
stars=np.load('a/stars.npy');starT=tex(W,H);starF=ctx.framebuffer([starT])
# galactic -> film frame, as in milkyway.py, and equatorial -> galactic (J2000)
_rx=lambda ax,a:np.array({'x':[[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]],'y':[[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]],'z':[[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]]}[ax])
GAL=_rx('y',np.radians(42))@_rx('x',np.radians(14))@_rx('z',np.radians(58))@np.array([[0,-1,0],[0,0,1],[-1,0,0]],float)
EQG=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
# film direction -> direction in the Planck cube map, which is stored mirror-reversed: galactic (x,y,z) sits at (x,-z,-y)
CMB=np.array([[1,0,0],[0,0,-1],[0,-1,0]],float)@GAL.T
def pole_sky(az): # turns the star field to the South Pole: south celestial pole overhead, centre of the galaxy at azimuth az
    up=GAL@EQG@np.array([0,0,-1.]);g=GAL@np.array([1.,0,0]);h=g-up*(g@up);h/=np.linalg.norm(h);a=np.radians(az);H=np.array([sin(a),0,-cos(a)]);U=np.array([0,1.,0])
    return np.outer(U,up)+np.outer(H,h)+np.outer(np.cross(U,H),np.cross(up,h))
SKY=Pass(NOI+'''uniform mat3 CMB;uniform vec3 up;uniform samplerCube mw,ce,cm;uniform sampler2D st;uniform mat3 R;uniform float f,tm,glow,con,mos,tint,nite,land,spread,ring,cells,tex_;uniform vec3 T;
float rid(float a,float s,float o){float q=a*s;return N(vec2(q*.012+o,o*3.1)).x*.55+N(vec2(q*.027+o,.37+o)).y*.30-abs(N(vec2(q*.055,o+.7)).z)*.20-abs(N(vec2(q*.13,o+.2)).w)*.085+N(vec2(q*.33,o+.9)).x*.022+N(vec2(q*.9,o+.6)).y*.007;}
vec3 sky(vec3 d,vec2 suv,float blur){vec3 n=textureLod(mw,d,0.).rgb*1.5+texture(st,suv).rgb*(1.-blur*.6);n+=vec3(.004,.007,.014)+vec3(.006,.012,.022)*exp(-abs(dot(d,up))*5.);
 float v=(texture(cm,CMB*d).r-.5)*con*tex_;vec3 g=pal(.60-.09*min(con,1.)+v)*(.52-.06*min(con,1.));vec3 ce_=texture(ce,d).rgb;float ang=degrees(acos(clamp(dot(d,T),-1.,1.)));float on=smoothstep(spread,spread-3.,ang)*cells;
 vec3 tt=pal(.06+.9*fract(ce_.r+0.))*.62;g=mix(g,tt,mos*on);g*=1.-.55*on*smoothstep(.10,.0,ce_.b-.02)*.8;g+=vec3(1.,.9,.7)*.20*on*smoothstep(.16,.04,ce_.b);
 float rr=abs(ang-1.158);g+=vec3(1.,.95,.8)*ring*(1.3*smoothstep(.055,.02,rr)+.16*step(ang,1.158));
 return mix(n*nite,g,glow);}
void main(){vec2 s=(uv-.5)*vec2(1920,1080)/f;vec3 d=normalize(R*vec3(s.x,s.y,-1.));vec3 c;
 if(land<.5){c=sky(d,uv,0.);o=vec4(c,1);return;}
 float az=atan(d.x,-d.z),el=atan(d.y/length(d.xz));float px=1.2/f;
 vec3 hz=mix(vec3(.012,.020,.036)*nite,pal(.6)*.30,glow);
 float h1=.070+.045*rid(az,8.,.13),h2=.040+.030*rid(az,14.,.41),h3=.014+.012*rid(az,26.,.77);h1=max(h1,.006);h2=max(h2,.004);h3=max(h3,.0025);
 float e=abs(el);bool wat=el<0.;float dist=wat?1.6/max(-el,.002):0.;vec3 dd=d;vec2 su=uv;
 if(wat){vec2 g=vec2(az*dist*.35,dist*.9);float w=(N(g*.23+vec2(0,tm*.010)).x+.6*N(g*.61+vec2(tm*.013,0)).y)*.0055*smoothstep(260.,8.,dist);e=abs(el+w*(1.+0.*e));dd=normalize(vec3(d.x,abs(d.y)+w,d.z));
  // where the mirrored direction falls on screen
  vec3 v=dd*R;su=vec2(v.x,v.y)/-v.z*f/vec2(1920,1080)+.5;}
 c=sky(dd,clamp(su,0.,1.),wat?.35:0.);
 vec3 a1=mix(hz*.62,vec3(.010,.014,.024)*mix(1.,2.2,glow),.45),a2=mix(hz*.30,vec3(.006,.009,.015)*mix(1.,1.6,glow),.6),a3=vec3(.0035,.005,.008);
 a1+=hz*.35*exp(-e*60.);a2+=hz*.30*exp(-e*90.);
 a1*=1.+.10*N(vec2(az*1.1-e*1.2,e*1.4)).x;
 c=mix(a1,c,smoothstep(h1-px,h1+px,e));c=mix(a2,c,smoothstep(h2-px,h2+px,e));c=mix(a3,c,smoothstep(h3-px,h3+px,e));
 if(wat){float fr=.45+.55*exp(el*7.);c=c*fr*vec3(.80,.88,.96)+vec3(.0015,.003,.006);c+=hz*.25*exp(-abs(el)*260.);}
 o=vec4(c,1);}''')
def yaw(y,p):
    y,p=np.radians(y),np.radians(p);f=np.array([sin(y)*cos(p),sin(p),-cos(y)*cos(p)]);x=np.cross(f,[0,1,0]);x/=np.linalg.norm(x);return np.stack([x,np.cross(x,f),-f],1)
def sky(t,y,p,hf,glow=0,con=1e-4,mos=0,nite=1,land=1,T=(0,0,-1),spread=-10,ring=0,cells=0,tex_=1.,fbo=None,Q=None):
    R=yaw(y,p);R=R if Q is None else Q.T@R;f=960/np.tan(np.radians(hf/2));mw,ce,cm=lazy('cubes',cubes);starF.clear()
    if glow<.999 and nite>0:
        v=stars[:,:3]@R;z=-v[:,2];ok=z>.2;X=960+v[ok,0]/z[ok]*f;Y=540-v[ok,1]/z[ok]*f;c=stars[ok,3:];k=(abs(X-960)<980)&(abs(Y-540)<560);X,Y,c=X[k],Y[k],c[k];L=c.mean(1);tw=1+.16*sin(t*6+np.arange(len(X))*2.3)
        s=np.clip(1.4+1.5*L**.4,1.4,5.5);starF.use();add();dots(np.stack([X,Y],1),s,(c/(L[:,None]+1e-6)*.5+.5)*(np.minimum(L**.75*1.5,5)*tw)[:,None]);ctx.disable(moderngl.BLEND)
    SKY(fbo or fb,CMB=CMB,up=(0,1,0) if Q is None else tuple(Q.T@np.array([0,1.,0])),nz=nz,mw=mw,ce=ce,cm=cm,st=starT,R=R,f=f,tm=float(t),glow=float(glow),con=float(con),mos=float(mos),nite=float(nite),land=float(land),T=T,spread=float(spread),ring=float(ring),cells=float(cells),tex_=float(tex_));return R,f
def proj(R,f,d): v=np.asarray(d,float)@R;return 960+v[...,0]/-v[...,2]*f,540-v[...,1]/-v[...,2]*f
def dirn(y,p): return -yaw(y,p)[:,2]
# textured quad (hand)
IQ=Pass('uniform sampler2D s;uniform vec4 r;uniform vec3 ti;uniform float a;void main(){vec2 p=vec2(uv.x*1920.,(1.-uv.y)*1080.);vec2 q=(p-r.xy)/r.zw;vec4 c=(q.x<0.||q.y<0.||q.x>1.||q.y>1.)?vec4(0):texture(s,q);o=vec4(c.rgb*ti,c.a)*a;}')
def hand(x,y,size,tip,ti=(1,1,1),a=1.):
    s=lazy('hand',lambda:mip(ntex(np.load('a/hand.npy'),4)));add();IQ(fb,s=s,r=(x-tip[0]*size,y-tip[1]*size,size,size),ti=ti,a=float(a));ctx.disable(moderngl.BLEND)
# ------------------------------------------------------------ map of space, to scale
MAP=Pass(NOI+'''uniform float W,ra,rb,tm,hot,on_b,cxy,lock,uni;uniform vec2 A,B,C;uniform float lit;
float fl(vec2 w){float s=0.,l=log2(W*.09);float k0=floor(l),fr=l-k0;for(int i=0;i<6;i++){float k=k0+float(i)-1.;float wt=(i==0?1.-fr:i==5?fr:1.);s+=wt*N(w*exp2(-k)*.06+k*.37+vec2(tm*.0010,0)).x;}return s*.34;}
vec3 bub(vec2 w,vec2 c,float r){float d=length(w-c),px=W/1920.;float x=d/max(r,1e-9);float R=max(r,px*2.);vec3 k=vec3(0);
 float in_=smoothstep(r+px,r-px,d);float z=sqrt(max(1.-x*x,0.));k+=vec3(.10,.42,.75)*in_*(.10+.55*pow(1.-z,2.2));k+=vec3(.35,.8,1.2)*1.5*exp(-pow((d-R)/(px*2.2),2.));k+=vec3(.12,.45,.8)*.30*exp(-abs(d-R)/(R*.10+px*3.))*.6;
 k+=vec3(1.3,1.5,1.7)*2.2*exp(-pow(d/(px*4.2),2.));k+=vec3(.3,.7,1.)*.5*exp(-d/(px*16.));return k;}
void main(){vec2 w=C+(uv-.5)*vec2(W,W*.5625);float n=fl(w-lock*C);vec3 g=mix(vec3(.050,.022,.012),vec3(.24,.085,.024),clamp(.42+.34*n,0.,1.4))*hot;g*=1.-.5*pow(length((uv-.5)*vec2(1.2,1.)),2.);vec3 c=g;
 c+=bub(w,A,ra)*lit;c+=bub(w,B,rb)*on_b;o=vec4(c,1);}''')
# ------------------------------------------------------------ the stretching sheet
GX,GY=520,380
_u=np.linspace(-1,1,GX);_v=np.linspace(0,1,GY);_g=np.stack(np.meshgrid(_u,_v),-1).reshape(-1,2).astype('f4')
_i=(np.arange(GY-1)[:,None]*GX+np.arange(GX-1)[None]).ravel();_ix=np.stack([_i,_i+1,_i+GX,_i+1,_i+GX+1,_i+GX],1).astype('i4').ravel()
HF='''uniform float S,r0,inn,n,q,lum,tm,big;uniform vec2 pc;
float lumps(vec2 x){return .66*N(x*.0155+.13).x+.24*N(x*.034+.41).y+.05*N(x*.085+.7).z;}
float qr(vec2 p){float s=0.,b=floor(n),fr=n-b;for(int i=0;i<6;i++){float a=(i==0?smoothstep(0.,1.,fr):1.)*(i==5?1.-fr:1.);vec2 of=vec2(fract((b-float(i))*.618),fract((b-float(i))*.383));s+=a*N(p*exp2(-(fr+float(i)))*.10+of).x;}return s*.42;}
float hh(vec2 p){vec2 x=p/S;float m=smoothstep(r0*.85,r0*1.7,length(x-pc));float a=lumps(x)*lum;float b=(.36*N(x*.036+.2).x+.10*N(x*.08+.5).y)*inn;return mix(b,a,m)*big+qr(p)*q;}
'''
SH=ctx.program(vertex_shader='#version 330\nin vec2 g;out vec2 P;out vec3 X;'+NOI+HF+'''uniform vec3 eye;uniform mat3 R;uniform float f,near,far,wid,ax,hs;
void main(){float d=near*pow(far/near,g.y);float x=g.x*((d+eye.y*.9)*wid+1.);vec3 fw=-R[2];vec2 F=normalize(fw.xz),Q=vec2(-F.y,F.x);P=eye.xz+F*(d-1.5)+Q*x;float h=hh(P)*hs;X=vec3(P.x,h,P.y);vec3 v=(X-eye)*R;gl_Position=vec4(v.x*f/960.,v.y*f/540.,(-v.z-.05)*1.0001-.05,-v.z);}''',
fragment_shader='#version 330\nin vec2 P;in vec3 X;out vec4 o;'+NOI+HF+'''uniform vec3 eye;uniform float hs,ga,gfix,rr,ron,fog,glow;uniform vec2 pa;
float ln(vec2 g,float w){vec2 a=abs(fract(g-.5)-.5),d=fwidth(g);vec2 l=smoothstep(d*(w+.7),d*w,a)*clamp(.42/d-.2,0.,1.);return max(l.x,l.y);}
void main(){float L=length(X-eye);float e=max(.012,L*.0022);float h=hh(P),hx=hh(P+vec2(e,0)),hz=hh(P+vec2(0,e));vec3 n=normalize(vec3(-(hx-h)/e*hs,1.,-(hz-h)/e*hs));vec3 v=normalize(eye-X);
 float T=.60+.30*h;vec3 c=pal(T);vec3 l1=normalize(vec3(-.65,.42,-.55)),l2=normalize(vec3(.8,.35,.2));float df=max(dot(n,l1),0.);float s1=pow(max(dot(n,normalize(l1+v)),0.),60.),s2=pow(max(dot(n,normalize(l2+v)),0.),28.);
 vec3 k=c*(.07+.80*df*smoothstep(-1.6,1.2,h))+c*glow*.5+vec3(1.,.85,.65)*s1*.35+vec3(.35,.55,1.)*s2*.14+vec3(.25,.4,.7)*pow(1.-max(dot(n,v),0.),5.)*.35;
 vec2 g=P/S;float fr=fract(n_());float a=0.;
 if(gfix>.5)a=ln(g*2.,.9);else{float b=log2(S);float f0=fract(b);a=max(ln(P*exp2(-f0)*1.0,.8)*1.,ln(P*exp2(1.-f0),.6)*smoothstep(.2,1.,f0));}
 k+=vec3(.95,.95,1.)*a*ga*exp(-L*.045);
 float D=length(P-pa);float w=fwidth(D);k+=ron*(vec3(.35,.8,1.25)*1.3*smoothstep(w*3.2,w*1.2,abs(D-rr))+vec3(.12,.42,.75)*.16*smoothstep(rr,rr*.2,D)*0.+vec3(.12,.42,.75)*.20*step(D,rr));
 vec3 F=vec3(.012,.018,.036);k=mix(F,k,exp(-pow(L/fog,1.5)));o=vec4(k,1);}'''.replace('fract(n_())','0.'))
_vb=ctx.buffer(_g.tobytes());_ib=ctx.buffer(_ix.tobytes());SV=ctx.vertex_array(SH,[(_vb,'2f','g')],_ib)
def Rl(e,tg): e=np.array(e,float);z=e-np.array(tg,float);z/=np.linalg.norm(z);x=np.cross([0,1.,0],z);x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z],1)
def sheet(eye,tg,f,S=1.,n=0.,r0=1.,pc=(0,0),inn=0.,q=0.,lum=1.,big=1.,ga=.0,gfix=0,pa=(0,0),rr=1.,ron=0.,fog=26.,hs=.85,glow=.10,far=90.,near=1.2,t=0.):
    R=Rl(eye,tg);fb.use();fb.clear(.012,.018,.036,1);ctx.enable(moderngl.DEPTH_TEST);ctx.disable(moderngl.BLEND);nz.use(0)
    for k,v in dict(nz=0,S=S,r0=r0,inn=inn,n=n,q=q,lum=lum,tm=t,big=big,pc=pc,eye=tuple(eye),R=tuple(R.T.ravel()),f=f,near=near,far=far,wid=1100/f,hs=hs,ga=ga,gfix=gfix,rr=rr,ron=ron,fog=fog,glow=glow,pa=pa).items():
        if k in SH:SH[k]=v
    SV.render(moderngl.TRIANGLES);ctx.disable(moderngl.DEPTH_TEST);c=PCam(R,eye,f)
    return c
def pin(c,x,z,h,col,a=1.,s=1.,lab=None):
    X,Y,d=c((x,h,z));X1,Y1,_=c((x,h+.42*s,z))
    if d<.2:return X,Y
    u=c.f/d;add();line(np.array([[X,Y],[X1,Y1]]),np.array(col)*.9*a,max(1.2,.012*s*u),a*.8);dots([[X1,Y1]],.34*s*u,np.array(col)*.55*a);dots([[X1,Y1]],.085*s*u,np.array(col)*1.2*a+.5*a,3,a);ctx.disable(moderngl.BLEND);return X1,Y1
def clear(c=(0,0,0)): fb.use();fb.clear(*c,1)
def lab(s,x,y,a,sz=30,col=tW,f='im',anc='m',tr=0): text(s,x,y,sz,f,col,a,anc,tr)
def cap(s,a,y=1022):
    for k in range(3 if a>.02 else 0): text(s,960,y,26,'im',(0,0,0),a*.8,'m')
    text(s,960,y,26,'im',(.95,.96,.98),a,'m')
def fmt(v): # light-years
    return f'{v/1e6:.0f} million light-years' if v>=1e7 else f'{v/1e6:.1f} million light-years' if v>=1e6 else f'{round(v,-int(np.floor(np.log10(v)))+1):,.0f} light-years' if v>=2 else None
def fage(s):
    y_=s/YR;s=s*(1+.0222*float(ss(3.3e5,3.7e5,y_))) # 372,000 years is usually rounded to 380,000, as the voice says
    y=s/YR
    if y>=1: return f'{round(y,-int(np.floor(np.log10(y)))+1):,.0f} years' if y>=10 else f'{y:.0f} year'+('s' if y>=1.5 else '')
    if s>=86400*2:return f'{s/86400:.0f} days'
    if s>=7200:return f'{s/3600:.0f} hours'
    if s>=120:return f'{s/60:.0f} minutes'
    return f'{s:.0f} second'+('' if round(s)==1 else 's')
def freach(s_ly): 
    ls=s_ly*YR
    if s_ly>=1: return fmt(max(s_ly,2)) if s_ly>=2 else '1 light-year'
    if ls>=86400*2:return f'{ls/86400:.0f} light-days'
    if ls>=7200:return f'{ls/3600:.0f} light-hours'
    if ls>=120:return f'{ls/60:.0f} light-minutes'
    return f'{ls:.0f} light-seconds'
exec(open('scenes.py').read())
