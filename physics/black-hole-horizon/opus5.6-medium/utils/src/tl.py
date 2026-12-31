import soundfile as sf,sys
sys.path.insert(0,'/root/bh/src')
from script import L
VO='/root/bh/out/vo_af_heart/'
dur={i:sf.info(VO+i+'.wav').duration for i,_,_ in L};text={i:t for i,t,_ in L};gap={i:p for i,_,p in L}
S={}
def seq(ids,t):
    for i in ids.split(): S[i]=t;t+=dur[i]+gap[i]
    return t
FPS=24;HZ=28.239 # horizon->centre, s
# --- 1 cold open
seq('a1 a2',1.2);TC1=S['a2']+dur['a2']+2.3
e=seq('a3 a4 a5',TC1+2.9);T1=e+.2           # end of open
T_title=T1;T2=T1+4.6                         # title card
e=seq('b1',T2-.6);Tb2=e;e=seq('b2',e+.5);Tb3=e+.6;e=seq('b3 b4',Tb3+.3);T3=e+.3
e=seq('c1 c2',T3+1.6);Tdg=S['c2']+dur['c2']+.15;e=seq('c3',Tdg+.5);Tdg2=e+1.2;e=seq('c4',Tdg2+.3);T4=e+.8
e=seq('d1',T4+.8);e=seq('d2',e+2.4);e=seq('d3',e+.6);e=seq('d4',e+.5);e=seq('d5',e+.5);e=seq('d6',e+1.0);e=seq('d7',e+.4);Td8=e+.2;e=seq('d8',Td8+.3);T5=e+.2
e=seq('e1',T5+1.0);e=seq('e2',e+.6);e=seq('e3',e+.9);e=seq('e4',e+.5);e=seq('e5',e+.2);e=seq('e6',e+.4);e=seq('e7',e+.6);e=seq('e8',e+.6);T6=e+1.2
S['f1']=T6+1.0;TC2=S['f1']+dur['f1']+2.2
S['f2']=TC2-.35;S['f3']=TC2+1.5;S['f4']=TC2+4.2;S['f5']=TC2+11.3;S['f6']=TC2+20.0;T7=TC2+HZ
S['g0']=T7+2.6;e=seq('g1',S['g0']+dur['g0']+1.6);T8=S['g1']-.6
e=seq('g2 g3',e+.3);e=seq('g4',e+.3);TE=e+5.5
END=TE
if __name__=='__main__':
    for k in ('TC1','T1','T2','Tb2','Tb3','T3','Tdg','Tdg2','T4','Td8','T5','T6','TC2','T7','T8','END'):print(k,round(globals()[k],2),end='  ')
    print({k:round(v,1) for k,v in S.items()})
