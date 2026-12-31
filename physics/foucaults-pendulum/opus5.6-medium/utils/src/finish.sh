#!/bin/bash
# frames + sound -> the finished film
cd "$(dirname "$0")"
ffmpeg -y -hide_banner -loglevel error -framerate 24 -i fr/%06d.jpg -i out/mix.wav -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -shortest -movflags +faststart -metadata title="Foucault's Pendulum" "out/Foucault's Pendulum.mp4"
