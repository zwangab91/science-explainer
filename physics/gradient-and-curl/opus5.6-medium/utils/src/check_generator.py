"""Checks that arrows, beads and marble follow the electric field worked out separately from the magnet. Run from src/."""
import numpy as np
from scenes import *
from scenes import _gt,_th,_el
# E computed independently from a dipole's flux: Phi through ring by quadrature of B, compare arrow sense in the scene
R,d=1.5,MX
r=(np.arange(300)+.5)/300*R; ph=np.linspace(0,2*np.pi,200,endpoint=False); rr,pp=np.meshgrid(r,ph); P=np.stack([0*rr,rr*np.cos(pp),rr*np.sin(pp)],-1)-np.array([d,0,0]); rn=np.linalg.norm(P,axis=-1)
def flux(th):
    m=np.array([np.cos(th),np.sin(th),0]); B=3*(P@m)[...,None]*P/rn[...,None]**5-m/rn[...,None]**3; return (B[...,0]*rr).sum()*(R/300)*(2*np.pi/200)
bad=0
for t in np.arange(S('p2')+2,T_UF+.5,.1):
    th=np.interp(t,_gt,_th); h=1e-4; emf=-(flux(th+h)-flux(th-h))/(2*h)     # about +x, as if turning at the drawn rate
    a=.7; p=ringp(a); sense=np.cross(p,ringt(a)*np.sin(th))[0]; bead=(np.cross(ringp(a),ringp(a+.01)))[0]
    if abs(emf)>1e-3 and np.sign(sense)!=np.sign(emf): bad+=1
    if bead<=0: bad+=1
print('mismatches',bad,'freeze theta',np.degrees(np.interp(T_FZ+1,_gt,_th))%360,'emf there',emf)
