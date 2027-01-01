#!/bin/bash
# Makes the film from start to finish: src/out/film.mp4 and src/out/film.srt
# REMAKE=1 ./build.sh records the voice and mixes the sound again instead of using the recordings.
set -e
export REMAKE
cd "$(dirname "$0")/src"; mkdir -p cache audio seg out
[ -f pt.so ] || { echo "run setup.sh first"; exit 1; }
python3 phys.py                                   # numbers and feedback loop
python3 -c "import sets; sets.pack(); import film"   # nucleus, and tables shared by the parallel workers
if [ "$REMAKE" = 1 ]; then python3 vo.py; python3 audio.py
else flac -s -f -d audio/vo.flac -o audio/vo.wav; flac -s -f -d audio/mix.flac -o audio/mix.wav; fi
python3 srt.py                                    # captions
bash all.sh                                          # 136 pieces of 2 s; run build.sh again to fill any gap
bash final.sh                                        # join, loudness, encode
