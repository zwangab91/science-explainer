# Draws single film frames as 16-bit pictures: testframes.py N N ...  -> out/test-N.png   (24 frames per second, title card = 0..71)
import sys,cv2,numpy as np,core,film,title
from render import HALO
for n in map(int,sys.argv[1:]):
    core.SHADOW=n<72 or (n-72)//96 in HALO
    o=title.frame(n) if n<72 else film.frame((n-72)/24)
    cv2.imwrite(f'out/test-{n}.png',(o.clip(0,1)*65535).astype(np.uint16)[...,::-1])
