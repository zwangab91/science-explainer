#!/bin/bash
# Draws a few frames and compares them with a finished film: bash test.sh /path/to/where-elements-come-from.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; [ -d venv ] && export PATH=$PWD/venv/bin:$PATH
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1; mkdir -p cache out; [ -f audio/vo.wav ] || ffmpeg -loglevel error -i audio/vo.flac audio/vo.wav
python3 - "$film" <<'P'
import sys,subprocess,numpy as np,film
for n in (348,1370,2160,2892,5016,5560):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(max(0,(n-.5)/24)),'-i',sys.argv[1],'-frames:v','1','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    a=np.frombuffer(r,np.uint8).astype(float);b=np.asarray(film.frame(n/24)).reshape(-1).astype(float)
    print(f'frame {n} ({n/24:.2f} s): PSNR {10*np.log10(255**2/max(((a-b)**2).mean(),1e-9)):.1f} dB',flush=True)
P
