from eng import *
import tables as TB
H_,k_,t_,_=TB.height()
hT=ctx.texture((4096,1),2,np.stack([k_,t_],-1).astype('f4').tobytes(),dtype='f4');hT.filter=(moderngl.LINEAR,)*2;hT.repeat_x=False
lt=np.linspace(np.log(2000),np.log(2e7),1024);cT=ctx.texture((1024,1),3,TB.col(np.exp(lt)).astype('f4').tobytes(),dtype='f4');cT.filter=(moderngl.LINEAR,)*2;cT.repeat_x=False
G=np.load('cache/gran.npy',mmap_mode='r');gt=[ctx.texture((1024,1024),1,dtype='f2') for _ in(0,1)];_g=[None,None]
for z in gt: z.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);z.anisotropy=8.
def gran(f): # f in frames of 25 s
    i=int(np.floor(f));
    for j in(0,1):
        k=(i+j)%len(G)
        if _g[j]!=k: gt[j].write(np.ascontiguousarray(G[k]).tobytes());gt[j].build_mipmaps();_g[j]=k
    return f-i
rs=np.random.default_rng(0);nz=ctx.texture((256,256),4,rs.random((256,256,4)).astype('f4').tobytes(),dtype='f4');nz.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);nz.build_mipmaps()
NO='''
float N2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return textureLod(nz,(i+f+.5)/256.,0.).r;}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*N2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}
float N3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 u=i.xy+vec2(37.,17.)*i.z+f.xy;vec2 r=textureLod(nz,(u+.5)/256.,0.).rg;vec2 r2=textureLod(nz,(u+vec2(37.,17.)+.5)/256.,0.).rg;return mix(r.x,r2.x,f.z);}
'''
SUN=Pass(NO.replace('\nfloat N2','\nuniform sampler2D nz;\nfloat N2',1)+'''
uniform sampler2D hT,cT,g0,g1;uniform float pw,gm,zc,f,ex,ct,cor,spx,spy,con,tm;uniform mat3 cam;uniform vec2 off;uniform vec3 tint;
const float R=695989.;const float top=560.;
vec3 bb(float l){return texture(cT,vec2((l-7.6009)/(16.8112-7.6009),.5)).rgb;}
vec2 tab(float h){return texture(hT,vec2((h+8000.)/8600.,.5)).rg;}
float gr(vec2 q,float fp){vec2 u=q/26000.;float l=log2(max(fp/25.4,.001));return mix(textureLod(g0,u,l).r,textureLod(g1,u,l).r,gm);}
void main(){vec2 s=(uv-.5)*vec2(1920,1080);vec3 rd=normalize(cam*vec3(s,f));float A=R+zc;vec3 C=vec3(0);float T=1.;
 float dz=rd.z,t0=0.,disc=A*A*dz*dz-(zc-top)*(2.*R+zc+top);bool hit=true;
 if(zc>top){if(disc<0.||dz>0.)hit=false;else t0=-A*dz-sqrt(disc);if(zc>3e6&&hit){float sb=length(rd.xy);} }
 if(hit){float t=t0;bool ext=false;float px=1./f;float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233))+tm)*43758.5453);
  float sn=length(rd.xy);float mu0=sqrt(max(1.-pow(A*sn/R,2.),0.));
  if(zc>60000.){ // far: analytic hit, same source function at tau=mu
   float b=A*sn;float th=-A*dz-sqrt(max(A*A*dz*dz-zc*(2.*R+zc),0.));vec2 lat=rd.xy*th;float si=min(length(lat)/R,1.);vec2 q=lat*(asin(si)/max(si,1e-5))+off;
   float fp=th*px/max(mu0,.25);float gg=gr(q,fp)*con*smoothstep(1500.,500.,fp);
   float net=fbm(q/42000.+3.)-.48+.6*(fbm(q/16000.)-.48);
   float lT=log(5772.*(.795+.245*pow(mu0+.012,.62)))+gg*.03+net*(.030+.05*(1.-mu0));
   for(int k=0;k<3;k++){vec2 sp=k==0?vec2(210000.,130000.):k==1?vec2(262000.,118000.):vec2(-290000.,-160000.);float rr=k==0?13000.:k==1?7000.:9000.;vec2 dq=(q-off-sp)/rr;float a=atan(dq.y,dq.x);float w=length(dq)*(1.+.25*(fbm(dq*1.7+float(k)*9.)-.5))+.12*(N2(vec2(a*9.,length(dq)*1.2))-.5);
    lT+=log(.70)*smoothstep(.62,.42,w)+log(.93)*smoothstep(1.25,1.05,w);}
   float e=smoothstep(-1.,1.,(R-b)/(px*A)*.7);C=bb(lT)*e;T=1.-e;}
  else for(int i=0;i<110;i++){float u=2.*A*t*dz+t*t;float hh=(u/A)/(1.+sqrt(1.+u/(A*A)))+zc;
   if(hh>top+1.&&i>0){ext=true;break;}vec2 lat=rd.xy*t;float si=length(lat)/(R+hh);vec2 q=lat*(asin(min(si,1.))/max(si,1e-6))*R/(R+hh)+off;
   float mu=abs(dz*A+t)/(R+hh);float g=gr(q,max(t*px/max(mu,.2),2.));
   vec2 sq=(q-off-vec2(spx,spy))/9000.;float sl=length(sq),spT=0.,sph=0.;
   if(sl<2.2){float a=atan(sq.y,sq.x);float w=sl*(1.+.22*(fbm(sq*1.6)-.5))+.10*(N2(vec2(a*26.,sl*1.3+tm*.02))-.5);float pn=smoothstep(1.3,1.12,w),um=smoothstep(.55,.42,w);float fil=N2(vec2(a*38.,sl*2.2-tm*.03))*.6+N2(vec2(a*80.,sl*3.))*.4;
     g=mix(g,(fil-.5)*3.,pn)*(1.-.85*um);spT=log(.94)*pn+log(.72)*um;sph=-70.*um-30.*pn;}
   float he=hh-g*38.-sph;vec2 kt=tab(he);float k=exp(kt.x);float damp=smoothstep(-2500.,-200.,hh);float lT=kt.y+(g*.036*con+spT)*damp;
   float ds=clamp(.30/k,.00001,max(6.,22./(mu+.025))*(hh>230.?2.6:1.));if(i==0)ds*=.3+.7*j;
   float dt=k*ds;float ab=1.-exp(-dt);C+=T*ab*bb(lT);T*=1.-ab;t+=ds;if(T<.01)break;}
  if(!ext){C/=max(1.-T,1e-4);T=0.;}}
 C=pow(max(C,0.),vec3(pw));{float L=dot(C,vec3(.3,.6,.1));C=max(mix(vec3(L),C,1.35),0.);}
 // corona: electron-scattered sunlight, falls off steeply; brightness lifted so the eye can see it
 if(cor>0.){float b=A*length(rd.xy)/R;if(dz>0.&&zc>0.)b=max(b,(R+zc)/R);if(b>.995){float a=atan(rd.y,rd.x);float st=.55+.9*pow(fbm(vec2(a*2.2+4.,.7+b*.13)),1.6)+.5*(fbm(vec2(a*13.,b*.5+tm*.01))-.45)+.35*(N2(vec2(a*45.,b*.6))-.5)*exp(-(b-1.)*1.2);
  float c=(1.6*pow(b,-17.)+.55*pow(b,-6.)+.055*pow(b,-2.3))*max(st,0.);C+=T*cor*c*smoothstep(20000.,120000.,zc)*vec3(.80,.90,1.06);
  float ch=exp(-(b-1.)*R/1500.);C+=T*cor*ch*vec3(1.1,.18,.22)*1.2*step(b,1.02)*.05/(max(dz,0.)+.05);}}
 o=vec4(C*ex*tint,1);}''')
def camM(pitch,yaw=0,roll=0): # pitch: -90 looks straight down, 0 at the horizontal
    p,y=np.radians(pitch),np.radians(yaw);F=np.array([np.sin(y)*np.cos(p),np.cos(y)*np.cos(p),np.sin(p)]);U=np.array([-np.sin(y)*np.sin(p),-np.cos(y)*np.sin(p),np.cos(p)]);X=np.cross(F,U)
    r=np.radians(roll);X,U=X*np.cos(r)+U*np.sin(r),U*np.cos(r)-X*np.sin(r);return np.stack([X,U,F],1)
def sun(zc,cam,fov=50,gt_=0.,ex=1.,cor=0.,off=(0,0),spot=(1e7,1e7),con=1.,tm=0.,pw=3.,tint=(1,1,1),fbo=None):
    ctx.disable(moderngl.BLEND);gm=gran(gt_);SUN(fbo or fb,nz=nz,hT=hT,cT=cT,g0=gt[0],g1=gt[1],gm=gm,zc=float(zc),f=float(540/np.tan(np.radians(fov/2))),ex=float(ex),ct=0.,cor=float(cor),cam=cam,off=off,spx=float(spot[0]),spy=float(spot[1]),tint=tuple(tint),pw=float(pw),con=float(con),tm=float(tm))
def save(n,t=0,**k): finish(t,**k);flush();Image.fromarray(read()).resize((960,540)).save(n)
if __name__=='__main__':
    import time
    R=695989.
    L=[(R*2,camM(-90),40,.5,.25),(12000,camM(-90),50,.45,0),(2500,camM(-20),55,.5,.4),(9000,camM(-30),50,.5,.4),(60,camM(-20),60,.5,.4),(-60,camM(5),60,.35,0),(R*7,camM(-90),40,.5,.25),(R*.25,camM(-35),50,.5,.12)]
    ims=[]
    for z,c,fv,e,co in L:
        t=time.time();sun(z,c,fv,3.3,e,co,spot=(-9000,24000));finish(1);im=read();print(z,time.time()-t);ims.append(Image.fromarray(im).resize((960,540)))
    S=Image.new('RGB',(1920,2160))
    for i,m in enumerate(ims): S.paste(m,(i%2*960,i//2*540))
    S.save('cache/s.png')
