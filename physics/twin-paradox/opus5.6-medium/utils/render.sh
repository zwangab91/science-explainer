cd ~/work/tw; n=$(python3 -c "import json;print(int(json.load(open('events.json'))['dur']*30))"); mkdir -p r; pids=()
for i in 0 1 2 3; do node shot.mjs video $((n*i/4)) $((n*(i+1)/4)) r/p$i.mp4 > r/l$i 2>&1 & done; wait; cat r/l?; echo ALLDONE2
