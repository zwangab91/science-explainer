#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh         also makes again everything that is included ready-made: stars, spectra, stills, narration
#   REMAKE="voice" ./build.sh   makes again only the parts named: stars spectra stills voice
#   STEP=sound ./build.sh       runs one step only: prepare, sound, render or encode
#   SEGMENTS="0 5" STEP=render  draws only these 8-second pieces (0 to 35)
#   MIX=recorded                uses audio/final-mix.flac instead of calculating the music again
#   WORKERS=4                   how many pieces are drawn at once
# Result: atomic-spectra.mp4 and atomic-spectra.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; [ "$REMAKE" = 1 ] && REMAKE="stars spectra stills voice"
export PY MESA_SHADER_CACHE_DISABLE=true PYTHONUTF8=1
cd src; mkdir -p seg cache audio plates
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
again(){ [[ " $REMAKE " == *" $1 "* ]]; }

if want prepare; then
  if again stars; then "$PY" stars.py; fi                          # stars.json
  if again spectra; then "$PY" synth.py; "$PY" spectra.py; fi      # cache/sun.npz, then cache/vega.npz and cache/iron.npz
  if again stills; then                                            # plates/*.exr: scene, light, width, samples
    "$PY" plates.py tubes amb 1920 64; for i in 0 1 2 3; do "$PY" plates.py tubes $i 1920 48; done
    "$PY" plates.py prism amb 2560 64; "$PY" plates.py prism lit 2560 64
    "$PY" plates.py burner amb 1920 96; "$PY" plates.py burner lit 1920 96
    "$PY" plates.py marbles amb 2880 32
  fi
fi

if want sound; then
  if again voice; then "$PY" vo.py; "$PY" comte.py; "$PY" patch_vo.py   # audio/vo.wav and cues.json (start and end of every sentence)
  else ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav; fi
  if [ "${MIX:-}" = recorded ]; then ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_f32le audio/mix.wav
  else "$PY" audio.py; fi                                          # music, effects and voice: audio/mix.wav
  "$PY" srt.py ../atomic-spectra.srt                               # captions, from cues.json
fi

if want render; then                                               # 8,474 frames in 36 pieces of 8 seconds: src/seg/*.mp4
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
  printf '%s\n' ${SEGMENTS:-$(seq 0 $(((N-1)/240)))} | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi

if want encode; then
  for f in seg/[0-9]*.mp4; do echo "file '$f'"; done > list.txt
  ffmpeg -hide_banner -nostats -i audio/mix.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p' > ln.json
  ffmpeg -y -v error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a -af "$("$PY" loudness.py)" -c:v libx264 -preset faster -b:v 9M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart ../atomic-spectra.mp4
fi
