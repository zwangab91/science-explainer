#!/bin/bash
# join the 2 s pieces, add sound (loudness about -14.5 LUFS), write out/Brownian Motion.mp4
cd /root/bm; ls seg/[0-9]*.mp4 | sed "s/.*/file '&'/" > list.txt; wc -l list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a -af "volume=4.4dB,alimiter=limit=0.70:attack=3:release=60:level=false,aresample=48000" -c:v libx264 -preset faster -crf 17 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -aac_coder fast -b:a 256k -movflags +faststart -metadata title="Brownian Motion" "out/Brownian Motion.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv "out/Brownian Motion.mp4"; ls -la out
ffmpeg -hide_banner -i "out/Brownian Motion.mp4" -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:"
