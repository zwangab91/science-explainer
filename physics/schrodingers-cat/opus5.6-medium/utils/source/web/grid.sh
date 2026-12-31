# grid.sh out w t1,t2,... : render stills in 3 parallel workers and tile them
out=$1; w=$2; IFS=, read -ra A <<< "$3"; rm -rf $out; mkdir -p $out; for k in 0 1 2; do l=""; for i in ${!A[@]}; do [ $((i%3)) = $k ] && l="$l,${A[$i]}"; done; [ -n "$l" ] && node render.mjs out=$out w=$w list=${l:1} | grep -v '^[0-9]' & done; wait
n=${#A[@]}; ffmpeg -v error -y -pattern_type glob -i "$out/*.jpg" -vf "scale=640:-1,tile=3x$(((n+2)/3))" -frames:v 1 $out.png
