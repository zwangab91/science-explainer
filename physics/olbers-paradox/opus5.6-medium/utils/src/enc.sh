#!/bin/bash
R="$(cd "$(dirname "$0")/.." && pwd)"
cd "$R";ls seg/[0-9]*.mp4|sed "s#^#file '$R/#;s#\$#'#">seg/list.txt
ffmpeg -y -v error -f concat -safe 0 -i seg/list.txt -i vo/mix.flac -af "loudnorm=I=-14.5:TP=-2:LRA=9,aresample=48000" -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart "deliver/Olbers' Paradox.mp4" && echo ENCODED
