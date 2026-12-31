#!/bin/bash
# Makes the film from start to finish: bash build.sh       (run setup.sh first)
#   REMAKE=1     also records the narration again and solves the starting wave again (otherwise the recorded ones are used)
#   USE_MIX=1    uses the recorded mix audio/final-mix.flac instead of calculating the sound again
#   STEP=...     runs one step only: simulate, sound, render or encode
#   WORKERS=4    how many parts are drawn at once
# Result: aharonov-bohm.mp4 and aharonov-bohm.srt in this folder. Finished parts are kept, so a stopped build can go on.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}
cd src; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want simulate; then
  # The electron wave, solved on a grid. Order matters: the sweep starts from the magnet-off state.
  # steady wave, magnet off: the original result is included, because the film's other waves start from it (see BUILD.md)
  if [ ! -f cache/st_0.000.npy ]; then
    if [ -n "${REMAKE:-}" ]; then "$PY" sim.py 0; else xz -dc ../data/st_0.000.npy.xz > cache/start.tmp; mv cache/start.tmp cache/st_0.000.npy; fi
  fi
  [ -f cache/st_0.700.npy ] || "$PY" runst.py          # steady waves at 0.1 0.2 0.3 0.4 0.5 0.7 flux quanta
  [ -f cache/pk_0.50.npy ]  || "$PY" packet.py .5      # one electron's wave packet passing the coil
  [ -f cache/st_nc.npy ]    || "$PY" nocoil.py s       # steady wave with no coil there at all
  [ -f cache/pk_nc.npy ]    || "$PY" nocoil.py p       # wave packet with no coil
fi

if want sound; then
  if [ -n "${REMAKE:-}" ]; then "$PY" vo.py            # narration: audio/vo.wav, and the line timings cues.json
  else ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav; fi
  if [ -n "${USE_MIX:-}" ]; then ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_f32le audio/mix.wav
  else "$PY" audio.py; fi                              # music, effects and voice: audio/mix.wav
  "$PY" srt.py; cp film.srt ../aharonov-bohm.srt       # captions, from cues.json
fi

if want render; then
  # 30 frames per second, in parts of 240 frames, each drawn by its own process
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
  seq 0 $(((N-1)/240)) | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi

if want encode; then "$PY" finish.py; mv final.mp4 ../aharonov-bohm.mp4; fi   # joins the parts, sets the loudness, encodes
