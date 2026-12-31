# two launches on a real-dispersion sea (deep water), crest counting. metres, seconds.
from gl3 import *
Gv=9.81;LAM=9.0;KW=2*np.pi/LAM;OM=np.sqrt(Gv*KW);CP=OM/KW;AMP=.42;VB=1.55
W_=[(AMP,KW,0.,0.),(.03,KW*2.3,.55,1.),(.026,KW*2.9,-.6,2.3),(.022,KW*5.1,.9,.7),(.02,KW*6.3,-.35,4.1)]   # amp,k,angle from -x,phase
def hgt(x,z,t): return sum(a*np.sin(k*(np.cos(b)*x+np.sin(b)*z)+np.sqrt(Gv*k)*t+p) for a,k,b,p in W_)
WG=' '.join(f'h+={a:.4f}*sin({k*np.cos(b):.5f}*p.x+{k*np.sin(b):.5f}*p.y+{np.sqrt(Gv*k):.5f}*t+{p:.3f});g+={a*k:.5f}*cos({k*np.cos(b):.5f}*p.x+{k*np.sin(b):.5f}*p.y+{np.sqrt(Gv*k):.5f}*t+{p:.3f})*vec2({np.cos(b):.5f},{np.sin(b):.5f});' for a,k,b,p in W_)
r_=np.random.default_rng(3);det=[]
for i in range(17):
    k=2.6*1.33**i;b=r_.normal()*.9;a=.034/k;det.append(f'q={k*np.cos(b):.4f}*p.x+{k*np.sin(b):.4f}*p.y+{np.sqrt(Gv*k):.4f}*t+{r_.uniform(0,6.28):.3f};g+={a*k:.5f}*cos(q)*vec2({np.cos(b):.4f},{np.sin(b):.4f})*smoothstep({160/k:.2f},{40/k:.2f},ds);')
SKY='''vec3 sky(vec3 d){float u=max(d.y,0.);vec3 c=mix(vec3(1.05,.47,.20),vec3(.38,.30,.36),smoothstep(0.,.16,u));c=mix(c,vec3(.055,.10,.21),smoothstep(.10,.55,u));vec3 s=normalize(vec3(.42,.085,-1.));float m=max(dot(d,s),0.);c+=vec3(1.5,.72,.28)*pow(m,14.)*.55+vec3(3.,1.9,.9)*pow(m,420.)*2.;
float cl=sin(d.x*7./(u+.12)+2.*sin(d.z*3./(u+.12)))*sin(d.x*2.3/(u+.1)+1.7);c+=vec3(.42,.20,.12)*smoothstep(.25,1.,cl)*smoothstep(.03,.12,u)*(1.-smoothstep(.15,.45,u))*.55;return c;}'''
SEAF=ctx.program(vertex_shader='#version 330\nin vec2 p;out vec2 n;void main(){n=p;gl_Position=vec4(p,.99999,1);}',fragment_shader='''#version 330
in vec2 n;out vec4 o;uniform vec3 eye,R,U,F;uniform float f,t;uniform mat4 M;uniform vec4 b0,b1;'''+SKY+'''
void H(vec2 p,out float h,out vec2 g){h=0.;g=vec2(0);'''+WG+'''}
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
float foam(vec2 p,vec4 b){vec2 q=(p-b.xy)*vec2(b.z,1.);float bk=-q.x-.3;float a=0.;if(bk>0.){float w=abs(abs(q.y)-(.35+bk*.33));a=exp(-w*w*9./(1.+bk*.25))*exp(-bk*.24)*.75;a+=exp(-q.y*q.y*3.)*exp(-bk*.33)*.8;}
 float e=length(q*vec2(.46,1.35));a+=.9*exp(-pow((e-1.)*4.5,2.));return a;}
void main(){vec3 d=normalize(R*n.x*f*1.7777778+U*n.y*f+F);gl_FragDepth=.99999;
 if(d.y>-.0015){o=vec4(sky(d),1);return;}
 float s=(eye.y-.5)/-d.y,h;vec2 g;for(int i=0;i<7;i++){vec3 x=eye+d*s;H(x.xz,h,g);float e=(x.y-h);s+=e/(-d.y+max(dot(g,d.xz),-.0)*.6+.02)*.85;if(s>2500.)break;}
 vec3 x=eye+d*s;H(x.xz,h,g);float ds=s;vec2 p=x.xz;float q;'''+' '.join(det)+'''
 float far=smoothstep(60.,500.,s);g*=1.-.75*far;vec3 N=normalize(vec3(-g.x,1,-g.y));float c=max(dot(N,-d),.02);float Fr=.02+.98*pow(1.-c,5.);vec3 r=reflect(d,N);r.y=abs(r.y);
 vec3 deep=mix(vec3(.006,.032,.045),vec3(.03,.13,.13),clamp(.35+h*.9,0.,1.)*pow(1.-c,1.5)+.1);vec3 col=mix(deep,sky(r),Fr);
 float fm=(foam(p,b0)+foam(p,b1));float nz=vn(p*3.1+vec2(t*.3,0))*.5+vn(p*8.3)*.3+vn(p*19.)*.2;fm=smoothstep(.42,.85,fm*(.35+1.15*nz));col=mix(col,vec3(.46,.40,.40)*(.7+.4*N.x),fm*.8);
 for(int k=0;k<2;k++){vec4 b=k==0?b0:b1;vec2 qv=(p-b.xy)*vec2(b.z,1.);col*=1.-.62*exp(-dot(qv*vec2(.42,1.1),qv*vec2(.42,1.1))*1.2);}
 col=mix(col,vec3(.62,.36,.25),smoothstep(80.,1600.,s)*.7);o=vec4(col,1);vec4 z=M*vec4(x,1);gl_FragDepth=clamp(z.z/z.w*.5+.5,0.,.99999);}''')
sv=ctx.vertex_array(SEAF,[(quad,'2f','p')])
MP_=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec3 n;in vec4 c;uniform mat4 M,B;out vec3 P,N;out vec4 C;void main(){vec4 w=B*vec4(p,1);P=w.xyz;N=mat3(B)*n;C=c;gl_Position=M*w;}',fragment_shader='#version 330\nin vec3 P,N;in vec4 C;out vec4 o;uniform vec3 eye;'+SKY+'''
void main(){vec3 n=normalize(N),v=normalize(eye-P);if(dot(n,v)<0.)n=-n;if(C.a>.9){o=vec4(C.rgb,1);return;}vec3 s=normalize(vec3(.42,.12,-1.));vec3 a=mix(vec3(.10,.085,.08),vec3(.24,.27,.36),n.y*.5+.5)+vec3(.30,.17,.10)*max(-n.z*.3+.35,0.);vec3 l=a+vec3(1.5,.75,.33)*max(dot(n,s),0.)*1.3;vec3 col=C.rgb*l;float F=.04+.96*pow(1.-max(dot(n,v),0.),5.);vec3 r=reflect(-v,n);col+=sky(vec3(r.x,abs(r.y),r.z))*F*C.a;o=vec4(col,1);}''')
def boat(hull,stripe):
    T=[]
    def quad_(a,b,c,d,col,sm=None):
        a,b,c,d=map(np.asarray,(a,b,c,d));n=np.cross(b-a,d-a);n=n/(np.linalg.norm(n)+1e-9)
        for v in(a,b,c,a,c,d): T.append([*v,*n,*col])
    def box(c,h,col,taper=0.):
        c=np.array(c,float);x,y,z=h;v=lambda i,j,k:c+np.array([i*x*(1-taper*(j>0)),j*y,k*z*(1-taper*(j>0))]);
        for f in([(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],[(1,-1,-1),(-1,-1,-1),(-1,1,-1),(1,1,-1)],[(1,-1,1),(1,-1,-1),(1,1,-1),(1,1,1)],[(-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1)],[(-1,1,1),(1,1,1),(1,1,-1),(-1,1,-1)]): quad_(*[v(*q) for q in f],col)
    n=36;m=14;L=2.3
    def hp(u,w):  # u 0..1 stern->bow, w -1..1 across keel
        x=-L+2*L*u;b=.86*(1-np.clip((u-.45)/.55,0,1)**2.4)*(1-.18*(1-u)**2);sh=.62+.42*np.clip((u-.35)/.65,0,1)**2;dp=-.42*(1-np.clip((u-.7)/.3,0,1)**2*.95);a=abs(w);y=dp+(sh-dp)*a**2.3;z=b*np.sign(w)*(1-(1-a)**2.6);return np.array([x+.38*np.clip((u-.8)/.2,0,1)*a,y,z*(.82+.18*a)])
    us=np.linspace(0,1,n);ws=np.linspace(-1,1,2*m+1)
    G=np.array([[hp(u,w) for w in ws] for u in us])
    du=np.gradient(G,axis=0);dw=np.gradient(G,axis=1);N=np.cross(du,dw);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    for i in range(n-1):
        for j in range(2*m):
            a=abs(ws[j]+ws[j+1])/2;col=stripe if .80<a<.93 else (.05,.03,.03) if a<.42 else hull
            for (p_,q_) in((i,j),(i+1,j),(i+1,j+1),(i,j),(i+1,j+1),(i,j+1)): T.append([*G[p_,q_],*N[p_,q_],*col,.5])
    for i in range(n-1): # deck & gunwale
        a,b=G[i,0],G[i,-1];c,d=G[i+1,-1],G[i+1,0];e=np.array([0,-.12,0]);quad_(a+e,b+e,c+e,d+e,(.36,.22,.12,.15))
        for k in(0,-1):
            p,q_=G[i,k],G[i+1,k];o=np.array([0,.05,0]);w=np.array([0,0,.05*(1 if k else -1)]);quad_(p+o-w,p+o+w,q_+o+w,q_+o-w,(.42,.24,.12,.3));quad_(p-o+w,p+o+w,q_+o+w,q_-o+w,(.42,.24,.12,.3))
    quad_(G[0,0],G[0,-1],G[0,m]*[1,1,1]+[0,0,.3],G[0,m]+[0,0,-.3],hull+(.4,))
    wh=(.72,.70,.66,.3);box((-.15,.98,0),(.72,.50,.50),wh,.06);box((-.18,1.52,0),(.86,.05,.60),stripe+(.4,))
    wn=(2.6,1.55,.62,1.)
    for x in(-.52,-.10,.30):
        for z in(-1,1): quad_((x-.15,.98,z*.492),(x+.15,.98,z*.492),(x+.15,1.33,z*.478),(x-.15,1.33,z*.478),wn)
    quad_((.575,1.0,-.34),(.575,1.0,.34),(.560,1.33,.32),(.560,1.33,-.32),wn)
    box((-.45,2.05,0),(.025,.52,.025),(.5,.5,.5,.3));box((-.45,2.6,0),(.06,.06,.06),(9.,7.5,5.,1.));box((-1.7,.62,0),(.18,.18,.3),(.2,.13,.08,.2));box((1.35,.72,0),(.22,.07,.2),(.25,.15,.09,.2))
    a=np.array(T,'f4');return ctx.vertex_array(MP_,[(ctx.buffer(a.tobytes()),'3f 3f 4f','p','n','c')])
B_=None
def sea(t,c,x0,x1,z0=-1.6,z1=1.9):
    """boat 0 heads into the waves (+x), boat 1 runs with them (-x)"""
    global B_
    if B_ is None: B_=(boat((.62,.60,.57),(.50,.045,.035)),boat((.035,.10,.17),(.66,.60,.50)))
    fb3.use();fb3.clear(0,0,0,1,depth=1.);ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);M=mvp(c,.1,3000.);mt=tuple(M.T.astype('f4').ravel())
    S=SEAF
    for k,v in dict(eye=c.pos,R=c.R[0],U=c.R[1],F=c.R[2]).items(): S[k]=tuple(v)
    S['f']=540/c.f;S['t']=t;S['M']=mt;S['b0']=(x0,z0,1.,0);S['b1']=(x1,z1,-1.,0);ctx.depth_func='<=';sv.render(moderngl.TRIANGLES,3)
    MP_['M']=mt;MP_['eye']=tuple(c.pos)
    for v,x,z,d in((B_[0],x0,z0,1),(B_[1],x1,z1,-1)):
        a,b=hgt(x-1.5,z,t),hgt(x+1.5,z,t);y=.5*(a+b)*.92-.02;sl=np.arctan((b-a)/3.)*.9;ro=.5*np.arctan((hgt(x,z+.7,t)-hgt(x,z-.7,t))/1.4)
        cs,sn=np.cos(sl),np.sin(sl);X=np.array([cs,sn,0])*d;Y=np.array([-sn,cs,0]);Z=np.array([0,0,d]);Y2=Y*np.cos(ro)-Z*np.sin(ro)*d;Z2=np.cross(X,Y2);B=np.eye(4);B[:3,0],B[:3,1],B[:3,2],B[:3,3]=X,Y2,Z2,(x,y,z);MP_['B']=tuple(B.T.astype('f4').ravel());v.render(moderngl.TRIANGLES)
    ctx.disable(moderngl.DEPTH_TEST);fb.use();add()
def crest_phase(x,t): return (KW*x+OM*t-np.pi/2)/(2*np.pi) # integer when a crest is at x
if __name__=='__main__':
    from PIL import Image;import time
    for i,(t,x0) in enumerate(((2.,-6.),(6.,.2))):
        s=time.time();c=Cam((-2,3.4,17),(0,.6,0),34);sea(t,c,x0,-x0);finish(1);a=read();print(time.time()-s);Image.fromarray(a).resize((960,540)).save(f'out/t_sea{i}.jpg')
