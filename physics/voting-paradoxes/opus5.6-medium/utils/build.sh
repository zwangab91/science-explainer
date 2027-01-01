#!/bin/bash
# The whole film, start to finish. REMAKE=1 also records the voice again and mixes the sound again.
set -e; cd "$(dirname "$0")"; [ -d venv ] && . venv/bin/activate; mkdir -p work audio; W="$PWD"
g++ -O3 -march=native -ffast-math -shared -fPIC src/rt.cpp -o work/librt.so -lembree4 -lpthread
g++ -O2 -shared -fPIC src/dn.cpp -o work/libdn.so -Iinputs/oidn/include -Linputs/oidn/lib -lOpenImageDenoise "-Wl,-rpath,$W/inputs/oidn/lib"
python3 src/check_votes.py | tee work/results.txt
python3 src/meshes.py
if [ -n "$REMAKE" ]; then for i in 0 1 2 3; do KOK="$W/voice" OMP_NUM_THREADS=1 python3 src/narr.py $i 4 & done; wait; python3 src/audio.py
else mkdir -p audio/lines; for f in audio/lines-flac/*.flac; do ffmpeg -y -loglevel error -i "$f" -c:a pcm_s16le "audio/lines/$(basename "$f" .flac).wav"; done; fi
[ -n "$PREP_ONLY" ] && exit 0
bash src/chunks.sh; bash src/finish.sh
