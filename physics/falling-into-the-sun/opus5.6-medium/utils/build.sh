#!/bin/bash
# Makes the film from start to finish: bash build.sh        (run setup.sh first)
#   REMAKE=1     also recalculates the solar model table, records the narration again and rebuilds the sound mix
#   STEP=name    runs one step only: sound, prepare, render or encode
#   JOBS=8       pieces drawn at the same time (default 4; one processor core and about 1 GB of memory each)
# A stopped render can be started again: finished pieces are kept in src/seg and src/seg2.
# Result: falling-into-the-sun.mp4 and falling-into-the-sun.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; . ./env.sh
STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
cd src; mkdir -p seg seg2 seg3 cache audio
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                            # narration: audio/vo.wav, and the sentence times cues.json
    "$PY" audio.py                         # music, effects and voice: audio/mix.wav
    ffmpeg -v error -y -i audio/mix.wav -af "volume=4.6dB,alimiter=limit=.66:attack=4:release=80:level=false" -c:a pcm_f32le audio/final.wav
    ffmpeg -v error -y -i audio/final.wav -c:a aac -aac_coder fast -b:a 256k audio/final.m4a
  else
    cp ../audio/final-mix.m4a audio/final.m4a   # the published film's own sound
  fi
  "$PY" srt.py; cp film.srt ../falling-into-the-sun.srt   # captions, from cues.json
fi

if want prepare; then
  [ -z "$REMAKE" ] || "$PY" phys.py        # solar model -> model.npz, and prints every number quoted in the film
  [ -f cache/gran.npy ] || "$PY" gran.py   # 40 minutes of the Sun's boiling surface, 200 MB (not in the archive because of its size)
fi

if want render; then
  # The first cut, in 31 pieces of 8 s, then the frames that were redrawn for the correction (see BUILD.md).
  seq 0 30 | CUES=cues_first.json xargs -P "$JOBS" -I{} "$PY" seg.py {} 7412
  xargs -a jobs.txt -P "$JOBS" -L1 "$PY" rng.py
fi

if want encode; then
  "$PY" asm3.py                            # cuts the pieces to length and writes the order into list.txt
  ffmpeg -v error -y -f concat -safe 0 -i list.txt -i audio/final.m4a -i film.srt -map 0:v -map 1:a -map 2:s -c:v copy -c:a copy -c:s mov_text -metadata:s:s:0 language=eng -metadata title="What If You Fell Into the Sun?" -movflags +faststart ../falling-into-the-sun.mp4
fi
