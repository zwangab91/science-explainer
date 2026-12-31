#!/bin/bash
# Makes the film from start to finish: src/film/out/Chaos.mp4 and src/film/out/film.srt
#   REMAKE_WEATHER=1  runs both 19-day forecasts again (about an hour) instead of using the saved results
#   REMAKE_SOUND=1    records the narration and mixes the sound again instead of using the recordings
#   WORKERS=4         number of pieces drawn at the same time
set -e
cd "$(dirname "$0")"; R="$PWD"
[ -f src/film/pt.so ] || { echo "run setup.sh first"; exit 1; }
if [ "$REMAKE_WEATHER" = 1 ]; then ( cd src/wx; PATH="$R/env-weather/bin:$PATH"
  python ic.py 2026-01-01T00                                   # starting weather from ERA5
  python run.py ic2_8_2026-01-01T00.nc a.npy 26 0              # the model
  python run.py ic2_8_2026-01-01T00.nc b.npy 26 0.3 ); fi      # its twin, 0.3 degrees different
export PATH="$R/env-film/bin:$PATH"
cd src/film; mkdir -p cache audio seg out
[ -f cache/crowd.npy ] && [ "$REMAKE" != 1 ] || python mkcrowd.py   # a thousand pendulums
[ -f cache/ecl.npy ] && [ "$REMAKE" != 1 ] || python ecl.py         # eclipse of 16 July 2186
if [ "$REMAKE_SOUND" = 1 ]; then python vo.py; python audio.py; ffmpeg -y -loglevel error -i audio/mix.wav -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 audio/mix.flac; fi
python srt.py                                                  # captions
bash rs.sh ${WORKERS:-4} $(seq 0 134)                          # 135 pieces of 2 s; run build.sh again to fill any gap
bash final.sh                                                  # join, loudness, encode
