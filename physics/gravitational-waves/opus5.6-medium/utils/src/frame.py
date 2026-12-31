# draws single frames of the film as PNG: python frame.py out_folder 300 1200 ...   (frames 54 to 165 come out without the title)
import os,sys; os.environ.setdefault('NUMBA_NUM_THREADS','4')
from table import FR
from shots3 import *
import shots1,shots2,shots3
for i in map(int,sys.argv[2:]):
    n=[n for n,a,b in FR if a<=i<b][0]
    cv2.imwrite(f'{sys.argv[1]}/{i}.png',(globals()['shot'+n](i/24,i)*255+.5).astype(np.uint8)[...,::-1])
