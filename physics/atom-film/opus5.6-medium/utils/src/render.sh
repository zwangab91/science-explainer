#!/bin/bash
# render.sh W H crf outdir nframes chunk ; J (4) workers over chunks, resumable
cd "$(dirname "$(readlink -f "$0")")/..";  mkdir -p $4; export W=$1 HH=$2 C=$3 D=$4 N=$5 K=$6
seq 0 $K $((N-1)) | xargs -P${J:-4} -I{} bash -c 's={}; e=$((s+K)); [ $e -gt $N ] && e=$N; f=$D/$(printf %05d $s).mkv; [ -s $f ] || { ./render $W $HH $s $e | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s ${W}x$HH -r 24 -i - -c:v libx264 -preset veryfast -crf $C -pix_fmt yuv444p -threads 1 -f matroska $f.tmp && mv $f.tmp $f; }'
