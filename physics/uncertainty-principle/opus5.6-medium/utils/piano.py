from eng import *
ms=ctx.framebuffer([ctx.renderbuffer((W,H),4,samples=4,dtype='f2')],ctx.depth_renderbuffer((W,H),samples=4));rt=tex(W,H);rf=ctx.framebuffer([rt])
def rbox(x0,x1,y0,y1,z0,z1,b):
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;V=[]
    S=[np.array(s) for s in np.ndindex(2,2,2)]
    P={}
    for s in S:
        g=1-2*s
        for ax in range(3): q=g*(h-b);q=q.astype(float);q[ax]=g[ax]*h[ax];P[(tuple(s),ax)]=(c+q,np.eye(3)[ax]*g[ax])
    def quad_(a,b_,c_,d): V.extend([a,b_,c_,c_,b_,d])
    for ax in range(3):
        o=[i for i in range(3) if i!=ax]
        for s0 in(0,1):
            k=lambda i,j:(lambda s:P[(tuple(s),ax)])([s0 if m==ax else (i if m==o[0] else j) for m in range(3)]);quad_(k(0,0),k(1,0),k(0,1),k(1,1))
        # chamfer edges parallel to ax
        for i in(0,1):
            for j in(0,1):
                f=lambda e,which:P[(tuple([e if m==ax else (i if m==o[0] else j) for m in range(3)]),o[which])];quad_(f(0,0),f(1,0),f(0,1),f(1,1))
    for s in S: V.extend([P[(tuple(s),a)] for a in range(3)])
    return np.array([np.r_[p,n] for p,n in V])
WH=[0,2,3,5,7,8,10] # semitones above A of the white keys
KEY=[];M=[];NW=28;n0=45 # A2..A6
def mk(x0,x1,y0,y1,z0,z1,b,k,mat):
    v=rbox(x0,x1,y0,y1,z0,z1,b);M.append(np.c_[v,np.full(len(v),k),np.full(len(v),mat)])
for w_ in range(NW+1):
    m=n0+12*(w_//7)+WH[w_%7];KEY.append(m);x=w_-NW/2;mk(x-.475,x+.475,-.8,0,-3,3,.045,len(KEY)-1,0)
    if w_<NW and WH[w_%7] in(0,3,5,8,10): KEY.append(m+1);mk(x+.5-.28,x+.5+.28,-.5,.5,-3,.8,.07,len(KEY)-1,1)
mk(-NW/2-1.6,NW/2+1.6,-1.0,1.1,-4.2,-3.05,.12,-1,2);mk(-NW/2-1.6,-NW/2-.55,-1,.5,-3.05,3.3,.12,-1,2);mk(NW/2+.55,NW/2+1.6,-1,.5,-3.05,3.3,.12,-1,2);mk(-NW/2-1.6,NW/2+1.6,-1.2,-.62,3.06,3.7,.1,-1,2)
KEY=np.array(KEY);HZ=440*2.**((KEY-69)/12);KX=np.array([ (m[:,0].min()+m[:,0].max())/2 for m in M[:len(KEY)]])
M=np.concatenate(M);vbo=ctx.buffer(M.astype('f4').tobytes());nk=len(KEY)
PR=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec3 n;in vec2 m;uniform mat3 R;uniform vec3 cp;uniform float foc;out vec3 P,N;flat out vec2 M_;void main(){P=p;N=n;M_=m;vec3 q=R*(p-cp);float zn=.5,zf=100.;gl_Position=vec4(q.x*foc/960.,q.y*foc/540.,(q.z*(zf+zn)-2.*zf*zn)/(zf-zn),q.z);}',
fragment_shader='''#version 330
in vec3 P,N;flat in vec2 M_;out vec4 o;uniform vec3 cp;uniform float E[60];uniform float kx[60];uniform float wt;
void main(){vec3 n=normalize(N),v=normalize(cp-P);int k=int(M_.x+.5);float mt=M_.y;vec3 al=mt<.5?vec3(.50,.50,.52):mt<1.5?vec3(.012):vec3(.018,.014,.012);float ro=mt<.5?.28:.2;
vec3 c=al*vec3(.012,.016,.026)*(1.+n.y);vec3 L[2]=vec3[2](vec3(-14,12,-9),vec3(13,15,6));vec3 K[2]=vec3[2](vec3(.45,.68,1.)*85.,vec3(.7,.8,1.)*26.);
for(int i=0;i<2;i++){vec3 l=L[i]-P;float d2=dot(l,l);l/=sqrt(d2);vec3 h=normalize(l+v);float nl=max(dot(n,l),0.),nh=max(dot(n,h),0.),a2=ro*ro*ro*ro;float d=nh*nh*(a2-1.)+1.;c+=K[i]/d2*nl*(al/3.14+.04*a2/(3.14*d*d));}
vec3 A=vec3(1.,.46,.09);float s=0.;for(int i=0;i<'''+str(nk)+''';i++){float x=P.x-kx[i];s+=E[i]/(1.+2.2*x*x);}
c+=A*s*(mt<.5?.030:.012)*(.4+.6*max(n.y,0.))*(mt<1.5?1.:1.6);
if(k>=0&&M_.x>-.5){float g=E[k];float fr=mt<.5?1.:.9;c=mix(c,c*.6,g*.5);c+=A*g*fr*(.55+.6*max(n.y,0.))*(1.1+.25*P.z/3.);c+=vec3(1.,.8,.5)*g*g*.25;}
o=vec4(c*wt,1);}''')
vao=ctx.vertex_array(PR,[(vbo,'3f 3f 2f','p','n','m')]);cop=Pass('uniform sampler2D s;void main(){o=texture(s,uv);}')
def draw(cam,E,w):
    e=np.zeros(60,'f4');e[:nk]=E;x=np.zeros(60,'f4');x[:nk]=KX
    ms.use();ctx.clear(0,0,0,0,depth=1.);ctx.enable(moderngl.DEPTH_TEST);ctx.disable(moderngl.BLEND)
    PR['R']=tuple(cam.R.T.ravel());PR['cp']=tuple(cam.pos);PR['foc']=float(cam.f);PR['E'].write(e.tobytes());PR['kx'].write(x.tobytes());PR['wt']=float(w);vao.render()
    ctx.disable(moderngl.DEPTH_TEST);ctx.copy_framebuffer(rf,ms);add();cop(fb,s=rt)
def lit(sig):  # exact power spectrum of exp(-t^2/4sig^2)*cos(2 pi 440 t), relative to its peak
    sf=1/(4*np.pi*sig);S=lambda f:(np.exp(-(f-440)**2/4/sf**2)+np.exp(-(f+440)**2/4/sf**2))**2;return S(HZ)/S(np.arange(1.,4000)).max()
