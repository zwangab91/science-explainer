#!/bin/sh
# Rebuild "Fission and Fusion" from this folder. Usage: sh build.sh [parallel jobs, default 4]
set -e
J=${1:-4}; N=6420; mkdir -p seg audio
[ -f cues.json ] || python3 vo.py          # narration + timings (recorded narration is already in cache/v_*.npy)
[ -f audio/mix.flac ] || { python3 audio.py; ffmpeg -v error -y -i audio/mix.wav -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 audio/mix.flac; }
python3 srt.py
seq 0 53 | xargs -P$J -I{} python3 seg.py {} $N   # 54 pieces of 120 frames
for i in $(seq -w 0 53); do echo "file 'seg/0$i.mp4'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy master.mp4
ffmpeg -v error -y -i master.mp4 -i audio/mix.flac -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -threads 6 -pix_fmt yuv420p \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -aac_coder fast -b:a 256k -movflags +faststart "Fission and Fusion.mp4"
ffmpeg -v error -i "Fission and Fusion.mp4" -map 0 -c copy -f streamhash -hash md5 -
