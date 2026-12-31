#!/bin/bash
# The whole film, start to finish. WORKERS=4 pieces are drawn at once.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; bash prepare.sh; export PATH="$PWD/venv/bin:$PATH"; cd src
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
seq 0 116 | xargs -P"${WORKERS:-4}" -I{} python3 seg.py {} 5616
for i in $(seq 0 116); do printf "file 'seg/%03d.mp4'\n" $i; done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 11M -maxrate 18M -bufsize 30M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af loudnorm=I=-14.5:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest "out/Cosmic Inflation.mp4"
echo "made src/out/Cosmic Inflation.mp4"
