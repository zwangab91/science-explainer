#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also recalculates the atoms, records the narration again and rebuilds the sound
#   STEP=render bash build.sh     runs one step only: atoms, sound, render or encode
#   SEGS="0 7 14" STEP=render bash build.sh     draws only these two-second pieces (0 to 138), again if they exist
# Result: pauli-exclusion.mp4 and pauli-exclusion.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
export ND=600 NP=1.2e7          # number of dust specks and light particles in the ring renderer, as used for the film
cd src; mkdir -p vo cache/seg out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want atoms && [ -n "$REMAKE" ]; then "$PY" pre.py; fi      # 86 atoms with the rule on and off: atoms.npz

if want sound; then
  if [ -n "$REMAKE" ]; then
    echo '{}' > vo/txt.json; "$PY" mkvo.py       # narration: vo/*.wav, and the time of every line: vo/cues.json
    "$PY" audio.py                               # music, effects and voice: cache/mix.wav
  else
    for f in ../audio/narration/*.flac; do ffmpeg -y -loglevel error -i "$f" "vo/$(basename "$f" .flac).wav"; done
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_f32le cache/mix.wav
  fi
  "$PY" srt.py; cp out/film.srt ../pauli-exclusion.srt    # captions, from the narration times
fi

if want render; then "$PY" render.py ${SEGS:-}; fi         # 139 pieces of 48 frames, four at a time; finished pieces are kept

if want encode; then
  "$PY" assemble.py                              # joins the pieces, sets the loudness to -15 LUFS: out/film.mp4 (1.7 GB)
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=(-map 0:v -map 0:a); [ -n "$REMAKE" ] || snd=(-i ../audio/film-sound.m4a -map 0:v -map 1:a)
  ffmpeg -y -loglevel error -i out/film.mp4 "${snd[@]}" -c:v libx264 -preset fast -threads 6 -b:v 8500k -maxrate 20M -bufsize 30M -aq-mode 3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart ../pauli-exclusion.mp4
fi
