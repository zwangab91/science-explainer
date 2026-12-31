import sys,numpy as np,time
from img import *
day,cfg=sys.argv[1],sys.argv[2]
C=dict(a=dict(start='gauss',ent=.3,tsv=3),b=dict(start='disc',w=60,ent=.3,tsv=3),c=dict(ent=.15,tv=.05,tsv=1,F=.7),d=dict(start='two',ent=.1,tsv=3,F=.5),e=dict(start='disc',w=70,ent=.4,tsv=2,F=.6),f=dict(start='gauss',w=50,ent=.2,tsv=2,F=.5),g=dict(start='disc',w=70,ent=.2,tsv=1,tv=.1,F=.5),h=dict(start='two',ent=.1,tsv=5,F=.6))[cfg]
s=Imager(load(day),48,110);I=s.run(**C);print(day,cfg,'chi',np.round(s.chi(I),2),'raw',ring(s,I),'b10',ring(s,I,10),flush=True);np.save(f'../data/im_{day}_{cfg}.npy',I.reshape(s.n,s.n))
