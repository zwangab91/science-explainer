from kit import *
import json,sys,soundfile as sf
from PIL import Image,ImageDraw
TAU=2*np.pi;sm=lambda a,b,t:float(ss(a,b,t));lerp=lambda a,b,k:np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
NUM=json.load(open('data/num.json'))
eVI=np.array([.50,.10,1.]);eWH=np.array([.75,.82,1.]);NC=[eAM,eCY,eVI];NT=[(1.,.72,.36),(.48,.84,1.),(.80,.62,1.)];NN=['A','C♯','E'];NF=np.array([440.,440*2**(4/12),440*2**(7/12)]);AMP=np.array([1.,.6,.8])
def cap(s,k,y=1024,x=960,sz=26):
    blob(x,y-8,min(len(s)*sz*.17,430),sz*.8,(0,0,0),.6*k)
    text(s,x,y,sz,'i',tG,k*.95,'m')
def lab(cam,p,s,k,sz=30,f='im',col=tW,dx=0,dy=0,anc='m'):
    q_,z=cam(np.asarray(p,float));blob(q_[0]+dx+(0 if anc=='m' else sz*len(s)*.25),q_[1]+dy-sz*.3,sz*len(s)*.16+14,sz*.55,(0,0,0),.55*k);text(s,q_[0]+dx,q_[1]+dy,sz,f,col,k,anc)
# ================================================================ the real sound of the opening
_o=sf.read('data/ode48.wav')[0];_v=sf.read('data/voices48.wav')[0].mean(1);_c=sf.read('data/cafe48.wav')[0].mean(1);G=NUM['gain'];n_=len(_v);SONG=_o[int(6.3*48000):int(6.3*48000)+n_];VOI=_v*G;CUP=(_c-_v)*G;MIX=SONG+VOI+CUP;MX=np.abs(MIX).max()
ENV=np.sqrt(np.convolve(MIX**2,np.ones(2400)/2400,'same'));ENV/=ENV.max()
def samp(x,ts): return np.interp(ts*48000,np.arange(len(x)),x)
# ================================================================ café
CJ={v:json.load(open(f'a/cafe_{v}.json')) for v in 'wc'}
CAF=Pass('''uniform sampler2D ro,pb,pa,fg,sc,ui;uniform vec3 v;uniform vec2 d0,d1,d2;uniform float w,sk,t,stk;uniform vec2 cup;uniform mat3 Hm;
vec4 L(sampler2D s,vec2 q){return texture(s,q);}
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float fb(vec2 p){float a=0.,k=.5;for(int i=0;i<5;i++){a+=k*vn(p);p=p*2.03+7.1;k*=.5;}return a;}
void main(){vec2 q=(uv-.5)/v.z+v.xy;vec3 c=L(ro,q*.94+.03+d0).rgb;vec4 a=L(pb,q*.94+.03+d1);c=c*(1.-clamp(a.a,0.,1.))+a.rgb;a=L(pa,q*.94+.03+d2);c=c*(1.-clamp(a.a,0.,1.))+a.rgb;c*=.62;
 vec2 s=(q-vec2(cup.x,1.-cup.y))*vec2(1.78,1.)/stk;float y=s.y;float wx=.028+.10*max(y,0.);float x=s.x+(fb(vec2(y*5.-t*.35,t*.12))-.5)*.16*smoothstep(0.,.25,y);float st=smoothstep(1.,.1,abs(x)/wx)*smoothstep(-.01,.05,y)*smoothstep(.46,.08,y)*smoothstep(.36,.72,fb(vec2(x*14.,y*7.-t*.55)));c+=vec3(1.,.86,.70)*st*.16*1.2;
 a=L(fg,q);c=c*(1.-clamp(a.a,0.,1.))+a.rgb*.80+L(sc,q).rgb*sk*3.5;
 vec3 g=Hm*vec3(q.x,1.-q.y,1.);vec2 p=g.xy/g.z;if(p.x>0.&&p.x<1.&&p.y>0.&&p.y<1.){vec2 b=abs(p-.5)*vec2(1.,2.17)-(vec2(.5,1.085)-.13);float r=length(max(b,0.))-.13;c+=pow(texture(ui,p).rgb,vec3(2.2))*1.25*smoothstep(0.,-.012,r);}
 o=vec4(c*w,1);}''')
UW,UH=660,1432
_ui=ctx.texture((UW,UH),3);_ui.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR)
def homo(P): # image coords -> unit square (y down)
    A=[]
    for (x,y),(u,v) in zip(P,((0,0),(1,0),(1,1),(0,1))):A+=[[x,y,1,0,0,0,-u*x,-u*y,u],[0,0,0,x,y,1,-v*x,-v*y,v]]
    A=np.array(A);h=np.linalg.solve(A[:,:8],A[:,8]);return np.append(h,1).reshape(3,3)
def ui(t,on,found,lv):
    """on: screen light 0..1; found 0..1; lv: loudness history (newest last)"""
    im=Image.new('RGB',(UW,UH),(0,0,0))
    if on>.01:
        y=np.linspace(0,1,UH)[:,None];bg=(np.array([10,22,58])*(1-y)+np.array([34,16,66])*y)*on;im=Image.fromarray(np.broadcast_to(bg[:,None],(UH,UW,3)).astype('u1').copy());d=ImageDraw.Draw(im,'RGBA');cx,cy=UW//2,int(UH*.40);a=(1-found)*on
        if a>.01:
            for k in range(4):
                u=(t*.45+k/4)%1;R=int(120+230*u);d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(120,190,255,int(170*(1-u)*a)),width=5)
            R=int(108+26*lv[-1]);d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(70,140,255,int(255*a)))
            for i in range(5):h=18+62*float(lv[-1-i*2]);x=cx-52+26*i;d.rounded_rectangle([x-7,cy-h,x+7,cy+h],7,fill=(255,255,255,int(255*a)))
            d.text((cx,int(UH*.70)),'Listening',font=font('im',56),fill=(235,240,255,int(255*a)),anchor='ms')
        if found>.01:
            f=int(255*found*on);d.rounded_rectangle([90,300,UW-90,300+UW-180],34,fill=(238,150,60,f))
            q=[(CLZ[i].real*175+cx,300+(UW-180)//2-CLZ[i].imag*200) for i in range(0,4096,4)]
            d.polygon(q,fill=(255,246,228,f))
            d.text((cx,905),'Ode to Joy',font=font('cb',98),fill=(255,255,255,f),anchor='ms');d.text((cx,980),'Beethoven',font=font('i',50),fill=(210,216,240,f),anchor='ms');d.text((cx,1050),'this film’s own café trio',font=font('i',38),fill=(160,170,205,f),anchor='ms')
    _ui.write(im.tobytes());_ui.build_mipmaps()
_cl=np.load('data/clef.npz');CLZ=_cl['z'];CLH=_cl['hop']
def cafe(t,V,v,on,found,px=0.,w=1.):
    ctx.disable(moderngl.BLEND);i=int(np.clip(t,0,n_/48000-1)*48000);lv=[ENV[max(0,min(n_-1,i-k*2400))] for k in range(12)][::-1] if t<24 else [.35+.3*np.sin(t*5+k)+.25*np.sin(t*8.3+k*2.) for k in range(12)]
    ui(t,on,found,np.clip(lv,0,1));J=CJ[V];sw=lambda a,b:(a*np.sin(t*b),.3*a*np.sin(t*b*1.7+1))
    CAF(fb,ro=plate(f'cafe_{V}_room'),pb=plate(f'cafe_{V}_pb'),pa=plate(f'cafe_{V}_pa'),fg=plate(f'cafe_{V}_fg'),sc=plate(f'cafe_{V}_scr'),ui=_ui,v=v,d0=(px*1.,0),d1=np.add((px*.75,0),sw(.0035,.7)),d2=np.add((px*.6,0),sw(.005,.9)),w=float(w),sk=float(on*(.5+.5*found)),t=float(t),stk=1. if V=='w' else 1.5,cup=J['cup'],Hm=homo(J['scr']));fb.use();add()
FND=q('a1',3)+1.3
def s_a1(t,f):
    u=t/q('a2');cafe(t,'w',view(.46+.0*u,.50,1.03+.13*ss(0,1,u)),sm(q('a1',2)-.1,q('a1',2)+.5,t),sm(FND,FND+.4,t),.012*(u-.5));return dict(fade=sm(.05,1.2,t),bk=.065)
# ================================================================ one line
def s_a2(t,f):
    a=q('a2')-.2;b=q('b1')-.35;S=Scene();c=Cam((0,1.0,9.5),(0,.35,0),42);S.draw(c,bg=1.15);dust(c,t)
    # window shrinks from 4 s to 14 ms; playback slows from real time to slow motion
    z=ss(q('a2',1)+.1,q('a2',2)+.3,t);W_=np.exp(lerp(np.log(4.),np.log(.014),z));t1=q('a2',1)+.1;tc=min(t,t1)+ (0 if t<t1 else .222*(1-np.exp(-(t-t1)/.222)))+max(0,t-q('a2',2))*.0016
    xs=np.linspace(0,1920,1921);ts=tc+(xs/1920-.5)*W_;k=sm(a,a+.8,t);sp=sm(q('a2',3)-.2,q('a2',3)+.7,t)*(1-ss(q('a2',3)+2.1,q('a2',3)+3.1,t));end=sm(q('a3',0,1)+.35,q('a3',0,1)+.9,t)
    y0=600+0*sp
    def wave(x,yc,amp,col,wd,kk):
        kl=float(ss(np.log(.45),np.log(.12),np.log(W_)));k1=kk
        if kl<1:
            kk=k1*(1-kl)
            n=int(W_*48000/1920);e=ts[:,None]+np.linspace(0,W_/1920,24);v=samp(x,e);hi=v.max(1);lo=v.min(1);fill(np.stack([xs,yc-hi*amp-1],1),np.stack([xs,yc-lo*amp+1],1),np.array(col)*kk*.8,0.)
        if kl>0:line(np.stack([xs,yc-samp(x,ts)*amp],1),np.array(col)*k1*kl,wd)
    A=300/MX
    if sp<.999:wave(MIX,y0,A,eWH*1.5,3.,k*(1-sp)*(1-end*.75))
    if sp>.001:
        for x,yy,col,s,tc_ in((SONG,330,eAM,'the song',NT[0]),(VOI,600,eCY,'the voices',NT[1]),(CUP,850,eVI,'the cups (enlarged)',NT[2])):
            yc=lerp(600,yy,sp);wave(x,yc,A*(2.2 if s[4]=='c' else .9),np.array(col)*1.7,2.6,sp);text(s,110,yc-70,34,'im',tc_,sp)
    # air: dots pushed together and apart by the same sound
    p=sm(q('a2',2)-.1,q('a2',2)+.7,t)*(1-sm(q('a2',3)-.5,q('a2',3)-.1,t))
    if p>0:
        r=np.random.default_rng(2);n=5200;X=r.uniform(-60,1980,n);Y=r.uniform(120,300,n);g=np.interp(X,xs,np.cumsum(samp(MIX,ts)));g-=g.mean();g*=80/(np.abs(g).max()+1e-9);dots(np.stack([X-g,Y],1),2.6,np.array([.30,.55,.95])*p*1.1);text('air, squeezed and stretched',110,92,30,'im',tB_,p);text('the wiggle',110,420,30,'im',tW,p)
    cap('the real sound of this scene: our own café and our own song, equally loud',sm(a+.3,a+1,t)*(1-sm(q('a3')-.4,q('a3'),t)))
    if end>0:blob(960,520,520,150,(0,0,0),.75*end);text('The Fourier Transform',960,560,150,'cb',(1,1,1),end,'m',2.)
    if end>0:pass
    return dict(fade=1-sm(b-.35,b,t))
tB_=(.62,.80,1.)
# ================================================================ three notes
def sheet(a,yc,h,X,z=0.): return np.stack([X,yc+h*a,np.full_like(X,z)],1)
def s_b(t,f):
    a=q('b1')-.35;S=Scene();T4=q('b4');e=q('c1')-.15;X=np.linspace(-8.5,8.5,520);c=Cam((-1.2+.10*(t-a),2.3,11.2),(0,1.75,0),36);W_=.0105;sl=(t-a)*.0011
    on=[sm(q('b1')-.1,q('b1')+.8,t),sm(q('b2',1),q('b2',1)+.8,t),sm(q('b3'),q('b3')+.6,t)]
    mg=ss(T4-1.9,T4-.9,t);back=ss(q('b4',3)-.1,q('b4',3)+1.2,t)*(1-0);yy=[3.55,2.0,.6];up=[.86,.65,.765];one=1-on[1]
    w=[AMP[i]*np.sin(TAU*NF[i]*((X/17+.5)*W_+sl)) for i in range(3)]
    for i in range(3):
        y0=lerp(yy[i],1.9,one) if i==0 else yy[i];k=on[i]*(1-mg)
        if k>.01:S.tube(sheet(w[i],lerp(y0,1.9,mg),.62+(.5*one if i==0 else 0),X),.034*k**.4,NC[i]*k,1.5*k,k=8)
    if mg>.01:S.tube(sheet(sum(w),1.9,.62,X),.040*mg**.4,eWH*.8*mg,1.5*mg*(1-.45*back),k=8)
    S.draw(c,bg=1.1,floor=-.35,rf=.8);dust(c,t)
    for i in range(3):
        y0=lerp(yy[i],1.9,one) if i==0 else yy[i];k=on[i]*(1-mg);n=NN[i].replace('♯',' sharp');py=c(np.array([0,y0+up[i]+.5*(one if i==0 else 0),0.]))[0][1];blob(300,py-12,190,20,(0,0,0),.6*k);text(f'{n}: {NF[i]:.0f} wiggles a second',90,py,34,'im',NT[i],k)
    cap('waves slowed down about 900 times' if 0 else 'drawn in slow motion',win(t,a+.6,T4))
    text('A + C♯ + E'.replace('♯','#'),960,150,54,'cb',tW,mg*(1-back),'m')
    # empty recipe
    for i in range(3):
        k=sm(q('b4',4)+.2+.35*i,q('b4',4)+.7+.35*i,t);x=660+300*i;blob(x,905,120,70,(0,0,0),.7*k);line([[x-95,970],[x+95,970]],np.array(NC[i])*.6*k,2.);text('?',x,945,110,'cb',NT[i],k,'m')
    text('which notes? how much of each?',960,1040,32,'i',tG,sm(q('b4',4)+.6,q('b4',4)+1.2,t),'m')
    return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ================================================================ heat in an iron ring
def heatc(T): # dark iron to yellow-white
    T=np.clip(T,0,1)[...,None];return np.concatenate([np.clip(T*1.7,0,1),np.clip(T*T*.85,0,1),np.clip(T**4*.5,0,1)],-1)
def s_c1(t,f):
    a=q('c1')-.15;e=q('c2')-.2;S=Scene();th=np.linspace(0,TAU,241);D=.008;s0=.10;tt=max(0,t-a-.3);n=np.arange(1,40);cn=np.exp(-n*n*(s0/2+D*tt*1.0))/np.pi*np.ones(39)
    c0=1/TAU;T=c0+(cn[:,None]*np.cos(n[:,None]*(th-np.pi/2))).sum(0);T0=c0+np.sum(np.exp(-n*n*s0/2))/np.pi;Tn=T/T0
    R=2.3;P=np.stack([R*np.cos(th),0*th,R*np.sin(th)],1);em=np.clip(Tn*1.35,0,1.2)**1.6*2.2;S.tube(P,.20,np.array([.34,.32,.33])*.5+heatc(Tn*1.15)*.9,em,met=.6,ro=.5,k=14)
    k=sm(a+1.6,a+2.6,t);sp=ss(q('c1',1)+.3,q('c1',1)+2.0,t);lift=.55;H=2.1
    crown=lambda y,o:P*np.array([1,0,1])+np.stack([0*th,o+y,0*th],1)
    if k>.01:
        S.tube(crown(Tn*H,lift),.026*k**.4,eWH*k,1.4*k*(1-.0*sp),k=6);
        for i in range(0,240,6):S.cyl(crown(0*th,.24)[i],crown(Tn*H,lift)[i],.007,(.35,.45,.6),.25*k,0)
    cols=[eAM,eCY,eVI,np.array([.1,1.,.45])]
    for i in range(4):
        if sp>.01:S.tube(crown(cn[i]*np.cos((i+1)*(th-np.pi/2))/T0*H,lift+sp*(1.95+.62*i)),.024,cols[i],1.5*sp,k=6)
    g=.10*(t-a);dd=9.2+1.5*sp;c=Cam((dd*np.sin(-.35+g*.35),3.6+1.5*sp,dd*np.cos(-.35+g*.35)),(0,.75+1.3*sp,0),34);S.draw(c,bg=1.1,floor=-.22,rf=.9);dust(c,t)
    text('Joseph Fourier, 1807',960,130,62,'cb',(1,1,1),win(t,a+.5,q('c1',1)+.2),'m')
    lab(c,(R*np.cos(-.2),Tn[int(240*(TAU-.2)/TAU)]*H+lift,R*np.sin(-.2)),'height = how hot',win(t,a+1.8,q('c1',1)+.3),30,dx=140,dy=-10)
    if sp>0:lab(c,(R*1.05,lift+2.6,0),'pure waves',sp,32,dx=140);lab(c,(R*1.05,lift+.35,0),'their sum, plus the average',sp,28,dx=190)
    cap('an iron ring, heated at one spot: calculated',win(t,a+.6,q('c1',1)+.6),1050)
    return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ================================================================ circles on circles
CK=[1,3,2,5,7,4,9,11];CA=np.array([1.,.52,.34,.26,.17,.15,.10,.08]);CP=np.array([0,.6,2.1,-.8,1.2,.3,2.2,-1.]);CCOL=[eAM,eCY,eVI]+[np.array([.15,1.,.5]),eAM,eCY,eVI,np.array([.15,1.,.5])]
def ringxy(p,r,n=72): a=np.linspace(0,TAU,n);return np.stack([p[0]+r*np.cos(a),p[1]+r*np.sin(a),np.full(n,p[2])],1)
def s_c2(t,f):
    a=q('c2')-.2;e=q('c3')-.15;S=Scene();w=TAU*.42;t0=q('c2',1)-.2
    on=[sm(a+.3,a+1.,t)]+[sm(q('c2',3)+.9,q('c2',3)+2.2,t),sm(q('c2',4)+.2,q('c2',4)+1.4,t)]+[sm(q('c2',5)+.1+.45*i,q('c2',5)+.7+.45*i,t) for i in range(5)]
    c=Cam((.5,2.1,11.4),(.35,1.9,0),36);C0=np.array([-3.45,2.0,0.]);tau=t-t0;R=1.25;p=C0.copy()
    def tip(tt_,on_=on): return sum(R*CA[i]*on_[i]*np.exp(1j*(CK[i]*w*tt_+CP[i])) for i in range(8))
    for i in range(8):
        if on[i]<.01:continue
        r=R*CA[i]*on[i];S.tube(ringxy(p,r),.018 if i else .024,CCOL[i],.9*on[i],k=6);z=r*np.exp(1j*(CK[i]*w*tau+CP[i]));p2=p+[z.real,z.imag,0];S.cyl(p,p2,.026*on[i]+.006,(.8,.82,.88),.12,.6);S.ball(p,.045,CCOL[i],.8);p=p2
    S.ball(p,.085,(1,1,1),1.6,glow=1);k=sm(q('c2',2)-.1,q('c2',2)+.6,t);X0=-.5
    if k>.01:
        L=9.6;u=np.linspace(0,min(max(tau,.05),L/1.25),700);y=tip(tau-u).imag;S.tube(np.stack([X0+1.25*u,C0[1]+y,0*u],1),.036,eWH,1.5*k*np.clip((L-1.25*u)/1.5,0,1)+.0,k=7);S.cyl(p,(X0,p[1],0),.010,(.6,.7,.9),.6*k,0);S.ball((X0,p[1],0),.06,(1,1,1),1.5*k,glow=1)
    S.draw(c,bg=1.1,floor=-.75,rf=.7);dust(c,t);n=sum(o>.5 for o in on)
    lab(c,(-3.45,-.45,0),'1 circle' if n<2 else f'{n} circles',on[0],36,'im',tW);lab(c,(3.2,4.35,0),'its height, traced out',k*(1-on[1]),32,'i',tG)
    return dict(fade=sm(a,a+.4,t)*(1-sm(e-.3,e,t)))
_F=np.fft.fft(CLZ)/4096;_ko=np.fft.fftfreq(4096,1/4096).astype(int);_od=np.argsort(-np.abs(_F));_od=_od[_ko[_od]!=0][:400];CF,CKK=_F[_od],_ko[_od]
def s_c3(t,f):
    a=q('c3')-.15;e=q('c4')-.15;S=Scene();T=7.0;u=np.clip((t-a-.25)/T,0,1.);R=2.05;C0=np.array([0,2.15,0.]);fin=ss(a+.25+T-.1,a+.25+T+.8,t);p=C0+np.array([0,0,0.])
    if fin<.99:
        for i in range(len(CF)):
            r=abs(CF[i])*R;z=CF[i]*np.exp(1j*TAU*CKK[i]*u)*R;p2=p+[z.real,z.imag,0]
            if i<40:S.tube(ringxy(p,r,56),max(.004,.014*min(1,r*3)),[eCY,eVI,eAM][i%3]*.9,.8*(1-fin),k=5);S.cyl(p,p2,max(.004,.02*min(1,r*3)),(.8,.82,.88),.15*(1-fin),.6)
            p=p2
        S.ball(p,.06,(1,1,1),2.*(1-fin),glow=1)
    uu=np.arange(0,u,1/2600)
    if len(uu)>4:
        z=(CF[:,None]*np.exp(1j*TAU*CKK[:,None]*uu)).sum(0)*R;hp=np.interp(uu*4096,np.arange(4096),CLH);w_=np.clip(1-hp*1.2,0,1)
        S.tube(np.stack([C0[0]+z.real,C0[1]+z.imag,0*uu],1),.030*np.clip(w_,.02,1),eAM*np.array([1,1.25,1.8]),1.7*w_*(.7+.3*fin)+1.2*np.exp(-(u-uu)*60)*w_,k=6)
    c=Cam((1.4*np.sin((t-a)*.25-.8),2.4,9.6),(0,2.05,0),36);S.draw(c,bg=1.1,floor=-.35,rf=.8);dust(c,t)
    k=sm(a+.5,a+1.2,t);text('400 circles',1330,520,64,'cb',(1,1,1),k,'l');text('each turning at its own steady speed',1330,565,28,'i',tG,k,'l');cap('calculated from the outline of a treble clef',k)
    return dict(fade=sm(a,a+.3,t)*(1-sm(e-.35,e,t)))
_px=np.array([0,.10,.10,.22,.22,.36,.50,.50,.62,.70,.78,.78,.92,1.]);_py=np.array([-.6,-.6,.7,.7,-.1,.95,-.1,-.9,-.9,-.2,-.2,.45,.45,-.6]);_xs=np.linspace(0,1,4096,endpoint=False);_ty=np.interp(_xs+1e-9*np.arange(4096),_px+1e-6*np.arange(14),_py);_tf=np.fft.rfft(_ty)/4096
def s_c4(t,f):
    a=q('c4')-.15;e=q('d1')-.15;S=Scene();u=np.clip((t-a-.7)/(e-a-1.9),0,1);N=float(np.exp(lerp(0,np.log(220),u**.9)));n=np.arange(1,260);w=np.clip(N+1-n,0,1);X=np.linspace(0,1,1100);y=_tf[0].real+2*((_tf[1:260]*w)[:,None]*np.exp(1j*TAU*n[:,None]*X)).real.sum(0)
    P=lambda y,z=0:np.stack([(X-.5)*14,2.0+y*1.45,0*X+z],1);S.tube(P(np.interp(X,_xs,_ty),-.06),.012,(.5,.55,.65),.55,k=5);S.tube(P(y),.036,eAM,1.7,k=7);c=Cam((-.8+.2*(t-a),2.3,11),(0,1.75,0),36);S.draw(c,bg=1.1,floor=-.45,rf=.8);dust(c,t)
    text(f'{int(N)} pure wave'+('s' if int(N)>1 else ''),960,140,60,'cb',NT[0],sm(a+.3,a+.8,t),'m');k=win(t,a+.2,q('c4',1)-.05);text('Lagrange and others: not convinced',960,950,36,'im',tW,k,'m')
    k=sm(q('c4',1)+.1,q('c4',1)+.7,t);cap('later proofs, from Dirichlet (1829) on, settled which shapes work: every one you could draw',k,960,sz=30);cap('grey: the target shape',sm(a+.3,a+.8,t))
    return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
# ================================================================ winding
TW=.07;ns=2600;WT=np.linspace(-TW/2,TW/2,ns);HN=.5+.5*np.cos(TAU*WT/TW);RT=np.exp(1j*(np.pi/2-.45))
G1=.55*np.sin(TAU*440*WT)*HN;G3=.8/2.4*(AMP[:,None]*np.sin(TAU*NF[:,None]*WT)).sum(0)*HN
def com(g,fr): return RT*((1+g)*np.exp(-1j*TAU*fr*WT)).mean()
R0=1.45;KT=np.radians(160)
def wound(S,g,fr,cols,prog=None,k=1.,tilt=True,ctr=(0,1.25,0),em=1.):
    """prog None: all wound. else: turns wound so far; the rest arrives along a tangent"""
    r=R0*(1+g);ctr=np.asarray(ctr,float);hh=np.clip(g/(np.abs(g).max()+1e-9)*.5+.5,0,1);col=cols*1.;e=(.12+1.15*hh**2)*em
    if prog is None:ang=TAU*fr*WT;z=RT*r*np.exp(-1j*ang);P=np.stack([z.real,0*WT,-z.imag],1);m=com(g,fr)
    else:
        turn=fr*(WT+TW/2)-prog;w=turn<=0;z=np.where(w,r*np.exp(-1j*(TAU*turn)),0);P=np.stack([np.where(w,z.real,r),0*WT,np.where(w,-z.imag,-TAU*R0*turn)],1);e=e*np.clip((13+P[:,2])/4,0,1);m=((1+g)*np.exp(-1j*TAU*turn)*w).mean()*1.
    T=abs(m)*KT*(1 if tilt else 0);T=min(T,.45);d=np.array([m.real,0,-m.imag]);d=d/(np.linalg.norm(d)+1e-9);ax=np.cross([0,1.,0],d);ax=ax/(np.linalg.norm(ax)+1e-9)
    def rot(p): p=np.asarray(p,float);return p*np.cos(T)+np.cross(ax,p)*np.sin(T)+ax*(p@ax)[...,None]*(1-np.cos(T))
    up=rot(np.array([0,1.,0]));O=np.array([0,0,0.])
    S.cyl(ctr+rot(O)-up*.04,ctr+up*.04,2.45,(.012,.016,.030),0,1.,.2);S.tube(ctr+rot(np.stack([2.45*np.cos(x:=np.linspace(0,TAU,120)),0*x,2.45*np.sin(x)],1)),.055,BRA,0,met=1,ro=.22,k=9)
    S.I[0].append(np.array([[*(ctr-[0,1.25,0]),.30,0,1.21,0,1.2,*BRA*.8,0,1,.3,0,0]],'f4'))
    lift=.11;S.tube(ctr+rot(P)*np.where(np.ones((len(P),1))>0,1,1)+up*lift,.0125,col,e*k,k=5)
    M=np.array([m.real,0,-m.imag])*R0*3.;S.cyl(ctr+up*.13,ctr+rot(M)+up*.13,.022,(1,1,1),.8,0);S.ball(ctr+rot(M)+up*.14,.085,(1,1,1),1.8,glow=1)
    return m,rot,ctr,up
FWR=317.
def s_d1(t,f):
    a=q('d1')-.15;e=q('d2')-.15;S=Scene();b=q('d1',2)-.1
    if t<b: # the mess lifts apart into circles
        c=Cam((.6,2.3,11.4),(.35,2.1,0),36);w=TAU*.13;tau=t-a+3;yy=[3.9,2.25,.75]
        for i in range(3):
            k=sm(a+.2+.5*i,a+.9+.5*i,t);C0=np.array([-4.3,yy[i],0]);r=.78*AMP[i];ph=NF[i]/440*w*4*tau;S.tube(ringxy(C0,r),.022,NC[i],1.*k,k=6);p=C0+[r*np.cos(ph),r*np.sin(ph),0];S.cyl(C0,p,.024,(.8,.82,.88),.12*k,.6);S.ball(p,.07,(1,1,1),1.4*k,glow=1);u=np.linspace(0,8.6,420);S.tube(np.stack([-2.6+u,C0[1]+r*np.sin(ph-u*NF[i]/440*2.6),0*u],1),.03,NC[i],1.4*k*np.clip((8.6-u)/1.5,0,1),k=6)
        S.draw(c,bg=1.1,floor=-.45,rf=.7);dust(c,t);tr=q('d1',1);text('how fast does each one turn?',960,1000,36,'i',tG,sm(tr+.2,tr+.9,t),'m');return dict(fade=sm(a,a+.35,t)*(1-sm(b-.3,b,t)))
    u=(t-b)/(e+.9-b);tot=FWR*TW;pr=tot*(.9*u**2.2+.1*u);wound(S,G1,FWR,eAM*np.array([1,1.2,1.6]),pr,tilt=False);c=dcam(t,b);S.draw(c,bg=1.1,floor=0.,rf=.7);dust(c,t);return dict(fade=sm(b,b+.35,t))
def dcam(t,b,lo=0.):
    x=np.clip((t-b)/9,0,1);return Cam(lerp((1.2,5.6,8.8),(-.6,5.2,8.6),ss(0,1,x)),(0,.95-lo,0),36)
def s_d2(t,f):
    a=q('d2')-.15;b=q('d1',2)-.1;e=q('d4')-.2;S=Scene();u=(t-b)/(a+.9-b);tot=FWR*TW
    fr=FWR if t<q('d3')+.2 else float(lerp(FWR,440.,ss(q('d3')+.2,q('d3')+3.1,t)))
    if u<1:m,rot,ct,up=wound(S,G1,FWR,eAM*np.array([1,1.2,1.6]),tot*(.9*u**2.2+.1*u),tilt=False)
    else:m,rot,ct,up=wound(S,G1,fr,eAM*np.array([1,1.2,1.6]))
    c=dcam(t,b);S.draw(c,bg=1.1,floor=0.,rf=.7);dust(c,t);k=sm(a+1.2,a+1.8,t)
    text(f'{fr:.0f} turns a second',130,150,58,'cb',(1,1,1),k);on=abs(fr-440)<.5;text('the note: 440 wiggles a second',130,200,32,'i',NT[0],k)
    q_,_=c(ct+rot(np.array([m.real,0,-m.imag])*R0*3)+up*.14);kk=sm(q('d2',1)+1.2,q('d2',1)+1.8,t)*(1-sm(q('d3'),q('d3')+.4,t));blob(q_[0]+140,q_[1]-62,90,22,(0,0,0),.7*kk);text('balance point',q_[0]+42,q_[1]-52,32,'im',tW,kk)
    text('balanced',1790,150,58,'cb',NT[1],win(t,q('d2',2)-.1,q('d3')+.3),'r');text('tipped',1790,150,58,'cb',NT[0],sm(q('d3',1)-.1,q('d3',1)+.3,t),'r')
    cap('tilt drawn from the calculated balance point, exaggerated',k);return dict(fade=1-sm(e-.35,e,t))
FS_=np.linspace(300,800,1001);SPC=np.array([abs(com(G3,x)) for x in FS_]);SPC/=SPC.max()
def swp(t): return float(np.interp(t,[q('d4',2)-.2,q('d4',3)+.2,q('d4',4)+.9,q('d4',5)+.12,q('d4',6)+.9,q('d5')+.25,q('d5')+.85,q('d5',1)+.35,q('d5',1)+1.0,q('d6')+.6,q('d6')+1.6],[340,380,405,440,447,554.37,562,659.26,668,740,800]))
def spx(fr): return 330+(np.asarray(fr)-300)/500*1260
def specplot(t,fr,k,base=1000,h=210):
    n=int(np.clip((fr-300)/.5,2,1000));x=spx(FS_);y=base-SPC*h;line([[330,base],[1590,base]],np.array([.25,.3,.4])*k,1.5)
    def colr(F): w=np.exp(-((F[:,None]-NF)/26)**2);return (w@np.array(NC)+.25*np.array([.5,.6,.9])*(1-np.clip(w.sum(1),0,1))[:,None])
    cc=colr(FS_[:n]);i0=max(0,int((340-300)/.5));s_=slice(i0,n)
    if n>i0+3:fill(np.stack([x,y],1)[s_],np.stack([x,0*y+base],1)[s_],cc[s_]*.30*k,0.);line(np.stack([x,y],1)[s_],cc[s_]*1.5*k,2.6)
    return y[n-1]
def s_d4(t,f):
    a=q('d4')-.2;e=q('d6',1)-.2;S=Scene();fr=swp(t);full=sm(q('d6')+.4,q('d6')+1.,t);em=1.
    wt=np.exp(-((fr-NF)/16)**2);col=eWH*.62*(1-min(1,wt.sum()))+wt@np.array(NC)*np.array([1,1.15,1.3]);m,rot,ct,up=wound(S,G3,fr,col,k=sm(a,a+.8,t))
    c=dcam(t,a,.62);S.draw(c,bg=1.1,floor=0.,rf=.7);dust(c,t);blob(960,935,560,75,(0,0,0),.62);k=sm(a+1.6,a+2.4,t);y=specplot(t,fr,k);
    if fr<799:dots([[spx(fr),y]],16,np.array([2,2,2.2])*k);text(f'{fr:.0f} turns a second',130,150,58,'cb',(1,1,1),k)
    text('how far it tips',318,900,26,'i',tG,k,'r');cap('winding speed',k,1050)
    for i,tt_ in enumerate((q('d4',5),q('d5'),q('d5',1)+.2)):text(NN[i].replace('♯','#'),spx(NF[i]),1000-AMP[i]*210-22,50,'cb',NT[i],sm(tt_+.1,tt_+.4,t),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(e-.3,e,t)))
def s_d6(t,f):
    a=q('d6',1)-.2;e=q('e1')-.15;S=Scene();c=Cam((-1.0+.12*(t-a),2.6,11.4),(0,1.7,0),36);X=np.linspace(-1,1,420);w=(AMP[:,None]*np.sin(TAU*NF[:,None]*((X*.5+.5)*.009+(t-a)*.0009))).sum(0);u=ss(a+.5,a+1.6,t)
    S.tube(np.stack([-4.6+2.7*X,1.9+.62*w,0*X],1),.036,eWH*.85,1.5,k=7);sh=AMP/AMP.sum()
    for i in range(3):
        H=3.6*AMP[i]*ss(a+1.2+.25*i,a+2.0+.25*i,t);x=2.9+1.55*i
        if H>.02:S.cyl((x,-.3,0),(x,-.3+H,0),.34,NC[i]*np.array([1,1.1,1.2]),.75,0,.3)
    if u>.01:S.arrows([[-1.3,1.9,0]],[[2.2*u,0,0]],(.8,.85,.95),.09,.4,.5)
    S.draw(c,bg=1.1,floor=-.3,rf=.9);dust(c,t);text('The Fourier transform',960,130,72,'cb',(1,1,1),sm(a+.2,a+.8,t),'m');lab(c,(-4.6,4.0,0),'a wiggle',1.,38,'im')
    for i in range(3):lab(c,(2.9+1.55*i,-.3+3.6*AMP[i]+.45,0),NN[i].replace('♯','#'),sm(a+1.8+.25*i,a+2.3+.25*i,t),60,'cb',NT[i]);lab(c,(2.9+1.55*i,.2,.4),f'{100*sh[i]:.0f}%',sm(a+2.,a+2.5,t),34,'im',(1,1,1))
    cap('each note’s share of the height. The full transform also records where each wave starts.',sm(a+1.8,a+2.4,t));return dict(fade=sm(a,a+.3,t)*(1-sm(e-.35,e,t)))
# ================================================================ the landscape
LD=np.load('data/land.npz');LS,LC,LF,LTT=LD['S'],LD['C'],LD['F'],LD['tt'];NTm,NFm=LS.shape;SMX=np.abs(LS).max()
ST=np.load('data/stars.npz');XT=lambda s:-6+12*np.asarray(s)/8.;ZF=lambda F:3.1-6.2*np.log2(np.asarray(F,float)/110)/np.log2(3000/110)
sT=(ST['t']*512+1024)/16000;sF=ST['f']*16000/2048.
_ht=ctx.texture((NFm,NTm),1,dtype='f4');_ht.filter=(moderngl.LINEAR,)*2;_ht.repeat_x=_ht.repeat_y=False
GX,GZ=620,300;_gi=np.arange(GX*GZ).reshape(GX,GZ);_ix=np.stack([_gi[:-1,:-1],_gi[1:,:-1],_gi[:-1,1:],_gi[:-1,1:],_gi[1:,:-1],_gi[1:,1:]],-1).astype('i4').ravel();_uv=np.stack(np.meshgrid(np.linspace(0,1,GX),np.linspace(0,1,GZ),indexing='ij'),-1).astype('f4').reshape(-1,2)
LP=ctx.program(vertex_shader='''#version 330
in vec2 u;uniform sampler2D h;uniform mat4 VP;uniform float x0,x1,z0,z1,amp;out vec3 W;out float Hh;out vec2 U;void main(){U=u;Hh=texture(h,vec2(u.y,u.x)).r;W=vec3(mix(x0,x1,u.x),Hh*amp,mix(z0,z1,u.y));gl_Position=VP*vec4(W,1);}''',fragment_shader='#version 330\n'+LIGHT+'''
in vec3 W;in float Hh;in vec2 U;uniform sampler2D h;uniform vec3 cp;uniform float front,k,amp,x0,x1,z0,z1,fogk;out vec4 o;
void main(){if(U.x>front)discard;float ex=1./620.,ez=1./320.;float hx=(texture(h,vec2(U.y,U.x+ex)).r-texture(h,vec2(U.y,U.x-ex)).r)*amp/(2.*ex*(x1-x0)),hz=(texture(h,vec2(U.y+ez,U.x)).r-texture(h,vec2(U.y-ez,U.x)).r)*amp/(2.*ez*(z1-z0));vec3 n=normalize(vec3(-hx,1.,-hz)),v=normalize(cp-W);
 float s=clamp(Hh,0.,1.);vec3 a=mix(vec3(.006,.014,.05),vec3(.012,.10,.34),smoothstep(.02,.24,s));a=mix(a,vec3(.20,.03,.30),smoothstep(.22,.40,s));a=mix(a,vec3(.85,.17,.03),smoothstep(.36,.58,s));a=mix(a,vec3(1.,.70,.28),smoothstep(.60,1.,s));
 vec3 c=shade(n,v,a,.05,.42)*.62+a*(.12+1.35*smoothstep(.25,1.,s));c+=vec3(.6,.8,1.)*2.2*smoothstep(.012,0.,front-U.x)*step(front,.999);vec2 q=gl_FragCoord.xy/vec2(1920.,1080.)-vec2(.5,.52);vec3 bk=mix(vec3(.013,.019,.040),vec3(.0015,.002,.005),smoothstep(0.,.75,length(q*vec2(1.,.8))))*1.1;o=vec4(mix(bk,c,k),1);}''')
_lvb=ctx.vertex_array(LP,[(ctx.buffer(_uv.tobytes()),'2f','u')],ctx.buffer(_ix.tobytes()))
def hmap(g): return np.clip(np.abs(LS+g*LC)/SMX,0,1.3)**.62
LA=2.5
class LScene(Scene):
    land=None
    def _go(s,cam,fy,dim):
        super()._go(cam,fy,dim)
        if s.land and fy>0:
            H,front,k=s.land;_ht.write(H.astype('f4').tobytes());_ht.use(0);LP['h']=0;LP['VP']=tuple(vp(cam).T.ravel());LP['cp']=tuple(cam.pos)
            for n,v in(('x0',float(XT(LTT[0]))),('x1',float(XT(LTT[-1]))),('z0',float(ZF(LF[0]))),('z1',float(ZF(LF[-1]))),('amp',LA),('front',float(front)),('k',float(k)),('fogk',0.)):
                if n in LP:LP[n]=v
            _lvb.render(moderngl.TRIANGLES)
def lcam(t):
    a=q('e1');return kfcam(t,(a,(-6.5,3.6,8.2),(-3.2,.5,0)),(q('e1',2)+.5,(-3.2,6.0,11.6),(0,.2,.3)),(q('e2'),(2.0,5.4,11.8),(0,.3,.2)),(q('e2',2)+1,(2.6,3.9,11.6),(0,.55,.2)),(q('e3')+.6,(2.0,5.0,11.6),(0,.3,0)),(q('e3',2)+1.2,(0,13.6,1.4),(0,0,.02)))
def kfcam(t,*k): return Cam(kf(t,*[(x[0],x[1]) for x in k]),kf(t,*[(x[0],x[2]) for x in k]),40)
sH=None
TPL=(q('e1',1)+.1,) # song excerpt starts playing here, in step with the picture
def s_e(t,f):
    global sH
    a=q('e1')-.15;S=LScene();g=ss(q('e2')+.3,q('e2',1)+1.6,t);H=hmap(g);t1=TPL[0];pt=np.clip((t-t1)/8,0,1)*8 # playing time inside the excerpt
    fr=np.clip((pt-LTT[0])/(LTT[-1]-LTT[0]),0,1);fr=1. if t>t1+8 else fr;ld=1-ss(q('e3')+.3,q('e3',1)+1.2,t);S.land=(H,fr if fr>0 else -1,ld) if ld>.002 and fr>0 else None
    c=lcam(t)
    # the wiggle lies along the front edge; a bright slice is cut from it
    k0=(1-sm(q('e2')-.4,q('e2')+.4,t))*sm(a+.1,a+.8,t)
    if k0>.01:
        n=1500;ts=np.linspace(0,8,n);sg=_o[int(14.3*48000):int(22.3*48000)+1200];m=np.array([sg[int(x*48000):int(x*48000)+256] for x in ts]);ms=np.abs(sg).max()/.42;b=np.where(np.abs(ts-pt)<.128,1.,.0);wv=(XT(ts),m.max(1)/ms,m.min(1)/ms,b)
    if t<t1+8.2 and t>t1:
        j=int(np.clip(np.interp(pt,LTT,np.arange(NTm)),0,NTm-1));h=H[j];S.tube(np.stack([np.full(NFm,XT(LTT[j])),h*LA+.02,ZF(LF)],1),.022,eWH,1.8*win(t,t1,t1+8.2,.3,.3),k=6)
    for i,p,d in((3,(-1.6,-.38,4.4),(3.2,0,0)),(4,(-6.5,0,2.6),(0,0,-4.6)),(5,(-6.7,.1,-3.3),(0,2.4,0))):
        k=win(t,q('e1',i)-.05,q('e2')+.35);S.arrows([p],[np.array(d)*k],(.8,.85,.95),.055,.3,.7*k)
    S.draw(c,bg=1.1);dust(c,t,k=.7)
    if k0>.01:
        x,hi,lo,b=wv;tp,_=c(np.stack([x,.3+hi,0*x+3.95],1));bt,_=c(np.stack([x,.3+lo,0*x+3.95],1));fill(tp,bt+[0,1.2],(eWH*.5)*((.35+2.2*b)*k0)[:,None],0.)
    # stars
    ks=ss(q('e3')-.1,q('e3')+.7,t)
    if ks>.01:
        if sH is None:
            H1=hmap(1.);sH=np.array([H1[max(0,i-3):i+4,max(0,j-4):j+5].max() for i,j in zip(np.interp(sT,LTT,np.arange(NTm)).astype(int),np.interp(sF,LF,np.arange(NFm)).astype(int))])
        fl=ss(q('e3',1)+.6,q('e3',2)+1.2,t);P=np.stack([XT(sT),(sH*LA+.06)*(1-fl),ZF(sF)],1);stars(c,P,ks)
    for (i,s,p) in((3,'time',(0,-.75,4.4)),(4,'pitch',(-7.1,-.15,0.6)),(5,'strength',(-6.7,2.95,-3.3))):lab(c,p,s,win(t,q('e1',i)-.05,q('e2')+.35),42,'cb',(1,1,1))
    text('our song',130,130,52,'cb',NT[0],win(t,q('e1',2),q('e1',5)+.1));text('our song + the café',130,130,52,'cb',tW,win(t,q('e2')+.5,q('e3')+.3))
    cap('heights compressed, so that quiet notes show',win(t,q('e1',5)-.1,q('e2',2)-.3));cap('both equally loud. 36 of the song’s 60 strongest peaks are still there.',win(t,q('e2',2)-.2,q('e3')+.3));cap('240 peaks from 8 seconds of sound',sm(q('e3',2),q('e3',2)+.6,t))
    return dict(fade=sm(a,a+.4,t))
def stars(c,P,k,col=(1.,.78,.42),sz=1.):
    p,z=c(P);A=.5+.9*(ST['a']/ST['a'].max())**.35;dots(p,sz*26*A*(11/z),np.array(col)*.55*k*A[:,None]);dots(p,sz*5.5*A*(11/z),np.array([1.6,1.5,1.3])*k*A[:,None])
# ================================================================ pairs, index, slide
PR=ST['P'];HSH=ST['h'];_pi=[i for i in ST['pin'] if 40<ST['t'][PR[i,0]]<150 and 14<(ST['t'][PR[i,1]]-ST['t'][PR[i,0]])<40 and 12<abs(ST['f'][PR[i,1]]-ST['f'][PR[i,0]])];P0=_pi[len(_pi)//2]
FC=Cam((0,13.6,1.4),(0,0,.02),40)
def s_f1(t,f):
    a=q('f1')-.0;e=q('f1',3)-.15;S=Scene();z=ss(q('f1')+.2,q('f1',1)+.2,t)*(1-ss(q('f1',2)+.0,q('f1',2)+1.4,t));i,j=PR[P0];Pp=np.stack([XT(sT),0*sT,ZF(sF)],1);md=(Pp[i]+Pp[j])/2;pos=lerp((0,13.6,1.4),md+[0,5.6,.6],z);tg=lerp((0,0,.02),md,z);c=Cam(pos,tg,40);S.draw(c,bg=1.1);dust(c,t,k=.7)
    al=ss(q('f1',2)+.2,q('f1',3)-.3,t);n=int(al*len(PR))
    if n>0:
        A,_=c(Pp[PR[:n,0]]);B,_=c(Pp[PR[:n,1]]);u=np.linspace(0,1,2)[:,None];L=A[:,None]*(1-u)+B[:,None]*u;line(L,np.array([.10,.32,.62])*.42,1.)
    stars(c,Pp,1-.55*z,sz=1+.0*z);k=sm(q('f1')+.6,q('f1')+1.2,t);pi,_=c(Pp[i]);pj,_=c(Pp[j]);u=np.linspace(0,ss(q('f1')+.9,q('f1')+1.7,t),20)[:,None]
    line(pi*(1-u)+pj*u,np.array([1.6,1.5,1.2])*k,3.)
    for p,r in((pi,k),(pj,sm(q('f1')+1.4,q('f1')+1.8,t))):x=np.linspace(0,TAU,60);line(np.stack([p[0]+26*np.cos(x),p[1]+26*np.sin(x)],1),np.array([1.5,1.3,.9])*r*(.4+.6*z),2.2)
    b=q('f1',1);lz=(1-sm(q('f1',2)+.4,q('f1',2)+.9,t));f1,f2,dt=sF[i],sF[j],sT[j]-sT[i];hi=pi[1]<pj[1]
    blob(pi[0]-150,pi[1],100,24,(0,0,0),.75*sm(b,b+.4,t)*lz);blob(pj[0]+150,pj[1],100,24,(0,0,0),.75*sm(b+.9,b+1.3,t)*lz)
    text(f'{f1:.0f} hertz',pi[0]-46,pi[1]+12,46,'cb',NT[0],sm(b,b+.4,t)*lz,'r');text(f'{f2:.0f} hertz',pj[0]+46,pj[1]+12,46,'cb',NT[1],sm(b+.9,b+1.3,t)*lz);y=max(pi[1],pj[1])+95;kk=sm(b+1.6,b+2.,t)*lz;line([[pi[0],y],[pj[0],y]],eVI*1.2*kk,2.);text(f'{dt:.2f} seconds apart',(pi[0]+pj[0])/2,y+52,46,'cb',NT[2],kk,'m')
    k=sm(q('f1',2)-.1,q('f1',2)+.4,t);blob(960,140,360,46,(0,0,0),.75*k);text(f'{int(HSH[P0]):,}',960,160,84,'cb',(1,1,1),k,'m',2.);cap(f'{len(PR):,} pairs, {len(PR):,} numbers',sm(q('f1',2)+.8,q('f1',2)+1.3,t));return dict(fade=1-sm(e-.25,e,t))
NCx,NRy=77,13;RS=617;_perm=np.r_[np.arange(RS),1000,np.arange(RS,1000)];_inv=np.empty(1001,int);_inv[_perm]=np.arange(1001)
def cards(c,k,glow_,t):
    ix=np.arange(1001);X=(ix%NCx-(NCx-1)/2)*.27;Y=(ix//NCx-6)*-.56+2.;hw,hh=.115,.24;g=glow_[_perm];Q=np.array([[-1,-1],[1,-1],[-1,1],[-1,1],[1,-1],[1,1]]);P=np.zeros((1001,6,3));P[...,0]=X[:,None]+Q[:,0]*hw;P[...,1]=Y[:,None]+Q[:,1]*hh;p,_=c(P);v=np.zeros((1001,6,8));v[...,:2]=p;v[...,2:5]=((np.array([.02,.045,.11])+np.clip(g,0,1)[:,None]*np.array([.06,.42,.95])*.45)*k)[:,None]*(.65+.35*Q[:,1:2]);v[...,5]=1;raw(v,0);return X,Y
def s_f2(t,f):
    a=q('f1',3)-.15;e=q('f2',1)-.1;S=Scene();c=Cam((-2.6+.5*(t-a),1.6,13-.55*(t-a)),(0,2,0),38);S.draw(c,bg=1.);u=np.clip((t-a-1.)/(q('f2',0,1)-a-1.3),0,1);nq=len(PR);cur=u*nq;qs,qi=ST['qs'],ST['qi'];age=(cur-qi);m=age>0;fl=np.zeros(1001);np.add.at(fl,qs[m],np.exp(-age[m]/60.));cnt=np.bincount(qs[m],minlength=1001);oth=cnt.copy();G_=np.clip(fl*.55,0,1)+.16*np.clip(cnt/30,0,1);G_[1000]=min(G_[1000],.75);X,Y=cards(c,sm(a,a+.5,t),G_,t)
    # numbers flying in
    for i in range(int(cur)-90,int(cur),3):
        if i<0 or u>=1:continue
        w=(cur-i)/90;hit=qs[qi==i]
        if len(hit)==0:continue
        j=_inv[hit[0]];p,_=c(np.array([X[j],Y[j],0]));s0=np.array([960,1110]);p2=s0+(p-s0)*w**.7;dots([p2],7,np.array([1.5,1.1,.6])*(1-w*.3));line(np.stack([s0+(p-s0)*max(0,w-.06)**.7,p2]),np.array([1.,.55,.15])*.5,1.4)
    k=sm(a+.3,a+.9,t);blob(960,95,420,42,(0,0,0),.7*k);text('our test index: 1,001 songs',960,112,54,'cb',(1,1,1),k,'m');k2=sm(q('f2')+.3,q('f2')+.9,t);n=int((cnt[:1000]>0).sum());blob(960,1000,460,34,(0,0,0),.75*k2);text(f'songs with at least one match: {int((cnt>0).sum()):,}',960,1010,40,'im',tW,k2,'m');cap('each bar is one song. 1,000 were invented by a program for this film.',k,1056)
    return dict(fade=sm(a,a+.3,t)*(1-sm(e-.25,e,t)))
tsS=(ST['ts']*512+1024)/16000;fsS=ST['fs']*16000/2048.;OF=ST['ho'];OT=float(ST['O'])*512/16000;OBN=np.arange(-250,1090);OC=np.array([(OF==o).sum() for o in OBN]);YF=lambda F:650-np.log2(np.asarray(F)/85)/np.log2(3150/85)*545
def s_f3(t,f):
    a=q('f2',1)-.1;e=q('f3')-.15;S=Scene();c=Cam((0,1,9),(0,1,0),40);S.draw(c,bg=1.);tl=q('f2',1)+3.35;d=float(np.interp(t,[a+.3,tl-.5,tl],[-.4,12.2,OT])) if t<tl-.5 else float(OT-(OT-12.2)*(1-ss(tl-.5-.35,tl,t))/(1-ss(tl-.85,tl,tl-.5)+1e-9))
    d=min(d,OT);lk=ss(tl-.02,tl+.18,t);pps=135.;x0=960-4*pps;xs=x0+(tsS-d)*pps;m=(xs>-20)&(xs<1940);fa=np.clip((xs+20)/160,0,1)*np.clip((1940-xs)/160,0,1);dots(np.stack([xs,YF(fsS)],1)[m],13,(eCY*.75)[None]*fa[m,None]);dots(np.stack([xs,YF(fsS)],1)[m],4,np.array([.5,.9,1.5])[None]*fa[m,None])
    xo=x0+sT*pps;yo=YF(sF);M=ST['m'];kk=1-.55*lk*(~M);dots(np.stack([xo,yo],1),15,np.array([1.,.55,.16])[None]*.8*kk[:,None]);dots(np.stack([xo,yo],1),4.5,np.array([1.6,1.35,.9])[None]*kk[:,None])
    line([[x0-14,85],[x0-14,672],[x0+8*pps+14,672],[x0+8*pps+14,85],[x0-14,85]],np.array([.5,.32,.12])*.6,1.6)
    if lk>0:
        th=np.linspace(0,TAU,26);pu=np.exp(-max(0,t-tl)*2.2);R=11+26*pu;C_=np.stack([xo[M],yo[M]],1)[:,None]+R*np.stack([np.cos(th),np.sin(th)],1);line(C_,np.array([1.5,1.4,1.1])*lk*(.55+1.2*pu),1.4)
    # how many pairs agree on this position
    bx=lambda o:300+(o*.032+.4)/35*1320;n=int(np.clip((d/.032)+250+1,1,len(OBN)));B=965;i=np.arange(n);hv=OC[i]*2.9;XX=bx(OBN[i]);sel=hv>0;v=np.zeros((sel.sum(),6,8));Q=np.array([[-1,0],[1,0],[-1,1],[-1,1],[1,0],[1,1]]);v[...,0]=XX[sel][:,None]+Q[:,0]*1.6;v[...,1]=B-hv[sel][:,None]*Q[:,1];big=(OC[i][sel]>40);v[...,2:5]=np.where(big[:,None],[[1.7,1.0,.35]],[[.25,.6,1.1]])[:,None];raw(v,0);line([[290,B+2],[1640,B+2]],np.array([.25,.3,.4]),1.5)
    text('the song in the index',150,60,32,'im',NT[1],.95);text('our stars',1770,60,32,'im',NT[0],.95,'r');text('pairs that line up',285,B-20,26,'i',tG,.95,'r');text('position along the song',960,1012,26,'i',tG,.95,'m');k=lk;text(f"{NUM['inline']} pairs in line",bx(OT/.032)+34,B-150,54,'cb',NT[0],k);text(f"best of the other 1,000 songs: {NUM['wrong']}",bx(OT/.032)+34,B-105,30,'i',tW,sm(tl+.5,tl+.9,t))
    return dict(fade=sm(a,a+.3,t)*(1-sm(e-.35,e,t)),expo=1+.35*np.exp(-max(0,t-tl)*5)*(t>=tl))
def s_f4(t,f):
    a=q('f3')-.15;e=q('g1')-.15;S=Scene();c=Cam((0,1,9),(0,1,0),40);S.draw(c,bg=1.);pps=170.;x0=330;b=q('f3',3)-.1
    def panel(y0,T,F,M,off,k,ti,co,n,cc):
        Y=lambda F:y0+345-np.log2(np.asarray(F)/85)/np.log2(3150/85)*330;xs=x0+(tsS-off)*pps;m=(xs>x0-5)&(xs<x0+8*pps+5);dots(np.stack([xs,Y(fsS)],1)[m],12,eCY*.75*k);dots(np.stack([xs,Y(fsS)],1)[m],3.6,np.array([.5,.9,1.5])*k)
        xo=x0+T*pps;dots(np.stack([xo,Y(F)],1),13,np.array([1.,.55,.16])*.75*k*(.5+.5*M)[:,None]);dots(np.stack([xo,Y(F)],1),4,np.array([1.6,1.35,.9])*k*(.5+.5*M)[:,None]);th=np.linspace(0,TAU,26)
        if M.any():line(np.stack([xo[M],Y(F)[M]],1)[:,None]+11*np.stack([np.cos(th),np.sin(th)],1),np.array([1.5,1.4,1.1])*.8*k,1.4)
        line([[x0-14,y0],[x0-14,y0+360],[x0+8*pps+14,y0+360],[x0+8*pps+14,y0],[x0-14,y0]],np.array([.3,.36,.5])*.6*k,1.6);text(ti,x0-14,y0-22,40,'cb',(1,1,1),k);text(n,x0+8*pps+14,y0-22,34,'im',cc,k,'r')
    y1=lerp(330,100,ss(b-.9,b,t));panel(float(y1),sT,sF,ST['m'],OT,sm(a+.1,a+.7,t),'this exact recording',0,f"{NUM['inline']} pairs in line",NT[0]);k=sm(b,b+.6,t);panel(590,(ST['tz']*512+1024)/16000,ST['fz']*16000/2048.,ST['mz'],float(ST['d2'])*.032,k,'the same tune, sung by someone else',0,f"{NUM['sung']} pair in line" if NUM['sung']==1 else f"{NUM['sung']} pairs in line",tG)
    cap('blue: the song in the index. gold: what the phone heard. The voice is synthetic; apps that recognize humming use other methods.',k,1020,sz=25);return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
# ================================================================ a photo from waves
PHW=np.load('data/photo_w.npy') if __import__('os').path.exists('data/photo_w.npy') else np.zeros((6,1080,1920,3),'u1');PHC=np.load('data/photo_c.npy') if __import__('os').path.exists('data/photo_c.npy') else np.ones((12,3))
_pt=[];_po=None
IMG=Pass('uniform sampler2D a,b;uniform float m,k;uniform vec4 r;void main(){vec2 p=(vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-r.xy)/r.zw;if(any(lessThan(p,vec2(0)))||any(greaterThan(p,vec2(1))))discard;vec3 c=mix(texture(a,p).rgb,texture(b,p).rgb,m);c=pow(c,vec3(2.2));c=c/(1.02-.80*c)*.92;o=vec4(c*k,1);}')
WAV=Pass('uniform float k,s;uniform vec4 r;uniform vec2 n;void main(){vec2 p=(vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-r.xy)/r.zw;if(any(lessThan(p,vec2(0)))||any(greaterThan(p,vec2(1))))discard;float v=cos(3.14159*n.x*p.x)*cos(3.14159*n.y*p.y)*s*.5+.5;o=vec4(mix(vec3(.01,.04,.16),vec3(1.,.72,.35),v)*k,1);}')
def s_g(t,f):
    global _po
    a=q('g1')-.15;e=q('h1')-.15;S=Scene();c=Cam((0,1,9),(0,1,0),40);S.draw(c,bg=1.);dust(c,t,k=.6)
    if not _pt:
        for x in list(PHW)+[np.array(Image.open('data/photo.png').convert('RGB'))]:
            q_=ctx.texture((x.shape[1],x.shape[0]),3,x.tobytes());q_.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);q_.build_mipmaps();_pt.append(q_)
    X,Y,W_,H_=560,120,1280,720;st=[(q('g1',1)+.9,0),(q('g1',2)+.15,1),(q('g1',2)+1.1,2),(q('g1',3)+.2,3),(q('g1',3)+1.3,4),(q('g1',3)+2.3,5)];ctx.enable(moderngl.BLEND)
    kw=sm(q('g1')+.6,q('g1')+1.2,t);k0=sm(a+.1,a+.7,t);cur=-1
    for tt_,i in st:
        if t>=tt_:cur=i
    full=1-sm(q('g1',1)+.4,q('g1',1)+.9,t);oc=np.round(PHC).astype(float)
    if cur<0:
        IMG(fb,a=_pt[6],b=_pt[6],m=0.,k=float(k0*.72),r=(X,Y,W_,H_))
    else:
        m=ss(st[cur][0],st[cur][0]+.35,t);IMG(fb,a=_pt[cur-1] if cur else _pt[6],b=_pt[cur],m=float(m),k=.72,r=(X,Y,W_,H_))
    for i in range(6):
        k=sm(q('g1',1)+.25*i,q('g1',1)+.5+.25*i,t);
        if k>.01:WAV(fb,k=float(k*.55),s=float(np.sign(PHC[i,2]) if PHC[i,2] else 1),r=(110+190*(i%2),150+170*(i//2),170,96),n=(PHC[i,1],PHC[i,0]))
    fb.use();add();line([[X,Y],[X+W_,Y],[X+W_,Y+H_],[X,Y+H_],[X,Y]],np.array([.4,.46,.6])*.6*k0,1.6);L=['9 waves','60 waves','400 waves','3,000 waves','1 wave in 100','1 wave in 25'];k=1. if cur>=0 else 0.
    text('the strongest waves in it',110,120,30,'i',tG,sm(q('g1',1),q('g1',1)+.5,t));text('+ …',110,690,40,'im',tG,sm(q('g1',1)+1.5,q('g1',1)+2,t))
    if cur>=0:text(L[cur],X+W_/2,925,66,'cb',(1,1,1),sm(st[cur][0],st[cur][0]+.2,t),'m')
    else:text('our café, as a photo',X+W_/2,925,66,'cb',(1,1,1),full*k0,'m')
    cap('waves: cosine patterns, calculated from the picture. JPEG does the same in small blocks, with a close cousin of the Fourier transform.',sm(q('g1',4)-.1,q('g1',4)+.4,t),1000,sz=26);return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
# ================================================================ the ear
GWx=lambda F:np.log10(np.asarray(F,float)/165.4+.88)/2.1 # Greenwood 1990: distance from the center end, as a share of the length
_u=np.linspace(0,1,1500);TURN=2.6
def spiral(u):
    # equal steps of u are (nearly) equal lengths along the coil
    r0,r1=.38,2.75;r=np.sqrt(r0**2+(r1**2-r0**2)*u);n=np.linspace(0,1,4000);rr=np.sqrt(r0**2+(r1**2-r0**2)*n);an=np.cumsum(1/rr);an=an/an[-1]*TURN*TAU;A=np.interp(u,n,an);return np.stack([r*np.cos(A+.4),1.35*(1-u)**1.2,r*np.sin(A+.4)],-1),r
SPR,_=spiral(_u)
def s_h(t,f):
    a=q('h1')-.15;e=q('i1')-.15;S=Scene();rad=.13+.24*_u;P=SPR*1.;S.tube(P,rad,np.array([.30,.085,.075]),.0,ro=.34,k=18)
    # shiver: an envelope for each pitch, on a ribbon along the top
    hi,lo=q('h1',2),q('h1',3);w3=sm(q('h1',4)+.2,q('h1',4)+1.,t);tones=[(10**np.interp(t,[hi-.4,hi+1.3],[np.log10(12000),np.log10(6000)]),win(t,hi-.3,lo-.1,.3,.3),np.array([.25,.6,1.])),(10**np.interp(t,[lo-.2,lo+1.4],[np.log10(250),np.log10(90)]),win(t,lo-.1,q('h1',4)+.1,.3,.3),np.array([1.,.35,.1]))]+[(NF[i],w3*AMP[i]**.5,NC[i]) for i in range(3)]
    sw0=win(t,q('h1',1)+1.2,hi-.2,.5,.4);tones.append((10**np.interp(t,[q('h1',1)+1.6,hi-.4],[np.log10(9000),np.log10(200)]),sw0,np.array([.6,.75,1.])))
    dsp=0;col=np.zeros((1500,3));ee=np.zeros(1500)
    for F,k,cc in tones:
        if k<.01:continue
        x0=GWx(F);d=_u-x0;env_=np.where(d>0,np.exp(-(d/.022)**2),np.exp(-(d/.010)**2));dsp=dsp+k*env_*np.cos(TAU*(d*32+t*2.2));col+=(k*env_)[:,None]*cc;ee+=k*env_
    col=col/(ee[:,None]+1e-6)*np.clip(ee,0,1)[:,None]+np.array([.55,.60,.72])*(1-np.clip(ee,0,1))[:,None];Q_=P+np.stack([0*_u,rad+.10+.15*dsp,0*_u],1);S.tube(Q_,.030+.022*np.clip(ee,0,1),col,.30+2.*np.clip(ee,0,1),k=7)
    g=t-a;c=kfcam(t,(a,(3.8,6.6,8.6),(0,.4,0)),(q('h1',3)+1,(-1.6,6.4,7.4),(0,.35,.1)),(q('h1',4)+1.4,(-1.4,5.0,4.7),(-.15,.12,.3)),(e,(-.9,5.0,4.7),(-.15,.12,.3)));S.draw(c,bg=1.15,floor=-.42,rf=.5);dust(c,t)
    text('the cochlea',130,140,64,'cb',(1,1,1),win(t,q('h1',1)+.6,q('h1',4)));text('about 35 mm long, coiled up inside your ear',130,186,30,'i',tG,win(t,q('h1',1)+.9,q('h1',4)))
    for i,(F,k,cc) in enumerate(tones[:2]):p=Q_[int(np.clip(GWx(F),0,.999)*1500)];lab(c,p,['high notes','low notes'][i],k,40,'cb',[NT[1],NT[0]][i],dy=-60)
    for i in range(3):p=Q_[int(GWx(NF[i])*1500)];lab(c,p,NN[i].replace('♯','#'),w3,58,'cb',NT[i],dx=[-0,0,0][i],dy=-70)
    blob(960,1022,520,24,(0,0,0),.75*sm(q('h1',2)-.2,q('h1',2)+.4,t));cap('positions from measurements (Greenwood, 1990). Shiver exaggerated. An ear is not an exact Fourier transform, but it sorts by pitch too.',sm(q('h1',2)-.2,q('h1',2)+.4,t),1030,sz=25);return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ================================================================ back in the café
def s_i(t,f):
    a=q('i1')-.15;b=q('i1',3,1)+.4;u=(t-a)/(DUR-a);fd=sm(q('i1',3)+2.1,q('i1',3)+2.6,t);cafe(t,'c',view(.60,.42,1.10-.07*ss(0,1,u)),1.,fd,.014*(u-.5),1-.42*sm(b,b+.8,t))
    X=1235
    for i,s in((1,'a stack of pure notes'),(2,'which ones, and how strong'),(3,'keep the strongest, find the match')):
        k=win(t,q('i1',i)+.2,b,.5,.4);y=300+95*i;blob(X+230,y-10,250,30,(0,0,0),.65*k);text(s,X-60 ,y,34,'im',tW,k)
    k=sm(b+.4,b+1.1,t)*(1-sm(DUR-1.1,DUR-.4,t));blob(1290,470,330,120,(0,0,0),.7*k);text('Every sound is',1190,430,66,'cb',(1,1,1),k);text('a stack of pure notes.',1190,500,66,'cb',(1,1,1),k);text('After Fourier (1822), Wang (2003), Greenwood (1990)',1190,556,25,'i',tG,k);return dict(fade=sm(a,a+.4,t)*(1-sm(DUR-.7,DUR-.05,t)),bk=.065)
SH=[(0,s_a1),(q('a2')-.2,s_a2),(q('b1')-.35,s_b),(q('c1')-.15,s_c1),(q('c2')-.2,s_c2),(q('c3')-.15,s_c3),(q('c4')-.15,s_c4),(q('d1')-.15,s_d1),(q('d2')-.15,s_d2),(q('d4')-.2,s_d4),(q('d6',1)-.2,s_d6),(q('e1')-.15,s_e),(q('f1'),s_f1),(q('f1',3)-.15,s_f2),(q('f2',1)-.1,s_f3),(q('f3')-.15,s_f4),(q('g1')-.15,s_g),(q('h1')-.15,s_h),(q('i1')-.15,s_i)]
def frame(t):
    f=int(round(t*24));fn=[s for a,s in SH if t>=a-1e-6][-1];QT.clear();EQS.clear();clear();k=fn(t,f) or {};fa=k.get('fade',1.);finish(f,k.get('expo',1.),fa,k.get('bk',.085))
    for i,x in enumerate(QT):QT[i]=x[:6]+(x[6]*fa,)+x[7:]
    flush();eqflush(fa);return read()
