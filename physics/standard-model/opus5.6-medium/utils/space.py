from table import *
SPX=Pass(open('space.glsl').read())
lay=tex(W,H,4,'f4');layf=ctx.framebuffer([lay]);la=tex(W,H,4,'f4');laf=ctx.framebuffer([la])
ov=Pass('uniform sampler2D s;uniform float k;void main(){vec4 c=texture(s,uv);o=vec4(c.rgb*k,c.a*k);}')
def cam(pos,tgt,fov=30,roll=0): return Proj(pos,look(pos,tgt,roll),1/np.tan(np.radians(fov/2)))
def space(P,ms=(),bub=(),caps=(),key=1.,k=1.,aa=2,bgc=(0,0,0)):
    """marbles (kind,pos,r[,glow]); bubbles (pos,r,rgb,strength); caps (a,b,r) or disc ('d',centre,r)"""
    p=SPX.p;ms=list(ms)[:20];a=np.zeros((20,4),'f4');b=a.copy();c=a.copy();d=a.copy();d[:,1]=1
    for i,m in enumerate(ms):
        kd=KIND[m[0]] if isinstance(m[0],str) else m[0];a[i]=[*m[1],m[2]];b[i]=[*kd['a'],kd['g']*(m[3] if len(m)>3 else 1)];c[i]=[*kd['b'],kd['n']];d[i]=[*(TILT.get(m[0],(0,1,.3)) if isinstance(m[0],str) else (0.2,1,.3)),kd['cl']]
        if len(m)>4 and m[4]: # spin about x/y
            th=m[4];v=d[i,:3].copy();d[i,:3]=[v[0]*np.cos(th)-v[2]*np.sin(th),v[1],v[0]*np.sin(th)+v[2]*np.cos(th)]
    e=np.zeros((12,4),'f4');f=e.copy();g=np.zeros((14,4),'f4');h=g.copy()
    for i,x in enumerate(bub): e[i]=[*x[0],x[1]];f[i]=[*x[2],x[3]]
    for i,x in enumerate(caps):
        if isinstance(x[0],str): g[i]=[*x[1],x[2]];h[i,3]=1
        else: g[i]=[*x[0],x[2]];h[i,:3]=x[1]
    for n,v in(('mp',a),('ma',b),('mb',c),('mc',d),('bs',e),('bc',f),('ca',g),('cb',h)):
        if n in p: p[n].write(v.tobytes())
    p['nm']=len(ms);p['nb']=len(bub);p['nc']=len(caps)
    laf.use();laf.clear();J=[(0,0)] if aa==1 else [(-.25,-.25),(.25,.25)]
    for j in J:
        ctx.disable(moderngl.BLEND);SPX(layf,C=tuple(P.p),R=P.R,F=float(P.F),jit=j,key=float(key),bgc=tuple(bgc))
        laf.use();ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);cp(laf,s=lay,k=1./len(J))
    add();ov(fb,s=la,k=float(k))
N3='''float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb3(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}
'''
BG=Pass(N3+'uniform vec3 a,b;uniform float t,k;void main(){vec2 q=(uv-.5)*vec2(1.78,1);float n=fb3(vec3(q*1.6,t*.02));o=vec4((mix(a,b,smoothstep(1.05,0.,length(q)))*(.75+.5*n))*k,1);}')
def bg(t,a=(.002,.003,.008),b=(.012,.018,.042),k=1.): ctx.disable(moderngl.BLEND);BG(fb,a=a,b=b,t=float(t),k=float(k));fb.use();add()
PL=Pass(N3+'''uniform float t,k;void main(){vec2 q=(uv-.5)*vec2(1.78,1);float n=fb3(vec3(q*2.2+vec2(0,t*.05),t*.10));float m=fb3(vec3(q*5.+n*3.,t*.16+4.));vec3 c=mix(vec3(.10,.018,.004),vec3(.75,.24,.045),smoothstep(.32,.75,n));c+=vec3(.9,.45,.14)*pow(m,4.)*1.3;o=vec4(c*k*(1.-.45*length(q)),1);}''')
SUN=Pass(N3+'''uniform float t,r,k;uniform vec2 c0;void main(){vec2 q=((uv-.5)*vec2(1.7778,1)-c0)/r;float d=length(q);vec3 c=vec3(0);
if(d<1.){float z=sqrt(1.-d*d);vec3 p=vec3(q,z);float a=t*.02;p.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*p.xz;float g=fb3(p*22.+fb3(p*9.)*2.+t*.05);float l=fb3(p*3.5+2.);float fil=smoothstep(.55,.72,fb3(p*6.+9.));float b=.55+.9*g+.35*(l-.5);b*=1.-.35*fil*(1.-z);float ld=.32+.68*pow(z,.6);c=mix(vec3(1.,.30,.04),vec3(1.,.66,.26),clamp(b*ld,0.,1.))*pow(b*ld,1.5)*2.3;}
float an=atan(q.y,q.x);float ra=fb3(vec3(cos(an)*3.,sin(an)*3.,t*.05))*1.3;float e=max(d-1.,0.);c+=step(1.,d)*vec3(1.,.55,.22)*(.9*exp(-e*9.)+.30*exp(-e*2.2)*ra);o=vec4(c*k,1);}''')
CELL=Pass(N3+'''uniform float z,k,t;vec2 r2(vec2 p){return vec2(h1(p),h1(p+17.3));}
void main(){vec2 q=(uv-.5)*vec2(1.7778,1)*z+vec2(3.3,1.7);vec2 i=floor(q);float a=9.,b=9.;vec2 id;for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++){vec2 g=i+vec2(x,y);vec2 p=g+.5+(r2(g)-.5)*.75;float d=length(q-p);if(d<a){b=a;a=d;id=g;}else if(d<b)b=d;}
float w=b-a;float wall=exp(-w*w*90.);float n=fb3(vec3(q*5.,2.));vec3 c=mix(vec3(.60,.42,.14),vec3(.90,.76,.42),h1(id+3.)*.5+.5*n)*(.35+.5*smoothstep(0.,.5,w));c=mix(c,vec3(1.,.93,.70)*1.1,wall*.8);c+=vec3(.9,.8,.5)*.5*pow(max(0.,1.-length(q-i-.3)*1.6),4.)*h1(id);o=vec4(c*k*.8*(1.-.3*length(uv-.5)),k);}''')
# nucleon / electron clusters: shaded ball impostors with contact shadow
BSP=ctx.program(vertex_shader='''#version 330
in vec2 k;in vec4 pr;in vec4 col;uniform mat3 R;uniform vec3 C;uniform float F;out vec2 e;flat out vec3 c;flat out vec4 cl;flat out float r;
void main(){c=(pr.xyz-C)*R;r=pr.w;cl=col;float d=-c.z;float g=r*d/sqrt(max(d*d-r*r,1e-6))*1.04;vec3 v=c;v.xy+=k*g*1.02;e=v.xy;gl_Position=vec4(v.x*F*9./16.,v.y*F,(-v.z*1.002-.4),-v.z);}''',
fragment_shader='''#version 330
in vec2 e;flat in vec3 c;flat in vec4 cl;flat in float r;out vec4 o;uniform mat3 R;uniform float key;
void main(){vec3 d=normalize(vec3(e,c.z));float b=dot(d,c),h=b*b-dot(c,c)+r*r;if(h<0.)discard;float t=b-sqrt(h);vec3 p=d*t,n=(p-c)/r;vec3 L=normalize(vec3(-.62,.80,.30))*R;L=normalize(vec3(-.6,.62,.5));
float w=max(dot(n,L)*.75+.25,0.);float f=pow(1.-max(-dot(n,d),0.),3.);vec3 hh=normalize(L-d);float s=pow(max(dot(n,hh),0.),70.);vec3 q=cl.rgb*(w*1.35*key+.10)*mix(.35,1.,cl.a)+f*cl.rgb*.7*cl.a+s*.8*key;o=vec4(q,1);
gl_FragDepth=clamp(1.-1./(1.+t*.05)*1.,0.,1.);}''')
qk=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes());bb=ctx.buffer(reserve=400*32,dynamic=True);bva=ctx.vertex_array(BSP,[(qk,'2f','k'),(bb,'4f 4f/i','pr','col')])
dep=ctx.depth_renderbuffer((W,H),samples=4);bcol=ctx.renderbuffer((W,H),4,samples=4,dtype='f2');bfb=ctx.framebuffer([bcol],dep)
def balls(P,p,r,col,ao,key=1.,k=1.):
    n=len(p);d=np.zeros((n,8),'f4');d[:,:3]=p;d[:,3]=r;d[:,4:7]=col;d[:,7]=ao;bb.write(d.tobytes())
    bfb.use();bfb.clear(0,0,0,0,1.);ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);BSP['R']=tuple(P.R.T.ravel().astype('f4'));BSP['C']=tuple(P.p);BSP['F']=float(P.F);BSP['key']=float(key);bva.render(moderngl.TRIANGLE_STRIP,4,instances=n);ctx.disable(moderngl.DEPTH_TEST)
    ctx.copy_framebuffer(layf,bfb);add();ov(fb,s=lay,k=float(k))
def pack(n,seed=1,flat=1.):
    """n unit-diameter balls relaxed under a central pull with hard cores"""
    g=np.random.default_rng(seed);p=g.normal(size=(n,3))*n**(1/3)*.6
    for it in range(500):
        p*=.985 if it<350 else .997
        for _ in range(3):
            d=p[:,None]-p[None];D=np.linalg.norm(d,axis=-1)+np.eye(n)*9;o=np.maximum(1.-D,0)*.5;p=p+(d/D[...,None]*o[...,None]).sum(1)*.8
    return p-p.mean(0)
import os
def pk(n,seed=1):
    f=f'cache/pack{n}_{seed}.npy'
    if not os.path.exists(f): np.save(f,pack(n,seed))
    return np.load(f)
def aoc(p,R): r=np.linalg.norm(p,axis=1);return np.clip((r/R)**2.2,.0,1)
# electron clouds: points drawn from solved orbitals. Slater/Clementi-Raimondi exponents (carbon 1s 5.673, 2s 3.217/2, 2p 3.136/2)
def cloud(n,sh,seed=2):
    """sh: list of (electrons, n, exponent) radial shells r^(2n) exp(-2 zeta r); returns points in units of bohr"""
    g=np.random.default_rng(seed);out=[];tot=sum(s[0] for s in sh)
    for ne,nn,z in sh:
        m=int(n*ne/tot);r=g.gamma(2*nn+1,1/(2*z),m);v=g.normal(size=(m,3));out.append(v/np.linalg.norm(v,axis=1)[:,None]*r[:,None])
    return np.concatenate(out)
CARB=cloud(9000,[(2,1,5.6727),(2,2,1.6083),(2,2,1.5679)])
HYD=cloud(6000,[(1,1,1.)],5)
g_=np.random.default_rng(9);PHS=g_.uniform(0,6.28,20000)
def edots(P,pts,s,col,k,size,t,c=(0,0,0),tw=1.):
    xy,z=P(pts*s+np.array(c));a=.55+.45*np.sin(PHS[:len(pts)]+t*2.6*tw);r=np.clip(size*P.F*540/z,1.1,60);dots(xy,r,np.array(col)[None]*(k*a*np.clip((size*P.F*540/z)/1.1,.15,1)**1.)[:,None])
def glow(P,c,r,col): xy,z=P(np.array([c],float));R=r*P.F*540/z[0];blob(xy[0,0],xy[0,1],R,R,np.array(col))
