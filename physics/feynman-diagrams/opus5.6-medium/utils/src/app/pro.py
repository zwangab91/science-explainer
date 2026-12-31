from eng import *
rng=np.random.default_rng(4)
# periodic 3-D noise
def noise3(n=64,b=1.7):
    k=np.fft.fftfreq(n)*n;K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2);A=np.where((K>1)&(K<22),np.maximum(K,1)**(-b),0)
    v=np.fft.ifftn(np.fft.fftn(rng.standard_normal((n,)*3))*A).real;return (v/v.std()).astype('f4')
NZ=ctx.texture3d((64,64,64),2,np.stack([noise3(),noise3()],-1).astype('f2').tobytes(),dtype='f2');NZ.filter=(moderngl.LINEAR,)*2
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
