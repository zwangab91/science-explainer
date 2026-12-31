# contact sheet of segments: cs.sh out seg...
o=$1; shift; n=0; rm -f /tmp/cs_*.png
for i in "$@"; do ffmpeg -v error -y -i ~/sun/seg/$i.mp4 -vf "fps=1,scale=480:-1,tile=4x2" -frames:v 1 /tmp/cs_$i.png; done
ffmpeg -v error -y -pattern_type glob -i '/tmp/cs_*.png' -vf "tile=1x$#" -frames:v 1 $o
