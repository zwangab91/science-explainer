from eng import *
import spectra,optics,exr,os
UP=(0,0,1)
def cam(loc,to,lens): c=Cam(loc,to,35,UP);c.f=lens/36*1920;return c
def pj(n): d=json.load(open(f'plates/{n}.json'));return cam(d['loc'],d['to'],d['lens'])
_pl={}
def plate(n):
    if n not in _pl: a=np.minimum(exr.load(f'plates/{n}.exr'),30)[::-1];_pl[n]=tex(a.shape[1],a.shape[0],3,'f2',a.astype('f2').tobytes());_pl[n].build_mipmaps();_pl[n].filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR)
    return _pl[n]
PLP=Pass('uniform sampler2D s;uniform vec3 k;uniform vec2 c;uniform float z;void main(){vec2 u=(uv-.5)/z+c;vec2 e=step(vec2(0),u)*step(u,vec2(1));o=vec4(texture(s,u).rgb*k*e.x*e.y,0);}')
def dplate(n,k=1.,z=1.,c=(.5,.5)):
    k=np.broadcast_to(np.asarray(k,float),(3,));ctx.enable(moderngl.BLEND);add();PLP(fb,s=plate(n),k=k,z=float(z),c=c)
def zpt(p,z,c):# plate pixel -> screen pixel
    p=np.asarray(p,float);return np.stack([(p[...,0]/1920-c[0])*z*1920+960,540-((1-p[...,1]/1080)-c[1])*z*1080],-1)
# ---------------- spectra
def _load(f): d=np.load(f);w=d['w']/10;r=np.clip(d['r'],0,1);cs=np.concatenate([[0],np.cumsum(r,dtype='f8')]);return w,cs
SUN,VEG=_load('cache/sun.npz'),_load('cache/vega.npz')
def absn(S,l0,l1,n=1920):
    w,cs=S;e=np.linspace(l0,l1,n+1);x=np.interp(e,w,np.arange(len(w)));C=np.interp(x,np.arange(len(cs)),cs);d=np.diff(x);return np.where(d>1e-6,np.diff(C)/np.maximum(d,1e-6),0)
def cont(S,l0,l1,g=1.8,n=1920):
    l=l0+(np.arange(n)+.5)/n*(l1-l0);return spectra.show(l)*(absn(S,l0,l1,n)**g)[:,None]
LN=dict(H=[(656.28,1.),(486.13,.75),(434.05,.5),(410.17,.35)],
 He=[(388.86,.5),(402.62,.25),(447.15,.55),(471.31,.3),(492.19,.35),(501.57,.55),(587.56,1.),(667.82,.6),(706.52,.45)],
 Na=[(588.995,1.),(589.592,.75)])
_ne=[(5330.78,60),(5341.09,100),(5400.56,200),(5764.42,70),(5852.49,200),(5881.90,100),(5944.83,50),(5975.53,60),(6030.00,100),(6074.34,100),(6096.16,30),(6143.06,100),(6163.59,100),(6217.28,100),(6266.50,100),(6328.16,30),(6334.43,100),(6382.99,100),(6402.25,200),(6506.53,150),(6598.95,100),(6678.28,50),(6929.47,100),(7032.41,100)]
LN['Ne']=[(a/10,(b/200)**.5) for a,b in _ne]
_f=np.load('cache/iron.npz');LN['Fe']=[(a/10,float(b)**.33) for a,b in zip(_f['w'],_f['I'])]
def emis(el,l0,l1,n=1920,wpx=1.5,gain=1.):
    l=l0+(np.arange(n)+.5)/n*(l1-l0);dl=(l1-l0)/n;o=np.zeros((n,3));s=max(wpx*dl,.012)
    for w,I in LN[el]:
        if l0-1<w<l1+1: o+=(np.exp(-.5*((l-w)/s)**2)*I)[:,None]*(spectra.show(w)*.85+.10*spectra.show(w).max())
    return o*gain
SPP=Pass('''uniform sampler2D s;uniform vec4 r;uniform float a,gl,sf;void main(){vec2 p=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y);vec2 u=(p-r.xy)/r.zw;
vec2 d=min(p-r.xy,r.xy+r.zw-p);float m=smoothstep(-sf,sf,min(d.x+sf,d.y));if(m<=0.){o=vec4(0);return;}vec3 c=texture(s,vec2(u.x,.5)).rgb;float v=.93+.07*cos((u.y-.5)*3.);o=vec4(c*v*gl*a*m,a*m);}''')
_st=[tex(1920,1,3,'f4') for _ in range(2)]
def strip(c,x,y,w,h,a=1.,g=.8,sf=1.2):
    if a<=.004: return
    t=_st[0];t.write(np.ascontiguousarray(c if len(c)==1920 else np.stack([np.interp((np.arange(1920)+.5)/1920,(np.arange(len(c))+.5)/len(c),c[:,i]) for i in range(3)],-1)).astype('f4').tobytes());add();SPP(fb,s=t,r=(x,y,w,h),a=float(a),gl=float(g),sf=float(sf))
def lx(l,l0,l1,x=0,w=1920): return x+(l-l0)/(l1-l0)*w
# ---------------- night sky : real stars (Hipparcos, via d3-celestial)
_s=json.load(open('stars.json'));RA=np.radians([q[0] for q in _s]);DE=np.radians([q[1] for q in _s]);MG=np.array([q[2] for q in _s]);BV=np.array([q[3] for q in _s])
SV=np.stack([np.cos(DE)*np.cos(RA),np.cos(DE)*np.sin(RA),np.sin(DE)],-1)
TS=4600*(1/(.92*np.clip(BV,-.35,2)+1.7)+1/(.92*np.clip(BV,-.35,2)+.62))
def bbc(T): l=np.linspace(400,700,31);B=l**-5./(np.exp(1.4388e7/l/np.asarray(T)[...,None])-1);c=np.clip((B@spectra.cmf(l))@spectra.M.T,0,None);return c/c.max(-1,keepdims=True)
SC=bbc(TS);iV=int(np.argmin(np.abs(MG-.03)+10*np.linalg.norm(SV-SV[np.argmin(np.hypot(np.degrees(RA)+80.7653,np.degrees(DE)-38.7837))],axis=1)))
def dirv(ra,de): ra,de=np.radians(ra),np.radians(de);return np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
MWP=Pass('''uniform mat3 R;uniform float foc,wt,hz;uniform vec3 np_,gc;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
float fb_(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.07+3.1;a*=.5;}return s;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540))/foc;vec3 d=normalize(vec3(q,1.)*R);float b=dot(d,np_);float f=fb_(d*7.),g=fb_(d*19.+7.);
float m=exp(-pow(abs(b)/.17,1.7))*(.35+.9*f);float du=smoothstep(.42,.66,fb_(d*9.+20.)+.25*exp(-b*b/.004)-.10);m*=1.-.75*du*exp(-b*b/.012);
vec3 c=vec3(.010,.016,.030)*(1.+.8*(1.-uv.y))+m*mix(vec3(.050,.052,.070),vec3(.085,.066,.055),g)*1.2;
c+=vec3(.05,.045,.05)*exp(-uv.y*3.2)*.6*hz;
float x=uv.x*6.;float r=.060+.055*ns(vec3(x*.6,1.,1.))+.030*ns(vec3(x*2.3,2.,1.))+.010*ns(vec3(x*17.,3.,1.))+.006*ns(vec3(x*60.,5.,1.));r=mix(-1.,r,hz);
float s=smoothstep(r-.0008,r+.0012,uv.y);o=vec4(c*wt*s,0.);}''')
def gal(l,b):
    A=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]]);l,b=np.radians(l),np.radians(b);return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])@A
def sky(ctr,fov,t,w=1.,hz=1.,spec=0.,roll=(0,0,1),vb=1.,off=0.):
    c=Cam((0,0,0),ctr,fov,roll);add();MWP(fb,R=c.R,foc=c.f,wt=float(w),hz=float(hz),np_=gal(0,90),gc=gal(0,0))
    q=SV@c.R.T;v=q[:,2]>.2;xy=np.stack([960+q[:,0]/np.maximum(q[:,2],.01)*c.f,540-q[:,1]/np.maximum(q[:,2],.01)*c.f],-1)
    v&=(np.abs(xy[:,0]-960)<1100)&(np.abs(xy[:,1]-540)<620)
    v&=xy[:,1]<(940 if t<8 else 1080*(1+(1-hz)-hz*.13)) # piece 0 of the film was drawn with the round number
    k=np.where(v)[0];F=10**(-.4*(MG[k]-3.2));tw=1+.22*np.sin(t*7.3+k*1.7)*np.sin(t*4.1+k*2.9)
    zoom=np.sqrt(35/fov);r=np.clip(1.5*F**.24*zoom,1.1,9);I=np.clip(1.1*F**.45*tw,.05,3.2)*w;I[k==iV]*=vb
    if spec<=0:
        dots(xy[k],r*1.6,SC[k]*I[:,None]);b=F>2;dots(xy[k][b],r[b]*7,SC[k][b]*(.05*I[b])[:,None])
    else:
        j=np.argsort(MG[k])[:170];rest=np.setdiff1d(np.arange(len(k)),j);dots(xy[k][rest],r[rest]*1.5,SC[k][rest]*(I[rest]*.7)[:,None])
        for m in j:
            L=spec*(38+34*min(F[m],8)**.4);h_=2.2+2.4*min(F[m],9)**.35;n=64;l=np.linspace(395,690,n+1);cc=spectra.show(l)
            S=VEG if TS[k[m]]>7600 else SUN;ab=absn(S,395,690,n+1)**2.2;pl=1/(l**5*(np.exp(1.4388e7/l/TS[k[m]])-1));pl/=pl.max()
            cc=cc*(ab*(.25+.75*pl))[:,None]*min(I[m],1.5*w)*(.75+.25*spec)*.9
            x=xy[k[m],0]+(np.linspace(-.5,.5,n+1))*L*2.2;y=np.full(n+1,xy[k[m],1]);line(np.stack([x,y],-1),cc,h_)
    return c,xy[iV]
# ---------------- prism overlay
_V,_d,_c=optics.setup();_LS=np.linspace(392,698,90);_FN=optics.fan(_LS,_V,_d,_c);ZA,ZB=2.95,4.3
def quad3(cm,A,B,col): # sheet between polyline A(n,3) z0/z1
    P=np.asarray(A,float);lo=np.concatenate([P,np.full((len(P),1),ZA)],1);hi=np.concatenate([P,np.full((len(P),1),ZB)],1);a,_=cm(lo);b,_=cm(hi);return a,b
def fade_fill(a,b,col,z,c):
    a=zpt(a,z,c);b=zpt(b,z,c);n=len(a);col=np.broadcast_to(col,(n,3));e=.18
    A=a+(b-a)*0;B=a+(b-a)*e;C_=a+(b-a)*(1-e);D=b;z0=np.zeros_like(col)
    fill(A,B,z0,0.) if 0 else None
    def s(p,c_): return np.concatenate([p,c_,np.zeros((n,1)),np.zeros((n,2))],-1)
    raw(_tri(s(A,z0),s(B,col)),0);raw(_tri(s(B,col),s(C_,col)),0);raw(_tri(s(C_,col),s(D,z0)),0)
import eng;_tri=eng._tri
_rg=np.random.default_rng(3);MO=np.stack([_rg.uniform(-30,-3,260),_rg.uniform(-.1,.1,260),_rg.uniform(ZA-.6,ZB+.6,260),_rg.uniform(0,6.28,260)],1)
def prism(t,reach,z=1.,c=(.5,.5),amb=.6,flame=0.,w=1.):
    """reach 0..1 white beam arrives, 1..2 fan spreads"""
    dplate('prism_amb',amb*w,z,c);k=float(np.clip((reach-1.75)/.25,0,1));cm=PRC
    if k>0: dplate('prism_lit',.30*k*w if not flame else np.array([.55,.30,.02])*.10*k*w,z,c)
    x1=-60+(60-3.0)*min(reach,1);n=24;X=np.stack([np.linspace(-60,x1,n),np.zeros(n)],1);a,b=quad3(cm,X,None,None)
    fl=.92+.08*np.sin(np.linspace(0,9,n)-t*.8);wc=np.array([1.,.95,.86]) if not flame else np.array([1.,.55,.04])*.8
    fade_fill(a,b,(wc*.34*w)[None]*fl[:,None],z,c)
    if reach>1:
        u=min(reach-1,1)
        for i,l in enumerate(_LS):
            col=spectra.show(l)
            if flame and not 586<l<592.5: continue
            P=_FN[i];ins=np.linspace(P[1],P[2],4);out=P[2]+(P[3]-P[2])*np.linspace(0,1,16)[:,None]*u
            for Q,g in((ins,.5),(out,1.)):
                a,b=quad3(cm,Q,None,None);s=np.linspace(0,1,len(Q)) if g==1. else np.zeros(len(Q));dn=(1/len(_LS)*(5.2-1.2*s)*(1-.25*s)) if not flame else .13*np.ones(len(Q))
                fade_fill(a,b,col[None]*(dn*g*.62*w)[:,None],z,c)
    m=MO.copy();m[:,0]=-32+(m[:,0]+30+t*.5)%30;m[:,1]+=.08*np.sin(t*.5+m[:,3]);m[:,2]+=.25*np.sin(t*.35+m[:,3]*2);on=(m[:,0]<x1)&(m[:,0]<-3)&(m[:,2]>ZA)&(m[:,2]<ZB)
    if on.any(): p,_=cm(m[on][:,:3]);dots(zpt(p,z,c),2.4*z,wc[None]*(.35+.35*np.sin(t*2+m[on][:,3]*5))[:,None]*w)
PRC=pj('prism')
# ---------------- flame
FLP=Pass('''uniform vec2 b;uniform float px,t,na,wt;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
void main(){vec2 p=(gl_FragCoord.xy-b)/px;float y=p.y;o=vec4(0);if(y<-.2||y>18.||abs(p.x)>5.)return;
float sw=(ns(vec3(0.,y*.35-t*2.6,t*.7))-.5)*.075*y;float x=p.x-sw+(ns(vec3(p.x*1.3,y*.9-t*7.,3.))-.5)*.045*y;
float H=9.6+1.1*(ns(vec3(t*2.2,1.,1.))-.5);float s=clamp(y/H,0.,1.);float w=(.62+1.05*pow(s,.55)*(1.-.35*s))*sqrt(max(1.-pow(s,2.6),0.));
float d=x/max(w,.01);float body=sqrt(max(1.-d*d,0.));float ed=exp(-pow((abs(d)-.86)/.22,2.));float tip=smoothstep(1.,.55,s);
float yc=3.3+.12*sin(t*9.);float cw=.60*(1.-clamp(y/yc,0.,1.));float cone=exp(-pow((abs(x)-cw)/.07,2.))*step(y,yc+.1)*smoothstep(-.1,.2,y);float inc=smoothstep(cw,cw-.1,abs(x))*step(y,yc);
float nz=ns(vec3(p.x*2.,y*.7-t*6.5,5.));
vec3 blue=vec3(.04,.09,.40)*(body*.5+ed*.35)*tip*(1.-.6*s)+vec3(.10,.42,.95)*cone*1.3;
vec3 yel=mix(vec3(1.,.36,.012),vec3(1.,.56,.07),body*body)*(pow(body,1.6)*(.45+1.25*nz)*(1.-.9*inc))*tip*(.35+.8*smoothstep(0.,4.,y));
o=vec4((blue*(1.-.5*na)+yel*na*1.15)*smoothstep(-.15,.15,y)*wt,0.);}''')
BUC=pj('burner')
def burner(t,na,z=1.,c=(.5,.5),amb=.55,grains=(0,0)):
    fl=.94+.06*np.sin(t*21)*np.sin(t*13.3);dplate('burner_amb',amb,z,c);dplate('burner_lit',(np.array([.02,.05,.20])*(1-na)*1.2+np.array([1.,.50,.035])*na*1.25)*fl,z,c)
    b,zz=BUC(np.array([0,0,12.6]));s=zpt(b,z,c);px=BUC.f/zz*z;add();FLP(fb,b=(s[0],1080-s[1]),px=float(px),t=float(t),na=float(na),wt=1.)
    # falling salt : free fall from 30 cm, sparks as it meets the flame
    if grains[1]>grains[0]:
        r=np.random.default_rng(4);n=420;t0=r.uniform(grains[0],grains[1],n);x0=r.normal(0,.55,n);y0=r.normal(0,.5,n);u=t-t0;zc=33-490*u*u*.055-9*u;m=(u>0)&(zc>14+r.uniform(0,6,n));P=np.stack([x0*(1+u*.6),y0,zc],-1)[m]
        if len(P):
            p,_=BUC(P);hot=np.clip((25-P[:,2])/5,0,1)[:,None];dots(zpt(p,z,c),2.2*z+hot[:,0]*2.5,(1-hot)*np.array([.5,.52,.55])+hot*np.array([2.2,1.15,.12]))
        q0=(u>0)&(u<1.2)&~m;P=np.stack([x0*1.3+.3*np.sin(t*3+t0*50),y0,16+(u-.55)*18],-1)[q0]
        if len(P): p,_=BUC(P);a=np.clip(1.15-u[q0],0,1)[:,None];dots(zpt(p,z,c),2.2,a*np.array([2.4,1.2,.12]))
# ---------------- tubes
def lampcol(el):
    c=sum(I**2*np.clip(spectra.cmf(np.array(w))@spectra.M.T,0,None) for w,I in LN[el]);return c/c.max()
TUC=[lampcol(e) for e in('H','He','Ne','Fe')]
def tubes(t,on,z=1.,c=(.5,.5),amb=.5):
    dplate('tubes_amb',amb,z,c)
    for i in range(4):
        if on[i]>0:
            f=on[i]*(1+.04*np.sin(t*50+i));f*= (.7+.3*np.sin(t*37)*np.sin(t*23.)) if i==3 else 1;dplate(f'tubes_{i}',(TUC[i]*.86+.05)*f*1.0,z,c)
# ---------------- staircase(s) : ray-traced boxes, one glowing ball
STP=Pass('''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,wt,br;uniform vec3 bl,bc;uniform vec4 B[24];uniform float D[24];uniform int nb;uniform float gz;uniform vec4 ph;uniform vec3 pc;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
bool hit(vec3 ro,vec3 rd,out float th,out vec3 n){th=1e9;vec3 i=1./rd;for(int k=0;k<nb;k++){vec3 lo=vec3(B[k].x,-D[k],-30.),hi=vec3(B[k].y,D[k],B[k].z);vec3 a=(lo-ro)*i,b=(hi-ro)*i,m=min(a,b),M=max(a,b);float t0=max(m.x,max(m.y,m.z)),t1=min(M.x,min(M.y,M.z));if(t0<t1&&t0>1e-3&&t0<th){th=t0;n=-sign(rd)*step(m.yzx,m)*step(m.zxy,m);}}return th<1e8;}
bool shad(vec3 p,vec3 l,float d){vec3 i=1./l;for(int k=0;k<nb;k++){vec3 lo=vec3(B[k].x,-D[k],-30.),hi=vec3(B[k].y,D[k],B[k].z);vec3 a=(lo-p)*i,b=(hi-p)*i,m=min(a,b),M=max(a,b);float t0=max(m.x,max(m.y,m.z)),t1=min(M.x,min(M.y,M.z));if(t0<t1&&t1>1e-3&&t0<d&&t0>-1e-3)return true;}return false;}
float soft(vec3 p,vec3 L,float rad){float s=0.;for(int i=0;i<4;i++){float a=h3(p*91.)*6.28+float(i)*1.5708;vec3 q=L+vec3(cos(a),sin(a)*.6,sin(a))*rad*(.35+.65*float(i)/3.)-p;float d=length(q);if(!shad(p,q/d,d))s+=.25;}return s;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp,c=vec3(0);float th;vec3 n;
vec3 bg=mix(vec3(.003,.005,.010),vec3(.011,.017,.032),smoothstep(-.5,.5,rd.z+.1));c=bg;
if(hit(ro,rd,th,n)){vec3 p=ro+rd*th+n*.002;float g=ns(p*3.)*.5+ns(p*11.)*.3+ns(p*41.)*.2;vec3 al=vec3(.34,.36,.41)*(.55+.75*g);
 vec3 K=normalize(vec3(-.5,-.6,1.));float kl=max(dot(n,K),0.);if(kl>0.&&shad(p,K,60.))kl=0.;c=al*(kl*vec3(.13,.18,.29)+vec3(.010,.014,.026)*(1.+.7*n.z));
 vec3 l=bl-p;float d=length(l);l/=d;float nl=max(dot(n,l),0.);if(nl>0.&&br>0.){nl*=soft(p,bl,.24);vec3 h=normalize(l-rd);c+=br*bc*(al*nl/(d*d+.12)*1.5+.35*nl*pow(max(dot(n,h),0.),24.)/(d*d+.3));}
 if(ph.w>0.){vec3 l=ph.xyz-p;float d=length(l);c+=ph.w*pc*al*max(dot(n,l/d),0.)/(d*d+.2)*1.2;}
 c*=mix(1.,.0,smoothstep(gz+3.5,gz-7.,p.z)*step(p.z,gz+3.5));c=mix(bg,c,exp(-max(th-14.,0.)*.012));
 float e=1e9;for(int k=0;k<nb;k++)if(abs(p.z-B[k].z)<.02||abs(p.y+D[k])<.02)if(p.x>B[k].x-.01&&p.x<B[k].y+.01)e=min(e,max(abs(p.z-B[k].z),abs(p.y+D[k])));c+=vec3(.30,.42,.62)*exp(-e*e/.0007)*.5;}
if(br>0.){vec3 oc=ro-bl;float b=dot(oc,rd),cc=dot(oc,oc)-.0576,h=b*b-cc;float tb=-b-sqrt(max(h,0.));if(h>0.&&tb<th&&tb>0.){vec3 m=normalize(ro+rd*tb-bl);float f=max(dot(m,-rd),0.);c=bc*(.55+1.9*f*f)*min(br,1.)+vec3(.25)*f*min(br,1.);}
 float dd=length(cross(rd,bl-ro));if(-b<th+.3)c+=bc*br*.045/(dd*dd*9.+.10);}
o=vec4(c*wt*.5,0.);}''')
E13=13.598;EV=1.25
hH=lambda n:EV*E13*(.25-1/n**2)
XS={2:-3.2,3:-1.4,4:.4,5:2.2,6:4.0};SW=.9
HB=[(XS[n]-SW,XS[n]+SW,hH(n),1.5) for n in(2,3,4,5,6)]
def stairs(cm,boxes,ball=None,bc=(1.,.66,.28),br=1.,w=1.,gz=-3.,ph=None,pc=(0,0,0)):
    B=np.zeros((24,4),'f4');D=np.ones(24,'f4')
    for i,b in enumerate(boxes): B[i,:3]=b[:3];D[i]=b[3]
    add();STP.p['B'].write(B.tobytes());STP.p['D'].write(D.tobytes());STP.p['nb']=len(boxes)
    for jx,jy in((-.25,-.25),(.25,.25)): STP(fb,j=(jx,jy),cp=cm.pos,R=cm.R,foc=cm.f,wt=float(w),br=float(br if ball is not None else 0),bl=tuple(ball if ball is not None else (0,0,0)),bc=bc,gz=float(gz),ph=tuple(ph) if ph is not None else (0,0,0,0),pc=tuple(pc))
BZ=.24
def bpos(n): return np.array([XS[n],-.2,hH(n)+BZ])
def hop(a,b,u,h=.5):
    u=float(np.clip(u,0,1));A,B=bpos(a),bpos(b);dn=A[2]>B[2];v=u if dn else 1-u;hi,lo=(A,B) if dn else (B,A);x=min(v*1.18,1.);p=hi+(lo-hi)*x;p[2]=hi[2]-(hi[2]-lo[2])*v**3.2+h*np.sin(np.pi*v)*(1-.35*v);return p
def packet(cm,p,dr,lam,L=1.6,I=1.):
    dr=np.asarray(dr,float);dr/=np.linalg.norm(dr);s=np.linspace(-1,1,200);env=np.exp(-s*s*5);wl=lam/656.3*.36;up=np.cross(dr,cm.R[2]);up/=np.linalg.norm(up)+1e-9
    P=np.asarray(p)[None]+dr[None]*(s*L/2)[:,None]+up[None]*(.17*env*np.sin(2*np.pi*(s*L/2)/wl))[:,None];xy,z=cm(P);col=spectra.show(lam)*2.2*I+.12*I;line(xy,col[None]*(env**.6)[:,None],2.8);line(xy,col[None]*.10*env[:,None],11)
# ---------------- orbital clouds
ORB=Pass('''uniform vec2 c;uniform float px,wt,cut;uniform int n;
float R1(float r){if(n==1)return exp(-r);if(n==2)return (1.-r/2.)*exp(-r/2.)*.3536;return (1.-2.*r/3.+2.*r*r/27.)*exp(-r/3.)*.19245;}
void main(){vec2 p=(gl_FragCoord.xy-c)/px;float r=length(p);float a=0.;o=vec4(0);if(r>30.)return;float u=r*R1(r);float d=u*u;float k=n==1?.136:n==2?.19:.10;
float v=d/k*(n==1?1.:n==2?1.:1.);float ph=R1(r)>0.?1.:0.;vec3 col=mix(vec3(1.,.42,.10),vec3(.12,.55,1.),ph);o=vec4(col*pow(v,.55)*smoothstep(28.,17.,r)*wt*.85+vec3(1.,.9,.75)*exp(-r*r*px*px/22.)*wt*2.,0.);}''')
H1P=Pass('''uniform vec2 c;uniform float px,wt,t;void main(){vec2 p=(gl_FragCoord.xy-c)/px;float r=length(p);/* column density of |psi_1s|^2 */float x=max(2.*r,.02);float K=x*(x<2.?(1./x+x*.5*log(x*.5)*(1.+x*x/8.)+.0386*x-.042*x*x*x-.00284*x*x*x*x*x):sqrt(1.5708/x)*exp(-x)*(1.+.375/x));o=vec4(vec3(.16,.52,1.)*clamp(K,0.,1.4)*.75*wt+vec3(1.,.45,.25)*exp(-r*r*900.)*5.*wt,0.);}''')
# ---------------- Sun disk / limb
SNP=Pass('''uniform vec2 c;uniform float r,t,wt,dark;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r_=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r_+=w.x*w.y*w.z*h3(i+o_);}return r_;}
float fb_(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+1.7;a*=.5;}return s;}
void main(){vec2 p=(gl_FragCoord.xy-c)/r;float d=length(p),th=atan(p.y,p.x);vec3 col=vec3(0);
if(dark<.5){if(d<1.){float mu=sqrt(1.-d*d);vec3 m=vec3(p,mu);float g=fb_(m*46.+vec3(0,0,t*.25)),g2=fb_(m*9.+3.);col=mix(vec3(1.,.86,.62),vec3(1.,.62,.28),1.-mu)*(.45+.62*mu)*(.30+1.30*g)*(.92+.16*g2)*.70;col*=smoothstep(1.,.996,d);}col+=vec3(1.,.75,.45)*.16*exp(-max(d-1.,0.)*7.)*step(1.,d);}
else{float h=d-1.;if(h>0.){vec2 cs=p/d;float st=pow(fb_(vec3(cs*3.2,d*.6)),1.6)*1.7+.30*fb_(vec3(cs*11.,d*1.2+5.));col+=vec3(.80,.88,1.)*.26*pow(d,-6.5)*(.35+st);
 float sp=.0035+.004*ns(vec3(p/d*150.,t*.3));col+=vec3(1.,.09,.15)*1.3*smoothstep(sp+.002,sp-.002,h);
 for(int i=0;i<3;i++){float a0=i==0?.62:i==1?1.02:.33;float ww=i==0?.075:i==1?.03:.04;float hh=i==0?.16:i==1?.065:.055;float x=(th-a0)/ww,y=h/hh;float a=abs(length(vec2(x,y*1.05))-.72);float f=fb_(vec3(x*3.+float(i)*9.,y*3.-t*.12,t*.1));float v=smoothstep(.34*f+.12,.0,a)*step(0.,y)*(.5+1.1*f);v+=smoothstep(.5,.2,abs(x))*smoothstep(1.,.0,y)*.35*f;col+=vec3(1.,.10,.17)*v*.95;}}
 }
o=vec4(col*wt,0.);}''')
def lab(s,x,y,a,sz=30,col=tW,f='im',anc='m',tr=0): text(s,x,y,sz,f,col,a,anc,tr)
exec(open('scenes.py').read())
