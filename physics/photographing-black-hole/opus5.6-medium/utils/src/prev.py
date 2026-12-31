# low-rate contact strip of the whole film, for spotting errors
import sys
from eng import *;import film
from PIL import Image
a,b,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3];T=np.arange(a,b,1.5);A=[]
for t in T: film.frame(t);A.append(cv2.resize(read(),(384,216),interpolation=cv2.INTER_AREA))
while len(A)%5: A.append(A[0]*0)
Image.fromarray(np.vstack([np.hstack(A[i:i+5]) for i in range(0,len(A),5)])).save(o)
