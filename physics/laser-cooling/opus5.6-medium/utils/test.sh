#!/bin/bash
# Draws six frames and compares them with the finished film (SSIM and PSNR): bash test.sh /path/to/film.mp4     (run setup.sh first)
# Other frames: FRAMES="100 2000" bash test.sh film.mp4. The film is compressed, so 1.0 is not expected.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; rm -rf t; mkdir -p t; PY=${PY:-python3}
F=${FRAMES:-413 1515 2755 3926 5097 6268}
(cd src; mkdir -p cache audio seg out; python3 phys.py > /dev/null; python3 -c "import sets; sets.bowl_sim()")
export T="$PWD/t"; (cd src; "$PY" - $F <<'E'
import sys,os;sys.path.insert(0,'.')
import film
from PIL import Image
T=os.environ['T']
for n in map(int,sys.argv[1:]):
    a=film.frame(n/24)
    if a is None:
        from eng import read
        a=read()
    Image.fromarray(a).save(f'{T}/{n}.png')
E
)
for n in $F; do
  i=$(ls t/$n.png t/$n.jpg t/$(printf %05d $n).png t/$(printf %06d $n).jpg 2>/dev/null | head -1 || true)
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -nostdin -hide_banner -nostats -i "$i" -ss $a -t 1 -i "$film" -filter_complex "[0:v]format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setpts=0,split[a][b];[1:v]trim=end_frame=1,setpts=0,format=yuv420p,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/24}") s): $r"
done
