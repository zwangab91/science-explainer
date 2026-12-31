import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')); from paths import ROOT,WORK
from eng import *
S=np.ones((64,128,3),f32)
for D in(20,40,80):
    c=Cam((-D,0,0),(0,0,0),2*math.degrees(math.atan(5/D))); o=np.zeros((Hh,W,3),f32); bh_render(o,S,c.arr(),np.array([[0,0,0,1.]]),1.,0.,0.)
    n=(o[Hh//2,:,0]==0).sum()/2; al=math.atan(n/c.k); print(D,'shadow impact parameter /rs',round(D*math.sin(al),4),'theory',round(math.sqrt(27)/2,4))
