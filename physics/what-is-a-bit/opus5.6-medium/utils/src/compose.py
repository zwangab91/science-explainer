# joins the shots, adds words, encodes.  compose.py out.mp4 start end | compose.py =t,t,t prefix
import sys,subprocess,os,numpy as np
from PIL import Image
from tl import *
from hud import draw
R_=lambda x:round(x*FPS);N=R_(D);X=.5
S=[('fr/crowd',0,CUT['mapA'],0),('seg/A.mkv',CUT['mapA'],CUT['crowd'],R_(CUT['mapA']-.6)),('fr/crowd',CUT['crowd'],FC,0),('F',FC,CUT['pope'],R_(CUT['fork']-.6)),('seg/P.mkv',CUT['pope'],CUT['let'],R_(CUT['pope']-.6)),('fr/let',CUT['let'],CUT['wall'],0),('seg/W.mkv',CUT['wall'],CUT['crowd2'],R_(CUT['wall']-.6)),('fr/crowd',CUT['crowd2'],CUT['mapZ'],0),('seg/Z.mkv',CUT['mapZ'],D+9,R_(CUT['mapZ']-.6))]
class Vid:
    def __init__(s,p):s.p=p;s.pr=None;s.i=-1
    def get(s,i):
        if s.pr is None or i<s.i or i>s.i+60:
            if s.pr:s.pr.kill()
            s.pr=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,i/FPS-.001):.5f}','-i',s.p,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);s.i=i-1
        while s.i<i:
            b=s.pr.stdout.read(1920*1080*3);s.i+=1
            if len(b)<1920*1080*3:break
            s.l=np.frombuffer(b,np.uint8).reshape(1080,1920,3)
        return s.l
VV={}
def src(k,f):
    p,a,b,o=S[k]
    if p[:2]=='fr':
        q=f'{p}/{f:06d}.jpg'
        return np.asarray(Image.open(q)) if os.path.exists(q) else np.zeros((1080,1920,3),np.uint8)
    if p=='F':p='seg/F.mkv'
    return VV.setdefault(p,Vid(p)).get(max(0,f-o))
def frame(f):
    t=f/FPS;k=max(i for i,s in enumerate(S) if t>=s[1]-X/2 or i==0);im=src(k,f).astype(np.float32)
    if k and t<S[k][1]+X/2:u=sst(S[k][1]-X/2,S[k][1]+X/2,t);im=im*u+src(k-1,f)*(1-u)
    im=draw(f).out(im);im=im*sst(0,.7,t)*(1-sst(D-.9,D-.1,t));return np.clip(im+.5,0,255).astype(np.uint8)
if sys.argv[1][0]=='=':
    for x in sys.argv[1][1:].split(','):Image.fromarray(frame(R_(float(x)))).save(f'{sys.argv[2]}_{float(x):06.2f}.png')
else:
    a,b=int(sys.argv[2]),min(N,int(sys.argv[3]));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[1]],stdin=subprocess.PIPE)
    for f in range(a,b):p.stdin.write(frame(f).tobytes())
    p.stdin.close();p.wait()
