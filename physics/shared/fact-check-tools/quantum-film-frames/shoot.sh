#!/bin/bash
# usage: shoot.sh film t  -> 1080p jpg with timestamp name
f=$1; t=$2
ffmpeg -v error -threads 1 -ss $t -i v/$f.mp4 -frames:v 1 -q:v 3 -y fr/${f}_$(printf %06.2f $t).jpg
