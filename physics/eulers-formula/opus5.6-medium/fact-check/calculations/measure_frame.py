# Measure the straight-piece paths in one full-size film frame (2:13.8). usage: python3 -I measure_frame.py frame.png
import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
H,W=r.shape;Y,X=np.mgrid[:H,:W];box=(X>500)&(X<1400)&(Y>380)&(Y<830)
red=(r>200)&(g<130)&(b<110)&(r-g>110)&box&(X<1300)&~((X>940)&(X<1140)&(Y>720))
yel=(r>190)&(g>150)&(b<130)&box&~((X>900)&(X<1180)&(Y>680))
wht=(abs(r-b)<45)&(r>190)&(g>190)&(b>190)&box&(Y<600)&(X>700)&(X<1000)
A=np.c_[2*X[wht],2*Y[wht],np.ones(wht.sum())];x0,y0,s=np.linalg.lstsq(A,(X[wht]**2+Y[wht]**2).astype(float),rcond=None)[0];R=np.sqrt(s+x0*x0+y0*y0)
print('white circle: centre %.0f %.0f, radius %.1f px'%(x0,y0,R))
for n,m in(('10 pieces (red)',red),('100 pieces (yellow)',yel)):
    x,y=X[m],Y[m];d=np.hypot(x-x0,y-y0);ang=np.degrees(np.arctan2(y0-y,x-x0))%360;k=(ang<185)&(ang>90);q=ang[k]>=ang[k].max()-1.2
    print(n,'end: %.2f from the fire (circle = 1), at %.0f degrees'%(np.median(d[k][q])/R,ang[k].max()))
