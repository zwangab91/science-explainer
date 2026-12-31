#!/bin/bash
mkdir -p seg;N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*30))");export N
seq 0 $(((N-1)/180))|xargs -P4 -I{} bash -c 'i={};o=$(printf seg/s%02d.mp4 $i);[ -f $o.ok ]||{ a=$((i*180));b=$((a+180));[ $b -gt $N ]&&b=$N;node render.mjs seq $o $a $b 30 2>&1|grep -E "ERR|rror"|grep -v 404;[ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $o)" = $((b-a)) ]&&touch $o.ok; }'
echo done $(ls seg/*.ok|wc -l)
