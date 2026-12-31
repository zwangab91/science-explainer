import sys,os,subprocess;sys.path.insert(0,'/root/bh/src')
from film import *
from multiprocessing import Pool
SEG=48;N=int(round(END*FPS));OUT='/root/bh/out/seg/';os.makedirs(OUT,exist_ok=True)
def do(s):
    fn=f'{OUT}{s:04d}.mp4'
    if os.path.exists(fn):return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','16','-threads','1','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','48','-f','mp4',fn+'.tmp'],stdin=subprocess.PIPE)
    for f in range(s*SEG,min(N,(s+1)*SEG)):p.stdin.write(frame_at(f/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(fn+'.tmp',fn);print(s,flush=True)
if __name__=='__main__':
    tab();ns=(N+SEG-1)//SEG;S0=[int(x) for x in sys.argv[1:]] or range(ns);print('frames',N,'segs',ns,flush=True)
    with Pool(4,maxtasksperchild=6) as p:list(p.imap_unordered(do,S0,1))
    print('DONE',flush=True)
