#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1        also solves the transistor again, moves the electrons again, records the narration again and rebuilds the sound
#   PLATES=1        also renders the Blender still pictures again (about 50 minutes; needs BLENDER=1 in setup.sh)
#   STEP=render     runs one step only: plates, voice, physics, sound, captions, render or encode
#   WORKERS=4       browsers drawing at the same time
# Result: "The Transistor.mp4" and "The Transistor.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}"
PY="${PY:-$ROOT/venv/bin/python}"; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; PLATES=${PLATES:-}; W=${WORKERS:-4}
cd src; mkdir -p r out st
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
waitall(){ for q in "$@"; do wait "$q"; done; }

if want plates && [ -n "$PLATES" ]; then B="$ROOT/venv-blender/bin/python"
  "$B" bl/die.py                                                  # pattern of the chip: bl/die.png, bl/dieh.png
  for n in "phone 2304 40" "end 2304 40" "sand 2304 36"; do TH=3 "$B" bl/plates.py $n; done     # name, width, samples per pixel
  for n in "chipm 2304 50" "chipw 2304 40" "title 1920 12"; do TH=4 "$B" bl/plates.py $n; done
  "$B" disp.py                                                    # depth pictures as 8-bit nearness: pl/*_v.png, pl/z0.json
fi

if want voice; then
  if [ -n "$REMAKE" ]; then "$PY" tts.py                          # narration out/vo.wav, line times app/timeline.json
  else ffmpeg -y -v error -i ../audio/narration.flac out/vo.wav; fi
fi

if want physics && [ -n "$REMAKE" ]; then
  export OPENBLAS_NUM_THREADS=1
  "$PY" device.py                                                 # current against gate voltage, prints the checks: out/dev1.npz
  p=(); for k in 0 1 2 3; do "$PY" tab.py $k & p+=($!); done; waitall "${p[@]}"        # one gate: out/tab0..5.npz
  for g in "0 1 2 3" "4 5 6"; do p=(); for k in $g; do "$PY" and.py $k & p+=($!); done; waitall "${p[@]}"; done   # two gates in a row: out/and0..6.npz
  p=(); for k in main and or not1 not2 fin end; do "$PY" sim.py $k & p+=($!); done; waitall "${p[@]}"   # moving electrons: app/d/*.p, *.h
  "$PY" sim.py merge
fi

if want sound; then
  if [ -n "$REMAKE" ]; then "$PY" audio.py                        # music, effects, voice: out/mix.wav
  else ffmpeg -y -v error -i ../audio/final-mix.flac out/mix.wav; fi
fi

if want captions; then python3 srt.py; cp out/tr.srt "../The Transistor.srt"; fi

if want render; then                                              # 5,586 pictures, r/000000.jpg on; finished ones are skipped
  dur=$(python3 -c "import json;print(json.load(open('app/timeline.json'))['dur'])")
  p=(); for k in $(seq 0 $((W-1))); do (cd app && node render.mjs out=../r w=1920 fps=24 start=0 end=$dur n=$W k=$k) & p+=($!); done; waitall "${p[@]}"
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  if [ -n "$REMAKE" ] || [ ! -f ../audio/film-sound.m4a ]; then
    snd=(-i out/mix.wav -af "loudnorm=I=-14.5:TP=-1.2:LRA=9:measured_I=-20.91:measured_TP=-3.45:measured_LRA=3.30:measured_thresh=-30.95:offset=0.05:linear=true" -ar 48000 -c:a aac -b:a 224k)
  else snd=(-i ../audio/film-sound.m4a -c:a copy); fi
  ffmpeg -y -v error -framerate 24 -i r/%06d.jpg "${snd[@]}" -map 0:v -map 1:a -c:v libx264 -preset fast -threads 6 -b:v 11M -maxrate 18M -bufsize 30M -pix_fmt yuv420p -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -t 232.7 -movflags +faststart "../The Transistor.mp4"
fi
