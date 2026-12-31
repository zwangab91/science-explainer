import sys,glob,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def f(p):
    im=Image.open(p);im.draft('RGB',(240,135));return np.asarray(im.convert('RGB').resize((160,90)),np.float32)
if __name__=='__main__':
    P=sorted(glob.glob('fr/*.jpg'));
    with ProcessPoolExecutor(3) as e:A=list(e.map(f,P,chunksize=60))
    n=[int(p[-10:-4]) for p in P];print(len(P))
    for i in range(1,len(P)-1):
        if n[i+1]-n[i-1]!=2:continue
        a,b,c=A[i-1],A[i],A[i+1];o=np.abs(b-(a+c)/2).mean();s=np.abs(a-c).mean()
        if o>2.0 and o>1.2*s:print('glitch?',n[i],round(float(o),2),round(float(s),2))
