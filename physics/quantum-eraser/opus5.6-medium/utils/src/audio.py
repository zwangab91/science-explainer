import json,numpy as np,soundfile as sf
src=open('PROJECT_FILES/electron-film/source/audio.py').read()
J=json.load(open('web/cues.json'));Q=J['cues'];C={k:v[0] for k,v in Q.items()};E={k:v[1] for k,v in Q.items()};TT=J['total'];at=lambda k,f:C[k]+(E[k]-C[k])*f
exec(src[:src.index('# ---- score')].replace('T=226.0',f'T={TT}'))
def tick(t,g,p=0,f=2400): x=tt(.06);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*110),g,p,.5)
def rain(t0,d,p,g,n=6400,cap=.022):
    last=-9
    for i in range(n):
        q=t0+d*((i+1)/n)**p
        if q-last<cap: continue
        last=q;tick(q,g*r.uniform(.5,1),r.uniform(-.7,.7),[1760,1976,2349,2637,3136][r.integers(5)])
def click(t,k,p=0,g=.1): bell(t,k,g,p,1.6,fx);tick(t,.12,p,1500)
def arp(a,b,notes,g=.02,st=.45):
    for i,q in enumerate(np.arange(a,b,st)): bell(q,notes[i%len(notes)],g*min(1,(b-q)/2,.3+(q-a)/2),np.sin(i*1.3)*.65,1.2)
L,Rr,E1,E2=69,65,74,81   # one note per detector
# opening
sub(.2,12,38,.08);rain(.7,8.9,.36,.10);pad(.3,8,[50,57,62,65],.045,1100);pad(7.8,6,[46,53,60,65],.04,1000)
for i,k in enumerate([E1,Rr,E2,L,E1,L,E2,Rr,E1,E2,L,Rr,E1,E2]): click(C['h3']+.9+i*.33,k,[.5,.3,.7,-.5][[E1,Rr,E2,L].index(k)],.05)
whoosh(at('h4',.86)-1.4,2.2,200,2500,.12,.65);pad(at('h4',.86)-.1,7.2,[50,57,62,66,69,74],.075,2600,.5,2.5);sub(at('h4',.86),7,38,.10,.3);arp(at('h4',.86),C['h6'],[74,78,81,86,81,78],.028,.3)
pad(C['h6']-.4,5,[45,52,58,61],.045,900);sub(C['h6']-.3,5,33,.09)
# stripes, then the trace
pad(C['a1']-.5,8,[50,57,62,65],.04,1200);arp(C['a1'],C['a3']-.5,[62,69,74,77,74,69],.017,.5);whoosh(C['a1']+.4,3.6,120,900,.10,.5)
rain(at('a1',.72),at('a2',.86)-at('a1',.72),.42,.07,2600,.05);pad(C['a2']-.3,9,[46,53,58,62,65,69],.05,2200)
boom(at('a3',.05),.22,90,40,1.6);bell(at('a3',.05),L,.06,-.4,2,fx);bell(at('a3',.05)+.1,Rr,.06,.4,2,fx);rain(at('a3',.05)+.8,5,.45,.06,2600,.05);pad(C['a3']-.2,7,[43,50,55,58],.045,900)
pad(C['a4']-.3,6.6,[48,55,60,63,67],.045,1300);riser(C['a4']+2.5,3.6,50,62,.03)
# the table
sub(C['b1']-.4,20,38,.07);pad(C['b1']-.4,5,[50,57,62,66],.05,1800);x=tt(28);add(fx,C['b1'],(np.sin(2*np.pi*110*x)+.5*np.sin(2*np.pi*165*x))*env(28,2,3),.018)
for a in(.45,.72,.93): q=at('b2',a);bell(q,86,.05,-.3,1.5,fx);bell(q+.06,86,.05,.3,1.5,fx)
def seq(a,b,ch,step=6.4,g=.036,br=1300):
    for i,q in enumerate(np.arange(a,b-1,step)): pad(q-.3,min(step+1.6,b-q+.8),ch[i%len(ch)],g,br)
D1=[[50,57,62,65],[46,53,60,65],[43,50,58,62],[45,52,57,60]];D2=[[50,57,62,66],[47,54,59,62],[43,50,59,62,66],[45,52,57,61,64]]
seq(C['b2'],C['b9'],D1);arp(C['b2'],C['b5'],[62,65,69,74,72,69,65,57],.015,.5);arp(C['b6'],C['b9'],[57,62,65,69,65,62,60,65],.015,.5)
rain(C['b3']+3.2,E['b5']-C['b3']-3.6,.5,.045,900,.09)
for n in range(4): q=C['b6']+1+n*1.35+.15;tick(q,.2,0,1300);click(q+1.4 if n%2==0 else q+.2,L if n%2==0 else 57,-.3,.05 if n%2==0 else .025)
click(at('b7',.60),L,-.5,.12);click(at('b7',.77),Rr,.5,.12)
for a,k,p in((.30,E1,.5),(.62,E2,-.1),(.86,E1,.5)): click(at('b8',a)+.55,k,p,.09)
pad(at('b8',.9),6,[41,48,55,60,64],.05,1600);click(C['b9']+.4,62,-.5,.13);boom(C['b9']+.4,.14,90,45,1.);click(C['b9']+2.05,E2,.5,.12)
# sorting
sub(C['c1']-.4,14,33,.08);rain(C['c1']-.4,2.6,.5,.08);seq(C['c1'],C['c4']-.5,D1[1:]);q0=at('c1',.45)
for i in range(60): bell(q0+i*.055+r.uniform(0,.04),[L,Rr,E1,E2][r.integers(4)]+12,.010,r.uniform(-1,1),.6)
whoosh(at('c2',.38)-.5,1.,1200,300,.08);bell(at('c2',.38),L,.07,-.3,2,fx);whoosh(C['c3']-.7,.9,1200,300,.08);bell(C['c3']-.2,Rr,.07,.3,2,fx)
q=at('c4',.62);whoosh(q-1.,1.8,200,2500,.12,.6);pad(q,8.4,[50,57,62,66,69,74],.07,2600,.4,2.5);sub(q,7,38,.10,.3);arp(q,C['d1']-.6,[74,78,81,86,81,78],.026,.3)
# two exits
seq(C['d1'],C['d2'],D1[2:],5.2);k=at('d1',.44)
for a,n in((C['d1']+1.2,E1),(k,E2),(k+1.5,E1),(k+2.6,E2),(k+3.6,E2),(k+4.6,E1)): click(a+.5,n,.4 if n==E1 else -.2,.09 if a==k else .055)
pad(C['d2']-.3,8,[43,50,59,62,66,69],.055,2200);arp(C['d2'],C['d3'],[74,81,78,86],.022,.4)
m=C['d3']+.3;whoosh(m,2.9,300,1400,.13,.85);pad(m+1,8.5,[50,57,62,65,69],.06,1500,1.6);boom(m+2.6,.2,85,38,2.);sub(m+1,8,38,.09)
whoosh(at('d4',.5)-.2,1.9,900,300,.09)
sub(C['e1']-.3,20,33,.07);seq(C['e1'],C['f1'],D1,5.2,.034,1100);rain(at('e1',.32),at('e2',.55)-at('e1',.32),.5,.06,3200,.045);q=at('e3',.66);whoosh(q,2.6,250,1600,.10,.8);pad(at('e3',.9),4,[50,57,62,66,69],.05,2300,.4)
# forwards
seq(C['f1'],C['f3'],D2,5.6,.04,1700)
for a,k,s in((at('f1',.42),62,None),(at('f2',.22)+.8,E1,.5),(at('f2',.52),62,None),(at('f2',.66)+.8,E2,.5),(at('f2',.80),62,None),(at('f2',.93)+.8,E1,.5)): click(a,k,s or -.2,.10)
f=C['f3']-.5;pad(f,5,[43,50,59,62,66,69],.055,2400);rain(f,4.0,.75,.05,900,.05)
for i in range(26): bell(f+.9+i*.13,[E1,E2][r.integers(2)]+12*r.integers(2),.018,.6,.8)
# the sea
sub(C['g1']-.5,34,38,.09);x=tt(43);n=flt(r.standard_normal((len(x),2)),700)*(.5+.5*np.sin(2*np.pi*.11*x+[0,1.2]*np.ones((len(x),1)).T[:1].T) if False else (.55+.45*np.sin(2*np.pi*.11*x))[:,None])*env(43,2,3)[:,None];add(fx,C['g1']-.6,n,.09)
seq(C['g1'],C['g3'],[[50,57,62,66,69],[43,50,59,62,66],[47,54,59,62,66],[45,52,57,61,64]],6.4,.05,1900);q=at('g1',.62);whoosh(q,3.2,300,2600,.13,.8,-.6,.4);bell(q,86,.07,-.5,2,fx);bell(q+3,86,.07,.5,2,fx)
click(C['g2']-.6,62,-.5,.12);q=at('g2',.12)
for i in range(20): tick(q+i/9,.09,.3,1500 if i%2 else 1900)
click(q+2.6,E1,.5,.12);q=at('g3',.86);whoosh(at('g3',.6),3.,150,3000,.13,.85,-.8,.8);pad(C['g3']-.3,11,[43,50,57,62,66],.05,1800);click(q,E2,-.5,.09);click(q+.3,E1,.5,.09)
pad(C['i1']-.4,10.6,[50,57,62,66,69,76],.055,2300)
for i in range(4): bell(C['i1']+.7+i*2.856,81,.05,-.6,2,fx);bell(C['i1']+.7+i*2.856,81,.05,.6,2,fx)
seq(C['i2'],C['i4'],D2[2:]+D2[:2],5.4,.05,2100);arp(C['i2'],C['i4']-.5,[62,69,74,78,81,78,74,69],.02,.45);whoosh(E['i2']-.6,2.2,300,1800,.10)
h=E['i4']-.1;bell(h,62,.16,0,3,fx);boom(h,.28,100,36,2.5);pad(h-.8,TT-h+.8,[38,50,57,62,66,69],.07,2100,.8,3.6)
exec(open('bed.txt').read().replace('vo/af_heart.wav','vo/all.wav'))
