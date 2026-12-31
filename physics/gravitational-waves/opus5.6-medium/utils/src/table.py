import json
from paths import ROOT
TL={e['id']:(e['t0'],e['t1']) for e in json.load(open(ROOT+'src/tl.json'))}
z=lambda i:TL[i][0]; TM=TL['e4e'][1]+.95; END=TL['i5'][1]+4.4
S=[('A',0),('B1',z('a3')-.3),('B2',14.75),('C',z('a4')-.25),('D',z('a5')-.35),('E',z('b1')-.45),('F',z('c1')-.3),('H',z('d2')-.3),('I',z('d3')+3.65),('J',z('d4')-.45),('K',z('e2')-.3),('L',z('e4a')-.15),('M',TM+2.1),('N',z('e6')-.2),('O',z('f1')-.35),('P1',z('f2')+1.45),('P2',z('g1')-.35),('Q',z('g2')-.3),('R',z('h1')-.3),('S',z('h2')-.3),('T1',z('i1')-.3),('T2',z('i2')-.3),('U',z('i3')-.35)]
FR=[(n,round(t*24),round((S[i+1][1] if i+1<len(S) else END)*24)) for i,(n,t) in enumerate(S)]
if __name__=='__main__':
    for r in FR: print(r,r[2]-r[1])
