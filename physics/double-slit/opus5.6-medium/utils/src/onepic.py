# Draws single film frames: python src/onepic.py 60 200 ...  writes cache/frame_60.png, cache/frame_200.png ...
import root,sys,time,cv2
from film import frame,FPS
for n in map(int,sys.argv[1:]):
    a=time.time();cv2.imwrite(f'cache/frame_{n}.png',frame(n/FPS)[...,::-1]);print('drew frame',n,'in',round(time.time()-a,1),'s',flush=True)
