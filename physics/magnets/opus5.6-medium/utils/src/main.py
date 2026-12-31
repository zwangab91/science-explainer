import os,sys;os.environ.setdefault('LP_NUM_THREADS','1')
import numpy as np,subprocess,time
from gfx import smooth
END=235.4
def m(n):
    import importlib;return importlib.import_module(n)
def wall(t):
    s=m('s_sim');return s.crit(178+(t-207)*.0) if False else s.crit(181.95-.0*t)
def zheat(t):
    s=m('s_sim');th=float(np.interp(t,[217.3,221.8,222.6,224.0,225.4],[114,121.6,123.3,125.3,126.6]));return s.fullheat(t,th)
def ag(t):return m('s_atoms').frame_agree(t)
SEG=[(0,30.7,1.0,lambda t:m('s_nail').hook(t)),(29.7,54.2,.45,lambda t:m('s_atoms').frame(t)),(53.75,84.4,.8,lambda t:m('s_coins').frame(t)),
(83.6,113.1,.6,lambda t:m('s_sim').cool(t)),(112.5,134.3,.5,lambda t:m('s_sim').cliff(t)),(133.8,151.6,.5,lambda t:m('s_xray').frame(t)),(151.1,158.5,.7,lambda t:m('s_atoms').frame_hot(t)),
(157.8,183.5,.6,lambda t:m('s_sim').crit(t)),(182.9,207.6,1.0,lambda t:m('s_three').frame(t)),(206.6,209.9,.6,wall),(209.3,213.7,.5,lambda t:m('s_nail').end(t)),(213.2,216.3,.4,ag),(215.9,217.8,.4,lambda t:m('s_atoms').frame_hot(t-62)),
(217.4,225.5,.6,zheat),(224.9,END+.1,0,lambda t:m('s_nail').end(t))]
def frame(f):
    t=f/24;a=[(i,s) for i,s in enumerate(SEG) if s[0]<=t<s[1]]
    im=a[0][1][3](t)
    if len(a)>1:
        s=a[1][1];k=smooth((t-s[0])/(a[0][1][1]-s[0]))
        if k>.002:im=((im.astype('f4')/255)**2.2*(1-k)+(s[3](t).astype('f4')/255)**2.2*k)**(1/2.2)*255+.5
    return im.astype(np.uint8)
if __name__=='__main__':
    C=48;w,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('ch',exist_ok=True);tot=int(END*24)
    only=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None
    while True:
        did=False
        for c in range(0,(tot+C-1)//C):
            if only is not None and c not in only:continue
            p=f'ch/{c:03d}.mp4';l=p+'.lock'
            if os.path.exists(p):continue
            try:os.close(os.open(l,os.O_CREAT|os.O_EXCL))
            except FileExistsError:continue
            did=True;t0=time.time()
            q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','12','-threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p+'.tmp.mp4'],stdin=subprocess.PIPE)
            for f in range(c*C,min(tot,c*C+C)):q.stdin.write(frame(f).tobytes())
            q.stdin.close();q.wait();os.rename(p+'.tmp.mp4',p);os.remove(l);print(c,round(time.time()-t0),flush=True)
        if not did:break
