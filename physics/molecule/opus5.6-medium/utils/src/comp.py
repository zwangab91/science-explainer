from zoom import *
import film,zoom
def setsize(w,h): film.W=zoom.W=w; film.H=zoom.H=h; [_c.pop(k) for k in list(_c) if k=='gr' or (isinstance(k,tuple) and k[0] in('m','fb'))]
F32=lambda a:a.astype(np.float32)/255 if a.dtype==np.uint8 else np.clip(a,0,1).astype(np.float32)
def body(o,h,s):  # camera fixed in the molecule's own frame, same view as the studio shot
    h=h/np.linalg.norm(h); s=s-h*(s@h); s/=np.linalg.norm(s); u=np.cross(h,s)
    H0=np.array([0,-.55,.75]);H0/=np.linalg.norm(H0);S0=np.array([1.,0,0]);U0=np.cross(H0,S0); R=np.stack([h,s,u],1)@np.stack([H0,S0,U0]); c=look([0,3.2,9.0],(0,-.25,0),(0,1,0),46)
    return np.concatenate([R@c[:3]+o,R@c[3:6],R@c[6:9],R@c[9:12],c[12:]])
def bt(X,s=10): return cache(('bt',id(X) if 0 else X[0],s),lambda:(smooth(X[1][:,0],s),smooth((X[1][:,1]+X[1][:,2])/2-X[1][:,0],s),smooth(X[1][:,1]-X[1][:,0],s)))
def mcam(tr,f): return body(*(ip(a,f) for a in tr))
def litby(p,c): return dict(p,lightDir=c[3:6]*.45+c[6:9]*.8-c[9:12]*.5,shadowR=0)
def s_match(t):
    use('me')
    x=t-(A('out4')-.3); ed=[0,1.45,2.75,4.0,4.4,4.75,99]; k=next(i for i in range(6) if x<ed[i+1])%3; ts=sub(t)
    if k==0:
        D,kd,tr=gas(); m=cfg['gme']; T=bt(('g',cache('gm',lambda:zy(np.asarray(D[:,m],float)*10))),3); g=lambda q:cfg['g0']+500+(q-t0)*2.2; t0=A('out4'); return gscene(t,[g(q) for q in ts],lambda i:mcam(T,g(ts[i])),litby(dict(GAS,focus=9.5,aperture=.10,lightCol=(1.5,1.36,1.18)),mcam(T,g(t))),trail=0,light=.6)
    if k==1:
        g=lambda q:1100+(q-A('out4'))*29; T=ltraj(12); return lscene(t,[g(q) for q in ts],lambda i:mcam(T,g(ts[i])),litby(dict(LIQ,focus=9.5,aperture=.11),mcam(T,g(t))),reach=32,light=.5)
    m=latt(); D,_=ice(); T=bt(('i',cache('im',lambda:zy(np.asarray(D[:,m],float)*10))),14); g=lambda q:2500+(q-A('out4'))*30; return iscene(t,[g(q) for q in ts],lambda i:mcam(T,g(ts[i])),litby(dict(ICE,focus=9.5,aperture=.10,fogDens=1/34),mcam(T,g(t))),m,reach=40,clr=2.6,hb=(True,6),hbg=1.3)
def s_trip(t):
    use('me')
    x=t-A('out3'); w0,h0=film.W,film.H; w=w0//3; out=np.zeros((h0,w0,3),np.float32); st=[-.35,2.35,4.75]; act=max(i for i in range(3) if x>=st[i] or i==0); ts=sub(t); setw(w,h0)
    for i in range(3):
        a=float(sst(st[i],st[i]+.55,x)); 
        if a<=0: continue
        if i==0:
            D,kd,tr=gas(); g=lambda q:cfg['g0']+250+(q-A('out3'))*60; o=lambda q:zy(ip(cache('gtr',lambda:smooth(tr,40)),g(q))); im=gscene(t,[g(q) for q in ts],lambda j:look(o(ts[j])+[12,7,20],o(ts[j]),(0,1,0),62),dict(GAS,focus=24,aperture=.08),light=.6)
        elif i==1:
            m=latt(); tr=itr(m,60); g=lambda q:2600+(q-A('out3'))*30; z0=float(np.asarray(ice()[0][1500,m,0,2])*10); im=iscene(t,[g(q) for q in ts],lambda j:look(ip(tr,g(ts[j]))+np.array([1.,46,.0]),ip(tr,g(ts[j])),(0,0,-1),25),dict(ICE,focus=46,aperture=.05,fogDens=1/59,fogPow=11,shadowR=26),m,reach=44,zlo=z0-10,zhi=z0+1.6,hb=(False,18),hbg=1.3,clr=0,r=(.80,.44))
        else:
            g=lambda q:700+(q-A('out3'))*30; im=lscene(t,[g(q) for q in ts],lambda j:orbit(g(ts[j]),15,.6+.05*(ts[j]-A('out3')),.3,62),dict(LIQ,focus=15),reach=34,hb=(True,6),hbg=1.5,plane=(.56,.80))
        im=F32(im); lum=1. if act==i or x>7.6 else .42; dx=0; out[:,i*w:i*w+w]=im*a*lum
    setw(w0,h0)
    for i in(1,2): out[:,i*w-1:i*w+2]*=0
    return out
def setw(w,h): film.W,film.H=w,h; film.__dict__['W'],film.__dict__['H']=w,h
def s_open(t): return s_cup(t,1.12+.03*t)
def s_win(t):
    x=t-(A('ice1')-.8); s=1.0+.16*x; return screen(chain('frost',[1,4,16],s),steam(t,.5,.5+.43*s,.083*s,.45))
def s_end(t): return screen(chain('frost',[1,4,16],1.0),0)*0+s_cup(t,1.10-.012*(t-B('out4')))
def s_black(t): return np.zeros((film.H,film.W,3),np.float32)
SH=[(0,s_open,0),(3.95,s_hook,0),(A('hook3')-.35,s_zoom,0),(A('you1')-1.5,s_hero,1.2),(A('liq1')-1.1,s_black,.7),(A('liq1')+1.5,s_pov,0),(A('liq3')-.7,s_third,.8),(A('esc1')-.6,s_esc,.9),(A('gas1')-.4,s_gas,1.3),(A('ice1')-.8,s_win,.7),
    (A('ice2')-.9,s_land,.7),(A('ice3')-.5,s_latt,.8),(A('out1')+.1,s_out,0),(A('out3')-.4,s_trip,.4),(A('out4')-.3,s_match,.0),(B('out4')+.3,s_end,.0),(TOTAL,None,0)]
def base(t):
    i=max(k for k in range(len(SH)-1) if SH[k][0]<=t); s,f,d=SH[i]; a=F32(f(t))
    if d and t<s+d and i: m=float(sst(0,1,(t-s)/d)); a=F32(SH[i-1][1](t))*(1-m)+a*m
    if f is s_pov:  # eyelids
        x=t-s; o=float(np.interp(x,[0,.45,.65,.95,1.6],[0,.35,.12,.9,1.6])); X,Y=cache('gr',lambda:np.meshgrid((np.arange(film.W)-film.W/2)/film.W,(np.arange(film.H)-film.H/2)/film.W))
        if x<1.6: e=.30*o*(1-(np.abs(X)/.75)**2.2)-np.abs(Y); a=a*np.clip(e/.045+.5,0,1)[...,None].astype(np.float32)
    if t<.8: a=a*float(sst(0,.8,t))
    if t>TOTAL-1.8: a=a*float(1-sst(TOTAL-1.8,TOTAL-.3,t))
    return a
# ---------------------------------------------------------------- typography
WHITE=(246,243,236);GOLD=(255,196,84);DIM=(222,228,230)
def fa(t,a,b,i=.5,o=.5): return float(sst(a,a+i,t)*(1-sst(b-o,b,t)))
class Ov:
    def __init__(s): s.im=Image.new('RGBA',(film.W,film.H),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.k=film.W/1920; s.used=False
    def text(s,xy,tx,sz,al,w=500,col=WHITE,anchor='mm',track=0,shadow=True):
        if al<=.004: return
        s.used=True; f=ImageFont.truetype(f'tex/f{w}.ttf',int(sz*s.k)); x,y=xy[0]*s.k,xy[1]*s.k
        if track:
            tw=sum(f.getlength(c)+track*s.k for c in tx)-track*s.k; x0=x-tw/2 if anchor[0]=='m' else x-tw if anchor[0]=='r' else x
            for c in tx: s._t((x0,y),c,f,al,col,'l'+anchor[1]); x0+=f.getlength(c)+track*s.k
        else: s._t((x,y),tx,f,al,col,anchor)
    def _t(s,xy,tx,f,al,col,an): s.d.text(xy,tx,font=f,fill=(*col,int(255*al)),anchor=an)
    def line(s,p,al,col=WHITE,w=2): 
        if al>.004: s.used=True; s.d.line([(x*s.k,y*s.k) for x,y in p],fill=(*col,int(255*al)),width=max(1,int(w*s.k)))
    def dot(s,x,y,r,al,col):
        if al>.004: s.used=True; k=s.k; s.d.ellipse([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],fill=(*col,int(255*al)))
    def comp(s,a):
        if not s.used: return a
        import cv2
        o=np.asarray(s.im,np.float32)/255; al=o[...,3:]; h,w=a.shape[:2]; q=cv2.resize(al[...,0],(w//4,h//4),interpolation=cv2.INTER_AREA); sh=cv2.GaussianBlur(q,(0,0),2.2*s.k+.3)*1.8+cv2.GaussianBlur(q,(0,0),13*s.k)*2.4; sh=cv2.resize(sh,(w,h),interpolation=cv2.INTER_LINEAR)[...,None]
        a=a*(1-np.clip(sh,0,.76)); return a*(1-al)+o[...,:3]*al
def fmtlen(m):
    for u,n,p in((1e-2,'centimetres','centimetre'),(1e-3,'millimetres','millimetre'),(1e-6,'micrometres','micrometre'),(1e-9,'nanometres','nanometre')):
        if m>=u*.999: v=round(m/u); return f"{v} {p if v==1 else n}"
    return f"{m*1e9:.1f} nanometres"
def scalebar(o,wd,al,x0=110,y=968):
    k=np.log10(wd*.24); k0=np.floor(k); 
    for e in(k0,k0+1):
        L=10**e; px=L/wd*1920; a=al*float(sst(90,170,px)*(1-sst(400,600,px)))
        if a>.01: o.line([(x0,y),(x0+px,y)],a,WHITE,3); o.line([(x0,y-9),(x0,y+9)],a,WHITE,3); o.line([(x0+px,y-9),(x0+px,y+9)],a,WHITE,3); o.text((x0,y-34),fmtlen(L),34,a,500,anchor='lm')
def slow(o,t,a,b,tx): o.text((1810,968),tx,32,.95*fa(t,a,b,.8,.6),500,WHITE,anchor='rm')
def legend(o,y,al,x=960):
    o.text((x-190,y),'slower',30,al,500,DIM,'rm'); cs=[(46,106,134),(120,90,120),(190,75,80),(255,72,54)]
    for i,c in enumerate(cs): o.dot(x-135+i*90,y,13,al,tuple(int(v*1.0) for v in c))
    o.text((x+190,y),'faster',30,al,500,WHITE,'lm')
def overlay(t,a):
    o=Ov(); dm=fa(t,B('out4')+.9,TOTAL-.0,.9,.1); a=a*(1-.5*dm)
    if A('zoom1')-.3<t<A('you1')-.8:
        al=fa(t,A('zoom1')+.0,A('you1')-1.0,.7,.6); wd=width(t); scalebar(o,wd,al); z=CW/wd; e=int(np.floor(np.log10(max(z,1.0001)))); o.text((1810,934),f"{10**max(e,0):,}×",58,al*float(sst(9.2,10.2,z)),500,WHITE,'rm'); o.text((1810,984),'closer',34,al*.85*float(sst(9.2,10.2,z)),500,DIM,'rm')
        q=fa(t,A('zoom2')+2.1,31.2,.5,.6)
        o.text((960,200),'one wave of light',38,q,500)
        if q>.01:
            px=548e-9/wd*1920/np.cos(.35)
            if px<1500: o.line([(960-px/2,250),(960+px/2,250)],q,WHITE,3);o.line([(960-px/2,240),(960-px/2,260)],q,WHITE,3);o.line([(960+px/2,240),(960+px/2,260)],q,WHITE,3)
        o.text((960,96),'computer simulation, colours are invented',40,fa(t,A('zoom3')+4.2,A('you1')-1.0),500,DIM)
    if A('you1')<t<A('liq1')-.6:
        P=heroP(t)[0]; c=herocam(t); (ox,oy),_=proj(c,P[0]);(hx,hy),_=proj(c,P[1]);(gx,gy),_=proj(c,P[2]); k=1920/film.W; ox,oy,hx,hy,gx,gy=[v*k for v in(ox,oy,hx,hy,gx,gy)]
        l=fa(t,A('you1')+1.1,A('you2')+1.0); o.line([(ox-40,oy-120),(ox-120,oy-215)],l); o.text((ox-130,oy-240),'oxygen',38,l,500,anchor='rm')
        l=fa(t,A('you1')+2.0,A('you2')+1.0); o.line([(hx+70,hy+60),(hx+165,hy+130)],l); o.text((hx+178,hy+140),'hydrogen',38,l,500,anchor='lm'); o.line([(gx-70,gy+60),(gx-165,gy+130)],l); o.text((gx-178,gy+140),'hydrogen',38,l,500,anchor='rm')
        o.text((960,968),'0.28 nanometres across',34,.85*fa(t,A('you1')+3.2,A('you2')+.4),500,DIM)
        l=fa(t,A('you2')+2.0,B('you2')-3.4); o.text((hx+20,hy+10),'+',92,l,700,(60,60,70)) if 0 else None; o.text((hx+190,hy+70),'slightly +',38,l,500,anchor='lm'); o.text((gx-190,gy+70),'slightly +',38,l,500,anchor='rm')
        l=fa(t,A('you2')+3.9,B('you2')-3.4); o.text((ox,oy-262),'slightly −',38,l,500)
        l=fa(t,A('you3')+.2,A('liq1')-1.0); o.text((960,915),'the grip',64,l,500,GOLD); o.text((960,982),'hydrogen bond',34,l*.9,500,DIM)
    l=fa(t,A('liq2')+.6,A('liq2')+4.6)
    if l>.004:
        k=1920/film.W; q=[np.array(proj(film.LAST[0],film.LAST[1][i])[0])*k for i in(1,2)]; m=(q[0]+q[1])/2; o.text((float(np.clip(m[0],500,1400)),float(np.clip(max(q[0][1],q[1][1])+190,300,1010))),'your two hydrogens',44,l,500,(255,226,150))
    rt=lambda f,dt:f'slowed {max(1,round(1/((f(t+.6)-f(t-.6))/1.2*dt)/1e12))} trillion times'
    if A('liq1')+2.6<t<A('gas1')-.4: slow(o,t,A('liq1')+2.6,A('gas1')-.4,rt(fl,8e-15))
    slow(o,t,A('gas1')+.9,A('ice1')-.8,'slowed 280 billion times')
    if A('ice2')-.2<t<A('ice3')-.2: slow(o,t,A('ice2')-.2,A('ice3')-.2,rt(gland,8e-15))
    slow(o,t,A('ice3')+.8,B('ice4')+.6,'slowed 4 trillion times'); o.text((960,900),'later, deep inside the crystal',40,fa(t,A('ice3')+.2,A('ice3')+3.4),500)
    l=fa(t,A('liq5')+.9,A('esc1')-.7); o.text((960,880),'temperature = average shaking',58,l,500); legend(o,960,l)
    l=fa(t,A('esc3')+.1,A('esc4')-.1); o.text((960,900),'evaporation',64,l,500)
    legend(o,960,fa(t,A('esc4')+.6,A('gas1')-.5))
    l=fa(t,A('gas2')+3.4,B('gas2')+1.2)
    if l>.004: o.dot(560,960,14,l,(122,127,200)); o.text((590,960),'nitrogen',32,l,500,anchor='lm'); o.dot(800,960,14,l,(200,88,84)); o.text((830,960),'oxygen',32,l,500,anchor='lm'); o.dot(1010,960,14,l,GOLD); o.text((1040,960),'you',32,l,500,anchor='lm')
    o.text((960,900),'ice',64,fa(t,A('ice4')-.1,A('ice4')+2.4),500)
    if A('out1')+.8<t<A('out2')+6.2: scalebar(o,10**float(keys(t,OT)),fa(t,A('out1')+.9,A('out2')+6.0))
    if A('out3')-.3<t<A('out4')-.3:
        for i,(n,s) in enumerate((('gas','the shaking wins'),('solid','the grip wins'),('liquid','too close to call'))): l=fa(t,A('out3')+[0,2.7,5.1][i],A('out4')+9,.45); o.text((320+640*i,905),n,60,l,500); o.text((320+640*i,968),s,32,l*.95,500,GOLD)
    l=B('out4')+.9; o.text((960,490),'Temperature is how hard molecules shake.',64,fa(t,l,TOTAL-.4,.7,1.0),500); o.text((960,585),'Solid, liquid or gas is who wins.',64,fa(t,l+1.0,TOTAL-.4,.7,1.0),500)
    l=max(fa(t,A('liq5')+.6,A('esc1')-.5),fa(t,A('esc4')+.4,A('gas1')-.4))
    if l>.004: yy=np.linspace(0,1,a.shape[0],dtype=np.float32)[:,None,None]; a=a*(1-.62*l*np.clip((yy-.66)/.26,0,1)**1.3)
    l=fa(t,.35,3.9,.6,.45)
    if l>.004: a=a*(1-.52*l); o.text((960,470),'What if you were',74,l,500); o.text((960,592),'a molecule?',148,l,700)
    return o.comp(a)
def frame(t): return (np.clip(overlay(t,base(t)),0,1)*255+.5).astype(np.uint8)
