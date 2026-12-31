#!/bin/bash
# stills: st.sh outdir width t,t,t  (split over 3 browsers)
cd "$(dirname "$0")/web"; IFS=, read -ra A <<< "$3"; rm -rf ../$1; mkdir -p ../$1; for k in 0 1 2; do l=""; for i in ${!A[@]}; do [ $((i%3)) = $k ] && l="$l,${A[$i]}"; done; [ -n "$l" ] && node render.mjs out=../$1 w=$2 list=${l#,} > ../st$k.log 2>&1 & done; wait; grep -h -E 'LOG|ERR|time' ../st?.log | head -${4:-12}
