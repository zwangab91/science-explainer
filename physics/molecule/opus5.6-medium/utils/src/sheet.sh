# sheet.sh out seg... : one row per 4 s piece, 4 frames each
o=$1; shift; l=(); for i in $*; do ffmpeg -y -v error -i seg/$i.mp4 -vf "select='not(mod(n,24))',scale=640:-1,tile=4x1" -frames:v 1 rev/s$i.png; l+=(-i rev/s$i.png); done
ffmpeg -y -v error "${l[@]}" -filter_complex vstack=$# $o
