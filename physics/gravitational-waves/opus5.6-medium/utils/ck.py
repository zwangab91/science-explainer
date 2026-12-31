from shots3 import *
import shots3
def q(k): return plate(k)
ims=[]
try: ims+=[shotP1(147,1),shotP2(152.5,1)]
except Exception as e: print(e)
o=plate('base_10')+plate('beam_10')*.8+plate('out_10'); ims.append(post(np.maximum(o,0),0,.65,.62))
g=np.vstack([cv2.resize(x,(1280,720),interpolation=cv2.INTER_AREA) for x in ims]); cv2.imwrite('/tmp/gw/t.jpg',(g[...,::-1]*255).astype(np.uint8))
