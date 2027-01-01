#!/bin/bash
# usage: grab.sh t1 t2 ...   (seconds, may be fractional)
for t in "$@"; do
  n=$(printf "%07.2f" "$t")
  ffmpeg -v error -y -ss "$t" -i WORK_FOLDER/film.mp4 -frames:v 1 -q:v 2 WORK_FOLDER/full/t_$n.jpg
done
