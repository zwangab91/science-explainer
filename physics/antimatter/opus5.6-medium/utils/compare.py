# compare.py FILM.mp4  : SSIM of each PNG in out/frames against the same frame of the finished film
import sys,os,subprocess,numpy as np
from PIL import Image
from skimage.metrics import structural_similarity as S,peak_signal_noise_ratio as Q
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','frames');v=[]
for f in sorted(os.listdir(d)):
    n=int(f[:-4]);r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,n/24-.02):.4f}','-i',sys.argv[1],'-frames:v','1','-vf','scale=in_color_matrix=bt709:out_range=pc','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    b=np.frombuffer(r,'u1').reshape(1080,1920,3);a=np.asarray(Image.open(f'{d}/{f}').convert('RGB'));s=S(a,b,channel_axis=2);v.append(s);print(f'{n:5d} {n/24:7.2f}s  SSIM {s:.4f}  PSNR {Q(b,a):.1f}',flush=True)
print('lowest',round(min(v),4),'mean',round(sum(v)/len(v),4))
