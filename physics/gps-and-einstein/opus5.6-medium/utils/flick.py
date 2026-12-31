# find single-frame brightness jumps that are not cuts
import glob,numpy as np,json;from PIL import Image;from concurrent.futures import ProcessPoolExecutor as X
F=sorted(glob.glob('fr/*.jpg'))
def f(p):
    i=Image.open(p);i.draft('RGB',(240,135));return np.asarray(i.resize((48,27)).convert('L'),float)
if __name__=='__main__':
    with X(4) as e:A=np.array(list(e.map(f,F,chunksize=64)))
    B=np.abs(A[1:-1]-(A[:-2]+A[2:])/2).max((1,2));C=np.abs(A[2:]-A[:-2]).max((1,2))
    s=[(int(i)+1,round((i+1)/30,2),round(B[i],1)) for i in np.argsort(-B) if C[i]<B[i]*1.0][:25];print(len(F),s)
