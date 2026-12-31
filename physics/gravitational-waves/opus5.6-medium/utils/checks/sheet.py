import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')); from paths import ROOT,WORK
import cv2,sys,glob,os,numpy as np
a,b,st=map(int,sys.argv[1:4]); ims=[]
F=sorted(glob.glob(WORK+'seg3/*.mp4')); S=[int(os.path.basename(f)[:5]) for f in F]
for f,s in zip(F,S):
    if s+60<=a or s>=b: continue
    c=cv2.VideoCapture(f); i=s
    while True:
        ok,x=c.read()
        if not ok: break
        if a<=i<b and (i-a)%st==0:
            y=cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(y,f'{i/24:.1f}',(6,18),0,.5,(255,255,255),1); ims.append(y)
        i+=1
while len(ims)%4: ims.append(ims[0]*0)
cv2.imwrite(WORK+'sheet.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,85])
