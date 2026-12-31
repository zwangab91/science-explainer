import sys,os,subprocess,time; os.environ['OMP_NUM_THREADS']='2'; sys.path.insert(0,'src'); import film,comp,json
W,H=film.W,film.H; N=int(comp.TOTAL*24); C=96; os.makedirs('seg',exist_ok=True)
a,b=float(sys.argv[1]),float(sys.argv[2])
import fcntl
for k in range(int(a*24)//C,min(N-1,int(b*24))//C+1):
    p=f'seg/{k:03d}.mp4'
    if os.path.exists(p): continue
    try: fd=os.open(p+'.lock',os.O_CREAT|os.O_EXCL)
    except FileExistsError: continue
    t0=time.time(); f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','2',p+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(k*C,min(N,(k+1)*C)): f.stdin.write(comp.frame(i/24).tobytes())
    f.stdin.close(); f.wait(); os.rename(p+'.tmp.mp4',p); os.remove(p+'.lock'); print(k,round(k*C/24,1),round(time.time()-t0,1),flush=True)
