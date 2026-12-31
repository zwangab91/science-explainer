#!/bin/bash
# Makes the film: ./build.sh            all steps, using the recorded simulations, still pictures and voice
#                 REMAKE=1 ./build.sh   the same, but makes those again first
#                 ./build.sh STEP...    only these steps: prepare simulate people stills voice sound bake crowd render join
# P=4 sets how many pieces are drawn at the same time (use the number of processor cores).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; cd src; mkdir -p seg cache out crowd audio blender/o
PY=$ROOT/venv/bin/python; P=${P:-$(nproc)}; export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
prepare(){ # compile the molecule painter and the ball simulation; unpack the recorded simulations and sound
  g++ -O3 -march=native -ffast-math -fno-finite-math-only -fopenmp -shared -fPIC -std=c++17 -o src/libmolr.so src/molr.cpp
  g++ -O3 -march=native -ffast-math -o wca src/wca.cpp
  "$PY" pack.py unpack
  [ -f audio/vo.wav ] || ffmpeg -loglevel error -i audio/vo.flac -c:a pcm_s16le audio/vo.wav
  [ -f audio/mix.wav ] || ffmpeg -loglevel error -i audio/mix.flac -c:a pcm_f32le audio/mix.wav; }
simulate(){ # one core each; arguments: dimensions, box, small balls, big ball's radius and mass, steps per frame, frames, step, temperature, seed, output, small ball size
  ./wca 3 26 9600 5 60 70 470 .002 1 5 sim/ball 1 & ./wca 2 40 1000 4 40 40 520 .003 1 3 sim/fine 1 & ./wca 2 40 110 4 40 40 520 .003 1 3 sim/coarse 3 & ./wca 2 34 760 3 8 160 420 .003 1 9 sim/share 1 & wait
  "$PY" sim/water2.py 900; }
people(){ # fetches the people from Microsoft Rocketbox and makes their texture sheets
  local B=https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/0943055db6ec570bcef9f2c8b41c9e5467c808f9 s f; mkdir -p rocketbox
  while read -r s f; do [ -f "rocketbox/$f" ] || curl -fsSL --retry 3 --create-dirs -o "rocketbox/$f" "$B/$f"; done < rocketbox.sha256
  (cd rocketbox && sha256sum -c --quiet ../rocketbox.sha256); "$PY" people.py; }
stills(){ # Blender (Cycles) pictures
  "$PY" blender/desk.py q=1 sharp=0; for w in drop tray spoon perrin; do "$PY" blender/small.py w=$w q=.9 s=56 name=$w; done; "$PY" blender/small.py w=glass q=.9 s=48 name=glass; }
voice(){ "$PY" vo.py; }          # writes audio/vo.wav and cues.json (every scene is timed from cues.json)
sound(){ "$PY" audio.py; }       # music and effects, mixed with the voice: audio/mix.wav
bake(){ (cd web && node bake.mjs); }  # poses of the eight people
crowd(){ # the giant ball pushed by a crowd: film frames 2162 to 2692
  local k n=${CROWD:-3} j=(); for ((k=0;k<n;k++)); do node web/render.mjs out=crowd w=1920 fps=24 start=90.1 end=112.2 n=$n k=$k & j+=($!); done; for k in "${j[@]}"; do wait $k; done; }
render(){ # 120 pieces of 48 frames
  local N; N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
  export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
  seq 0 $(((N-1)/48)) | xargs -P"$P" -I{} "$PY" seg.py {} $N; }
join(){ # joins the pieces, sets the loudness, writes the film and its subtitles
  ls seg/[0-9]*.mp4 | sed "s/.*/file '&'/" > list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a -af "volume=4.4dB,alimiter=limit=0.70:attack=3:release=60:level=false,aresample=48000" -c:v libx264 -preset faster -crf 17 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -aac_coder fast -b:a 256k -movflags +faststart -metadata title="Brownian Motion" "out/Brownian Motion.mp4"
  "$PY" srt.py; mv out/film.srt "out/Brownian Motion.srt"; ls -la out; }
if [ $# -gt 0 ]; then for s in "$@"; do echo "== $s"; $s; done; exit; fi
[ -f src/libmolr.so ] || prepare
[ -z "${REMAKE:-}" ] || for s in simulate people stills voice; do echo "== $s"; $s; done
for s in sound bake crowd render join; do echo "== $s"; $s; done
