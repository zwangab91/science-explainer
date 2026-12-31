import json,numpy as np,sys
T=json.load(open('out/t.json'));S=lambda k:T[k][0];E=lambda k:T[k][1]
sys.path.insert(0,'src');from script import L
def ts(t):t=max(0,t);return f"{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}"
H="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: big,Inter Display Medium,66,&H00FFFFFF,&H0,&H60000000,&H0,0,0,0,0,100,100,0,0,1,1.2,0,2,80,80,116,1
Style: note,Inter Medium,40,&H10F6F2EE,&H0,&H30000000,&H0,0,0,0,0,100,100,0.2,0,1,2.2,0,2,80,80,58,1
Style: tag,Inter Medium,42,&H00FFFFFF,&H0,&H60000000,&H0,0,0,0,0,100,100,0.3,0,1,1.1,0,4,0,0,0,1
Style: title,Inter Display Medium,84,&H00FFFFFF,&H0,&H50000000,&H0,0,0,0,0,100,100,-0.5,0,1,2,0,5,80,80,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ev=[]
def d(a,b,st,tx,fi=450,fo=450,ex=''):ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\fad({fi},{fo}){ex}}}{tx}")
def fmt(m):
    for u,s in(('cm',1e-2),('mm',1e-3),('µm',1e-6),('nm',1e-9),('pm',1e-12),('fm',1e-15)):
        if m>=s*.9995:
            v=m/s;return (f"{v:.0f}" if v>=10 else f"{v:.1f}")+' '+u
    return f"{m/1e-15:.1f} fm"
# zoom read-out
lw=[float(x) for x in open('out/lw.txt')];a=int((S('z1')+.1)*24);b=int((S('z5')-.1)*24)
def run(a,b,f,sub):
    for i in range(a,b,2):
        al=min(1,(i-a)/14,(b-i)/14);A=f"&H{int(255*(1-al)):02X}&"
        ev.append(f"Dialogue: 0,{ts(i/24)},{ts((i+2)/24)},big,,0,0,0,,{{\\alpha{A}}}{f(i)}");ev.append(f"Dialogue: 0,{ts(i/24)},{ts((i+2)/24)},note,,0,0,0,,{{\\alpha{A}}}{sub}")
run(a,b,lambda i:fmt(10**lw[i]*1e-2),'width of this view')
# ocean
trk=[l.split() for l in open('out/trk1.txt')]
for i,x,y in trk:
    i=int(i);t=i/24;t0,t1=S('b3')+3.0,S('b4')+2.5
    if t0<=t<t1:
        al=min(1,(t-t0)/.5,(t1-t)/.5);X,Y=float(x)*1920,float(y)*1080;A=f"&H{int(255*(1-al)):02X}&"
        ev.append(f"Dialogue: 0,{ts(t)},{ts((i+2)/24)},tag,,0,0,0,,{{\\alpha{A}\\pos({X+26:.1f},{Y-44:.1f})}}you")
d(S('b3')+.3,S('b4')+2.6,'note','Not to scale. A real light wave is about 5,000 times wider than an atom.')
d(S('c1')+4.6,S('c2')+.6,'note','From here on, the glow is a translation. The colours are our choice, not the atom’s.',400,400)
d(S('c2')+1.2,S('c3')+.4,'note','Hydrogen atom, computed from the Schrödinger equation')
d(S('c3')+1.7,E('c3')+.5,'tag','the old textbook picture',400,500,r'\pos(1290,475)')
d(S('c4')+3.4,E('c4')+.4,'note','Brighter = the electron is more likely to be there')
# dive read-out, same path as the renderer
n1,n4=S('n1'),S('n4')
def dive(i):
    t=i/24;d_=np.log10(11-2.2);u=np.clip((t-n1-.6)/(n4-n1-.4),0,1);s=u*u*(3-2*u)*.45+u*.55;ld=d_+(-4.18-d_)*s
    return fmt(10**ld*2*np.tan(np.radians(20))*16/9*52.9e-12)
run(int((n1+1.0)*24),int((n4+2.0)*24),dive,'width of this view')
# marble
t0,t1=S('n5')+1.7,E('n5')+.35
for l in open('out/trk2.txt'):
    i,x,y=l.split();i=int(i);t=i/24
    if t0<=t<t1:
        al=min(1,(t-t0)/.4,(t1-t)/.3);A=f"&H{int(255*(1-al)):02X}&";ev.append(f"Dialogue: 0,{ts(t)},{ts((i+2)/24)},tag,,0,0,0,,{{\\alpha{A}\\an2\\pos({float(x)*1920-40:.1f},{float(y)*1080-34:.1f})}}your nucleus, as a 1 cm marble")
d(E('n5')-1.2,E('n5')+.45,'tag','most likely distance of your electron',350,250,r'\an2\pos(760,215)')
d(S('n6')+1.9,E('n6')+.5,'big','99.95% of you is this dot')
# light
d(S('p1')+1.3,S('p1')+3.0,'big','Red',250,300,r'\c&H5A5AFF&');d(S('p2')-.1,S('p2')+1.1,'big','Green',250,300,r'\c&H7DFF7D&');d(S('p2')+1.35,S('p2')+2.6,'big','Blue',250,300,r'\c&HFF9A6A&')
d(E('p3')-1.3,S('p4')+.6,'big','Ultraviolet, 121.6 nanometres',350,400,r'\c&HFF9AC8&')
d(S('p4')+.9,E('p5')-.3,'note','Slowed down about two million billion times')
d(S('p5')+1.6,E('p5')+1.0,'note','The excited shape, from the same equation',300,400) if 0 else None
d(S('p6')+1.8,E('p6')+.5,'big','Ultraviolet, 121.6 nanometres',350,400,r'\c&HFF9AC8&')
# bond
d(S('m1')+.0,S('m1')+1.9,'tag','you',500,500,r'\an5\pos(960,850)')
d(S('m3')+1.0,E('m3')+.4,'note','Hydrogen molecule, H₂ (Heitler–London–Wang calculation)')
d(S('m2')+.8,E('m2')-.1,'note','Needs opposite electron spins, and something to carry off the spare energy')
d(S('p1')+.2,E('p2')+.4,'note','Waves drawn far smaller than life. Their relative lengths are right.')
d(S('p7')+.9,E('p7')+.4,'note','Artist’s impression. Ultraviolet shown as violet.')
d(S('n4')+2.1,S('n5')+.9,'note','Artist’s impression of a proton',250,300)
# water
d(S('w1')+4.6,E('w1')+.6,'big','Water, H₂O')
d(S('w2')+1.4,E('w3')-.3,'note','Simulated liquid water, slowed about 8 trillion times. Each ball is one atom’s haze.',450,450,r'\bord7\blur6\3c&H000000&\3a&H30&')
d(S('e2')+.6,S('e2')+5.6,'big','13.8 billion years old')
d(S('e6')+2.6,T['END']+.6,'title','What if you were an atom?',900,700,r'\pos(960,900)\blur0.6')
open('out/o.ass','w').write(H+'\n'.join(x for x in ev if x)+'\n')
# captions
o=[];n=1
for id,x,_ in L:
    a,b=T[id];x=x.replace('D N A','DNA');w=x.split();k=-(-len(x)//84);per=-(-len(w)//k);cs=[' '.join(w[i:i+per]) for i in range(0,len(w),per)];tot=sum(map(len,cs));t=a
    for c in cs:
        e=t+(b-a)*len(c)/tot;f=lambda z:f"{int(z//3600):02d}:{int(z//60)%60:02d}:{int(z%60):02d},{int(z%1*1000):03d}";o.append(f"{n}\n{f(t)} --> {f(e)}\n{c}\n");n+=1;t=e
open('out/captions.srt','w').write('\n'.join(o))
