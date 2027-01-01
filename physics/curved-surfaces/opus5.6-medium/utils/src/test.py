import sys,subprocess
from scenes import *
F=sys.argv[1]
for i in (150,1180,2100,3650,4600,6240):
    b=frame(i/24).astype(float);r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(i/24-.01),'-i',F,'-frames:v','1','-vf','scale=in_color_matrix=bt709:in_range=tv','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(H,W,3).astype(float);x,y=a.mean(2),b.mean(2);g=lambda z:gaussian_filter(z,1.5);mx,my=g(x),g(y);s=((2*mx*my+6.5)*(2*(g(x*y)-mx*my)+58.5)/((mx**2+my**2+6.5)*(g(x*x)-mx**2+g(y*y)-my**2+58.5))).mean()
    print('frame %d (%.1f s): PSNR %.1f dB, SSIM %.4f'%(i,i/24,10*np.log10(255**2/((a-b)**2).mean()),s),flush=True)
