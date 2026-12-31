#!/bin/bash
# test.sh film.mp4 : draws six frames and compares each with the same frame of the film (run setup.sh first)
set -e;F="$(realpath "$1")";cd "$(dirname "$0")";python3 src/prep.py >/dev/null;mkdir -p test;cd src
python3 - "$F" <<'P'
import sys,subprocess,numpy as np,cv2,film
def ssim(a,b):
    a,b=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY).astype('f8') for x in(a,b)];g=lambda x:cv2.GaussianBlur(x,(11,11),1.5);m,n=g(a),g(b);p,q,r=g(a*a)-m*m,g(b*b)-n*n,g(a*b)-m*n
    return float((((2*m*n+6.5025)*(2*r+58.5225))/((m*m+n*n+6.5025)*(p+q+58.5225))).mean())
for k in (96,768,1296,2904,4128,5400):
    a=film.frame(k/24);o=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,k/24-.02)),'-i',sys.argv[1],'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    b=np.frombuffer(o,np.uint8).reshape(a.shape);d=a.astype('f8')-b;cv2.imwrite(f'../test/{k}.png',np.hstack([a,b])[...,::-1])
    print(f'{k/24:6.1f} s  PSNR {10*np.log10(65025/(d*d).mean()):.1f} dB  SSIM {ssim(a,b):.4f}  mean difference {abs(d).mean():.2f} of 255')
P
