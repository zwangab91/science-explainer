from eng import *
import moderngl
A=.125;NX,NY=640,144;SC=.1;Lx,Ly=NX*A,NY*A
dep=ctx.depth_renderbuffer((W,H));fbd=ctx.framebuffer([hdr],dep)
# supersampled raster: draw at 2x then box down into hdr
ssT=tex(W*2,H*2);ssF=ctx.framebuffer([ssT],ctx.depth_renderbuffer((W*2,H*2)))
blit=Pass('uniform sampler2D s;uniform float w;void main(){o=vec4(texture(s,uv).rgb*w,0.);}')
VSH='''#version 330
in vec3 p;in vec3 n;in vec4 c;out vec3 P,N;out vec4 C;uniform vec3 cp;uniform mat3 R;uniform float foc;
void main(){P=p;N=n;C=c;vec3 q=R*(p-cp);float zn=.05,zf=40.;gl_Position=vec4(q.x*foc/960.,q.y*foc/540.,(zf+zn)/(zf-zn)*q.z-2.*zf*zn/(zf-zn),q.z);}'''
LIT='''
uniform vec3 cp;in vec3 P,N;in vec4 C;out vec4 o;
float D_(float nh,float a2){float d=nh*nh*(a2-1.)+1.;return a2/(3.1416*d*d);}
float sq(vec3 d,vec3 c,vec3 u,vec3 v,vec2 s,float e){float z=dot(d,c);if(z<=0.)return 0.;vec2 q=vec2(dot(d,u),dot(d,v))/z;return smoothstep(s.x+e,s.x-e,abs(q.x))*smoothstep(s.y+e,s.y-e,abs(q.y));}
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.010,.012,.018),vec3(.030,.036,.052),d.y*.5+.5);float e=.05+r;
 vec3 a=normalize(vec3(-.55,.75,.35)),b=normalize(vec3(.85,.35,.25)),g=normalize(vec3(-.1,.45,-.9));vec3 Y=vec3(0,1,0);
 c+=vec3(1.,.93,.84)*1.8*sq(d,a,normalize(cross(Y,a)),normalize(cross(a,cross(Y,a))),vec2(.55,.32),e)/(1.+r*2.);
 c+=vec3(.55,.72,1.)*1.2*sq(d,b,normalize(cross(Y,b)),Y,vec2(.2,.8),e)/(1.+r*2.);
 c+=vec3(.55,.72,1.)*.8*sq(d,g,normalize(cross(Y,g)),Y,vec2(1.2,.10),e)/(1.+r*2.);return c;}
vec3 lit(vec3 n,vec3 v,vec3 alb,vec3 f0,float r){vec3 L[3]=vec3[3](normalize(vec3(-.55,.75,.40)),normalize(vec3(.85,.40,.25)),normalize(vec3(-.2,.45,-.9)));vec3 K[3]=vec3[3](vec3(1.,.93,.84)*1.8,vec3(.55,.72,1.)*.7,vec3(.7,.8,1.)*.6);vec3 c=vec3(0);
 for(int i=0;i<3;i++){float nl=max(dot(n,L[i]),0.);vec3 h=normalize(L[i]+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);c+=K[i]*nl*(alb*.7+(f0+(1.-f0)*pow(1.-vh,5.))*min(D_(nh,max(r*r*r*r,.0004)),14.)*.12/(.3+.7*max(dot(n,v),.05)));}
 float fr=pow(1.-max(dot(n,v),0.),5.);return c+alb*mix(vec3(.03),vec3(.09,.11,.15),n.y*.5+.5)*1.5+env(reflect(-v,n),r)*(f0+(max(vec3(1.-r),f0)-f0)*fr);}
'''
GP=ctx.program(vertex_shader=VSH,fragment_shader='#version 330\n'+LIT+'''
uniform sampler2D V,D,Q;uniform float E0,E1,f0_,f1_,l0,l1,dg,pg,t,con,flaw,amb,rel;uniform vec3 dc;
void main(){vec3 v=normalize(cp-P);if(C.a<.5){o=vec4(lit(normalize(N),v,C.rgb*.12,C.rgb,.25)*amb,1);return;}
 if(C.a<.8){if(flaw>.5&&P.y>.012){o=vec4(lit(normalize(N),v,vec3(.20,.085,.03),vec3(.05),.4)*amb,1);return;}o=vec4(lit(normalize(N),v,C.rgb,vec3(.10),.3)*amb,1);return;}
 vec2 uv=vec2(P.x/8.+.5,(.9-P.z)/1.8);float h=texture(V,uv).r;vec2 px=vec2(1./640.,1./144.);vec2 g=vec2(texture(V,uv+vec2(px.x,0)).r-texture(V,uv-vec2(px.x,0)).r,texture(V,uv+vec2(0,px.y)).r-texture(V,uv-vec2(0,px.y)).r)/.025*.5;
 vec3 n=rel>0.?normalize(cross(dFdx(P),dFdy(P))):vec3(0,1,0);if(n.y<0.)n=-n;if(flaw>.5)n=normalize(vec3(-g.x*rel,1.,g.y*rel));float G=length(g)*.1+1e-4; // |grad V| per unit l
 vec3 alb=vec3(.022,.030,.055);vec3 F=vec3(.12,.14,.19);float fm=flaw*smoothstep(1.,4.,h);
 if(flaw>.5){alb=mix(alb,vec3(.20,.085,.03),fm);F=mix(F,vec3(.10,.07,.05),fm);}
 vec3 c=lit(n,v,alb,F,.28)*amb;
 float w=fwidth(h)+1e-5;
 if(con>0.){float k=abs(fract(h/.09+.5)-.5)*.09;c+=vec3(.10,.15,.28)*con*smoothstep(w*1.4,0.,k)*smoothstep(.09,.02,w);}
 float a=smoothstep(E0+w,E0-w,h)*f0_,b=smoothstep(E1+w,E1-w,h)*f1_;
 c+=vec3(.012,.085,.16)*a*(.8+.2*sin(P.x*3.+t));c=mix(c,c*.35+vec3(.55,.24,.03)*.55,b*.55);
 float wl=max(.32*G,w*1.3);float e0=(h-E0)/wl,e1=(h-E1)/max(.22*G,w*1.2);
 c+=vec3(.10,.68,1.)*1.5*l0*exp(-e0*e0);c+=vec3(1.,.55,.10)*1.2*l1*exp(-e1*e1);
 if(dg>0.){float d=texture(D,uv).r;d=pow(max(d,0.),.62);c+=mix(dc,vec3(.75,.95,1.),d*d*.75)*d*dg*(1.-fm*.9);}
 if(pg>0.)c+=texture(Q,vec2(uv.y,.5)).rgb*pg;
 o=vec4(c,1);}''')
FL=Pass('''uniform vec3 cp;uniform mat3 R;uniform float foc,wt,amb,gl;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
void main(){vec3 rd=normalize(vec3((gl_FragCoord.xy-vec2(W2,H2))/foc,1.)*R);vec3 c=vec3(.006,.008,.014)*(1.+rd.y);float th=(-.2-cp.y)/rd.y;if(th>0.&&th<40.){vec3 p=cp+rd*th;float r=length(p.xz-vec2(-.6,-.4));vec3 a=vec3(.020,.024,.036)*exp(-r*r*.045)*amb;vec2 q=abs(p.xz)-vec2(4.1,.9);float d=length(max(q,0.))+min(max(q.x,q.y),0.);a*=1.-.8*exp(-max(d,0.)*3.5);
 a+=gl*vec3(.02,.10,.16)*exp(-max(d,0.)*3.)*.5;c+=a*exp(-th*.06);}o=vec4(c*wt,1.);}'''.replace('W2','1920.').replace('H2','1080.'))
def cube(lo,hi,c):
    v=[];lo=np.array(lo,float);hi=np.array(hi,float)
    for ax in range(3):
        for s in(0,1):
            n=np.zeros(3);n[ax]=1 if s else -1;b,d=(ax+1)%3,(ax+2)%3
            for u,w in((0,0),(1,0),(0,1),(0,1),(1,0),(1,1)):
                p=np.zeros(3);p[ax]=(hi if s else lo)[ax];p[b]=(hi if u else lo)[b];p[d]=(hi if w else lo)[d];v.append([*p,*n,*c])
    return np.array(v,'f4')
_V=np.load('cache/V.npy').astype(float)
def bil(M,X,Y): # sample a map at (X,Y) in l
    from scipy.ndimage import map_coordinates
    return map_coordinates(M,[np.clip(np.asarray(X)/Lx*M.shape[0]-.5,0,M.shape[0]-1),np.clip(np.asarray(Y)/Ly*M.shape[1]-.5,0,M.shape[1]-1)],order=1)
class Chip:
    def __init__(s,V,hs,Hm=None):
        s.V=V;s.hs=hs;s.Hm=V if Hm is None else Hm
        nx,ny=min(V.shape[0],640),V.shape[1];X=np.linspace(0,Lx,nx+1);Y=np.linspace(0,Ly,ny+1);gx,gy=np.meshgrid(X,Y,indexing='ij');h=s.h(gx,gy)
        P=np.stack([(gx-Lx/2)*SC,h,.9-gy*SC],-1);f=lambda P,n,c:np.concatenate([P,np.broadcast_to(np.array([*n,*c],float),P.shape[:-1]+(7,))],-1)
        G=f(P,(0,1,0),(0,0,0,1.));q=np.stack([G[:-1,:-1],G[1:,:-1],G[:-1,1:],G[:-1,1:],G[1:,:-1],G[1:,1:]],2).reshape(-1,10)
        def skirt(L,n): B=L.copy();B[:,1]=-.2;a,b=f(L,n,(.03,.035,.05,.7)),f(B,n,(.03,.035,.05,.7));return np.stack([a[:-1],b[:-1],a[1:],a[1:],b[:-1],b[1:]],1).reshape(-1,10)
        g=(1.,.70,.30,0.)
        q=np.concatenate([q,skirt(P[:,0],(0,0,1)),skirt(P[:,-1],(0,0,-1)),skirt(P[0],(-1,0,0)),skirt(P[-1],(1,0,0)),cube((-4.35,-.2,-.9),(-4.,.10,.9),g),cube((4.,-.2,-.9),(4.35,.10,.9),g)]).astype('f4')
        s.n=len(q);s.va=ctx.vertex_array(GP,[(ctx.buffer(q.tobytes()),'3f 3f 4f','p','n','c')]);s.T=ctx.texture(V.shape,1,V.T.astype('f4').tobytes(),dtype='f4');s.T.filter=(moderngl.LINEAR,)*2;s.T.repeat_x=s.T.repeat_y=False
    def h(s,X,Y): return np.clip(bil(s.Hm,X,Y),-1,8)*s.hs
    def pos(s,X,Y,up=.02): return np.stack([(np.asarray(X)-Lx/2)*SC,s.h(X,Y)+up,.9-np.asarray(Y)*SC],-1)
DT=ctx.texture((320,72),1,dtype='f4');DT.filter=(moderngl.LINEAR,)*2;DT.repeat_x=DT.repeat_y=False
QTx=ctx.texture((1024,1),3,dtype='f4');QTx.filter=(moderngl.LINEAR,)*2;QTx.repeat_x=False
flat=Chip(np.zeros((40,18)),.0);_y=(np.arange(NY)+.5)*A;_w=np.maximum(np.maximum(3.0-_y,_y-(Ly-3.0)),0)/3.0;WALL=2.6*_w**2;dirt=Chip(_V,.62,_V-WALL[None])
def draw(ch,cam,w=1.,t=0.,E0=0.,E1=0.,f0=0.,f1=0.,l0=0.,l1=0.,D=None,dg=0.,dc=(.06,.55,1.),prof=None,pg=0.,con=0.,flaw=0.,amb=1.,rel=.9,gl=0.):
    if w<.003: return
    ssF.use();ctx.disable(moderngl.BLEND|moderngl.DEPTH_TEST);ssF.clear(0,0,0,0,depth=1.);FL(ssF,cp=cam.pos,R=cam.R,foc=cam.f*2,wt=1.,amb=float(amb),gl=float(gl));ssF.use()
    ctx.enable(moderngl.DEPTH_TEST)
    if D is not None: DT.write(np.ascontiguousarray(D.T,'f4').tobytes())
    if prof is not None: QTx.write(prof.astype('f4').tobytes())
    ch.T.use(0);DT.use(1);QTx.use(2)
    for k,v in dict(V=0,D=1,Q=2,E0=E0,E1=E1,f0_=f0,f1_=f1,l0=l0,l1=l1,dg=dg,pg=pg,t=t,con=con,flaw=flaw,amb=amb,rel=rel if ch.hs else 0.,foc=cam.f).items():
        if k in GP: GP[k]=v if isinstance(v,int) else float(v)
    GP['cp']=tuple(cam.pos);GP['R']=tuple(cam.R.astype('f4').T.ravel());GP['dc']=tuple(dc)
    ch.va.render(moderngl.TRIANGLES,ch.n);ctx.disable(moderngl.DEPTH_TEST);fb.use();add();blit(fb,s=ssT,w=float(w))
def cleardepth(): ssF.use();ssF.clear(0,0,0,0,depth=1.)
def electrons(cam,P,k=1.,col=(.35,.80,1.),r=.022,glow=2.6):
    """small bright balls with a halo"""
    if len(P)==0: return
    xy,z=cam(P);k=np.broadcast_to(np.asarray(k,float),(len(P),));R_=cam.px(z)*r;c=np.array(col,float);c=np.broadcast_to(c,(len(P),3))
    dots(xy,R_*glow,c*k[:,None]*.42,2);dots(xy,R_*1.02,c*k[:,None]*.75+.0,3,a=k*.9);dots(xy-np.stack([R_*.28,R_*.30],1),R_*.55,np.ones((len(P),3))*k[:,None]*.65,2)
def field(cam,t,k,n=(17,5),top=1.6,y0=.03,al=1.):
    """magnetic field threading the chip, running down"""
    if k<.01: return
    for i in range(n[0]):
        for j in range(n[1]):
            x=(i+.5)/n[0]*8-4;z=.9-(j+.5)/n[1]*1.8;y=np.linspace(top,y0,26);P=np.stack([np.full(26,x),y,np.full(26,z)],1);xy,zz=cam(P);ph=(y*1.3+t*.9+(i*.37+j*.61))%1.;b=(.10+.9*np.exp(-((ph-.5)/.16)**2))*ss(top,top*.55,y)
            line(xy,np.array([.42,.20,1.])*(k*al*.55*b)[:,None],cam.px(zz)*.006)
