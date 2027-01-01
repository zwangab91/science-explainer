"""python3 render.py still T [T ...] | python3 render.py range A B out.mp4   (frames A..B-1)"""
import sys,os,subprocess,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *; from PIL import Image; from scipy.ndimage import gaussian_filter, zoom
RW,RH=int(os.environ.get("RW",1440)),int(os.environ.get("RH",810)); SPP=int(os.environ.get("SPP",4)); NT=int(os.environ.get("NT",2))
yy,xx=np.mgrid[0:H,0:W]; VG=(1-.30*(((xx/W-.5)*1.15)**2+((yy/H-.5)*1.0)**2)*2)[...,None].astype("f4")
import cv2
def frame(n):
    t=n/FPS; f=shot(t); A,draw=f(t); B,_=f(t+.5/FPS)
    if [o[0] for o in A.o]!=[o[0] for o in B.o]: B=A   # something appeared or left between the two instants
    for i,(a,b) in enumerate(zip(A.o,B.o)):   # a jump (the staircase's hidden offset) must not blur
        if np.linalg.norm(np.array(a[2]).reshape(3,4)[:,3]-np.array(b[2]).reshape(3,4)[:,3])>1.5: B.o[i]=a
    for a,b in zip(A.bulk,B.bulk): w=(a[1].reshape(len(a[1]),-1)[:,11]<-40)|(b[1].reshape(len(b[1]),-1)[:,11]<-40); b[1][w]=a[1][w]   # parked figures do not blur
    c=render(A,B,RW,RH,SPP,n+1,NT,3); s=cv2.resize(np.maximum(np.minimum(c,8)-1.0,0),(RW//4,RH//4),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(s,(0,0),5)*.5+cv2.GaussianBlur(s,(0,0),18)*.35
    c=cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC)+cv2.resize(b,(W,H))*.35
    m=tone(c*VG,EXPO.get(f.__name__,1.45)); g=np.random.default_rng(n).normal(0,.008,(H//1,W//1,1)).astype("f4"); m=np.clip(m+g*(1-m*.5),0,1)
    im=np.empty((H,W,4),"u1"); im[...,:3]=(m*fade(t)*255+.5).astype("u1"); im[...,3]=255; im=np.ascontiguousarray(im)
    sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),im,W*4); draw(sf.getCanvas()); sf.flushAndSubmit() if hasattr(sf,"flushAndSubmit") else None
    return im[...,:3]
EXPO=dict(s_stairs=.72,s_dinner=1.5,s_end=1.5,s_lists=1.5,s_order=1.45,s_rules=1.5,s_arrow=1.45,s_boxes=1.6,s_city=1.5)
if __name__=="__main__":
    if sys.argv[1]=="still":
        os.makedirs(R+"/work/st",exist_ok=True)
        for a in sys.argv[2:]: n=int(round(float(a)*FPS)); Image.fromarray(frame(n)).save(f"{R}/work/st/{float(a):07.2f}.png"); print(a,flush=True)
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","11","-pix_fmt","yuv420p","-threads","2","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",out+".part.mp4"],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n).tobytes())
        p.stdin.close(); p.wait(); os.rename(out+".part.mp4",out)
