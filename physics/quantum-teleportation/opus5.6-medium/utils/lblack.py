import glob,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
def f(p):
    im=Image.open(p);im.draft('L',(480,270));a=np.asarray(im.convert('L')).astype(float);return np.percentile(a,90),a.max()
if __name__=='__main__':
    fs=sorted(glob.glob('fr/*.jpg'))
    with P(4) as e:r=list(e.map(f,fs,chunksize=64))
    o=[i for i,(m,x) in enumerate(r) if m<7 and x>140]
    g=[]
    for i in o:
        if g and i-g[-1][1]<=1:g[-1][1]=i
        else:g.append([i,i])
    print(g)
