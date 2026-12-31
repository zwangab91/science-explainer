from lib import *
import numpy as np
w=A['w'];rg=np.random.default_rng(3)
if w=='fibre':
    blk=mat('blk',(.012,.013,.016),.5);bg((.002,.004,.008),1);cube((0,0,-.6),(40,40,.1),blk)
    g=mat('g',(.35,.6,.9),.08,em=(.12,.35,.9),es=.25);tips=mat('t',(1,1,1),.3,em=(1,.12,.06),es=45)
    for i in range(150):
        a=rg.random()*6.28;r=.32*math.sqrt(rg.random());sp=rg.normal(0,1.15);up=rg.normal(.1,.8);L=3.6+rg.random()*2.4
        p=[(-7+0*k,r*math.cos(a),r*math.sin(a)) if k==0 else (-7+(7+L)*k/40,r*math.cos(a)+sp*max(0,k/40-.42)**2*4.5,r*math.sin(a)+up*max(0,k/40-.42)**2*4.5) for k in range(41)]
        tube(p,.022,g);q=V(p[-1]);d=(q-V(p[-2])).normalized();o=cyl(q+d*.004,.024,.012,tips);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    light('AREA',(-3,-4,5),120,(.4,.6,1),3,(0,0,0));camera((9.6,-3.2,1.1),(2.2,.1,.1),62,1.4,(4.6,0,0));render('fibre')
if w=='bar':
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1500,1000),(236,232,222));d=ImageDraw.Draw(im);x=330
    # EAN-13 bars, demo number 5901234123457
    code='5901234123457';Lc='0001101 0011001 0010011 0111101 0100011 0110001 0101111 0111011 0110111 0001011'.split();G=[''.join('10'[int(c)] for c in s)[::-1] for s in Lc];Rc=[''.join('10'[int(c)] for c in s) for s in Lc]
    par='LLLLLL LLGLGG LLGGLG LLGGGL LGLLGG LGGLLG LGGGLL LGLGLG LGLGGL LGGLGL'.split()[int(code[0])]
    b='101'+''.join((Lc if p=='L' else G)[int(c)] for c,p in zip(code[1:7],par))+'01010'+''.join(Rc[int(c)] for c in code[7:])+'101'
    for i,c in enumerate(b):
        if c=='1':d.rectangle([260+i*10,300,269+i*10,780],fill=(12,12,12))
    f=ImageFont.truetype(os.path.dirname(SRC)+'/fonts/InterDisplay-MediumItalic.otf',74);d.text((300,790),'5 901234 123457',font=f,fill=(12,12,12));d.text((260,110),'TOMATO SOUP',font=f,fill=(150,30,20));im.save(SRC+'/bl/o/label.png')
    lab=mat('lab',r=.45,tex=SRC+'/bl/o/label.png',coat=.2);red=mat('can',(.45,.03,.02),.35,coat=.4);met=mat('m',(.8,.8,.8),.2,1);bel=mat('bel',(.03,.03,.033),.55,bump=(80,.3,4));gls=mat('gs',(.6,.65,.7),.05,.0,coat=1)
    cube((0,0,-.05),(20,20,.1),bel)
    n=80;v=[];uv=[]
    a0,a1=-math.pi/2-.95,-math.pi/2+.95
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for z in(.12,1.52):v.append((1.005*math.cos(a),1.005*math.sin(a),z));uv.append((i/n,(z-.12)/1.4))
    o=mesh('lab',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],lab);u=o.data.uv_layers.new()
    for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
    cyl((0,0,.82),1,1.5,red);lathe([(.9,1.5),(1.03,1.5),(1.03,1.62),(.98,1.62),(.96,1.56),(.9,1.55),(.0001,1.55)],(0,0,0),met);lathe([(1.03,.02),(1.03,.1),(1,.12)],(0,0,0),met)
    for x,y,s in((-3,3,1.3),(2.8,3.4,1),(5,1.8,1.5)):cyl((x,y,.9*s),.8*s,1.8*s,[met,red,gls][int(s*2)%3],bv=.04)
    a=light('AREA',(-3,-4,5),260,(.85,.92,1),3,(0,0,.8));b_=light('AREA',(4,-1,4),160,(1,.85,.7),2,(0,0,.8));bg((.02,.024,.03),1)
    camera((.9,-4.6,1.55),(.05,0,.78),55,2.8,(0,-1,.7));print('P',[proj((1.006*math.cos(a0+(a1-a0)*t),1.006*math.sin(a0+(a1-a0)*t),.72)) for t in np.linspace(0,1,13)],flush=True);render('bar')
if w=='steel':
    st=mat('st',(.5,.51,.53),.38,1,bump=(90,.1,6));noz=mat('n',(.85,.62,.3),.2,1);hd=mat('h',(.12,.13,.14),.35,.8);hot=mat('hot',(0,0,0),1,em=(1,.42,.12),es=60)
    # plate split by a cut kerf along x up to x=0
    cube((0,2.02,-.1),(16,4,.2),st);cube((0,-2.02,-.1),(16,4,.2),st);cube((4.03,0,-.1),(7.94,.045,.2),st)
    cube((-.12,0,-.08),(.36,.035,.1),hot)
    cyl((0,0,.27),.05,.42,noz,r2=.24);cyl((0,0,.75),.26,.55,noz,bv=.02);cyl((0,0,1.7),.42,1.4,hd,bv=.03);cyl((0,0,1.08),.33,.1,st,bv=.01);cube((.0,.7,1.8),(.7,1,1),hd,bv=.05)
    light('POINT',(-.05,-.0,.045),14,(1,.55,.2),.02);light('AREA',(-4,3,4),160,(.45,.62,1),2,(0,0,0));light('AREA',(5,-3,3),60,(.6,.75,1),2,(0,0,0));bg((.004,.005,.007),1)
    camera((-3.1,-3.6,1.15),(-.25,0,.32),58,2.8,(0,0,.1));print('P',proj((0,0,.03)),proj((-1,0,0)),flush=True);render('steel')
