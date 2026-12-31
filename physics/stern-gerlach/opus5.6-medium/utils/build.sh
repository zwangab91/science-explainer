#!/bin/bash
# Makes "Quantum Spin.mp4" from start to finish. Everything it writes goes to build/.
#   bash build.sh                 all steps, using the recorded voice and sound mix in data/
#   REMAKE=1 bash build.sh        also remakes the plate pictures, the voice and the sound mix
#   bash build.sh render encode   only the named steps: physics voice sound captions render encode
#   PICK=60,900 bash build.sh render   only these frame numbers. JOBS=4 sets the number of browsers.
set -euo pipefail
ROOT="$(dirname "$(readlink -f "$0")")"; cd "$ROOT/src"
PY="$ROOT/venv/bin/python"; export CHROME="${CHROME:-$ROOT/browser/chrome-headless-shell-linux64/chrome-headless-shell}"
JOBS=${JOBS:-4}; REMAKE=${REMAKE:-0}; mkdir -p "$ROOT/build/frames" out
[ -e tts ] || ln -s ../models tts
STEPS="${*:-physics voice sound captions render encode}"
want(){ case " $STEPS " in *" $1 "*) return 0;; esac; return 1; }

if want physics && [ "$REMAKE" = 1 ]; then "$PY" phys.py; fi          # app/d/*, results.json
if want voice; then
  if [ "$REMAKE" = 1 ]; then "$PY" tts.py                                # out/vo.wav, app/timeline.json
  else ffmpeg -v error -y -i "$ROOT/data/narration.flac" -c:a pcm_s16le out/vo.wav; fi
fi
if want sound; then
  if [ "$REMAKE" = 1 ]; then "$PY" audio.py                              # out/mix.wav
    ffmpeg -v error -y -i out/mix.wav -af "loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.8:level=false" out/m2.wav
  else ffmpeg -v error -y -i "$ROOT/data/final-mix.flac" -c:a pcm_s16le out/m2.wav; fi
fi
if want captions; then "$PY" srt.py; cp out/film.srt "$ROOT/build/Quantum Spin.srt"; fi
if want render; then
  cd app
  # Frames 0-2919 follow the final timeline. Frames 2920-7148 are the part after the corrected plate scene: they keep the clock of the
  # first cut (259 frames earlier), because beads, wobbling atoms and film grain are placed by absolute time.
  part(){ node render.mjs out="$ROOT/build/frames" w=1920 fps=30 n=$JOBS k=$1 first=$2 last=$3 tl=$4 off=$5 ${PICK:+pick=$PICK}; }
  for seg in "0 2919 timeline 0" "2920 7148 timeline-first 259"; do
    set -- $seg; pids=()
    for ((k=0;k<JOBS;k++)); do part $k $1 $2 $3 $4 & pids+=($!); done
    for p in "${pids[@]}"; do wait $p; done
  done
  cd ..
fi
if want encode; then
  n=$(ls "$ROOT/build/frames" | grep -c '\.jpg$'); [ "$n" = 7149 ] || { echo "$n of 7149 frames are there; run the render step first"; exit 1; }
  ffmpeg -v error -y -framerate 30 -i "$ROOT/build/frames/%06d.jpg" -i out/m2.wav -i out/film.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -disposition:s:0 0 -movflags +faststart "$ROOT/build/Quantum Spin.mp4"
  ls -l "$ROOT/build/Quantum Spin.mp4"
fi
