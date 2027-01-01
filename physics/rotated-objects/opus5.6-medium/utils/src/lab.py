"""The Vienna experiment, rebuilt: a squashed cube of thin tubes (0.6 x 1 x 1 m), a flash of green light, a camera that sees one slice of depth at a time."""
from scene import *
LAB=Pass(COM+'''
uniform float cx;uniform float L;uniform float warm;uniform float alp;uniform float shell; // cube centre x ; path travelled by the flash (m) ; room light
const vec3 LS=vec3(.32,1.25,5.);
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,e=b-a;return length(q-e*clamp(dot(q,e)/dot(e,e),0.,1.))-r;}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float fr(vec3 p){vec3 q=abs(p);vec3 h=vec3(.3,.5,.5);float a=length(vec2(q.y-h.y,q.z-h.z)),b=length(vec2(q.x-h.x,q.z-h.z)),c=length(vec2(q.x-h.x,q.y-h.y));
  a=max(a,q.x-h.x);b=max(b,q.y-h.y);c=max(c,q.z-h.z);float j=length(q-h)-.024;return min(min(a,min(b,c))-.0135,j);}
int id;
float mp(vec3 p){float d=1e9;id=0;
  float f=fr(p-vec3(cx,1.22,0));if(f<d){d=f;id=1;}
  vec3 q=p-vec3(cx,0,0);float t=bx(q-vec3(0,.66,0),vec3(.42,.02,.60),.01);t=min(t,cap(vec3(abs(q.x),q.y,abs(q.z)),vec3(.38,.05,.55),vec3(.38,.65,.55),.018));if(t<d){d=t;id=2;}
  float w=length(vec2(length(vec3(abs(q.x)-.38,q.y-.045,abs(q.z)-.55).yz)-.0,abs(q.x)-.38))-.045;if(w<d){d=w;id=4;}
  vec3 r=p-vec3(-.02,1.25,5.05);float k=bx(r-vec3(0,0,.16),vec3(.085,.075,.17),.012);float ln=max(length(r.xy)-.055,abs(r.z+.07)-.075);k=min(k,ln);if(k<d){d=k;id=3;}
  float leg=min(cap(p,vec3(-.02,1.16,5.2),vec3(-.42,0,5.0),.014),min(cap(p,vec3(-.02,1.16,5.2),vec3(.16,0,4.9),.014),cap(p,vec3(-.02,1.16,5.2),vec3(.0,0,5.65),.014)));if(leg<d){d=leg;id=3;}
  vec3 s=p-vec3(.32,1.25,5.2);float l=bx(s-vec3(0,0,.05),vec3(.07,.07,.20),.01);l=min(l,cap(p,vec3(.32,1.2,5.25),vec3(.32,0,5.25),.022));l=min(l,bx(p-vec3(.32,.01,5.25),vec3(.16,.01,.16),.004));if(l<d){d=l;id=5;}
  return d;}
vec3 nrm(vec3 p){vec2 e=vec2(.001,0);return normalize(vec3(mp(p+e.xyy)-mp(p-e.xyy),mp(p+e.yxy)-mp(p-e.yxy),mp(p+e.yyx)-mp(p-e.yyx)));}
float flash(vec3 p){float r=length(p-LS),u=(L-r)/.045;return exp(-u*u);}
vec3 shade(vec3 p,vec3 n,vec3 d,vec3 c,float gl){vec3 K=vec3(-1.6,3.1,2.2)-p;float k=length(K);K/=k;vec3 a=c*(vec3(.030,.038,.060)*(n.y*.35+.65)+warm*vec3(1.5,1.2,.9)*max(dot(n,K),0.)/(k*k)*1.6);
  vec3 l=normalize(LS-p);float r=length(p-LS);float g=flash(p)*max(dot(n,l),0.)*step(L,40.);float dcy=exp(-max(L-r,0.)*3.)*step(r,L)*max(dot(n,l),0.);
  a+=c*vec3(.06,1.,.20)*(g*6.+dcy*.55)*step(-3.,dot(l,vec3(0,0,1))-.0);a+=gl*vec3(.8)*pow(max(dot(reflect(d,n),K),0.),40.)*.15*warm;return a;}
vec3 surf(vec3 p,vec3 d){vec3 n=nrm(p);mp(p);int i=id;vec3 c=i==1?vec3(.80,.82,.84):i==2?vec3(.10,.085,.075):i==4?vec3(.03):i==3?vec3(.035,.037,.042):vec3(.02,.05,.22);return shade(p,n,d,c,1.);}
vec3 room(vec3 o,vec3 d,out float t){ // floor, back wall, side wall
  float tf=d.y<0.?-o.y/d.y:1e9,tw=d.z<0.?(-3.2-o.z)/d.z:1e9,ts=d.x<0.?(-6.5-o.x)/d.x:(6.5-o.x)/d.x;t=min(tf,min(tw,ts));vec3 p=o+d*t;
  if(t==tf){vec2 q=p.xz/.6;vec2 f=abs(fract(q)-.5);float gr=smoothstep(.485,.497,max(f.x,f.y));return shade(p,vec3(0,1,0),d,vec3(.16,.155,.15)*(1.-.5*gr)*(.9+.2*fbm(p.xz*4.)),0.)*(1.-.55*smoothstep(.9,.1,length((p.xz-vec2(cx,0))*vec2(1.3,1.))));}
  if(t==tw){float b=step(abs(p.x),2.6)*step(1.0,p.y)*step(p.y,2.5);vec3 c=mix(vec3(.30,.29,.28),vec3(.025,.05,.042),b);return shade(p,vec3(0,0,1),d,c,0.);}
  return shade(p,vec3(-sign(d.x),0,0),d,vec3(.28,.27,.26),0.);}
vec3 tr(vec3 o,vec3 d){float tr_;vec3 bg=room(o,d,tr_);float t=.05;bool h=false;for(int i=0;i<90;i++){float s=mp(o+d*t);if(s<.0008*(1.+t*.4)){h=true;break;}t+=s*.95;if(t>tr_)break;}
  vec3 c=h?surf(o+d*t,d):bg;float te=h?t:tr_;
  if(!h&&d.y<0.&&tr_==-o.y/d.y){vec3 p=o+d*tr_,r=vec3(d.x,-d.y,d.z);float u=.02;bool k=false;for(int i=0;i<36;i++){float s=mp(p+r*u);if(s<.002){k=true;break;}u+=s;if(u>3.)break;}if(k)c+=surf(p+r*u,r)*.10;}
  if(shell>0.){vec3 q=o-LS;float b=dot(q,d);float ro=L,cc=dot(q,q)-ro*ro,hh=b*b-cc;if(hh>0.){float s=sqrt(hh);for(int j=0;j<2;j++){float u=-b+(j==0?-s:s);if(u>0.&&u<te){vec3 p=o+d*u;vec3 g=normalize(p-LS);float cone=smoothstep(.80,.90,-g.z);c+=shell*vec3(.03,.55,.12)*cone*min(ro/(s+.12),5.)*.07/(1.+.12*ro*ro);}}}}
  return c;}
void main(){vec2 px=gl_FragCoord.xy-rect.xy-rect.zw*.5;vec3 c=vec3(0);
  for(int i=0;i<aa;i++){vec2 j=vec2(float(i)+.5,fract(float(i)*.618+.31)*float(aa))/float(aa)-.5;c+=min(tr(cp,normalize(cR*vec3((px+j)/cf,1.))),vec3(12.));}o=vec4(c/float(aa)*alp,alp);}''')
def room(c,cx=0.,L=99.,warm=1.,shell=0.,rect=(0,0,W,H),alpha=1.,aa=None):
    x,y,w,h=rect;fb.use();ctx.scissor=(int(x),int(H-y-h),int(w),int(h))
    if alpha>=1: ctx.disable(moderngl.BLEND)
    else: add()
    LAB(fb,cp=c['pos'],cR=c['R'].T,cf=c['f'],rect=(x,H-y-h,w,h),aa=aa or AA,cx=float(cx),L=float(L),warm=float(warm),alp=float(alpha),shell=float(shell),tm=0.);ctx.scissor=None
# ---- what the fast camera records. Camera 5 m from the cube's middle. slice i: light back from distance r_i +- (300 ps gate); position j: cube moved by 0.8 * slice step
N=32;DZ=.0599585;GATE=.04497;SW,SH=480,360;FOVY=20.
def slices():
    fn='cache/slices.npy'
    if os.path.exists(fn): return np.load(fn)
    ys,xs=np.mgrid[0:SH,0:SW];f=SH/2/np.tan(np.radians(FOVY/2));d=np.stack([(xs+.5-SW/2)/f,-(ys+.5-SH/2)/f,-np.ones_like(xs,float)],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True)
    out=np.zeros((N,N,SH,SW),'f2');rad=.0135;hx,hy,hz=.3,.5,.5
    for j in range(N):
        ox=(j-(N-1)/2)*.8*DZ
        E=[]
        for a in(-1,1):
            for b in(-1,1): E+=[((-hx,a*hy,b*hz),(hx,a*hy,b*hz)),((a*hx,-hy,b*hz),(a*hx,hy,b*hz)),((a*hx,b*hy,-hz),(a*hx,b*hy,hz))]
        for A,B in E: # nearest point between ray and tube axis; thin tubes light up where the axis passes
            A=np.array(A)+[ox,0,-5];B=np.array(B)+[ox,0,-5];u=(B-A);ln=np.linalg.norm(u);u/=ln
            b_=d@u;w=-A;dd=(d@w);e=w@u;den=1-b_**2+1e-9;s=(b_*e-dd)/den;tt=np.clip((e-b_*dd)/den,0,ln);P=A+u*tt[...,None];s=np.sum(P*d,-1);dist=np.linalg.norm(P-d*s[...,None],axis=-1)
            cov=np.clip((rad+.5*s/f-dist)/(s/f),0,1);sin=np.sqrt(np.clip(1-(P@u/np.linalg.norm(P,axis=-1))**2,0,1));br=cov*(.15+.85*sin)
            for i in range(N):
                r=4.15+i*DZ;g=np.exp(-.5*((s-r)/(GATE/2))**2);out[j,i]=np.maximum(out[j,i],br*g)
    np.save(fn,out);return out
def stitched(S,n):
    """frame n: near slices from the later position, far slices from the earlier one"""
    a=np.zeros((SH,SW),'f4')
    for i in range(N):
        j=n-i
        if 0<=j<N: a=np.maximum(a,S[j,i])
    return a
def hot(a): a=np.clip(a,0,1)[...,None];return np.concatenate([np.clip(a*2.6,0,1)**1.3,np.clip(a*2.2-.75,0,1)**1.2*.85,np.clip(a*3-2.1,0,1)*.7],-1)*1.0
if __name__=='__main__':
    import time
    s=time.time();S=slices();print(time.time()-s)
    im=np.concatenate([hot(stitched(S,n)) for n in(20,31,40)],1);Image.fromarray((im**(1/2.2)*255).astype('u1')).save('/tmp/st.png')
    c=cam((-1.9,1.75,7.2),(.15,1.05,0),40);t0=time.time();room(c,0,3.6,.5,1.);print(time.time()-t0);finish();Image.fromarray(read()).save('/tmp/l1.png');print(time.time()-t0)
    c=cam((-2.6,1.6,2.6),(0,1.15,-.1),40);room(c,0,4.95,.25,1.);finish();Image.fromarray(read()).save('/tmp/l2.png')
