import numpy as np
from PIL import Image,ImageFilter
r=np.random.default_rng(12);W,H=1600,900
y=np.linspace(0,1,H)[:,None];x=np.linspace(0,1,W)[None]
g=np.stack([(.10+.16*np.exp(-((x-.22)/.3)**2-((y-.35)/.4)**2))*np.ones((H,W)),.055+.085*np.exp(-((x-.22)/.3)**2-((y-.35)/.4)**2)+.02*x*np.ones((H,W)),.045+.03*np.exp(-((x-.2)/.3)**2)+.055*np.exp(-((x-.88)/.25)**2-((y-.3)/.4)**2)*np.ones((H,W))],-1)
im=np.clip(g*255,0,255)
S=np.zeros((H,W,3))
for _ in range(26):
    cx,cy=r.uniform(0,W),r.uniform(60,520);R=r.uniform(18,46);c=np.array([1.,.62,.30]) if r.random()<.75 else np.array([.5,.7,1.]);d=np.hypot(np.arange(W)[None]-cx,np.arange(H)[:,None]-cy);S+=(np.clip(R-d,0,3)/3*(.75+.25*(d/R)))[...,None]*c*r.uniform(12,55)
import sys
im=np.clip(im+S,0,255).astype('u1');Image.fromarray(im).filter(ImageFilter.GaussianBlur(3)).save(sys.argv[1] if len(sys.argv)>1 else 'loaf/bg.png')
