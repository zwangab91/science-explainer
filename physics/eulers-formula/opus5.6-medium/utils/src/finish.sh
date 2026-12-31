#!/bin/bash
# frames + sound -> the finished film. Uses the published film's compressed sound (out/mix.m4a) if it is there
cd "$(dirname "$0")"; S=(-i out/mix.wav); A=(-c:a aac -b:a 256k); [ -f out/mix.m4a ] && S=(-i out/mix.m4a) && A=(-c:a copy)
ffmpeg -y -hide_banner -loglevel error -framerate 24 -i fr/%06d.jpg "${S[@]}" -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv "${A[@]}" -shortest -movflags +faststart -metadata title="Euler's Formula" "out/Euler's Formula.mp4"
