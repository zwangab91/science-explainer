import subprocess,glob,os,sys,cv2,numpy as np
seen='/root/film/out/reviewed.txt';d=set(open(seen).read().split()) if os.path.exists(seen) else set()
fs=[f for f in sorted(glob.glob('/root/film/out/ch/?????.mp4')) if f not in d][:20];R=[]
for f in fs:
    c=cv2.VideoCapture(f);r=[]
    for n in(5,35,65):
        c.set(1,n);ok,i=c.read();r.append(cv2.resize(i,(480,270),interpolation=cv2.INTER_AREA) if ok else np.zeros((270,480,3),np.uint8))
    i=np.hstack(r);cv2.putText(i,os.path.basename(f)[:5],(5,20),0,.6,(0,255,255),1);R.append(i)
if len(R)%2:R.append(R[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]));open(seen,'a').write(' '.join(fs)+' ')
