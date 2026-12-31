import json,os,math
R=os.path.dirname(os.path.abspath(__file__));TL=json.load(open(R+'/web/timeline.json'));L={l['i']:l for l in TL['lines']};D=TL['dur'];FPS=24
T=lambda i,k=0:L[i]['t1'] if k<0 else L[i]['s'][k]
def sst(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
# moment at which each of the 33 answers takes effect
Q=[0]*34
Q[1]=T('a2',3)+.35;Q[2]=T('a3',2)+.2;Q[3]=T('a4',1)+1.1;Q[4]=T('a4',2)+.75
for k in range(6):Q[5+k]=T('a4',-1)+.35+k*.42
for k in range(10):Q[11+k]=T('a5',-1)+.25+k*.29
for k in range(3):Q[21+k]=T('a6',-1)+.35+k*.45
Q[24]=T('b1',1)+1.95;Q[25]=T('b1',2)+1.55;Q[26]=T('b1',3)+1.9;Q[27]=Q[26]+.45
Q[28]=T('b2')+.3
for k in range(4):Q[29+k]=T('b2',1+k)+.15
Q[33]=T('b3')+1.45
POP=8.3e9
# cuts between shots
CUT=dict(hook=0,title=T('h2',-1)+.35,mapA=T('h2',-1)+3.0,crowd=T('a7',-1)+.15,fork=T('c3')-.45,pope=T('d1')-.5,let=T('e1')-.45,wall=T('f1')-.5,crowd2=T('g1')-.6,mapZ=T('g2')-.5,end=D)
FC=T('c3',1)-.55  # the square stays until the first fork
