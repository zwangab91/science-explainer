#!/bin/bash
# bash test.sh FILM.mp4   draws 8 frames spread over the film and compares each with the same frame of the film (after prepare.sh).
set -euo pipefail
F=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; export PATH="$PWD/venv/bin:$PATH"; cd src
T="6 20.5 40 72 90 140 200 215"; python3 sheet.py out/test.jpg $T
python3 - "$F" $T <<'P'
import subprocess,sys,cv2,numpy as np
for t in map(float,sys.argv[2:]):
    a=cv2.imread(f'out/s_{t:07.2f}.png').astype('f4');ss=max(0,(round(t*24)-.5)/24)
    b=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{ss:.4f}','-i',sys.argv[1],'-frames:v','1','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,'u1').reshape(1080,1920,3).astype('f4')
    print(f'{t} s: PSNR {10*np.log10(65025/((a-b)**2).mean()):.1f} dB')
P
