#!/bin/bash
# joins the 2 s pieces and adds the sound -> out/Chaos.mp4
set -e
ls seg/[0-9]*.mp4 | sort | sed "s#^#file '$PWD/#;s#\$#'#" > out/list.txt
ffmpeg -y -loglevel error -i audio/mix.flac audio/mix.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -i audio/mix.wav -af "volume=${GAIN:-4.8}dB,alimiter=limit=0.89:level=false,aresample=48000" -c:v libx264 -preset medium -b:v 9500k -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart -metadata title="Chaos" out/Chaos.mp4
