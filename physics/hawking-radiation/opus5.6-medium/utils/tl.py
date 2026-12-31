import soundfile as sf,sys
sys.path.insert(0,'/home/user/hr/src')
from script import L
VO='/home/user/hr/out/vo/'
dur={i:sf.info(VO+i+'.wav').duration for i,_,_ in L};text={i:t for i,t,_ in L};gap={i:p for i,_,p in L}
S={};FPS=24
def seq(ids,t):
    for i in ids.split():S[i]=t;t+=dur[i]+gap[i]
    return t
e=seq('a1',.9);TT=e-.2                      # title
e=seq('a2 a3 a4',TT+3.4);TB=e+.1
e=seq('b1',TB+.4);e=seq('b2 b3 b4',e);TC=e
e=seq('c1 c2 c3 c4',TC+.1);TD=e
e=seq('d1 d2 d3 d4',TD+.3);TE=e-.2
e=seq('e1',TE+.4);TF=e-.1
e=seq('f1 f2',TF+.5);TF3=e
e=seq('f3',TF3+.3);TG=e
e=seq('g1 g2',TG+.3);TH_=e
e=seq('h1',TH_+.4);TH2=e
e=seq('h2',TH2+.3);TH3=e;e=seq('h3',TH3+.2);TI=e
e=seq('i1',TI+.3);TI2=e-.1;e=seq('i2 i3 i4 i5',TI2+.1);TFL=S['i5']+dur['i5']+.5;e=seq('i6',TFL+2.2);TJ=e
e=seq('j1',TJ+.3);TJ2=e;e=seq('j2 j3',TJ2+.3);TK=e
e=seq('k1',TK+.4);TK2=e;e=seq('k2 k3',TK2);END=e+1.6
if __name__=='__main__':print({k:round(v,1) for k,v in globals().items() if k[0]=='T' or k=='END'});print({k:round(v,1) for k,v in S.items()})
