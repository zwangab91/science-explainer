import sys,subprocess; from render import *
for n in (480,1100,1640,2900,4120,4900):
    a=frame(n).astype(float); r=subprocess.run(["ffmpeg","-loglevel","error","-ss",str((n-.25)/FPS),"-i",sys.argv[1],"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    b=np.frombuffer(r,"u1").reshape(H,W,3).astype(float); print(f"frame {n} ({n/FPS:.2f} s): PSNR {10*np.log10(255**2/((a-b)**2).mean()):.1f} dB")
