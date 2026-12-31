#!/bin/bash
# Makes the film: bash build.sh  ->  out/Resonance.mp4 and out/Resonance.srt
# By default it uses the recorded audio and the rendered plates in this archive. REMAKE=1 makes those again from nothing.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; R=$PWD; PY="$R/venv/bin/python"; [ -x "$PY" ] || PY=python3; export PYTHON=$PY
mkdir -p src/o src/cache src/audio src/seg src/st out; cd src
if [ -n "${REMAKE:-}" ]; then
  "$PY" vo.py; bash ../render_all.sh; "$PY" audio.py
else
  cp -r --update=none ../plates/. o/
  ffmpeg -y -loglevel error -i ../audio/narration.flac audio/vo.wav; ffmpeg -y -loglevel error -i ../audio/final-mix.flac audio/mix.wav
fi
[ -z "${PREPARE_ONLY:-}" ] || exit 0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
N=${FRAMES:-$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")}   # FRAMES=144 makes only the first 6 seconds, as a quick test
export N PY; seq 0 $(((N-1)/48)) | xargs -P"$(nproc)" -I{} sh -c '"$PY" seg.py {} $N'
ls seg/[0-9]*.mp4 | sort | sed "s/.*/file '&'/" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "volume=${GAIN:-4}dB,alimiter=limit=0.72:level=false" -c:a aac -b:a 256k -movflags +faststart -shortest ../out/Resonance.mp4
mkdir -p out; "$PY" srt.py; cp out/film.srt ../out/Resonance.srt; echo "finished: out/Resonance.mp4"
