import sys,os,subprocess;sys.path.insert(0,'/home/user/hr/src')
from film import *
from multiprocessing import Pool
FP=int(os.environ.get('FPSX','24'));SEG=2*FP;N=int(END*FP);OUT=os.environ.get('OUT','/home/user/hr/out/seg/');os.makedirs(OUT,exist_ok=True)
def do(s):
    fn=f'{OUT}{s:04d}.mp4'
    if os.path.exists(fn):return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FP),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','48','-f','mp4',fn+'.tmp'],stdin=subprocess.PIPE)
    for f in range(s*SEG,min(N,(s+1)*SEG)):p.stdin.write(np.ascontiguousarray(frame_at(f/FP)).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(fn+'.tmp',fn);print(s,flush=True)
if __name__=='__main__':
    ns=(N+SEG-1)//SEG;S0=[int(x) for x in sys.argv[1:]] or range(ns)
    with Pool(4,maxtasksperchild=8) as p:list(p.imap_unordered(do,S0,1))
    print('DONE',flush=True)
