import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import soundfile as sf
from script import L
VO=R0+'work/vo/';FPS=24
dur={i:sf.info(VO+i+'.wav').duration for i,_,_ in L};text={i:t for i,t,_ in L};gap={i:p for i,_,p in L};S={}
t=3.9
E_={'a4':.6,'b2':.9,'c1':.5,'c5':.6,'d1':.2,'d5':.8,'e3':.7,'e5':.6,'f1':.6,'f2':.8,'g2':.8,'h2':.6,'h6':1.4}
X={}
for i,_,p in L:
    S[i]=t;t+=dur[i]+p+E_.get(i,0);X[i]=S[i]+dur[i]
TE=X['i2']+.9;END=TE+6.2
cut=lambda a,b,f=.55:X[a]+(S[b]-X[a])*f
Tb=cut('a4','b1');Tcity=S['b1']+5.55;Tc=cut('b2','c1');Tcoin=cut('c1','c2',.35);Tc4=S['c4']-.35;Td1=cut('c5','d1');Td=cut('d1','d2',.7);Te=cut('d5','e1');Te4=cut('e3','e4');Tf=cut('e5','f1');Tf2=cut('f1','f2');Tg=cut('f2','g1');Th=cut('g2','h1');Th3=cut('h2','h3');Ti=cut('h6','i1',.72)
Tbh=S['h6']+.75
if __name__=='__main__':
    print({k:round(v,1) for k,v in S.items()});print('END',END,[round(x,1) for x in(Tb,Tcity,Tc,Tcoin,Tc4,Td1,Td,Te,Te4,Tf,Tf2,Tg,Th,Th3,Ti)])
