"""Redraws the mountain and paddle-wheel panels of our film "Gradient and Curl" without words (80 frames each, 640x1080)."""
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import engine; engine.Frame.text=lambda s,*a,**k:None
import engine as e
from scenes import *
for i in range(80):
    t=S('r1')+4+i/24; f=s_pair(t,S('r1')-2,S('r1')+1.,'','')
    for q in f: q.G2.l=[]
    im=toimg(render(f,i)); im.crop((160,0,800,1080)).save(f'../a/pair/0_{i:02d}.jpg',quality=92); im.crop((1120,0,1760,1080)).save(f'../a/pair/1_{i:02d}.jpg',quality=92)
