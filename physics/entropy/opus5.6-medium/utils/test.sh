#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh film.mp4   (run setup.sh first)
# EVERY=16 bash test.sh film.mp4   instead draws every 16th frame of the film and checks it against checks/frames.sha256
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
for s in voice gas egg; do REMAKE= STEP=$s bash build.sh; done
export PATH=$ROOT/node-v22.24.0-linux-x64/bin:$PATH FONTCONFIG_FILE=$ROOT/fonts/fonts.conf CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; cd src/cos; [ -f nb_d.npy ] || "$PY" sim.py nbody
if [ -n "${EVERY:-}" ]; then L=$(seq 0 $EVERY 5110); else L=${FRAMES:-48 648 1440 3072 4400 4990}; fi
"$PY" ren.py "[n for n in map(int,'$(echo $L)'.split()) if 4091<=n<4716]" out
cd ../film/web; rm -rf ../t
if [ -n "${EVERY:-}" ]; then p=(); for k in 0 1 2 3; do node render.mjs out=../t fps=24 start=0 end=212.9583333333 n=$((EVERY*4)) k=$((EVERY*k)) & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  cd "$ROOT"; mkdir -p src/film/fr; sed 's|src/film/fr/|src/film/t/|' checks/frames.sha256 | sha256sum -c --ignore-missing 2>/dev/null | awk '/OK$/{o++}/FAILED$/{f++;print}END{print o+0" frames identical to the originals, "f+0" different"}'
else for n in $L; do
  node render.mjs out=../t fps=24 start=$(awk "BEGIN{printf \"%.9f\",$n/24}") end=$(awk "BEGIN{printf \"%.9f\",($n+1)/24}") >/dev/null
  f=$(printf %06d $n).jpg; a=$(awk "BEGIN{x=($n-.5)/24;printf \"%.4f\",x<0?0:x}")
  r=$(ffmpeg -hide_banner -nostats -i ../t/$f -ss $a -i "$film" -filter_complex "[0:v]format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  g=different; grep -q "$(sha256sum ../t/$f | cut -c1-64)" "$ROOT/checks/frames.sha256" && g="byte for byte the original picture"
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\",$n/24}") s): $r $g"; done; fi
