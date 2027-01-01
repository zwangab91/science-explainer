from eng import *
import eng,json,world as wd,pizza as pz
from pizza import bokeh_env
_tex=eng._tex
_C=json.load(open(HERE+'/cues.json'));CU={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']};DUR=_C['dur']
q=lambda i,j=0,e=0:CU[(i,j)][e]
SER='cormorant-garamond-latin-600-normal';SERI='cormorant-garamond-latin-500-italic';SB='inter-latin-600-normal'
AMB=lin('#ffab33');CYA=lin('#5fd0ea');RED=lin('#ff4a2a')
def T(name,f):
    if name not in _tex:tex(name,f())
    return _tex[name]
def studio(s,env='cool',wood_=True,key=1.):
    if env=='cool':
        if 'envc' not in _tex:
            h,w=256,512;y=np.linspace(1,-1,h)[:,None];x=np.linspace(-1,1,w)[None];a=lin('#141a24')*(.7+.5*np.clip(y,0,1))[...,None]*np.ones((h,w,1));a+=lin('#27405a')*(np.exp(-((y-.12)/.22)**2)*(.55+.45*np.cos(3.14*x)))[...,None]*.8;a+=lin('#3a2a1c')*(np.exp(-((y-.05)/.12)**2)*np.exp(-((x-.35)/.18)**2))[...,None];_tex['envc']=u8(np.clip(a,0,1))
        s.envtex(_tex['envc'],1.)
    else:
        if 'bk' not in _tex:_tex['bk']=bokeh_env()
        s.envtex(_tex['bk'],1.)
    s.light((-.7*1,1.15,.75),(0,.05,0),.6,.6,np.array((27,23,17.5))*key);s.light((.9,.75,-.7),(0,.05,0),.7,.5,np.array((7,9,11.5))*key);s.light((.6,.5,1.4),(0,.1,0),.8,.6,np.array((2.4,2.7,3.2))*key)
    if wood_:s.mesh(plane(0,1.7,1.3,rep=1.2),s.mat((.62,.62,.62),.34,.04,tex=T('wood',lambda:wood(seed=3))))
def ant(pos,fwd,up,L=.02,phase=0.):
    # an ant: body of three parts, six legs in a tripod gait
    f=norm(np.array(fwd,float));u=norm(np.array(up,float));f=norm(f-u*(f@u));r=np.cross(f,u);M=np.stack([f,u,r],1)*L;ms=[]
    for c,s_ in(((-.36,.20,0),(.24,.16,.17)),((-.02,.20,0),(.17,.085,.085)),((.27,.22,0),(.135,.115,.125)),((-.13,.20,0),(.04,.06,.05))):ms.append(sphere(c,s_,16,24))
    for k,(x,sx) in enumerate(((.09,.30),(-.01,-.02),(-.09,-.34))):
        for sd in(-1,1):
            g=phase*2*np.pi+(np.pi if (k+(sd>0))%2 else 0);st=.10*np.cos(g);li=max(np.sin(g),0)*.07;hip=np.array([x,.18,sd*.06]);foot=np.array([sx+st,li,sd*.40]);kn=(hip+foot)/2+np.array([0,.20,sd*.05]);b=np.linspace(0,1,9)[:,None];ms.append(tube(hip*(1-b)**2+2*kn*b*(1-b)+foot*b**2,np.linspace(.022,.010,9),7))
    for sd in(-1,1):
        w=.03*np.sin(phase*5+sd);ms.append(tube([(.37,.27,sd*.05),(.50,.38+w,sd*.13),(.66,.29+w,sd*.20)],.010,6))
    m=join(ms);m.pop('uv',None);return xf(m,M,pos)
def antmat(s):return s.mat(lin('#3a130a'),.22,.06)
# ---------------------------------------------------------------- pizza shots
def pizza_state(n,t):
    d=pz.__dict__.setdefault('_mv',{})
    if n not in d:z=np.load(HERE+'/../data/'+n+'.npz');d[n]=(z['X'],z['e'],float(z['t0']))
    X,e,t0=d[n];k=np.clip((t-t0)*24,0,len(X)-1);i=int(k);j=min(i+1,len(X)-1);u=k-i;return X[i]*(1-u)+X[j]*u,e[i]*(1-u)+e[j]*u
def title(o,t,a,b):
    al=win(t,a,b,.9);o.text((960,850),'Curved Surfaces',150,font=SER,a=al);o.text((960,965),'Why folding a pizza slice keeps it stiff',42,font=SERI,a=win(t,a+.8,b,.9))
def s_hook(t):
    X,_=pizza_state('A',t);s=Scene();pz.build(s,X);e=path(t,[(0,(.36,.40,.46)),(q('a1',1)+.8,(.38,.36,.47)),(q('a2')-.2,(.42,.27,.47)),(q('a2')+2.6,(.56,.31,.33)),(q('a4'),(.60,.30,.20)),(q('b1'),(.50,.34,.36))]);a=path(t,[(0,(.0,.205,0)),(q('a1',1)+1.,(.0,.175,0)),(q('a2')+1.,(.01,.20,0)),(q('a4'),(.0,.215,0)),(q('a4',2,1),(-.0,.20,0)),(q('b1'),(.0,.18,0))])
    cam=dict(eye=e,at=a,fov=float(21.5-4.0*ramp(t,q('a2')+2.,q('a4'))*(1-ramp(t,q('a4'),q('a4',2,1)))),ap=.004,fd=np.linalg.norm(e-np.array([.03,.21,.02])));o=Over(finish(s.render(cam)))
    title(o,t,q('a4',2,1)+.35,q('b1')-.15);return o
def strainc(e,scale=.02):
    v=np.clip(e/scale,0,1);g=pz.geo();S=pz.smooth(v[:,None]);f=pz.RectBivariateSpline(np.arange(37)/36*pz.RR,np.linspace(-1,1,S.shape[1]),S[...,0],kx=1,ky=1);return np.clip(f.ev(np.broadcast_to(g['r'][:,None],g['sr'].shape),np.clip(g['sr'],-1,1)),0,1)[...,None]
def surfline(P0,n,h,a,b,sv=None,rv=None):
    g=pz.geo()
    if sv is not None:
        j=np.argmin(abs(g['s']-sv));i0,i1=[np.argmin(abs(g['r']-x)) for x in(a,b)];i0,i1=min(i0,i1),max(i0,i1);p=P0[i0:i1,j]+n[i0:i1,j]*(g['h'][i0:i1,j,None]*0+h)
    else:
        # straight across: every point the same distance from the crust
        jj=np.arange(*[np.argmin(abs(g['s']-x)) for x in(a,b)]);ii=np.array([np.argmin(abs(g['r']-rv/np.cos(g['s'][j]*pz.TH))) for j in jj]);p=P0[ii,jj]+n[ii,jj]*h;p=np.stack([gaussian_filter(p[:,k],5,mode='nearest') for k in range(3)],1)
    p=np.stack([gaussian_filter(p[:,k],3,mode='nearest') for k in range(3)],1);return p[::4]
def s_theory(t):
    X,e=pizza_state('B',t);s=Scene();psh=ramp(t,q('e4'),q('e4')+.5);v=ramp(t,q('e4')+.4,q('e4')+1.6)*(1-ramp(t,q('e4',1,1)+.1,q('e4',1,1)+.8));sc=None
    if v>0:w=strainc(e)**1.3*v;sc=1*(1-w)+w*np.array([3.2,.18,.10])
    push=None
    if psh>0:
        P0,n=pz.deform(X);g=pz.geo();i=np.argmin(abs(g['r']-.035));p=P0[i,150]+n[i,150]*(g['h'][i,150]+.002)+pz.OFF;push=p+[0,.12*(1-psh)+.14*ramp(t,q('e4',1,1)+.1,q('e4',1,1)+.8),0]
    P0,n=pz.build(s,X,sc,push,plate=False)
    # the two crossing lines: across (amber when bent, blue when straight) and along
    across=np.clip(ramp(t,q('e3')+.3,q('e3')+2.6),0,1);droop=np.clip(-(X[0,1])/.10,0,1)*(1-0);lw=ramp(t,q('e1',1)-.3,q('e1',1)+.8)*(1-ramp(t,q('e4')-.3,q('e4')+.2))
    if lw>.01:
        for kind,b in(('x',across),('l',min(droop*1.3,1))):
            c=CYA*(1-b)+AMB*b;m=s.mat((0,0,0),1,0,emit=c*1.6,flags=1|16)
            p=surfline(P0,n,.0155,-.80*lw,.80*lw,rv=.140) if kind=='x' else surfline(P0,n,.0145,.150-.118*lw,.150+.045*lw,sv=0);s.mesh(tube(p,.0013,8),m)
    e_=path(t,[(q('e1')-.3,(.42,.47,.42)),(q('e2')+.4,(.42,.43,.44)),(q('e2')+2.2,(.44,.31,.49)),(q('e3')+3,(.56,.33,.34)),(q('e4')+1.5,(.52,.30,.34)),(q('e5'),(.50,.30,.37))]);a=path(t,[(q('e1'),(.0,.205,0)),(q('e2')+1.6,(.02,.175,0)),(q('e3')+2.4,(.02,.205,0)),(q('e4')+2,(.02,.195,0))])
    cam=dict(eye=e_,at=a-np.array([0,.012,0]),fov=22.5,ap=.0035,fd=np.linalg.norm(e_-np.array([.03,.21,.02])));o=Over(finish(s.render(cam)))
    # bookkeeping line
    y=930;A=win(t,q('e1',1),q('e2')+.2,.4);o.text((960,y),'flat slice:   0 × 0 = 0',54,a=A,font=SB)
    B=win(t,q('e2')+.9,q('e3')+.4,.4)
    def eq(parts,al,yy=y):
        f=FN(SB,54);ws=[f.getlength(p) for p,_ in parts];x=960-sum(ws)/2
        for (p,c),w in zip(parts,ws):o.text((x+w/2,yy),p,54,col=c,a=al,font=SB);x+=w
    eq([('bend along',AM),('  ×  ',IV),('0 across',CY),('  =  0',IV)],B)
    eq([('bend across',AM),('  ×  ',IV),('0 along',CY),('  =  0',IV)],win(t,q('e3')+2.2,q('e4')+.1,.4))
    o.text((960,y),'red = stretched',48,col=(255,140,110),a=win(t,q('e4')+1.2,q('e5')-.1,.4),font=SB)
    o.text((960,1012),'Shape and stretch calculated for a 71 gram slice.',28,col=DIM,a=win(t,q('e2')+.9,q('e5')-.1,.5));return o
# ---------------------------------------------------------------- paper
PW,PL=.21,.30;RT=PL/(2*np.pi)*1.0005
TRI=np.array([(-.070,-.055),(.075,-.045),(-.005,.070)])   # triangle on the sheet: (u along roll, v across), metres
def paper_tex(pr,la,walk=False):
    k=6000;w,h=int(PL*k),int(PW*k);im=Image.new('RGB',(w,h),(238,233,221));n=fnoise(h,w,.6,4)*1.0;a=np.asarray(im).astype(np.float32)+n[...,None]*1.6;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);X=lambda p:(np.asarray(p)*[1,-1]+[PL/2,PW/2])*k
    P=np.vstack([TRI,TRI[:1]])
    for j in range(3):
        u=np.clip(pr*3-j,0,1)
        if u>0:d.line([tuple(X(P[j])),tuple(X(P[j]+(P[j+1]-P[j])*u))],fill=(28,52,92),width=11);[d.ellipse([*(X(c)-5.5),*(X(c)+5.5)],fill=(28,52,92)) for c in(P[j],P[j]+(P[j+1]-P[j])*u)]
    if la>0:
        for j in range(3):
            c=TRI[j];a,b=TRI[(j+1)%3]-c,TRI[(j+2)%3]-c;a1,a2=np.degrees(np.arctan2(-a[1],a[0])),np.degrees(np.arctan2(-b[1],b[0]));lo,hi=min(a1,a2),max(a1,a2)
            if hi-lo>180:lo,hi=hi,lo+360
            r=.019*k;p=X(c);o=Image.new('RGBA',im.size,(0,0,0,0));dd=ImageDraw.Draw(o);dd.pieslice([*(p-r),*(p+r)],lo,hi,fill=(226,122,24,int(150*la)));dd.arc([*(p-r),*(p+r)],lo,hi,fill=(200,90,10,int(255*la)),width=7);mid=np.radians((lo+hi)/2);tx=p+np.array([np.cos(mid),np.sin(mid)])*r*1.75;dd.text(tuple(tx),'%d°'%ANG[j],font=FN(SB,74),fill=(60,40,30,int(255*la)),anchor='mm');im.paste(o,(0,0),o)
            d=ImageDraw.Draw(im)
    return np.asarray(im)
def _ang():
    o=[]
    for j in range(3):a,b=TRI[(j+1)%3]-TRI[j],TRI[(j+2)%3]-TRI[j];o.append(np.degrees(np.arccos(a@b/np.linalg.norm(a)/np.linalg.norm(b))))
    r=[round(x) for x in o];r[2]=180-r[0]-r[1];return r
ANG=_ang()
def roll(uv,k,h=0.):
    u,v=uv[...,0],uv[...,1];lift=(1-np.cos(min(k*PL/2,np.pi)))/k if k>1e-4 else 0
    x=np.sin(k*u)/k if k>1e-4 else u;y=(np.cos(k*u)-1)/k if k>1e-4 else 0*u;n=np.stack([np.sin(k*u),np.cos(k*u),0*u],-1);p=np.stack([x,y+lift+.0012,-v],-1);return p+n*h,n
def paper(s,k,pr,la,c=(0,0),yaw=0.,name='pap',tx=None):
    U,Vv=np.meshgrid(np.linspace(-PL/2,PL/2,121),np.linspace(-PW/2,PW/2,25),indexing='ij');uv=np.stack([U,Vv],-1);p,n=roll(uv,k);A=rot((0,1,0),yaw);key=(name,round(pr,4),round(la,3))
    if _tex.get(name+'_k')!=key:tex(name,paper_tex(pr,la) if tx is None else tx);_tex[name+'_k']=key
    m=grid(p,np.stack([U/PL+.5,Vv/PW+.5],-1));m['n']=n.reshape(-1,3);s.mesh(xf(m,A,(c[0],0,c[1])),s.mat((.9,.9,.9),.7,.02,trans=.12,tex=_tex[name]));return A,np.array([c[0],0,c[1]])
def on_paper(a,k,A,c,h=0.):
    p,n=roll(np.asarray(a,float),k,h);return p@A.T+c,n@A.T
def ink_done(t):return np.clip((t-q('b1',1)-.1)/1.9,0,1)
def s_paper(t):
    s=Scene();studio(s,'cool');k=1/RT*ramp(t,q('b2')+.1,q('b2',0,1)+.7);pr=float(ink_done(t));la=ramp(t,q('b1',2),q('b1',2)+.8);yaw=.25;A,c=paper(s,k,pr,la,yaw=yaw)
    if 0<pr<1:
        P=np.vstack([TRI,TRI[:1]]);j=min(int(pr*3),2);u=pr*3-j;tip=P[j]+(P[j+1]-P[j])*u;tp,_=on_paper(tip,0,A,c);b=tp+np.array([.05,.13,.05]);d=norm(b-tp);s.mesh(tube([tp,tp+d*.014],np.array([.0004,.0032]),12),s.mat(lin('#e0b583'),.6));s.mesh(tube([tp+d*.014,b],.0034,6),s.mat(lin('#1d5b4f'),.3))
    ap=(t-q('b3')-.2)/7.5
    if t>q('b3')-.2:
        P=np.vstack([TRI,TRI[:1]]);w=1.10+ap*.62;j=int(w)%3;u=w%1;pp=P[j]+(P[j+1]-P[j])*u;dd=P[j+1]-P[j];p0,n0=on_paper(pp,k,A,c);p1,_=on_paper(pp+dd*.02,k,A,c);s.mesh(ant(p0,p1-p0,n0,.017,t*2.6),antmat(s))
    e=path(t,[(q('b1')-.2,(.05,.50,.42)),(q('b1',2,1),(.10,.40,.40)),(q('b2',1)+.5,(.30,.24,.38)),(q('b2',2,1)+.3,(.32,.22,.36)),(q('b3')+2.4,(.13,.235,.24)),(q('b4'),(.18,.24,.22))]);a=path(t,[(q('b1'),(0,.0,0)),(q('b2',1),(0,.045,0)),(q('b2',2,1)+.3,(0,.045,0)),(q('b3')+2.4,(.0,.062,0))])
    cam=dict(eye=e,at=a,fov=30,ap=.003,fd=np.linalg.norm(e-np.array([0,.05 if k>5 else 0,.02])));o=Over(finish(s.render(cam)));o.text((960,960),f'{ANG[0]}° + {ANG[1]}° + {ANG[2]}° = 180°',58,font=SB,a=win(t,q('b1',2)+.6,q('b2')+.3,.4));o.text((960,960),f'still {ANG[0]}° + {ANG[1]}° + {ANG[2]}° = 180°',54,font=SB,a=win(t,q('b3',1),q('b4')-.1,.4));return o
def line_tex(kind):
    # latitude/longitude lines on a cream ball
    h,w=1500,3000;a=np.ones((h,w,3),np.float32)*lin('#efe6d2');n=fnoise(h,w,1.,7);a*=(1+.012*n)[...,None];y=(np.arange(h)+.5)/h*180;x=(np.arange(w)+.5)/w*360
    sn=np.maximum(np.sin(np.radians(y)),.02);m=np.maximum((np.abs((y+7.5)%15-7.5)<.28)[:,None]*1.,(np.abs((x+7.5)%15-7.5)[None]*sn[:,None]<.28)*1.);m=gaussian_filter(m.astype(np.float32),1.0);a=a*(1-m[...,None]*.42)+lin('#7c8fa0')*m[...,None]*.42;return u8(a)
def s_two(t):
    s=Scene();studio(s,'cool');A,c=paper(s,1/RT,1.,1.,c=(-.16,0),yaw=.5);r=.075;s.mesh(sphere((.15,r,0),r,64,128),s.mat((.95,.95,.95),.3,.04,tex=T('grid',lambda:line_tex(0))))
    e=path(t,[(q('b4'),(.06,.24,.60)),(q('c1'),(.0,.21,.56))]);cam=dict(eye=e,at=(0,.055,0),fov=33,ap=.003);o=Over(finish(s.render(cam)))
    o.text((590,890),'curved only from outside',44,a=win(t,q('b4',1)-.1,q('c1'),.4),font=SB,col=CY);o.text((1330,890),'curved in itself',44,a=win(t,q('b4',2)-.1,q('c1'),.4),font=SB,col=AM);return o
# ---------------------------------------------------------------- Gauss's number
def glow(s,p,c,r=.0016,g=1.7):s.mesh(tube(p,r,8),s.mat((0,0,0),1,0,emit=np.asarray(c)*g,flags=1|16))
def prof_surface(a,b,c0,n=64,m=128):return sphere(c0,(b,a,b),n,m)
OBJ=dict(egg=(-.36,0),ball=(-.12,0),chip=(.13,0),tube=(.40,0))
def chip_h(x,z,a=.052,b=.036):return .30*(x*x/(2*.030)-z*z/(2*.022))*1.0
def chip_mesh(c,y0):
    R_=np.linspace(0,1,60);ph=np.linspace(0,2*np.pi,129);x=R_[:,None]*.058*np.cos(ph);z=R_[:,None]*.041*np.sin(ph);P3=np.stack([x+c[0],y0+chip_h(x,z),z+c[1]],-1);uv=np.stack([x/.13+.5,z/.13+.5],-1);t=grid(P3,uv,wrap=False)
    dx=.6*x/.030*.5*1.0;nx=-.30*x/.030;nz=.30*z/.022;N=norm(np.stack([nx,np.ones_like(nx),nz],-1));t['n']=N.reshape(-1,3);b=grid(P3-N*.0013,uv);b['n']=-N.reshape(-1,3);return join([t,b])
def chip_tex():
    h=w=1200;n=fnoise(h,w,1.5,31,lo=5);n2=fnoise(h,w,1.,32,lo=25);v=np.clip(.5+.25*n+.12*n2,0,1)[...,None];a=lin('#eeb850')*(1-v)+lin('#f7d98c')*v;b=np.clip((n+.6*n2-1.5)*1.2,0,1)[...,None];a=a*(1-b*.6)+lin('#a8611c')*b*.6;y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j];e=np.clip((np.hypot(x/.89,y/.63)-.86)/.16,0,1)[...,None];a=a*(1-.55*e)+lin('#b06a22')*.55*e;d=fnoise(h,w,.4,33);a=np.where((d>3.1)[...,None],lin('#8a2f12'),a);return u8(np.clip(a,0,1))
def stand(s,x,z,h,r=.02):
    ph=np.linspace(0,2*np.pi,49);pr=np.array([(0,h),(r*.35,h),(r*.35,h-.004),(r*.16,h-.012),(r*.16,.014),(r*.9,.006),(r,.003),(r,0)]);p=np.stack([pr[:,:1]*np.sin(ph)+x,np.broadcast_to(pr[:,1:],(8,49)),pr[:,:1]*np.cos(ph)+z],-1);m=grid(p);s.mesh(m,s.mat((.93,.66,.33),.22,metal=1))
def s_number(t):
    s=Scene();studio(s,'cool');OF=.0012
    ex,bx,cx,tx=[OBJ[k][0] for k in('egg','ball','chip','tube')]
    # rugby-ball shaped egg: long axis along x
    ea,eb,ey=.070,.045,.045;m=sphere((0,0,0),(eb,ea,eb),64,128);m=xf(m,rot((0,0,1),np.pi/2),(ex,ey,0));s.mesh(m,s.mat(lin('#e9d9c2'),.42,.04))
    r=.05;s.mesh(sphere((bx,r,0),r,64,128),s.mat(lin('#b3261a'),.10,.05))
    cy=.055;stand(s,cx,0,cy-.0014,.022);s.mesh(chip_mesh((cx,0),cy),s.mat((.95,.95,.95),.5,.04,tex=T('chip',chip_tex)))
    A,c=paper(s,1/RT,1.,1.,c=(tx,0),yaw=0.);ttop=2*RT
    g=lambda a,b:ramp(t,a,b)
    def arcs(p1,p2,c1,c2,u1,u2):
        for p,c_,u in((p1,c1,u1),(p2,c2,u2)):
            if u>.02:n=len(p);h=n//2;w=max(int(h*u),2);glow(s,p[h-w:h+w+1],c_)
    v=np.linspace(-1,1,61);dot=lambda p,u:s.mesh(sphere(p,.0036*u,14,20),s.mat((0,0,0),1,0,emit=(2.2,2.1,1.9),flags=1|16)) if u>.02 else None
    # points tilted toward the camera
    al=.62
    def ellp(a1,a2):  # a1 along long axis, a2 around it
        x=(ea+OF)*np.sin(a1);rr=(eb+OF)*np.cos(a1);return np.stack([ex+x,ey+rr*np.cos(a2),rr*np.sin(a2)],-1)
    dot(ellp(0,al),g(q('c1',1),q('c1',1)+.4));arcs(ellp(0*v,al+v*1.0),ellp(v*.95,al+0*v),AMB,lin('#ff5a3c'),g(q('c1',2)+.4,q('c1',2)+1.6),g(q('c1',2)+2.4,q('c1',2)+3.6))
    b0=np.array([0,np.cos(al),np.sin(al)]);b1=np.array([1.,0,0]);b2=np.array([0,-np.sin(al),np.cos(al)]);B=lambda d,a:np.array([bx,r,0])+(r+OF)*(b0*np.cos(a)[:,None]+d*np.sin(a)[:,None]);bb=q('c2');dot(B(b1,np.zeros(1))[0],g(bb-.2,bb+.2));arcs(B(b1,v*1.0),B(b2,v*1.0),AMB,AMB,g(bb+.4,bb+1.2),g(bb+.9,bb+1.9))
    cc=q('c3');X=v*.056;Z=v*.039;dot((cx,cy+OF,0),g(cc-.2,cc+.2));arcs(np.stack([cx+X,cy+OF+chip_h(X,0*X),0*X],-1),np.stack([cx+0*Z,cy+OF+chip_h(0*Z,Z),Z],-1),AMB,lin('#c78bff'),g(cc+.8,cc+1.7),g(cc+1.9,cc+2.9))
    tt=q('c4');th=v*1.3;zz=v*PW*.49;al2=.0;dot((tx,ttop+OF,0),g(tt-.2,tt+.2));RR=RT+OF;arcs(np.stack([tx+RR*np.sin(th),RT+.001+RR*np.cos(th),0*th],-1),np.stack([tx+0*zz,ttop+OF+.001+0*zz,zz],-1),AMB,CYA,g(tt+1.0,tt+2.),g(tt+2.7,tt+3.8))
    K=[(q('c1')-.2,(ex+.02,.21,.36),(ex,.05,0)),(q('c1',3),(ex+.09,.20,.31),(ex,.046,0)),(q('c2')+.4,(bx+.06,.19,.30),(bx,.044,0)),(q('c3')-.4,(bx+.10,.18,.29),(bx,.044,0)),(q('c3')+1.0,(cx+.13,.16,.25),(cx,.050,0)),(q('c4')-.4,(cx+.05,.17,.27),(cx,.050,0)),(q('c4')+1.,(tx+.20,.25,.38),(tx,.022,0)),(q('d1'),(tx+.25,.23,.36),(tx,.022,0))]
    e=path(t,[(a,b) for a,b,_ in K]);a=path(t,[(a_,c_) for a_,_,c_ in K]);cam=dict(eye=e,at=a,fov=30,ap=.0025,fd=np.linalg.norm(e-a)-.02);o=Over(finish(s.render(cam)))
    f=FN(SB,56)
    def eq(parts,al,y=930):
        ws=[f.getlength(p) for p,_ in parts];x=960-sum(ws)/2
        for (p,c_),w in zip(parts,ws):o.text((x+w/2,y),p,56,col=c_,a=al,font=SB);x+=w
    PU=(206,160,255);A2=(255,140,120)
    eq([('bend',AM),(' × ',IV),('bend',A2),(' = Gauss’s number',IV)],win(t,q('c1',3),q('c2')+.2));eq([('down',AM),(' × ',IV),('down',AM),(' = above zero',IV)],win(t,q('c2',1),q('c3')+.2));eq([('up',AM),(' × ',IV),('down',PU),(' = below zero',IV)],win(t,q('c3',1),q('c4')+.2));eq([('bend',AM),(' × ',IV),('0',CY),(' = 0',IV)],win(t,q('c4',3),q('d1')));return o
# ---------------------------------------------------------------- bending without stretching: catenoid -> helicoid
def assoc(U,V,th,c=.045):
    # Bonnet's family: every member has the same lengths on the surface. U around, V along.
    x=c*(np.cos(th)*np.cosh(V)*np.cos(U)+np.sin(th)*np.sinh(V)*np.sin(U));y=c*(np.cos(th)*np.cosh(V)*np.sin(U)-np.sin(th)*np.sinh(V)*np.cos(U));z=c*(np.cos(th)*V+np.sin(th)*U);N=np.stack([np.cos(U)/np.cosh(V),np.sin(U)/np.cosh(V),-np.tanh(V)],-1);return np.stack([x,z,y],-1),np.stack([N[...,0],N[...,2],N[...,1]],-1)
def iso_tex():
    h,w=1024,2048;v=np.linspace(1,-1,h)[:,None]*1.35;K=-1/np.cosh(v)**4;a=np.clip(-K,0,1);col=lin('#f3ead8')*(1-a[...,None])+lin('#2f6fd6')*a[...,None];col=np.broadcast_to(col,(h,w,3)).copy();y=(np.arange(h)+.5)/h*18;x=(np.arange(w)+.5)/w*32;m=np.maximum((abs((y+.5)%1-.5)<.035)[:,None],(abs((x+.5)%1-.5)<.03)[None]).astype(np.float32);col=col*(1-m[...,None]*.75)+lin('#12263f')*.75*m[...,None];return u8(col)
def s_iso(t):
    s=Scene();studio(s,'cool');th=np.pi/2*(ramp(t,q('d1',1)-.2,q('d1',1)+3.6)-ramp(t,q('d1',3)+.6,q('d2')+3.2));U,V=np.meshgrid(np.linspace(-np.pi,np.pi,193),np.linspace(-1.35,1.35,61),indexing='ij');p,n=assoc(U,V,th);sc=.70;yaw=.5+.12*(t-q('d1'));A=rot((0,1,0),yaw)@rot((0,0,1),.10);off=np.array([0,.155,0]);p=p@A.T*sc+off;n=n@A.T
    m=grid(p,np.stack([(U+np.pi)/2/np.pi,V/2.7+.5],-1));
    if (m['n']*n.reshape(-1,3)).sum(1).mean()<0:n=-n
    m['n']=n.reshape(-1,3);s.mesh(m,s.mat((.95,.95,.95),.28,.05,tex=T('iso',iso_tex)))
    pts=[(1.1,0.),(.2,.62),(2.0,-1.05)];H=[]
    e=np.array((.05,.24,.52));at=(0,.145,0);cam=dict(eye=e,at=at,fov=32,ap=.002,fd=np.linalg.norm(e-np.array(at))-.03)
    for u,v in pts:
        # keep to the side of the surface that faces the camera
        P1,N1=assoc(np.array(u),np.array(v),th);P1=P1@A.T*sc+off;N1=N1@A.T;N1=N1*np.sign(N1@(e-P1));H.append(P1);s.mesh(sphere(P1+N1*.001,.0038,14,20),s.mat((0,0,0),1,0,emit=(2.4,1.5,.5),flags=1|16))
    o=Over(finish(s.render(cam)));al=win(t,q('d1',1)-.4,q('e1'),.5)
    for (u,v),P1,(dx,dy) in zip(pts,H,((-330,0),(330,-190),(330,150))):
        a=proj(cam,P1)[0,:2];K=-1/np.cosh(v)**4;b=np.array([960+dx*1.5,{0:430,-190:300,150:640}[dy]]);o.line([a,b],AM,2.5,al*.8);th_=np.linspace(0,2*np.pi,40);o.line(np.stack([a[0]+11*np.cos(th_),a[1]+11*np.sin(th_)],1),AM,4,al);o.text((b[0]+(-10 if dx<0 else 10),b[1]),('%.2f'%K).replace('-','−'),54,col=AM,a=al,font=SB,anchor='rm' if dx<0 else 'lm')
    o.text((960,960),'Bent, never stretched. Gauss’s number stays put at every point.',42,a=win(t,q('d1',2),q('d2')-.1,.4),font=SB);o.text((960,945),'“Theorema egregium”',66,a=win(t,q('d2',1)+.2,q('e1')-.05,.5),font=SERI);o.text((960,1012),'the remarkable theorem  ·  C. F. Gauss, 1827',34,a=win(t,q('d2',1)+.6,q('e1')-.05,.5),col=DIM);return o
# ---------------------------------------------------------------- thin things made stiff
def s_tape(t):
    s=Scene();studio(s,'warm');u=ramp(t,q('e5',0)-.2,q('e5',1,1)-.1);L=.05+.37*u;h=.12;w=.025;n=140;x=np.linspace(0,L,n);z=np.linspace(-1,1,21);k=1/.017;X,Z=np.meshgrid(x,z,indexing='ij');sag=-.010*(X/.5)**4*2;P3=np.stack([X-.20,h+sag+(1-np.cos(k*Z*w/2))/k,np.sin(k*Z*w/2)/k],-1);m=grid(P3,np.stack([X/.5,Z*.5+.5],-1))
    if m['n'][:,1].mean()<0:m['n']=-m['n']
    def tp():
        im=Image.new('RGB',(5000,250),(246,196,28));d=ImageDraw.Draw(im)
        for i in range(500):
            X_=i*10;l=110 if i%10==0 else 75 if i%5==0 else 45;d.line([(X_,0),(X_,l)],fill=(20,20,20),width=2);d.line([(X_,250),(X_,250-l*.6)],fill=(20,20,20),width=2)
        for i in range(1,50):d.text((i*100,135),str(50-i) if 0 else str(i),font=FN(SB,60),fill=(20,20,20),anchor='mm')
        return np.asarray(im)
    s.mesh(m,s.mat((.95,.95,.95),.30,.05,tex=T('tape',tp)));s.mesh(box((-.20+L,h-.010+sag[-1,0],0),(.0016,.022,.022)),s.mat((.75,.75,.77),.25,metal=1))
    q_=np.linspace(0,2*np.pi,65);pw=lambda a,e:np.sign(a)*np.abs(a)**e;rr=np.array([(0,.021),(.030,.021),(.0335,.019),(.035,.015),(.035,-.015),(.0335,-.019),(.030,-.021),(0,-.021)]);p=np.stack([-.232+rr[:,:1]*pw(np.cos(q_),.6),h-.018+rr[:,:1]*pw(np.sin(q_),.6),np.broadcast_to(rr[:,1:],(8,65))],-1);cs=grid(p)
    c0=np.array([-.232,h-.018,0]);cs['n']*=np.sign(((cs['p']-c0)*cs['n']).sum(1,keepdims=True)+1e-12);s.mesh(cs,s.mat(lin('#c8321c'),.3,.05));s.mesh(sphere((-.232,h-.018,.0205),(.018,.018,.003),20,40),s.mat((.75,.75,.77),.25,metal=1));s.mesh(box((-.232,(h-.053)/2,0),(.05,h-.053,.036)),s.mat(lin('#3a2417'),.6))
    e=(.20+.05*u,.30,.40);return Over(finish(s.render(dict(eye=e,at=(-.01,.095,0),fov=39,ap=.003))))
def s_grass(t):
    s=Scene(env=((.55,.75,1.0),(.9,.95,.85),(.05,.09,.03)));
    if 'envg' not in _tex:
        h,w=512,1024;y=np.linspace(1,-1,h)[:,None];r=np.random.default_rng(4);a=(lin('#4e7a2e')*np.clip(1-abs(y),.2,1)[...,None]*.8*np.ones((h,w,1)));a+=(lin('#cfe08a')*np.clip(y*1.2+.1,0,1)[...,None]);n=fnoise(h,w,1.4,8,lo=4);a*=(1+.35*n)[...,None];Y,X=np.mgrid[:h,:w]
        for k in range(170):
            cx,cy,rad=r.uniform(0,w),h/2-abs(r.normal(20,55)),r.uniform(3,9);a+=(np.clip(rad-np.hypot(X-cx,Y-cy),0,1))[...,None]*lin('#f4f3b0')*r.uniform(.1,.6)
        _tex['envg']=u8(np.clip(a,0,1))
    s.envtex(_tex['envg'],1.15);s.light((-.5,1.3,-.9),(0,.1,0),.5,.5,(34,31,22));r=np.random.default_rng(11);bl=[]
    for k in range(240):
        if k==0:x0,z0,L,hd,lean,w=.0,.0,.19,.5,.42,.0100
        else:x0,z0=r.uniform(-.30,.30),r.uniform(-.75,-.05);L=r.uniform(.09,.18);hd=r.uniform(0,6.28);lean=r.uniform(.1,.6);w=r.uniform(.0028,.0062)
        sw=.05*np.sin(t*1.7+x0*9)+.02*np.sin(t*3.1+k);v=np.linspace(0,1,34);ang=(lean+sw)*v**1.3*1.5;ds=L/33;hx=np.cumsum(np.sin(ang))*ds;hy=np.cumsum(np.cos(ang))*ds;D=np.array([np.cos(hd),0,np.sin(hd)]);S_=np.array([-np.sin(hd),0,np.cos(hd)]);c=np.array([x0,0,z0])+hx[:,None]*D+hy[:,None]*[0,1,0];N=np.cos(ang)[:,None]*-D+np.sin(ang)[:,None]*np.array([0,1,0]);ww=w*(1-v**2.6)*(.6+.4*np.minimum(v*4,1));q_=np.linspace(-1,1,13);f=1.05
        P3=c[:,None]+S_*(np.sin(q_*f)/f)[None,:,None]*ww[:,None,None]+N[:,None]*((1-np.cos(q_*f))/f)[None,:,None]*ww[:,None,None];m=grid(P3);g=(.85+.15*np.cos(q_*30))[None,:,None]*(.75+.35*v)[:,None,None]*(lin('#7cb83a') if k==0 else lin('#3f7a1e')*r.uniform(.6,1.2));m['c']=np.broadcast_to(g,P3.shape).reshape(-1,3);bl.append(m)
    s.mesh(join(bl),s.mat((1,1,1),.38,.04,trans=.35));e=np.array((-.10,.20,.19));return Over(finish(s.render(dict(eye=e,at=(.02,.125,0),fov=30,ap=.004,fd=np.linalg.norm(e-np.array([.02,.14,.01])))),2.0))
def s_roof(t):
    s=Scene();h,w=256,512
    def sk():
        y=np.linspace(1,-1,h)[:,None];n=fnoise(h,w,1.7,3,sx=1,sy=2.4);a=lin('#f2b27a')*np.exp(-np.clip(y,0,1)/.22)[...,None]+lin('#3f6fa8')*(1-np.exp(-np.clip(y,0,1)/.30))[...,None];a=a*np.ones((h,w,1));c=np.clip((n-.5)*.6,0,1)[...,None]*np.clip(y*6,0,1)[...,None];return u8(np.clip(a*(1-c*.5)+lin('#ffdcb8')*c*.5,0,1))
    if 'sky' not in _tex:_tex['sky']=sk()
    s.envtex(_tex['sky'],1.1);s.light((-3.4,1.9,1.4),(0,0,0),.7,.7,(75,52,32));n=700;x=np.linspace(-1.5,1.5,n);z=np.linspace(-1,1,30);X,Z=np.meshgrid(x,z,indexing='ij');Y=.022*np.sin(X*2*np.pi/.10);A=rot((1,0,0),.42)
    def rt():
        a=np.ones((700,1400,3),np.float32)*lin('#9aa5ac');q1=fnoise(700,1400,1.3,3,sx=.5,sy=3);q2=fnoise(700,1400,.9,5);m=np.clip((q1+.5*q2-1.0)*1.1,0,1)[...,None];return u8(np.clip(a*(1+.08*q2)[...,None]*(1-m)+lin('#7a3c1c')*m*(1+.2*q2)[...,None],0,1))
    m=grid(np.stack([X,Y,Z],-1),np.stack([X/3+.5,Z/2+.5],-1));m['n']*=np.sign(m['n'][:,1:2]);s.mesh(xf(m,A,(0,.55,0)),s.mat((.95,.95,.95),.38,.05,metal=0,tex=T('roof',rt)));b=[xf(sphere((-1.475+.2*i+.0,.0235,zz),(.010,.005,.010),8,14),A,(0,.55,0)) for i in range(15) for zz in(-.6,.0,.6)];s.mesh(join(b),s.mat((.7,.7,.72),.3,metal=1));s.mesh(box((0,-.35,-.2),(2.7,1.1,1.5)),s.mat(lin('#8c6a4a'),.8));s.mesh(plane(-.9,9,9),s.mat(lin('#5a5a34'),1,0))
    u=(t-q('e5',3));e=np.array((1.05-.10*u,1.02,2.0));return Over(finish(s.render(dict(eye=e,at=(.12,.52,.15),fov=32,ap=.006,fd=1.9))))
# ---------------------------------------------------------------- orange
def peel_tex():
    h,w=1200,2400;n=fnoise(h,w,.35,3,sy=1,sx=2,lo=140);n1=fnoise(h,w,1.5,4,lo=3);a=lin('#f07a12')*(1+.07*n1+.05*n)[...,None];return u8(np.clip(a,0,1))
def peel(op,Ro=.045,ng=8,th=.0032):
    # each strip keeps its length along the meridian and its width; 'op' takes both bends from 1/R to 0
    so,si=[],[];k=max(1-op,1e-3)/Ro;ns=61;nw=17;S=np.linspace(.0,np.pi*Ro*.985,ns);rg=np.random.default_rng(2)
    bump=fnoise(256,256,.3,9,lo=50)
    for g in range(ng):
        az=2*np.pi*(g+.5)/ng;D=np.array([np.sin(az),0,np.cos(az)]);T_=np.array([np.cos(az),0,-np.sin(az)]);w=np.linspace(-1,1,nw)*np.pi/ng*(1-.012*min(op*20,1));rho=np.sin(k*S)/k;y=(1-np.cos(k*S))/k;N=np.sin(k*S)[:,None]*D-np.cos(k*S)[:,None]*np.array([0,1,0]);rad=Ro*np.sin(S/Ro);W=rad[:,None]*w[None]
        # sideways bend of the strip: exact ball when closed, flat when open
        sr=np.maximum(np.abs(np.sin(k*S))/k,1e-5);phi=w[None]*np.ones((ns,1));Pb=np.stack([np.zeros_like(W)]*3,-1);cs=(rho[:,None]*np.cos(phi))[...,None]*D+(rho[:,None]*np.sin(phi))[...,None]*T_+y[:,None,None]*np.array([0,1,0]);fl=(rho[:,None,None]*D+y[:,None,None]*np.array([0,1,0]))+W[...,None]*T_;b=ease(np.clip(op/.75,0,1));P3=cs*(1-b)+fl*b;NN=norm((np.sin(k*S)[:,None,None]*(np.cos(phi)[...,None]*D+np.sin(phi)[...,None]*T_)-np.cos(k*S)[:,None,None]*np.array([0,1,0]))*(1-b)+N[:,None]*b)
        uv=np.stack([(phi+az)/2/np.pi,np.broadcast_to((S/Ro/np.pi)[:,None],W.shape)],-1);j=(np.arange(ns)*4+g*31)%256;bb=bump[j][:,(np.arange(nw)*5)%256]*.00012;Pi=P3-NN*th*np.minimum(1,.25+(1-abs(np.linspace(-1,1,nw)))*6)[None,:,None];o=grid(P3+NN*bb[...,None],uv);sg=np.sign((o['n']*NN.reshape(-1,3)).sum(1).mean());o['n']*=sg;so.append(o);i=grid(Pi,uv);sg=np.sign((i['n']*-NN.reshape(-1,3)).sum(1).mean());i['n']*=sg;si.append(i)
        for e_ in(0,-1):
            m=grid(np.stack([P3[:,e_],Pi[:,e_]],1));m['n']*=np.sign((m['n']@T_).mean()*(-1 if e_==0 else 1)+1e-9);si.append(m)
    for x in si:x.pop('uv',None)
    return join(so),join(si)
def fruit_mesh(c,r):
    n,m=70,200;th,ph=np.meshgrid(np.linspace(0,np.pi,n),np.linspace(0,2*np.pi,m),indexing='ij');g=np.abs(np.sin(ph*5));rr=r*(1-.055*(1-np.clip(g*4,0,1))**2*np.sin(th)**.5);d=np.stack([np.sin(th)*np.sin(ph),np.cos(th),np.sin(th)*np.cos(ph)],-1);o=grid(d*rr[...,None]+c);sg=np.sign((o['n']*d.reshape(-1,3)).sum(1).mean());o['n']*=sg;nn=fnoise(n,m,1.1,3);v=(1-np.clip(g*3.2,0,1))[...,None]*.6+np.clip(nn*.22,0,.35)[...,None];o['c']=(lin('#f08a1c')*(1-v)+lin('#f8dcae')*v).reshape(-1,3);return o
def s_orange(t):
    s=Scene();studio(s,'cool');op=ramp(t,q('f1',1)+.2,q('f1',3)+2.2);Ro=.045;so,si=peel(op);s.mesh(dict(so,p=so['p']+[0,.0036,0]),s.mat((1,1,1),.33,.05,tex=T('peel',peel_tex)));s.mesh(dict(si,p=si['p']+[0,.0036,0]),s.mat(lin('#f3e6c6'),.8,.02))
    t5=q('f1',2)+.75;lift=ramp(t,t5,t5+1.5);mv=ramp(t,t5+.7,t5+2.4);fc=np.array([0,.0036+Ro,0])+lift*np.array([0,.11,0])*(1-mv)+mv*np.array([-.19,0,-.13]);fr=.0405;fc[1]=max(fc[1]-mv*(.0036+Ro-fr),fr);s.mesh(fruit_mesh(fc,fr),s.mat((1,1,1),.35,.04))
    e=path(t,[(q('f1')-.2,(.10,.17,.33)),(q('f1',2),(.10,.24,.36)),(q('f1',3)+2.4,(.05,.44,.24))]);a=path(t,[(q('f1'),(0,.04,0)),(q('f1',2),(0,.05,0)),(q('f1',3)+2,(-.02,.0,0))]);cam=dict(eye=e,at=a,fov=36,ap=.0025);o=Over(finish(s.render(cam)))
    o.text((960,955),'above zero',54,col=AM,a=win(t,q('f1',1),q('f1',2)+.1,.3),font=SB);o.text((960,955),'the table: zero',54,col=CY,a=win(t,q('f1',2)+.2,q('f1',3)+.1,.3),font=SB);o.text((960,985),'It lies flat only because it ripped.',46,a=win(t,q('f1',3)+2.2,q('f2')-.05,.4),font=SB);return o
# ---------------------------------------------------------------- the map
LM=wd.LAM
def earth_img(circ):
    k='earth'+str(circ)
    if k not in _tex:
        im=Image.open(HERE+'/../assets/earth-blue-marble.jpg').convert('RGB');a=lin(np.asarray(im)/255.);a=np.clip(a*1.9+.012,0,1)
        h,w=a.shape[:2];la=np.radians(90-(np.arange(h)+.5)/h*180)[:,None];lo=np.radians((np.arange(w)+.5)/w*360-180)[None]
        g=np.maximum(abs((np.degrees(la)+15)%30-15)<.13,abs((np.degrees(lo)+15)%30-15)*np.cos(la)<.13);a=np.where(g[...,None],a*.6+.25,a)
        if circ:
            p=wd.xyz(*np.broadcast_arrays(lo,la))
            for lt in(-60,-30,0,30,60):
                for ln in range(-150,180,30):
                    c=wd.xyz(np.radians(ln*1.),np.radians(lt*1.));d=np.degrees(np.arccos(np.clip(p@c,-1,1)));m=np.clip((5.2-d)/.15,0,1)*.42;e=np.clip((.32-abs(d-5.2))/.12,0,1);a=a*(1-m[...,None])+AMB*m[...,None]*1.;a=a*(1-e[...,None])+lin('#ffcf80')*e[...,None]
        tex(k,u8(a))
    return _tex[k]
def mapxyz(lo,la,u,R0,uh=0.,eq=0.):
    # u 0 globe, 1 tube wrapped on the equator, 2 flat map; eq: Mercator (0) -> equal areas (1)
    a=min(u,1.);b=np.clip(u-1,0,1);my=wd.mercy(la)*(1-eq)+eq*np.sin(la)*2.0;fx=1.;cr=np.cos(la)*(1-a)+a;y=np.sin(la)*(1-a)+my*a;k=1-b;kk=max(k,1e-4);ang=lo*kk;x=np.sin(ang)/kk*cr;z=(np.cos(ang)-1)/kk*cr+cr*1.0
    return np.stack([x*fx,y,z],-1)*R0
def map_mesh(u,eq=0.):
    lo,la=np.meshgrid(np.linspace(-np.pi,np.pi,241),np.linspace(-LM,LM,161),indexing='ij');P3=mapxyz(lo,la,u,1.,eq=eq);m=grid(P3,np.stack([(lo+np.pi)/2/np.pi,la/np.pi+.5],-1))
    if u<.02:m['n']=wd.xyz(lo,la).reshape(-1,3)
    else:
        c=P3-np.array([0,0,-1e3])*float(u>1.9);d=wd.xyz(lo*max(1-max(u-1,0),0),la*0);sg=np.sign((m['n']*d.reshape(-1,3)).sum(1));m['n']*=np.where(sg==0,1,sg)[:,None]
    return m
def frame_of(t):
    # the map stands upright as a globe and lies back when flat
    return None
def slab(coords2,h0,h1,holes=False):
    p=np.asarray(coords2,float)
    if np.allclose(p[0],p[-1]):p=p[:-1]
    tr=wd.ec.triangulate_float64(p,np.array([len(p)],np.uint32)).reshape(-1,3);n=len(p);top=np.c_[p,np.full(n,h1)];m=dict(p=top,n=np.tile([0,0,1.],(n,1)),t=tr.astype(int));q_=np.vstack([p,p[:1]]);sd=grid(np.stack([np.c_[q_,np.full(n+1,h1)],np.c_[q_,np.full(n+1,h0)]],1));return m,sd
def map_scene(t,u,eq,circ,gr=None,af=0.,cam=None,scale=.12,exp=1.,tilt=0.):
    s=Scene();studio(s,'cool',wood_=False)
    s.mesh(plane(-.42,2.6,2,rep=1.6),s.mat((.55,.55,.55),.34,.04,tex=T('wood',lambda:wood(seed=3))));A=rot((1,0,0),tilt);Q=lambda m:xf(dict(m,p=m['p']*scale),A,(0,0,-scale*min(u,1.) *0))
    # the flat map hangs on a board
    b=np.clip(u-1,0,1);m=map_mesh(u,eq);off=np.array([0,0,-scale*1.0*b]);mm=Q(m);mm['p']=mm['p']+off;s.mesh(mm,s.mat((.95,.95,.95),.45,.03,tex=earth_img(circ)))
    if b<.02 and u<.05:
        for sg in(1,-1):
            la=np.linspace(LM,np.pi/2,8);lo=np.linspace(-np.pi,np.pi,65);LO,LA=np.meshgrid(lo,la,indexing='ij');mc=grid(wd.xyz(LO,sg*LA),np.stack([(LO+np.pi)/2/np.pi,sg*LA/np.pi+.5],-1));mc['n']=wd.xyz(LO,LA*sg).reshape(-1,3);m2=Q(mc);s.mesh(m2,s.mat((.95,.95,.95),.45,.03,tex=earth_img(circ)))
    def lay(ring,col,h0,h1,g=0):
        lo,la=ring;p=np.stack([lo,wd.mercy(la)*(1-eq)+eq*2*np.sin(la)],1);fx=1.;p[:,0]*=fx;tp,sd=slab(p,h0,h1);mt=s.mat(col,.4,.04)
        for x in(tp,sd):x=Q(x);x['p']=x['p']+off+[0,0,scale];s.mesh(x,mt)
    if gr is not None:
        for P_ in wd.GR:
            if P_.area>1:lo,la=wd.slide(P_.exterior.coords,*gr[:2]);lay((lo,np.clip(la,-LM,LM)),lin('#ff9d2e'),.0+gr[2],.02+gr[2])
    if af>0:
        for P_ in wd.AF:
            if P_.area>2:lo,la=np.radians(np.array(P_.exterior.coords)).T;lay((lo,la),lin('#3aa0c8'),0,.012*af)
    return Over(finish(s.render(cam),exp))
def s_globe(t):
    a,b=q('f2',1),q('f2',1,1);u=ramp(t,a-.2,a+1.9)+ramp(t,a+1.9,b+.4);u=float(u);spin=0
    e=path(t,[(q('f2'),(.0,.10,.62)),(a,(.0,.06,.66)),(a+1.7,(.0,.03,1.16)),(b,(0,.0,1.12))]);at=path(t,[(q('f2'),(0,0,0)),(b,(0,0,-.02))]);o=map_scene(t,u,0.,1,cam=dict(eye=e,at=at,fov=36,ap=.001));o.text((960,1010),'The orange circles are all the same size on the globe.',40,a=win(t,a+.3,q('f3')-.05,.4),font=SB);return o
CF=dict(eye=(0,.0,1.10),at=(0,.0,-.0),fov=36,ap=.001)
def s_green(t):
    a,b=q('f3'),q('f4');up=ramp(t,a+.2,a+.9);g0=ramp(t,q('f3',2)+.2,b-.7);la=np.radians(72)*(1-g0)+np.radians(3.)*g0;lo=wd.G0[0]*(1-g0)+np.radians(19.)*g0;af=ramp(t,q('f3',1)+.7,q('f3',1)+1.5);e=path(t,[(a-.3,(0,.0,1.12)),(q('f3',1)+.4,(-.03,.115,.86)),(q('f3',2)+.5,(-.03,.115,.84)),(b-.3,(.03,.015,.66))]);at=path(t,[(a-.3,(0,0,-.02)),(q('f3',1)+.4,(-.03,.115,0)),(q('f3',2)+.5,(-.03,.115,0)),(b-.3,(.03,-.005,0))]);o=map_scene(t,2.,0.,0,gr=(lo,la,.016*up+.012*np.sin(np.pi*g0)),af=af,cam=dict(eye=e,at=at,fov=36,ap=.0008))
    o.text((960,985),'Africa: 14 × Greenland',62,font=SB,a=win(t,q('f4')+.1,q('f5')-.05,.35));return o
def s_equal(t):
    eq=ramp(t,q('f5')+.1,q('f5')+2.6);bk=0;o=map_scene(t,2.,eq,1,cam=dict(eye=(0,0,1.10-.05*eq),at=(0,0,0),fov=36,ap=.001));o.text((960,1010),'sizes right, shapes wrong',52,a=win(t,q('f5',1)-.2,q('f5',2)+.2,.4),font=SB);o.text((960,1010),'No flat map can keep both.',52,a=win(t,q('f5',2)+.4,q('g1'),.4),font=SB);return o
# ---------------------------------------------------------------- the walk
RB=.10;CB=np.array([0,RB,0])
VA=np.array([0,1,0.]);yw=-.62;VB=np.array([np.sin(yw),0,np.cos(yw)]);VC=np.array([np.sin(yw+np.pi/2),0,np.cos(yw+np.pi/2)])
TILT=rot((1,0,0),.50)
def gc(a,b,u):w=np.pi/2*np.asarray(u,float)[...,None];return a*np.cos(w)+b*np.sin(w)
def walk_u(t):
    k=[(q('g2',1),q('g2',1,1)+.1),(q('g2',2)+.7,q('g2',2,1)+.2),(q('g2',3)+.7,q('g2',4)+.3)];return [float(np.clip((t-a)/(b-a),0,1)) for a,b in k]
def corner(s,P_,d1,d2,sz=.013,c=None):
    a=[gc(P_,d1,x*.12)*1.003 for x in np.linspace(0,1,2)];p=lambda x,y:norm(P_+d1*x*.17+d2*y*.17)*(RB+.0012);L=np.array([p(1,0)]+[p(1,y) for y in np.linspace(0,1,6)]+[p(x,1) for x in np.linspace(1,0,6)]);glow(s,L@TILT.T+CB,lin('#fff2d0'),.0010,1.5)
def ball_scene(t,s,us,face=None):
    m=sphere((0,0,0),RB,72,144);s.mesh(xf(m,TILT,CB),s.mat((.93,.93,.93),.34,.04,tex=T('grid',lambda:line_tex(0))));legs=((VA,VB),(VB,VC),(VC,VA))
    for (a,b),u in zip(legs,us):
        if u>.005:p=gc(a,b,np.linspace(0,u,max(int(40*u),3)))*(RB+.001);glow(s,p@TILT.T+CB,AMB,.0017,1.8)
def s_ball(t):
    s=Scene();studio(s,'cool');us=walk_u(t);ball_scene(t,s,us);legs=((VA,VB),(VB,VC),(VC,VA));j=0 if us[1]<=0 else 1 if us[2]<=0 else 2;a,b=legs[j];u=us[j];P_=gc(a,b,np.array(u));F_=-a*np.sin(np.pi/2*u)+b*np.cos(np.pi/2*u)
    # turning on the spot between legs
    if j<2 and u>=1:
        t0=(q('g2',1,1)+.1,q('g2',2,1)+.2)[j];v=ramp(t,t0,t0+.55);n_=legs[j+1];F_=F_*np.cos(np.pi/2*v)+n_[1]*np.sin(np.pi/2*v)
    mv=any(0<x<1 for x in us);s.mesh(ant((P_*(RB+.0005))@TILT.T+CB,F_@TILT.T,P_@TILT.T,.030,t*2.2 if mv else .2),antmat(s))
    if us[0]>=1:corner(s,VB,VA,VC)
    if us[1]>=1:corner(s,VC,VB,VA)
    if us[2]>=1:corner(s,VA,VB,VC)
    e=path(t,[(q('g1')-.2,(-.13,.30,.30)),(q('g2'),(-.13,.29,.32)),(q('g2',1,1),(-.06,.20,.42)),(q('g2',3),(.05,.19,.42)),(q('g3'),(.0,.26,.40)),(q('g3',2),(.02,.26,.42))]);cam=dict(eye=e,at=(0,.084,0),fov=34,ap=.002,fd=np.linalg.norm(e-np.array([0,.14,.06])));o=Over(finish(s.render(cam)))
    for P_,k,(d1,d2) in((VB,us[0]>=1 and t>q('g2',2),(VA,VC)),(VC,us[1]>=1 and t>q('g2',3),(VB,VA)),(VA,us[2]>=1,(VB,VC))):
        if k:x=proj(cam,(norm(P_+.36*d1+.36*d2)*RB)@TILT.T+CB)[0];o.text(x[:2],'90°',46,font=SB,col=(120,60,10),shadow=False)
    o.text((960,985),'90° + 90° + 90° = 270°',62,font=SB,a=win(t,q('g3')+.9,q('g3',2),.4));return o
def s_flatwalk(t):
    s=Scene();studio(s,'cool');a=q('g3',2)-.15;L=.085;pts=np.array([(-.02,.055),(-.02,-.03),(.065,-.03),(.065,.055)]);k=6000
    if 'sq' not in _tex:im=paper_tex(0,0);tex('sq',im)
    A,c=paper(s,0,0,0,yaw=.2,name='sq',tx=np.asarray(paper_tex(0,0)) if 'sq_k' not in _tex else None);u=np.clip((t-a-.1)/1.75,0,1)*3;j=min(int(u),2);f=u-j;W=lambda p,h=0.:on_paper(p,0,A,c,h)[0]
    for i in range(3):
        if u>i:v=min(u-i,1);glow(s,[W(pts[i],.001),W(pts[i]+(pts[i+1]-pts[i])*max(v,.02),.001)],AMB,.0013,1.6)
    p=pts[j]+(pts[j+1]-pts[j])*f;s.mesh(ant(W(p),W(pts[j+1])-W(pts[j]),(0,1,0),.022,t*4 if u<3 else .2),antmat(s));cam=dict(eye=(.06,.30,.24),at=(.01,.0,0),fov=34,ap=.002);o=Over(finish(s.render(cam)));x=proj(cam,W(pts[0]))[0]
    o.text((x[0]-20,x[1]-60),'start',42,font=SB,a=win(t,a,q('g3',3)+9,.3));o.text((960,985),'Same walk on flat paper: not home.',52,font=SB,a=win(t,a+1.0,q('g3',3)+9,.3));return o
def s_know(t):
    s=Scene();studio(s,'cool');ball_scene(t,s,(1,1,1));P_=VA;corner(s,VB,VA,VC);corner(s,VC,VB,VA);corner(s,VA,VB,VC);s.mesh(ant((P_*(RB+.0005))@TILT.T+CB,((VB+VC))@TILT.T,P_@TILT.T,.030,.2),antmat(s));e=path(t,[(q('g3',3)-.2,(.03,.265,.24)),(q('h1'),(.0,.30,.52))]);f=(VA*RB)@TILT.T+CB;cam=dict(eye=e,at=path(t,[(q('g3',3)-.2,(0,.17,.03)),(q('h1'),(0,.10,0))]),fov=34,ap=.0025,fd=np.linalg.norm(e-f));return Over(finish(s.render(cam)))
# ---------------------------------------------------------------- space
def stars():
    h,w=2048,4096;r=np.random.default_rng(12);a=np.zeros((h,w,3),np.float32);n=5200;z=r.uniform(-1,1,n);y=((np.arccos(z)/np.pi)*h).astype(int)%h;x=r.integers(0,w,n);m=r.pareto(1.4,n)*.05+.03;c=lin('#ffffff')+r.normal(0,.15,(n,1))*np.array([-1,0,1.]);
    for i in range(n):a[y[i],x[i]]+=np.clip(c[i],.4,1.4)*min(m[i],2.5)
    b=gaussian_filter(a,(.7,.7,0))*3.2+gaussian_filter(a,(2.2,2.2,0))*1.2;g=fnoise(h//4,w//4,1.6,5);yy=np.linspace(-1,1,h//4)[:,None];xx=np.linspace(-np.pi,np.pi,w//4)[None];band=np.exp(-((yy-.35*np.sin(xx+1))/.16)**2)*np.clip(.5+.3*g,0,1);bb=np.asarray(Image.fromarray(band.astype(np.float32)).resize((w,h),2));return u8(np.clip(b+bb[...,None]*lin('#2a3350')*.55+lin('#05070c'),0,1))
def space(s,g=1.):
    if 'star' not in _tex:_tex['star']=stars()
    s.envtex(_tex['star'],g)
def s_earth(t):
    s=Scene();space(s,.9);s.light((-6,2.2,4.5),(0,0,0),1.8,1.8,(95,90,82));spin=.03*(t-q('h1'));m=sphere((0,0,0),1.,90,180);m['uv'][:,0]=(m['uv'][:,0]+.5)%1.0001;th=m['uv'].copy();a=rot((0,1,0),-.6+spin);lo,la=np.meshgrid(np.linspace(-np.pi,np.pi,181),np.linspace(-np.pi/2,np.pi/2,91),indexing='ij');P3=wd.xyz(lo,la);m=grid(P3,np.stack([(lo+np.pi)/2/np.pi,la/np.pi+.5],-1));m['n']=P3.reshape(-1,3);tn='earthp'
    if tn not in _tex:
        im=lin(np.asarray(Image.open(HERE+'/../assets/earth-blue-marble.jpg').convert('RGB'))/255.);h,w=im.shape[:2];n=fnoise(h//2,w//2,1.45,6,sx=.7);c=np.asarray(Image.fromarray(n).resize((w,h),2));c=np.clip((c-.35)*.7,0,1)[...,None]**1.2;tex(tn,u8(np.clip(im*1.5*(1-c)+c*.92,0,1)))
    s.mesh(xf(m,rot((1,0,0),.35)@a),s.mat((1,1,1),.5,.03,tex=_tex[tn]));e=path(t,[(q('h1')-.1,(0,.1,2.75)),(q('h2',0,1),(.5,.2,4.6)),(q('h3'),(1.2,.3,6.2))]);at=path(t,[(q('h1')-.1,(0,.35,0)),(q('h2',1),(.5,.1,0))]);cam=dict(eye=e,at=at,fov=34);img=s.render(cam)
    # thin blue air at the edge
    h,w=img.shape[:2];c,ed=proj(cam,[(0,0,0),(0,0,0)])[0],None;d=np.linalg.norm(e);k=H/2/np.tan(np.radians(17));R0=k*np.tan(np.arcsin(1/d));Y,X=np.mgrid[:h,:w]*(H/h);rr=np.hypot(X-c[0],Y-c[1])/R0;sun=np.clip(.45+.65*((c[0]-X)*.75+(c[1]-Y)*.3)/R0/np.maximum(rr,.1),0,1);img=img+(np.where(rr>1,np.exp(-(rr-1)/.022),np.exp((rr-1)/.09)*.55)*sun)[...,None].astype(np.float32)*np.array([.18,.42,1.],np.float32)*.8;o=Over(finish(img,1.1))
    o.text((1480,440),'Bernhard Riemann, 1854',50,font=SER,a=win(t,q('h2')+.4,q('h3')-.1,.6),anchor='mm');o.text((1480,500),'from curved surfaces to curved space',34,a=win(t,q('h2')+1.6,q('h3')-.1,.6),col=DIM);o.text((1480,610),'Albert Einstein, 1915',50,font=SER,a=win(t,q('h2',1)+.6,q('h3')-.1,.6));o.text((1480,670),'curved space and time = gravity',34,a=win(t,q('h2',1)+1.5,q('h3')-.1,.6),col=DIM);return o
def sun_tex():
    h,w=1024,2048;n=fnoise(h,w,.5,3,lo=90,sx=1,sy=2);n2=fnoise(h,w,1.5,4,lo=4,sy=2);v=np.clip(.55+.17*n+.12*n2,0,1)[...,None];a=lin('#c23c06')*(1-v)+lin('#ffc24a')*v
    return u8(np.clip(a,0,1))
def s_sun(t):
    s=Scene();space(s,.8);bd=ramp(t,q('h3',1)-.1,q('h3',1)+1.8);dr=np.clip((t-q('h3')-.2)/2.2,0,1);tl=rot((1,0,0),-1.22);b0=1.75;Rs=1.;V3=2*b0;L=b0*np.sqrt(3);gl=[]
    s.mesh(sphere((0,0,0),Rs,60,120),s.mat((0,0,0),1,0,emit=(1.9,1.5,1.2),tex=T('sunt',sun_tex),flags=8|16))
    A0=.17*bd;corners=[];x=np.linspace(-L,L,81);y=b0+A0*(np.sqrt(L*L+b0*b0)-np.sqrt(x*x+b0*b0));xy=np.stack([x,y],1)
    for j in range(3):
        an=2*np.pi*j/3;M=np.array([[np.cos(an),-np.sin(an)],[np.sin(an),np.cos(an)]]);p=xy@M.T;n=max(int(dr*81),3);P3=np.stack([p[:,0],0*p[:,0],-p[:,1]],1)@tl.T;corners.append(P3[0]);glow(s,P3[:n],lin('#8fe0ff'),.018,2.6);s.mesh(sphere(P3[0],.07,14,20),s.mat((0,0,0),1,0,emit=(1.6,2.1,2.4),flags=1|16))
        # straight comparison
        if bd>.02:
            p0=np.stack([x,0*x+b0],1)@M.T;Q3=np.stack([p0[:,0],0*p0[:,0],-p0[:,1]],1)@tl.T
            for k in range(0,80,8):glow(s,Q3[k:k+4],(.35,.35,.35),.008,bd)
    e=path(t,[(q('h3')-.2,(0,.3,9.2)),(q('i1'),(.5,.5,8.2))]);cam=dict(eye=e,at=(0,.55,0),fov=46);img=s.render(cam);h,w=img.shape[:2];c=proj(cam,(0,0,0))[0];R0=H/2/np.tan(np.radians(23))/np.linalg.norm(e);Y,X=np.mgrid[:h,:w]*(H/h);rr=np.hypot(X-c[0],Y-c[1])/R0;g=np.where(rr>1,.55*np.exp(-(rr-1)/.16)+.20*np.exp(-(rr-1)/.7),0)[...,None].astype(np.float32);mu=np.sqrt(np.clip(1-rr*rr,0,1))[...,None].astype(np.float32);img=np.where(rr[...,None]<1,img*(.45+.55*mu),img)+g*np.array([1.,.45,.12],np.float32);o=Over(finish(img,1.,bloom=.12))
    o.text((960,950),'corners add up to more than 180°',56,font=SB,a=win(t,q('h3',2),q('i1')-.05,.4));o.text((960,1020),'Bending hugely exaggerated. The real extra is less than a thousandth of a degree.',32,col=DIM,a=win(t,q('h3',1),q('i1')-.05,.5));return o
# ---------------------------------------------------------------- close
def s_end(t):
    X,_=pizza_state('A',q('b1')-.1);s=Scene();pz.build(s,X,plate=False);z=t>q('i2',2,1)-3 and t>q('i2',1)+.5;a0,a1=(q('i1'),q('i2',0,1)+.3) if not z else (q('i2',2,1)-.0,DUR);u=(t-a0)/(a1-a0)
    e=lerp((.58,.33,.30),(.50,.30,.42),u) if not z else lerp((.40,.26,.44),(.60,.36,.50),ease(u*.9));at=(.0,.21,0) if not z else lerp((.02,.20,0),(.0,.165,0),ease(u))
    o=Over(finish(s.render(dict(eye=e,at=at,fov=19.5,ap=.004,fd=np.linalg.norm(np.array(e)-np.array([.03,.21,.02]))))));o.text((960,935),'Bend it one way, and it can’t bend the other without stretching.',56,font=SER,a=win(t,q('i1',1)+.4,q('i2')-.1,.5) if not z else win(t,a0+.8,DUR-.6,.9));return o
def s_teaser_map(t):
    u=(t-q('a4',1))/(q('a4',2)-q('a4',1));return map_scene(t,1.0+ramp(u,-.1,.75),0.,1,cam=dict(eye=(0,.0,.95+.15*u),at=(0,0,-.02),fov=36,ap=.001))
def s_endmap(t):
    u=(t-q('i2',1))/2.;return map_scene(t,2.,0.,1,cam=dict(eye=(-.05+.06*u,.02,.98),at=(-.05+.06*u,.02,0),fov=36,ap=.001))
def cutaway_sun(t):
    return s_sun(q('h3',2)-.2+(t-q('a4',2))*.8) 
SHOTS=[(0,q('a4',1)-.1,s_hook),(q('a4',1)-.1,q('a4',2)-.1,s_teaser_map),(q('a4',2)-.1,q('a4',2,1)+.2,lambda t:notext(s_sun,q('h3',1)+1.+(t-q('a4',2))*.8)),(q('a4',2,1)+.2,q('b1')-.2,s_hook),(q('b1')-.2,q('b4')-.15,s_paper),(q('b4')-.15,q('c1')-.2,s_two),(q('c1')-.2,q('d1')-.2,s_number),(q('d1')-.2,q('e1')-.1,s_iso),(q('e1')-.1,q('e5')-.05,s_theory),(q('e5')-.05,q('e5',2)-.1,s_tape),(q('e5',2)-.1,q('e5',3)-.1,s_grass),(q('e5',3)-.1,q('f1')-.2,s_roof),(q('f1')-.2,q('f2')-.15,s_orange),(q('f2')-.15,q('f3')-.1,s_globe),(q('f3')-.1,q('f5')-.1,s_green),(q('f5')-.1,q('g1')-.2,s_equal),(q('g1')-.2,q('g3',2)-.15,s_ball),(q('g3',2)-.15,q('g3',3)-.1,s_flatwalk),(q('g3',3)-.1,q('h1')-.2,s_know),(q('h1')-.2,q('h3')-.2,s_earth),(q('h3')-.2,q('i1')-.2,s_sun),(q('i1')-.2,q('i2',1)-.1,s_end),(q('i2',1)-.1,q('i2',2)-.1,s_endmap),(q('i2',2)-.1,q('i2',2,1)+.1,lambda t:s_know(q('g3',3)+(t-q('i2',2))*.95)),(q('i2',2,1)+.1,DUR+1,s_end)]
def notext(f,t):
    k=Over.text;Over.text=lambda *a,**b:None
    try:return f(t)
    finally:Over.text=k
def frame(t):
    for a,b,f in SHOTS:
        if a<=t<b:
            im=f(t).out();fd=min(1,(t+.02)/.6)*np.clip((DUR-.1-t)/1.2,0,1);return im if fd>=1 else (im*fd).astype(np.uint8)
