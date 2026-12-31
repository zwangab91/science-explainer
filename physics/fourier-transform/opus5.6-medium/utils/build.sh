#!/bin/bash
# Makes the film from start to finish. Steps can be run alone: build.sh data | plates | voice | photo | sound | render | encode
# REMAKE=1 remakes the slow results that come with the package (café pictures, voice clips, song index).
set -e
cd "$(dirname "$0")/src"; mkdir -p seg out audio cache a data bl/t bl/log
W=${WORKERS:-$(nproc)}; S=${1:-all}; run(){ [ "$S" = all ] || [ "$S" = "$1" ]; }
export LP_NUM_THREADS=1
if run plates && { [ "$REMAKE" = 1 ] || [ ! -f a/cafe_c_pb.npy ]; }; then ( cd bl; T=$W bash q.sh ); fi
if run data; then
  if [ "$REMAKE" = 1 ] || [ ! -f data/lib.npz ]; then python3 dsp.py song; python3 dsp.py cafe; python3 dsp.py lib; fi
  python3 dsp.py match; python3 prep.py stars clef
fi
if run voice; then [ "$REMAKE" = 1 ] && rm -f cache/v_*.npy; python3 vo.py; python3 srt.py; fi
if run photo; then   # the photo in the "photo from waves" scene is the film's own frame at 5 s
  if [ "$REMAKE" = 1 ] || [ ! -f data/photo.png ]; then python3 still.py 5.0; cp out/s_0005.00.png data/photo.png; fi
  python3 prep.py photo
fi
if run sound; then python3 audio.py; fi
if run render; then
  N=$(python3 -c "import json;print(-(-int(json.load(open('cues.json'))['dur']*24)//48)-1)")
  bash rs.sh $W $(seq 0 $N)      # finished pieces are skipped, so it can be stopped and restarted
fi
if run encode; then bash final.sh "../The Fourier Transform.mp4"; fi
