"""contact.py worker n step : small frames every step seconds, for a contact sheet"""
import os,sys; os.environ.update(RW='480',RH='270')
from film import *
w,n,st=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); T_=np.arange(.6,DUR,st)
for i in range(w,len(T_),n): toimg(render(frame(T_[i]),i)).save(f'prev/{i:04d}.jpg',quality=88)
