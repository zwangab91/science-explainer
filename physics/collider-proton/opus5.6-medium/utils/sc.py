# shader scenes
from eng import *
from PIL import Image
rng=np.random.default_rng(4)
# periodic 3-D noise
def noise3(n=64,b=1.7):
    k=np.fft.fftfreq(n)*n;K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2);A=np.where((K>1)&(K<22),np.maximum(K,1)**(-b),0)
    v=np.fft.ifftn(np.fft.fftn(rng.standard_normal((n,)*3))*A).real;return (v/v.std()).astype('f4')
NZ=ctx.texture3d((64,64,64),2,np.stack([noise3(),noise3()],-1).astype('f2').tobytes(),dtype='f2');NZ.filter=(moderngl.LINEAR,)*2
earth=Image.open('../npm/package/example/img/earth-blue-marble.jpg').convert('RGB').resize((2048,1024));ET=ctx.texture(earth.size,3,earth.tobytes());ET.filter=(moderngl.LINEAR,)*2
CAMG='uniform vec3 cp;uniform mat3 cr;uniform float cf;vec3 rd(){vec2 q=(uv-.5)*vec2(1920,1080);return normalize(cr[0]*q.x+cr[1]*q.y+cr[2]*cf);}\n'
def cu(c): return dict(cp=c.pos,cr=c.R.T,cf=float(c.f))
blit=Pass('uniform sampler2D s;uniform float g;void main(){o=vec4(texture(s,uv).rgb*g,0);}')
# ---- volumetric proton: k = thickness/width of the fast part, kh = same for the slow-gluon haze
VP=tex(W//2,H//2);vfb=ctx.framebuffer([VP])
vol=Pass(CAMG+'''uniform sampler3D nz;uniform float k,kh,T,g,hz_,qk,sd;uniform vec3 c0,tint;uniform mat3 rot;
vec3 march(vec3 O,vec3 D,float kk,int N,int mode){O.z/=kk;D.z/=kk;float a=dot(D,D),b=dot(O,D),c=dot(O,O)-1.7,h=b*b-a*c;if(h<0.)return vec3(0);h=sqrt(h);float s0=max((-b-h)/a,0.),s1=(-b+h)/a;if(s1<=s0)return vec3(0);
 float ds=(s1-s0)/float(N);float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5);vec3 A=vec3(0);
 for(int i=0;i<N;i++){vec3 p=O+D*(s0+ds*(float(i)+j));float r2=dot(p,p);vec3 w=texture(nz,p*.23+vec3(0,0,T*.05)+sd).rgr*.10;
  if(mode==0){vec2 n=texture(nz,p*.42+w+vec3(T*.11,-T*.07,T*.05)+sd).rg;float f=pow(1./(1.+7.*abs(n.x+.35*n.y)),3.)*2.6+.10;float e=exp(-r2*2.6);A+=e*f*mix(tint,vec3(1.),.35*f*e);}
  else {float n=texture(nz,p*.3+w-vec3(T*.05)+sd).g;A+=exp(-r2*2.0)*(1.+.45*n)*tint;}}
 return A*ds;}
void main(){vec3 O=(cp-c0)*rot,D=rd()*rot;vec3 a=march(O,D,k,34,0)*g*pow(k,-.72);if(hz_>0.)a+=march(O,D,kh,16,1)*hz_*g;
 vec3 QC[3]=vec3[3](vec3(1.,.16,.12),vec3(.15,1.,.25),vec3(.2,.4,1.));
 for(int i=0;i<3;i++){float ph=float(i)*2.0944+sd*3.;vec3 q=.42*vec3(cos(ph+T*.9+.5*sin(T*.7+ph)),sin(ph+T*.9+.4*cos(T*1.1+ph)),.8*sin(T*1.3+ph*2.));vec3 o2=O,d2=D;o2.z/=k;d2.z/=k;o2-=q;float L=length(d2);d2/=L;float b2=dot(o2,o2)-pow(dot(o2,d2),2.);float z=-dot(o2,d2);if(z>0.){a+=qk*g*pow(k,-.72)/L*(QC[i]*exp(-b2/.018)*2.2+vec3(1)*exp(-b2/.003)*3.);}}
 o=vec4(a,0);}''')
def proton(cam,k=1.,kh=None,T=0.,g=1.,haze=0.,qk=1.,tint=(1.,.42,.10),pos=(0,0,0),rot=np.eye(3),sd=0.):
    ctx.disable(moderngl.BLEND)
    vol(vfb,nz=NZ,k=float(k),kh=float(kh or k),T=float(T),g=float(g),hz_=float(haze),qk=float(qk),sd=float(sd),c0=pos,tint=tint,rot=np.asarray(rot).T,**cu(cam));fb.use();add();blit(fb,s=VP,g=1.)
# ---- ball in exact special relativity. mode seen: the light that arrives together; measured: one instant. c=1, moves along +x (world), radius 1
ball=Pass(CAMG+'''uniform sampler2D et;uniform float be,seen,t,g,tx,grid,yaw;uniform vec3 c0,tint;
void main(){vec3 d=rd();float ga=1./sqrt(1.-be*be);vec3 O=cp-c0,D=d;O.x=ga*(O.x-be*t);D.x=ga*(D.x+be*seen);
 float a=dot(D,D),b=dot(O,D),c=dot(O,O)-1.,h=b*b-a*c;float fh=fwidth(h);if(h<0.){o=vec4(0);return;}float s=(-b-sqrt(h))/a;if(s<0.){o=vec4(0);return;}
 vec3 n=O+D*s;vec3 v=normalize(-D);float mu=max(dot(n,v),0.);float cy=cos(yaw),sy=sin(yaw);vec3 m=vec3(cy*n.x+sy*n.z,n.y,-sy*n.x+cy*n.z);
 float lon=atan(m.z,m.x),lat=asin(clamp(m.y,-1.,1.));vec3 col;
 float px=2.2/cf*length(cp-c0)/max(mu,.12);
 if(tx>.5){vec3 e=texture(et,vec2(.5-lon/6.2832,lat/3.14159+.5)).rgb;col=pow(e,vec3(2.2))*(.12+1.7*max(dot(n,normalize(vec3(-.45,.35,.82))),0.))+vec3(.1,.3,.8)*pow(1.-mu,3.)*.6;}
 else{float st=.2618;float f1=abs(fract(lat/st+.5)-.5)*st,f2=abs(fract(lon/st+.5)-.5)*st*cos(lat);float l=max(1.-smoothstep(px*.5,px*1.6,f1),(1.-smoothstep(px*.5,px*1.6,f2))*step(.12,cos(lat)));
  vec3 base=m.x>0.?tint:tint.bgr*vec3(.55,.8,.9);col=base*(.10+.5*mu)+l*grid*(base*.9+.25);col+=base*pow(1.-mu,3.)*.5;}
 float ed=clamp(h/max(fh*1.4,1e-6),0.,1.);o=vec4(col*g*ed,ed);}''')
def rball(cam,be=0.,seen=1,t=0.,g=1.,tx=0,grid=1.,pos=(0,0,0),tint=(1.,.40,.08),yaw=0.,rect=None):
    fb.use();add()
    if rect: ctx.scissor=rect
    ball(fb,et=ET,be=float(be),seen=float(seen),t=float(t),g=float(g),tx=float(tx),grid=float(grid),c0=pos,tint=tint,yaw=float(yaw),**cu(cam));ctx.scissor=None;fb.scissor=None
# ---- blackbody colour x visible luminance (linear sRGB), relative to 5772 K
def planck_rgb():
    lam=np.arange(380,781,5)*1e-9;T=np.logspace(2.5,6,512)[:,None]
    g=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2);l=lam*1e9
    X=1.056*g(l,599.8,.0264,.0323)+.362*g(l,442,.0624,.0374)-.065*g(l,501.1,.049,.0382);Y=.821*g(l,568.8,.0213,.0247)+.286*g(l,530.9,.0613,.0322);Z=1.217*g(l,437,.0845,.0278)+.681*g(l,459,.0385,.0725)
    B=1/lam**5/np.expm1(np.minimum(.0143877769/lam/T,600));xyz=np.stack([(B*c).sum(1) for c in(X,Y,Z)],1);i=np.argmin(abs(T[:,0]-5772));xyz/=np.interp(np.log(5772),np.log(T[:,0]),xyz[:,1])
    M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.204,1.057]]);return T[:,0],xyz[:,1],np.maximum(xyz@M.T,0)
bT,bY,bR=planck_rgb()
_c=bR/(bR.max(1,keepdims=True)+1e-30);_b=np.concatenate([_c,np.log10(bY+1e-12)[:,None]],1).astype('f4')
BB=ctx.texture((512,1),4,_b.tobytes(),dtype='f4');BB.filter=(moderngl.LINEAR,)*2
# ---- the beam pipe as seen at Lorentz factor ga: each view direction is aberrated back to the lab and traced
pipe=Pass(CAMG+'''uniform sampler2D bb;uniform float bes,lg,z0,T0,fc,mag,lr,line;uniform vec2 lc;
vec3 sky(float th,float ph,float mg){th/=mg;float ga=pow(10.,lg);float be=sqrt(max(1.-1./(ga*ga),0.));float D0=ga*(1.+be);
 float tl=2.*atan(tan(min(th,3.14159)*.5)*D0);float D=ga*(1.+be*cos(tl));  // lab direction, blueshift factor
 vec2 e=vec2(cos(ph),sin(ph));float st=sin(tl),ct=cos(tl);
 float s=1e9;float hit=0.;s=.023/max(st,1e-7);float y=e.y*st*s;if(abs(y)>.0184){s=.0184/max(abs(e.y)*st,1e-7);hit=1.;}
 vec2 p=e*st*s;float z=ct*s+z0;float fw=max(fwidth(z),1e-6);
 float r=0.;float w=.0016;float zz=abs(fract(z/.05+.5)-.5)*.05;r=smoothstep(w+fw,w,zz)*clamp(.05/(fw*3.),0.,1.);
 float sl=0.;if(hit>.5){float row=abs(abs(p.x)-.0065);float q=abs(fract(z/.016+(p.x>0.?.5:0.))-.5)*.016;sl=smoothstep(.0012,.0008,row)*smoothstep(.0044+fw,.0040,q)*clamp(.016/(fw*2.),0.,1.);}
 float a1=abs(fract(atan(p.y,p.x)/.5236+.5)-.5)*.5236;float al=smoothstep(.016,.008,a1);
 float str=.30+.75*r+.18*al-.24*sl;
 float shade=str*str*(.10+.9*exp(-s*3.)+.35*exp(-s*22.));float dk=smoothstep(-.32,.10,log(D)/2.302585);vec3 c=fc*dk*shade*vec3(.07,.20,.62);
 float T=T0*D;vec4 b=texture(bb,vec2((log(T)/2.302585-2.5)/3.5*(511./512.)+.5/512.,.5));float L=T<320.?0.:pow(pow(10.,b.a),.42);
 float bs=abs(tl-1.5708);float bw=max(fwidth(tl)*1.7,.012);vec3 bd=vec3(1.,.45,.08)*smoothstep(bw,bw*.4,bs)*bes;float ln=mix(1.,.35+.9*r+.25*al-.2*sl,line);c+=b.rgb*min(L*2.2,14.)*ln*mix(1.,.085*pow(D/14494.,.55)*1.4,line);return c+bd;}
void main(){vec3 d=rd();float th=acos(clamp(d.z*-1.,-1.,1.)),ph=atan(d.y,d.x);vec3 c=sky(th,ph,1.);
 if(lr>0.){vec2 q=(uv-.5)*vec2(1920,1080)-lc;float r=length(q);if(r<lr){vec2 a=q/cf;c=sky(length(a),atan(q.y,q.x),mag);}c+=vec3(.5,.7,1.)*smoothstep(2.2,.6,abs(r-lr))*.7;}
 o=vec4(c,1);}''')
# ---- terrain around Geneva
Z=np.load('cache/terr.npz');hh=Z['h'];mpp=float(Z['mpp']);tcx=Z['c'];SK=1
hs=hh[::SK,::SK];ny,nx=hs.shape;km=mpp*SK/1000
gx,gy=np.meshgrid((np.arange(nx)*SK-tcx[0])*mpp/1000,-(np.arange(ny)*SK-tcx[1])*mpp/1000)
dy,dx=np.gradient(hs/1000,km);nrm=np.stack([-dx,dy,np.ones_like(dx)],-1);nrm/=np.linalg.norm(nrm,axis=-1,keepdims=True)
lake=((np.abs(hs-np.median(hs[(hs>370)&(hs<374)]))<.8)&(np.hypot(dx,dy)<.004)).astype('f4')
from scipy.ndimage import median_filter,gaussian_filter
lake=gaussian_filter(median_filter(lake,5),.8)
vv=np.concatenate([np.stack([gx,gy,hs/1000*1.6],-1),nrm,lake[...,None]],-1).astype('f4')
ii=np.arange(nx*ny).reshape(ny,nx);idx=np.stack([ii[:-1,:-1],ii[1:,:-1],ii[:-1,1:],ii[:-1,1:],ii[1:,:-1],ii[1:,1:]],-1).astype('i4')
TPg=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec3 n;in float l;uniform vec3 cp;uniform mat3 cr;uniform float cf;out vec3 P,N;out float L;out float z;void main(){P=p;N=n;L=l;vec3 q=p-cp;vec3 v=vec3(dot(q,cr[0]),dot(q,cr[1]),dot(q,cr[2]));z=v.z;gl_Position=vec4(v.x*cf/960.,v.y*cf/540.,(v.z*1.002-.2),v.z);}''',fragment_shader='''#version 330
in vec3 P,N;in float L;in float z;out vec4 o;uniform float g,ring,rR,ph;uniform vec3 cp;
void main(){vec3 n=normalize(N);vec3 l=normalize(vec3(-.75,.35,.42));float d=max(dot(n,l),0.);float h=P.z/1.6;vec3 a=mix(vec3(.05,.085,.06),vec3(.13,.13,.12),smoothstep(.7,1.4,h));a=mix(a,vec3(.75,.8,.9),smoothstep(1.15,1.6,h)*smoothstep(.75,.95,n.z));
float t1=fract(sin(dot(floor(P.xy*9.),vec2(12.99,78.2)))*43758.5),t2=fract(sin(dot(floor(mat2(.8,.6,-.6,.8)*P.xy*4.),vec2(39.3,11.1)))*2358.5);float lo=1.-smoothstep(.75,1.,h);a*=mix(1.,.62+.45*t1+.35*t2,lo*(1.-smoothstep(14.,34.,z)*.8));d=pow(d,1.25);vec3 c=a*(d*vec3(1.6,1.05,.72)*.95+vec3(.05,.085,.18));vec3 v=normalize(P-cp);vec3 r=reflect(v,vec3(0,0,1));vec3 w=vec3(.012,.03,.065)+vec3(.8,.48,.30)*pow(max(dot(r,normalize(vec3(-.75,.35,.22))),0.),14.)+vec3(.02,.04,.08);c=mix(c,w,L);
float q=length(P.xy);float e=abs(q-rR);float an=atan(P.y,P.x);float f1=fract((an+ph)/6.28318),f2=fract((an-ph*.93+2.)/6.28318);
float gl=exp(-e*e/.0036)*1.6+exp(-e/.28)*.16;c+=ring*(gl*vec3(.25,.65,1.)+exp(-e*e/.006)*(pow(f1,14.)*vec3(.3,.9,1.)*7.+pow(1.-f2,14.)*vec3(1.,.45,.1)*7.));
float fog=1.-exp(-max(z-9.,0.)*.022);c=mix(c,vec3(.10,.11,.17)*.7,fog);o=vec4(c*g,1);}''')
tvb=ctx.buffer(vv.tobytes());tib=ctx.buffer(idx.tobytes());tva=ctx.vertex_array(TPg,[(tvb,'3f 3f 1f','p','n','l')],tib)
def terrain(cam,g=1.,ring=1.,rR=4.243,ph=0.):
    fb.use();ctx.disable(moderngl.BLEND);skyp(fb,g=float(g),**cu(cam));ctx.enable(moderngl.DEPTH_TEST)
    TPg['cp']=tuple(cam.pos);TPg['cr']=tuple(cam.R.ravel());TPg['cf']=float(cam.f);TPg['g']=float(g);TPg['ring']=float(ring);TPg['rR']=float(rR);TPg['ph']=float(ph)
    tva.render(moderngl.TRIANGLES);ctx.disable(moderngl.DEPTH_TEST)
skyp=Pass(CAMG+'uniform float g;void main(){vec3 d=rd();float h=max(d.z,0.);vec3 c=mix(vec3(.10,.11,.17)*.7,vec3(.012,.02,.055),smoothstep(0.,.35,h))+vec3(.5,.25,.10)*.35*exp(-h*9.)*pow(max(dot(normalize(d.xy),normalize(vec2(-.75,.35))),0.),3.);o=vec4(c*g,1);}')
def TCam(pos,tgt,fov): return Cam(pos,tgt,fov,up=(0,0,1))
# ---- a person with a hoop of circumference 3.68 m (radius 0.585 m); metres, y up
man=Pass(CAMG+'''uniform float g,t,hy,hr;
float cap(vec3 p,vec3 a,vec3 b,float r,float r2){vec3 q=p-a,e=b-a;float h=clamp(dot(q,e)/dot(e,e),0.,1.);return length(q-e*h)-mix(r,r2,h);}
float sm(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float map(vec3 p){vec2 s=.05*vec2(cos(t),sin(t));vec3 hp=vec3(s.x,.97,s.y);float d=cap(p,hp+vec3(-.055,0,0),hp+vec3(.055,0,0),.105,.105);
 d=sm(d,cap(p,hp+vec3(0,.08,0),vec3(0,1.33,0),.095,.125),.09);d=sm(d,cap(p,vec3(-.13,1.40,0),vec3(.13,1.40,0),.062,.062),.10);d=sm(d,cap(p,vec3(0,1.42,0),vec3(0,1.56,0),.05,.048),.05);
 d=min(d,length((p-vec3(0,1.655,.01))*vec3(1.18,1.,1.05))-.112);
 for(int i=0;i<2;i++){float m=i==0?1.:-1.;vec3 q=vec3(p.x*m,p.y,p.z);vec3 h2=vec3(hp.x*m+.085,.90,hp.z);d=sm(d,cap(q,h2,vec3(.11,.50,.03),.082,.055),.05);d=sm(d,cap(q,vec3(.11,.50,.03),vec3(.12,.09,-.01),.054,.036),.03);d=sm(d,cap(q,vec3(.12,.05,-.02),vec3(.13,.035,.13),.038,.03),.03);
  d=sm(d,cap(q,vec3(.19,1.40,0),vec3(.42,1.27,.02),.045,.037),.05);d=sm(d,cap(q,vec3(.42,1.27,.02),vec3(.56,1.46,.08),.035,.027),.03);d=min(d,length(q-vec3(.575,1.50,.09))-.043);}
 return d;}
void main(){vec3 d=rd();o=vec4(0);vec3 c=vec3(0);float a=0.;
 float tf=(0.-cp.y)/d.y;if(tf>0.){vec3 p=cp+d*tf;float r=length(p.xz);c=vec3(.016,.024,.042)*exp(-r*.35)*1.6;c+=vec3(.10,.30,.55)*.30*exp(-pow(abs(r-hr)*2.6,1.4));c*=1.-.6*exp(-dot(p.xz,p.xz)*9.);a=1.;}
 float b=dot(cp.xz,d.xz)/dot(d.xz,d.xz);vec2 m=cp.xz-d.xz*b;if(dot(m,m)<.6){float s=max(-b-.9,0.);for(int i=0;i<70;i++){vec3 p=cp+d*s;float h=map(p);if(h<.0015){vec2 e=vec2(.002,0);vec3 n=normalize(vec3(map(p+e.xyy)-h,map(p+e.yxy)-h,map(p+e.yyx)-h));float rm=pow(1.-max(dot(n,-d),0.),2.5);
   c=vec3(.035,.045,.07)*(.5+.5*n.y)+vec3(.35,.6,1.)*rm*.55+vec3(1.,.6,.3)*max(dot(n,normalize(vec3(.8,.5,.3))),0.)*.16;
   vec3 rr=vec3(p.x,0,p.z);vec3 h3=normalize(rr+1e-5)*hr+vec3(0,hy,0);vec3 L=h3-p;c+=vec3(.2,.6,1.)*max(dot(n,normalize(L)),0.)*.05/(dot(L,L)+.02);break;}s+=h;if(s>30.)break;}}
 o=vec4(c*g,1);}''')
def person(cam,g=1.,t=0.,hy=1.0,hr=.585): fb.use();ctx.disable(moderngl.BLEND);man(fb,g=float(g),t=float(t),hy=float(hy),hr=float(hr),**cu(cam))
