#!/bin/bash
# joins the segments, sets loudness, writes out/film.mp4
set -e; mkdir -p out; for k in $(seq -f %03g 0 59); do echo "file '$PWD/seg/$k.mp4'"; done > list.txt
ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=3.7dB,aresample=192000,alimiter=limit=0.82:attack=2:release=60:level=false,aresample=48000" -c:a pcm_f32le audio/master.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/master.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 19 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -aac_coder fast -b:a 256k -shortest -movflags +faststart out/film.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of compact out/film.mp4; ls -la out/film.mp4
