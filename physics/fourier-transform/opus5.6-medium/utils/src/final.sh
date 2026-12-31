#!/bin/bash
# final.sh out.mp4 : join the 2 s pieces, set the sound to about -14.5 LUFS, encode
set -e
N=$(python3 -c "import json;print(-(-int(json.load(open('cues.json'))['dur']*24)//48))")
for i in $(seq 0 $((N-1))); do printf "file '%03d.mp4'\n" $i; done > seg/list.txt
ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=${GAIN:-4.6}dB,alimiter=limit=0.80:attack=4:release=80:level=disabled" -ar 48000 -c:a pcm_s24le audio/final.wav
# the published film's own compressed sound is used unless REMAKE=1 (another ffmpeg build gives slightly different AAC bytes)
A=../recorded/final-mix.m4a; AC="-c:a copy"; if [ "$REMAKE" = 1 ] || [ ! -f $A ]; then A=audio/final.wav; AC="-c:a aac -b:a 256k"; fi
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/list.txt -i $A -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 $AC -movflags +faststart -metadata title="The Fourier Transform" "$1"
