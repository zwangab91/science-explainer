import sys,time,sets as S,numpy as np
from sets import *
from eng import *
import gl3
s=(960,540);N=sys.argv[1:]
J=dict(ball=lambda:S.s_ball(ballcam(.35,.16,15),s,4,1),ring=lambda:S.s_ring(orb((0,1.4,0),.2,.42,15,26),s,4,1),coil=lambda:S.s_coil(orb((0,2.9,0),.2,.3,17,26),s,4,1),leiden=lambda:S.s_leiden(orb((0,9.3,0),.3,.05,34,26),s,4,1),bowl=lambda:S.s_bowl(orb((0,YB+.0,0),.3,.33,17,26),.2,s,4,1),mri=lambda:S.s_mri(orb((0,9,0),.55,.14,52,34),s,4,1),
atoms=lambda:S.s_atoms(cam((2.,1.6,17),(0,0,-2),34,.22,15.5),AT+jig(1.,.12),s,4,1,[glow((-3,.0,2),(1,0,0),.16,.16,(2.,7.,14.)),glow((4,1.0,0),(1,0,0),.16,.16,(2.,7.,14.))]))
for n in N:
    t=time.time();im=J[n]();print(n,time.time()-t);gl3.put(im);fb.use();finish(1,1.1);flush();Image.fromarray(read()).resize((960,540)).save(f'out/s_{n}.jpg',quality=90)
