#!/bin/bash
mkdir -p seg2; N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*30))"); export N
seq 0 $(((N-1)/270)) | xargs -P4 -I{} bash -c 'i={}; o=$(printf seg2/s%02d.mp4 $i); [ -f $o.ok ] || { a=$((i*270)); b=$((a+270)); [ $b -gt $N ] && b=$N; node render.mjs seq $o $a $b 30 2>&1 | grep -E "ERR|rror" | grep -v 404; [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $o)" = $((b-a)) ] && touch $o.ok; }'
