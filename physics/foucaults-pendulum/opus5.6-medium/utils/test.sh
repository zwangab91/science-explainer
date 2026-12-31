#!/bin/bash
# bash test.sh "film.mp4" : draws eight frames and compares each with the same frame of the film (run setup.sh first)
set -e; F="$(realpath "$1")"; cd "$(dirname "$0")"; N="120 1000 1900 2700 4000 4370 4950 5200"; FRAMES="$N" bash build.sh; cd src
for i in $N; do ffmpeg -y -v error -i "$F" -vf "select=eq(n\,$i)" -frames:v 1 out/t.png; printf "%5d  " $i; ffmpeg -hide_banner -i "$(printf fr/%06d.jpg $i)" -i out/t.png -lavfi "[0]format=rgb24[a];[1]format=rgb24[b];[a]split[a1][a2];[b]split[b1][b2];[a1][b1]psnr;[a2][b2]ssim" -f null - 2>&1 | grep -o 'average:[0-9.inf]*\|All:[0-9.]*' | tr '\n' ' '; echo; done
