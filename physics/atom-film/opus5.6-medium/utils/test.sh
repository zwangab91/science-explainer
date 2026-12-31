#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4     (run STEP=prepare ./build.sh first)
#   FRAMES="700 1500" ./test.sh film.mp4   picks other frames (82 or later; the ones before are the title on black)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; export FONTCONFIG_FILE=$PWD/fonts/fonts.conf; mkdir -p out/test
for n in ${FRAMES:-300 1000 2300 3400 4600 5700}; do
  o=83; [ $n -lt 2784 ] || o=84; [ $n -lt 5886 ] || o=85; f=$((n-o));   # film frame -> drawn frame (see BUILD.md)
  t=$(awk "BEGIN{printf \"%.5f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  # same path as the film: 4:4:4 working copy, labels on top, then 4:2:0
  ./render 1920 1080 $f $((f+1)) | ffmpeg -nostats -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv444p -threads 1 out/test/$n.mkv
  ffmpeg -nostdin -nostats -loglevel error -y -i out/test/$n.mkv -vf "setpts=PTS+$t/TB,ass=${LABELS:-data/o2.ass},setpts=PTS-STARTPTS,format=yuv420p" -frames:v 1 -c:v ffv1 out/test/$n-film.mkv
  r=$(ffmpeg -nostdin -hide_banner -nostats -i out/test/$n-film.mkv -ss $a -i "$film" -filter_complex "[0:v]split[a][b];[1:v]trim=end_frame=1,setpts=PTS-STARTPTS,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(printf %.3f $t) s): $r"
done
