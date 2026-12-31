#!/bin/bash
# Makes the film from start to finish. REMAKE=1 also makes the ball packing, noise, body, narration and sound again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; [ -d venv ] && export PATH=$PWD/venv/bin:$PATH
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p cache seg out
ffmpeg -y -loglevel error -i audio/vo.flac audio/vo.wav; ffmpeg -y -loglevel error -i audio/mix.flac -c:a pcm_f32le audio/mix.wav
if [ -n "${REMAKE:-}" ]; then python3 prep.py; python3 vo.py; python3 audio.py; fi
bash all.sh; tail -1 all.log | grep -q done && ! grep FAIL all.log
python3 srt.py; bash final.sh
