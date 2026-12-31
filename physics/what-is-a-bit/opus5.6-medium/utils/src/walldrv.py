# what the wall of lamps shows: random answers, the narrator's own voice, this film's music, a face, the film itself
import sys,subprocess,numpy as np,soundfile as sf
from PIL import Image
from tl import *
W=int(sys.argv[1]);N,M=320,180;a=CUT['wall']-.6;b=CUT['crowd2']+.7
B=np.array([[0]]);
for _ in range(3):B=np.block([[4*B,4*B+2],[4*B+3,4*B+1]])
TH=np.tile((B+.5)/64,(M//8+1,N//8+1))[:M,:N];rg=np.random.default_rng(8)
vo,sr=sf.read('out/vo.wav');mu,sm=sf.read('out/music.wav');mu=mu.mean(1)
tv,ts,tf,ta,tm=[T('f1',k) for k in(1,2,3,4,5)]
yy,xx=np.mgrid[0:M,0:N]
def rand(f):r=np.random.default_rng(1000+f//5);return (r.random((M,N))>.5).astype(float)
def voice(t):  # loudness of the narration, sliding past; newest at the right
    o=np.zeros((M,N));
    for c in range(8,N-8,4):
        i=int((t-(N-8-c)/N*1.9)*sr);e=np.sqrt((vo[max(0,i-300):i+300]**2).mean()) if i>300 else 0;h=int(min(76,3+e*470));o[90-h:90+h,c:c+3]=1
    return o
def song(t):
    i=int(t*sm);x=mu[i-8192:i+8192]*np.hanning(16384);S=np.abs(np.fft.rfft(x));fq=np.fft.rfftfreq(16384,1/sm);o=np.zeros((M,N))
    for k in range(38):
        lo,hi=70*2**(k/6.2),70*2**((k+1)/6.2);s=(fq>=lo)&(fq<max(hi,lo+4));v=np.log10(S[s].max()+1e-3)+.35;h=int(np.clip(v*58,2,160));o[M-10-h:M-10,10+k*8:16+k*8]=1
        o[M-10-h:M-10:6]=0
    return o
FACE=np.asarray(Image.open('st/face.png').convert('L').crop((330,120,970,480)).resize((N,M),3)).astype(float)/255
lo,hi=np.percentile(FACE,4),np.percentile(FACE,99);FACE=np.clip((FACE-lo)/(hi-lo),0,1)**1.05
def face(t):return (FACE>TH).astype(float)
import functools
P=subprocess.Popen(['ffmpeg','-v','error','-ss',str(18-(CUT['mapA']-.6)),'-i','seg/A.mkv','-vf',f'setpts=PTS/3.2,fps=24,scale={N}:{M}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);MV=np.frombuffer(P.stdout.read(24*12*N*M),np.uint8).reshape(-1,M,N);P.kill()
def movie(t):
    i=int(np.clip((t-ta)*24,0,len(MV)-1));g=MV[i]/255.;return (np.clip(g*1.9-.10,0,1)>TH).astype(float)
def img(f):
    t=f/FPS;o=rand(f)
    for t0,fn in((tv-.15,lambda:voice(t)),(ts-.1,lambda:song(t)),(tf-.1,lambda:face(t)),(ta-.1,lambda:movie(t))):
        if t>t0:
            n=fn();d=np.hypot(xx-160,(yy-90)*1.3)/200;w=np.clip((t-t0)*5-d*.9,0,1);o=np.where(w>.5,n,o)
    return o
def cam(t):
    k=sst(a,ts+.3,t);w=np.exp(np.log(15)*(1-k)+np.log(338)*k);u=1-k
    cx,cy=20*u*.9,6*u;z=sst(tm+.5,b,t);w=w*(1-.06*z);return cx,cy,w,.32*u-.10*(1-u),-.55*u+.12*np.sin((t-a)*.25)*(1-u)
v=sys.argv[3] if len(sys.argv)>3 else '';sel=[round(float(x)*FPS) for x in v.split(',')] if v else range(round(a*FPS),round(b*FPS))
m=subprocess.Popen(['sim/wall',str(W)],stdin=subprocess.PIPE,stdout=subprocess.PIPE);H=W*9//16
def feed():
    for f in sel:
        o=.6*img(f)+.4*img(f-1);c=cam(f/FPS);m.stdin.write((f"{f} "+' '.join(f'{x:.5f}' for x in c)+'\n').encode());m.stdin.write((o*255).astype(np.uint8).tobytes())
    m.stdin.close()
import threading;threading.Thread(target=feed).start()
if v:
    for f in sel:Image.frombytes('RGB',(W,H),m.stdout.read(W*H*3)).save(f'{sys.argv[2]}_{f/FPS:06.2f}.png')
else:subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[2]],stdin=m.stdout)
