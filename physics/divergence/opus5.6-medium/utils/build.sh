#!/bin/bash
# Makes the film from start to finish. Steps can be run alone: build.sh voice | prepare | check | sound | render | encode
# REMAKE=1 speaks the narration again and redraws the included intermediate files. WORKERS=n sets the number of parallel processes.
set -e
cd "$(dirname "$0")/src"; mkdir -p seg out audio cache a/pair
W=${WORKERS:-$(nproc)}; S=${1:-all}; run(){ [ "$S" = all ] || [ "$S" = "$1" ]; }
need(){ [ "$REMAKE" = 1 ] || [ ! -f "$1" ]; }
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
if run voice; then
  if [ "$REMAKE" = 1 ]; then rm -f cache/v_*.npy; fi
  if need cues.json || [ "$S" = voice ]; then python3 vo.py; else ffmpeg -y -loglevel error -i ../recorded/narration.flac -c:a pcm_s16le audio/vo.wav; fi
  python3 srt.py
fi
if run prepare; then
  if need a/bed.npz; then python3 bed.py; fi
  if need a/sim.npz; then python3 sim.py & fi
  if need a/simh.npz; then python3 simh.py & fi
  wait
  if need a/helm.npz; then python3 helm.py; fi
  if need a/mag.npz; then python3 magnet.py; fi
  if need a/pair/1_79.jpg; then python3 pair/panels.py; fi
fi
if run check; then python3 field.py; fi
if run sound; then
  if [ ! -f audio/vo.wav ]; then ffmpeg -y -loglevel error -i ../recorded/narration.flac -c:a pcm_s16le audio/vo.wav; fi
  python3 film_t.py; python3 audio.py
fi
if run render; then bash rs.sh $W; fi        # finished pieces are skipped, so it can be stopped and restarted
if run encode; then bash final.sh "../Divergence.mp4"; fi
