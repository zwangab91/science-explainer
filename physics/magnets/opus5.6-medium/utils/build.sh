#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh    makes everything again, also the voice, the sound, all simulations and all Blender pictures
#   STEP=sims ./build.sh   runs one step only: voice, sims, blender, sound, render or encode
#   JOBS=4                 how many pieces to draw at once (default: number of cores)
# Result: magnets-and-phase-transitions.mp4 and .srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-$(nproc)}
export FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
export LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe   # draw with Mesa's software renderer, as the film was
cd src; mkdir -p sim nail ch
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want voice; then
  if [ -n "$REMAKE" ]; then "$PY" tts.py                                  # vo.wav and timing.json
  else ffmpeg -y -loglevel error -i ../audio/narration.flac vo.wav; fi  # timing.json is already here
  "$PY" fin.py; cp subs.srt ../magnets-and-phase-transitions.srt          # captions
fi

if want sims; then
  cp ../data/flips.npz ../data/crc.txt sim/                             # see "Known gaps" in BUILD.md
  if [ -n "$REMAKE" ]; then rm -f sim/{heat,nail,mesh,cool2,pair}.npz sim/*.npy
    "$PY" sims.py d3; "$PY" sims.py crit 90; "$PY" crit2.py                   # critical picture: 90 updates, then until gold and blue nearly balance
  else cp ../data/mesh.npz sim/; for f in crit_b d3; do xz -dc ../data/$f.npy.xz > sim/$f.npy; done; fi
  [ -f sim/cool2.npz ] || "$PY" sims.py cool 2                            # "start hot", then cooling
  [ -f sim/heat.npz ]  || "$PY" sims.py heat                              # heating curve
  [ -f sim/pair.npz ]  || "$PY" sims.py pair                              # 3% cooler and 3% warmer
  [ -f sim/nail.npz ]  || "$PY" sims.py nail 3                            # patches in the nail
  "$PY" -c "import s_three"                                               # surface of the 3D crowd, sim/mesh.npz, if missing
fi

if want blender; then
  # A picture that already exists is kept. Pictures from the optional blender-frames archives belong in src/nail/.
  if [ -n "$REMAKE" ]; then rm -f nail/*.exr; else cp ../plates/*.exr nail/; fi
  SPP=20 "$PY" nailrun.py plates                                          # hanging nail, lying nail, empty table, glow layers
  SPP=20 "$PY" nailrun.py fall 0 38                                       # the fall
  RW=1440 SPP=10 "$PY" nailend.py 1 84 1 end                              # the last scene
  SPP=32 "$PY" nailend.py 84 85 1 final                                   # its last picture
fi

if want sound; then
  if [ -n "$REMAKE" ]; then "$PY" mix.py                                  # mix.wav, needs vo.wav and sim/
  else ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le mix.wav; fi
fi

if want render; then
  # 118 pieces of 2 seconds each, ch/000.mp4 to ch/117.mp4. Finished pieces are kept, so a stopped run can go on.
  rm -f ch/*.lock ch/*.tmp.mp4; p=(); for i in $(seq $JOBS); do "$PY" main.py $i $JOBS & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  for i in $(seq -f %03g 0 117); do echo "file 'ch/$i.mp4'"; done > list.txt
  ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -i subs.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -threads 6 -preset fast -crf 19 -maxrate 24M -bufsize 48M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -movflags +faststart ../magnets-and-phase-transitions.mp4
fi
