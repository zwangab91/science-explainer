#!/bin/bash
# Makes the film from start to finish. Steps can be run alone: build.sh voice | check | plates | sound | render | encode
# REMAKE=1 remakes the slow results that come with the package (voice clips and Blender pictures).
set -e
cd "$(dirname "$0")/src"; mkdir -p seg out audio cache a bl/t bl/log
W=${WORKERS:-$(nproc)}; S=${1:-all}; run(){ [ "$S" = all ] || [ "$S" = "$1" ]; }
export LP_NUM_THREADS=1
if run plates && { [ "$REMAKE" = 1 ] || [ ! -f a/hz_c_s2.npy ]; }; then ( cd bl; bash q.sh ); fi
if run voice; then
  [ "$REMAKE" = 1 ] && rm -f cache/v_*.npy
  python3 vo.py; python3 srt.py
fi
if run check; then python3 phys.py; fi
if run sound; then python3 film_t.py; python3 audio.py; fi
if run render; then
  N=$(python3 -c "import json,math;print(math.ceil(json.load(open('cues.json'))['dur']*24/48)-1)")
  bash rs.sh $W $(seq 0 $N)        # pieces that already exist are skipped, so it can be stopped and restarted
fi
if run encode; then bash final.sh "../Maxwell's Equations.mp4"; fi
