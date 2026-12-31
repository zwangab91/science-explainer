import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys;sys.path.insert(0,ROOT+'/src')
from render import *
import soundfile as sf
D_=3.6;out=ROOT+'/out/card.mp4'
def fr(t):
    e=.55*(t/D_)**2;im=bsky(e,E=6,gain=.16*math.exp(-e),fov=80,basis=rolled(BS,.6));o=disp(im)
    q=ss(.25,.95,t)*(1-ss(D_-.45,D_-.05,t));text(o,'Moving at the',W/2,455,84,q,fn=L_);text(o,'Speed of Light',W/2,580,150,q,CY,L_)
    o=o*ss(0,.5,t)*(1-ss(D_-.4,D_-.03,t));g=np.random.default_rng(int(t*30)).standard_normal((H,W,1)).astype(np.float32);return (np.clip(np.clip(o,0,1)+g*.005,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1:]==['still']:cv2.imwrite(ROOT+'/out/card.png',cv2.resize(fr(1.8),(1280,720),interpolation=cv2.INTER_AREA)[...,::-1])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(108):p.stdin.write(fr(i/30).tobytes())
        p.stdin.close();p.wait()
        SR=48000;n=int(D_*SR);t=np.arange(n)/SR;s=np.zeros(n)
        for m,a in((26,.5),(38,.5),(50,.3),(57,.3),(62,.25),(69,.2),(74,.12)):
            f=440*2**((m-69)/12)
            for d in(.997,1,1.003):s+=a*np.sin(2*np.pi*f*d*t+m*d)/3
        s*=np.minimum(1,t/.9)*np.minimum(1,(D_-t)/.7)*.10;b=np.sin(2*np.pi*np.cumsum(38+34*np.exp(-np.maximum(0,t-.3)*9))/SR)*np.exp(-np.maximum(0,t-.3)*1.6)*(t>.3)*.28;x=np.tanh(s+b)*np.minimum(1,(D_-t)/.3)
        sf.write(ROOT+'/out/card.wav',np.stack([x,x],1),SR)
