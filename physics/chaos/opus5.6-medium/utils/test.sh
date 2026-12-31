#!/bin/bash
# bash test.sh published.mp4   draws nine frames and compares each with the same frame of the film (SSIM, 1 = identical)
set -e
F="$(realpath "$1")"; cd "$(dirname "$0")"; R="$PWD"; export PATH="$R/env-film/bin:$PATH" MESA_SHADER_CACHE_DISABLE=true
cd src/film; mkdir -p test; python testframes.py 72 480 1104 1512 1944 2760 3096 4128 5760
for n in 72 480 1104 1512 1944 2760 3096 4128 5760; do
  ffmpeg -y -loglevel error -i "$F" -vf "select=eq(n\,$n)" -fps_mode passthrough -frames:v 1 test/film_$n.png
  echo "frame $n: $(ffmpeg -hide_banner -i test/new_$n.png -i test/film_$n.png -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')"
done
